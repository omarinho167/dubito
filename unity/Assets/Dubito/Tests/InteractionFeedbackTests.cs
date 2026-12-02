using System;
using System.Linq;
using Dubito.Core;
using Dubito.Networking;
using Dubito.Presentation;
using NUnit.Framework;

namespace Dubito.Tests
{
    public sealed class InteractionFeedbackTests
    {
        static ScreenCardArea Area(float x) => new ScreenCardArea(new ScreenPoint(x, 0), new ScreenPoint(x, 80),
            new ScreenPoint(x + 40, 80), new ScreenPoint(x + 40, 0));

        [Test]
        public void LoupeRetainsSixPixelMarginThenRequiresThirtyMilliseconds()
        {
            var areas = new[] { Area(0), Area(20) };
            var target = new HandLoupeTarget();
            Assert.That(target.Tick(areas, 10, 40, 0), Is.Zero);
            Assert.That(target.Tick(areas, 26, 40, 1), Is.Zero, "6 px inside the neighbour keeps the current target");
            Assert.That(target.Tick(areas, 27, 40, .029f), Is.Zero);
            Assert.That(target.Tick(areas, 27, 40, .001f), Is.EqualTo(1));
        }

        [Test]
        public void LoupeChangeMustBeContinuousAndClickHasNoAddedDelay()
        {
            var areas = new[] { Area(0), Area(20) };
            var target = new HandLoupeTarget();
            target.Tick(areas, 10, 40, 0);
            target.Tick(areas, 30, 40, .020f);
            target.Tick(areas, 10, 40, .010f);
            Assert.That(target.Tick(areas, 30, 40, .020f), Is.Zero);
            Assert.That(target.Tick(areas, 30, 40, 0, true), Is.EqualTo(1));
            target.Reset();
            Assert.That(target.Target, Is.EqualTo(-1));
            Assert.That(target.Tick(areas, 10, 40, 0), Is.Zero);
        }

        [Test]
        public void LoupeReachesEveryStableCardIncludingBothEndsWithOneToFiftyOneCards()
        {
            // D-141 also covers pickup hands of 40–51, not only the 26-card two-player deal.
            for (int count = 1; count <= 51; count++)
            {
                var areas = Enumerable.Range(0, count).Select(i => Area(i * 20)).ToArray();
                var target = new HandLoupeTarget();
                for (int i = 0; i < count; i++) Assert.That(target.Tick(areas, i * 20 + 10, 40, .030f), Is.EqualTo(i));
                for (int i = count - 1; i >= 0; i--) Assert.That(target.Tick(areas, i * 20 + 10, 40, .030f), Is.EqualTo(i));
                Assert.That(target.Tick(areas, -20, 40, 0), Is.EqualTo(-1));
            }
        }

        [Test]
        public void EmptyAndDegenerateFanCannotCapturePointer()
        {
            var target = new HandLoupeTarget();
            Assert.That(target.Tick(Array.Empty<ScreenCardArea>(), 0, 0, 1), Is.EqualTo(-1));
            Assert.That(HandLoupeTarget.Pick(new[] { default(ScreenCardArea) }, 100, 100), Is.EqualTo(-1));
        }

        [TestCase(0, 1.22f, .012f, 0f)]
        [TestCase(1, 1.10f, .005f, .008f)]
        [TestCase(2, 1.04f, .002f, .016f)]
        [TestCase(25, 1f, 0f, .016f)]
        public void LoupeFalloffAndSpreadCap(int distance, float scale, float lift, float spread)
        {
            var pose = HandLoupePose.For(distance, 0, false);
            Assert.That(pose.Scale, Is.EqualTo(scale).Within(.00001));
            Assert.That(pose.Lift, Is.EqualTo(lift).Within(.00001));
            Assert.That(pose.Spread, Is.EqualTo(spread).Within(.00001));
            var left = HandLoupePose.For(0, distance, true);
            Assert.That(left.Spread, Is.EqualTo(-spread).Within(.00001));
            Assert.That(left.Lift, Is.LessThanOrEqualTo(HandLoupePose.MaxLift));
        }

        [Test]
        public void SelectedCardReturnsToFullSizeAndStaysClearlyRaisedWithoutHover()
        {
            var rest = HandLoupePose.For(0, -1, true);
            Assert.That(rest.Scale, Is.EqualTo(1)); Assert.That(rest.Lift, Is.EqualTo(HandLoupePose.SelectedLift)); // D-140: 5.5 cm Assert.That(rest.Spread, Is.Zero);
            var hovered = HandLoupePose.For(0, 0, true);
            Assert.That(hovered.Scale, Is.EqualTo(1.22f)); Assert.That(hovered.Lift, Is.EqualTo(HandLoupePose.MaxLift));
        }

        [Test]
        public void Hold590MillisecondsDoesNotSend600SendsExactlyOnceEvenHeldTwoSeconds()
        {
            var hold = new DoubtHoldGesture(); hold.Press(HoldSource.Mouse, 10);
            Assert.That(hold.Tick(10.590, true), Is.False);
            Assert.That(hold.Progress, Is.EqualTo(.590 / .6).Within(.00001));
            int sent = hold.Tick(10.600, true) ? 1 : 0;
            for (int ms = 610; ms <= 2000; ms += 10) if (hold.Tick(10 + ms / 1000.0, true)) sent++;
            Assert.That(sent, Is.EqualTo(1)); Assert.That(hold.Progress, Is.EqualTo(1));
        }

        [Test]
        public void MouseAndDShareOneRealClockWithoutRestartOrDoubleSpeed()
        {
            var hold = new DoubtHoldGesture(); hold.Press(HoldSource.Keyboard, 0);
            hold.Tick(.2, true); hold.Press(HoldSource.Mouse, .2);
            Assert.That(hold.Tick(.3, true), Is.False);
            Assert.That(hold.Progress, Is.EqualTo(.5f).Within(.00001));
            Assert.That(hold.Tick(.590, true), Is.False); Assert.That(hold.Tick(.600, true), Is.True);
        }

        [TestCase(HoldCancelReason.Release)]
        [TestCase(HoldCancelReason.Exit)]
        [TestCase(HoldCancelReason.Escape)]
        [TestCase(HoldCancelReason.FocusLoss)]
        [TestCase(HoldCancelReason.Unavailable)]
        [TestCase(HoldCancelReason.SeatChange)]
        public void HoldCancellationClearsProgressAndNeedsFreshPress(HoldCancelReason reason)
        {
            var hold = new DoubtHoldGesture(); hold.Press(HoldSource.Mouse, 0); hold.Press(HoldSource.Keyboard, 0);
            hold.Tick(.590, true); hold.Cancel(reason);
            Assert.That(hold.Progress, Is.Zero); Assert.That(hold.Held, Is.False); Assert.That(hold.Tick(2, true), Is.False);
            hold.Press(HoldSource.Keyboard, 3);
            Assert.That(hold.Tick(3.590, true), Is.False); Assert.That(hold.Tick(3.600, true), Is.True);
        }

        [TestCase(HoldSource.Mouse)]
        [TestCase(HoldSource.Keyboard)]
        public void ReleasingEitherHeldSourceCancelsBoth(HoldSource source)
        {
            var hold = new DoubtHoldGesture(); hold.Press(HoldSource.Mouse, 0); hold.Press(HoldSource.Keyboard, .2);
            hold.Tick(.5, true); hold.Release(source);
            Assert.That(hold.Progress, Is.Zero); Assert.That(hold.Tick(.6, true), Is.False);
            hold.Press(source, 1); Assert.That(hold.Tick(1.6, false), Is.False); Assert.That(hold.Tick(2, true), Is.False);
        }

        [Test]
        public void FifthCardRefusalPreservesAllFourIdentitiesAndTheirOrder()
        {
            var hand = Session().CurrentView.Hand;
            var selection = new CardSelection();
            foreach (var card in hand.Take(4)) selection.Toggle(card);
            var original = selection.Cards.ToArray();
            Assert.That(selection.Toggle(hand[4]), Is.False);
            Assert.That(selection.Cards, Is.EqualTo(original));
        }

        [TestCase(true, false, true, true, ButtonFeedbackState.Pending)]
        [TestCase(false, false, true, true, ButtonFeedbackState.Disabled)]
        [TestCase(false, true, true, true, ButtonFeedbackState.Press)]
        [TestCase(false, true, false, true, ButtonFeedbackState.Hover)]
        [TestCase(false, true, false, false, ButtonFeedbackState.Rest)]
        public void OneButtonResolverEnforcesStatePriority(bool pending, bool enabled, bool press, bool hover, ButtonFeedbackState expected)
        { Assert.That(ButtonFeedbackResolver.Resolve(pending, enabled, press, hover), Is.EqualTo(expected)); }

        static LocalGameSession Session() => new LocalGameSession(new GameConfig(3), new SystemRandomSource(2303));

        [Test]
        public void PendingPlayIgnoresTimerAndUnrelatedRevisionButRecognizesExactAcceptedCards()
        {
            var session = Session(); var before = session.CurrentView; var cards = before.Hand.Take(2).ToArray();
            var pending = new PendingTableCommand(before, CommandKind.Play, cards, CardRank.Queen);
            session.Tick(.2); Assert.That(pending.AppliedBy(session.CurrentView), Is.False);
            session.Play(cards, CardRank.Queen); Assert.That(pending.AppliedBy(session.CurrentView), Is.True);
            var wrongCards = new PendingTableCommand(before, CommandKind.Play, before.Hand.Skip(2).Take(2), CardRank.Queen);
            Assert.That(wrongCards.AppliedBy(session.CurrentView), Is.False);

            session = Session(); before = session.CurrentView;
            pending = new PendingTableCommand(before, CommandKind.Play, before.Hand.Take(1), CardRank.Ace);
            session.RemovePlayer(before.TurnOrder.Last()); Assert.That(pending.AppliedBy(session.CurrentView), Is.False);
            session.Tick(46); Assert.That(pending.AppliedBy(session.CurrentView), Is.False);
        }

        [TestCase(CommandKind.Doubt)]
        [TestCase(CommandKind.Discard)]
        public void PendingDoubtOrDiscardRecognizesItsOwnResult(CommandKind kind)
        {
            var session = Session(); session.Play(session.CurrentView.Hand.Take(1).ToArray(), CardRank.Ace);
            session.SetControlledPlayer(session.CurrentView.ActivePlayerId);
            var before = session.CurrentView; var pending = new PendingTableCommand(before, kind);
            session.Tick(.1); Assert.That(pending.AppliedBy(session.CurrentView), Is.False);
            if (kind == CommandKind.Doubt) session.Doubt(); else session.Discard();
            Assert.That(pending.AppliedBy(session.CurrentView), Is.True);
            Assert.That(new PendingTableCommand(before, kind == CommandKind.Doubt ? CommandKind.Discard : CommandKind.Doubt).AppliedBy(session.CurrentView), Is.False);
        }

        static LocalGameSession PendingVictory()
        {
            var session = Session(); int opener = session.ControlledPlayerId;
            for (int steps = 0; steps < 100 && !session.CurrentView.PendingWinnerId.HasValue; steps++)
            {
                session.SetControlledPlayer(session.CurrentView.ActivePlayerId);
                if (session.ControlledPlayerId == opener || session.CurrentView.PileCount == 0)
                    session.Play(session.CurrentView.Hand.Take(4).ToArray(), session.CurrentView.RoundRank ?? CardRank.Ace);
                else session.Discard();
            }
            Assert.That(session.CurrentView.PendingWinnerId.HasValue, Is.True);
            session.SetControlledPlayer(session.CurrentView.ActivePlayerId); return session;
        }

        [Test]
        public void PendingPlayConfirmingWinnerDoesNotMistakeTimeoutForAcceptance()
        {
            var session = PendingVictory(); var before = session.CurrentView; var cards = before.Hand.Take(1).ToArray();
            var pending = new PendingTableCommand(before, CommandKind.Play, cards, before.RoundRank.Value);
            session.Play(cards, before.RoundRank.Value);
            Assert.That(pending.AppliedBy(session.CurrentView), Is.True);
            Assert.That(session.CurrentView.Hand, Is.EqualTo(before.Hand), "RULES §6: no new cards moved");
            session = PendingVictory(); before = session.CurrentView;
            pending = new PendingTableCommand(before, CommandKind.Play, before.Hand.Take(1), before.RoundRank.Value);
            session.Tick(46);
            Assert.That(session.CurrentView.Phase, Is.EqualTo(GamePhase.Finished));
            Assert.That(pending.AppliedBy(session.CurrentView), Is.False);
        }
    }
}
