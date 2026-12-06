using System;
using System.Linq;
using Dubito.Core;
using NUnit.Framework;

namespace Dubito.Tests.Core
{
    public partial class ActionTests
    {
        private static void Tick(GameEngine e, double seconds)
        {
            Assert.That(e.AdvanceTime(seconds).Error, Is.EqualTo(CommandError.None));
            Invariants(e.State);
        }
        private static void Leave(GameEngine e, int player)
        {
            Assert.That(e.RemovePlayer(player).Error, Is.EqualTo(CommandError.None));
            Invariants(e.State);
        }
        private static void Won(GameEngine e, int player)
        {
            Assert.That(e.State.WinnerId, Is.EqualTo(player));
            Assert.That(e.State.PendingWinnerId, Is.Null);
            Assert.That(e.State.Phase, Is.EqualTo(GamePhase.Finished));
        }

        [TestCase(TestName = "C-CHR-01")]
        public void TimeoutPreservesPileAndClosesWindow()
        {
            var e = Open(); var pile = e.State.Pile.ToArray(); Tick(e, 45);
            Assert.That(e.State.Pile, Is.EqualTo(pile));
            Assert.That(e.State.RoundRank, Is.EqualTo(CardRank.Seven));
            Assert.That(e.State.ActivePlayerId, Is.EqualTo(2));
            Assert.That(e.State.SkippedTurns[1], Is.EqualTo(1));
            Assert.That(e.State.LastPlay.IsDoubtWindowOpen, Is.False);
        }
        [Test]
        public void ViewExposesOwnSkippedTurnsForTheExclusionWarning()
        {
            var e = Open(); Tick(e, 45);
            Assert.That(PlayerView.Create(e.State, 1).OwnSkippedTurns, Is.EqualTo(1));
            Assert.That(PlayerView.Create(e.State, 2).OwnSkippedTurns, Is.EqualTo(0));
        }
        [TestCase(TestName = "C-CHR-02")]
        public void TimeoutOnEmptyPile() { var e = Game(); Tick(e, 45); AssertEmptyRound(e, 1); }
        [TestCase(TestName = "C-CHR-03")]
        public void SecondConsecutiveSkipExcludesAndStopsTheGame()
        {
            var e = Open(); Tick(e, 45); Play(e, 2, null, e.State.Hands[2].First());
            Discard(e, 0);
            var hand = e.State.Hands[1].ToArray(); Tick(e, 45);
            Assert.That(e.State.TurnOrder, Is.EqualTo(new[] { 0, 2 }));
            Assert.That(e.State.Hands[1], Is.Empty);
            Assert.That(hand.All(c => e.State.RemovedCards.Contains(c)), Is.True);
            AssertStopped(e);
        }
        [TestCase(TestName = "C-CHR-04")]
        public void ConfirmedActionResetsSkips()
        {
            var e = Open(); Tick(e, 45); Play(e, 2, null, e.State.Hands[2].First());
            Discard(e, 0); Play(e, 1, CardRank.Seven, C(CardRank.Four));
            Assert.That(e.State.SkippedTurns[1], Is.Zero);
            Play(e, 2, null, e.State.Hands[2].First());
            Discard(e, 0); Tick(e, 45);
            Assert.That(e.State.TurnOrder.Contains(1), Is.True);
            Assert.That(e.State.SkippedTurns[1], Is.EqualTo(1));
        }
        [TestCase(TestName = "C-CHR-05")]
        public void ElapsedTimeDuringRevelationHasNoEffect()
        { var e = Open(); Doubt(e, 1); var before = e.State; Tick(e, 900); Assert.That(e.State, Is.SameAs(before)); }
        [TestCase(TestName = "C-CHR-06")]
        public void CorrectDoubtResetsElapsedTimer()
        { var e = Open(); Tick(e, 35); Doubt(e, 1); Resolve(e); AssertEmptyRound(e, 1); }
        [TestCase(TestName = "C-CHR-07")]
        public void ActionBeforeExpirationIsAccepted()
        { var e = Open(); Tick(e, 44.9); Play(e, 1, CardRank.Seven, C(CardRank.Four)); Assert.That(e.State.RemainingTurnSeconds, Is.EqualTo(45)); }
        [Test]
        public void CountdownAloneDoesNotMakeCommandsStale()
        {
            // The host ticks time every frame: a command prepared before a tick must stay valid.
            var e = Open();
            var command = new GameCommand(Guid.NewGuid(), e.State.Revision, CommandKind.Play, new[] { C(CardRank.Four) });
            Tick(e, 10);
            Assert.That(e.State.RemainingTurnSeconds, Is.EqualTo(35));
            Send(e, 1, command);
        }
        [TestCase(TestName = "C-CHR-08")]
        public void ActionAfterExpirationIsRejected()
        { var e = Open(); Tick(e, 45); Send(e, 1, new GameCommand(Guid.NewGuid(), e.State.Revision, CommandKind.Play, new[] { C(CardRank.Four) }), CommandError.NotYourTurn); }
        [TestCase(TestName = "C-DOU-09")]
        public void NextPlayerCannotDoubtAfterSkip()
        { var e = Open(); Tick(e, 45); Doubt(e, 2, CommandError.NoDoubtablePlay); }
        [TestCase(TestName = "C-DOU-12")]
        public void WindowNeverReopensAfterFullCycle()
        { var e = Open(false, 2); Tick(e, 45); Tick(e, 45); Doubt(e, 1, CommandError.NoDoubtablePlay); }
        [TestCase(false, TestName = "C-CHR-09")]
        [TestCase(true, TestName = "C-CHR-09 (hôte répondant)")]
        public void SecondSkipConfirmsPendingVictoryWithoutExcludingTheRespondent(bool respondentIsHost)
        {
            var pending = Pending(false);
            var state = new GameState(pending.State);
            state.MutableSkippedTurns[2] = 1;
            var e = new GameEngine(state, hostPlayerId: respondentIsHost ? 2 : 0);
            var hand = state.Hands[2].ToArray();

            Tick(e, 45);

            Won(e, 1);
            Assert.That(e.State.Departure, Is.Null);
            Assert.That(e.State.TurnOrder, Is.EqualTo(state.TurnOrder));
            Assert.That(e.State.Hands[2], Is.EqualTo(hand));
        }

        [TestCase(TestName = "C-VIC-04")]
        public void PendingVictoryConfirmedByTimeout() { var e = Pending(false); Tick(e, 45); Won(e, 1); }

        [TestCase(TestName = "C-VIC-05")]
        public void RespondentDepartureCancelsPendingVictory()
        { var e = Pending(false); Leave(e, 2); AssertStopped(e); }

        [TestCase(false, TestName = "C-VIC-06")]
        [TestCase(true, TestName = "C-VIC-06 (pose honnête)")]
        public void PendingWinnerDepartureStopsWithoutRevelation(bool honest)
        { var e = Pending(honest); Leave(e, 1); AssertStopped(e); }

        [TestCase(TestName = "C-VIC-07")]
        public void FirstDepartureStopsThreePlayerGameWithoutWinner()
        {
            var e = Open();
            Leave(e, 1);
            AssertStopped(e);
            Assert.That(e.State.TurnOrder, Is.EqualTo(new[] { 0, 2 }));
        }

        [TestCase(TestName = "C-VIC-14")]
        [TestCase(TestName = "C-DEC-06")]
        public void HostCanStopWithoutWinner()
        {
            var e = new GameEngine(Pending(true).State, hostPlayerId: 1);
            Assert.That(e.RemovePlayer(1, DepartureReason.Voluntary).Error, Is.EqualTo(CommandError.None));
            Assert.That(e.State.Departure.IsHost, Is.True);
            AssertStopped(e);
            Invariants(e.State);
        }

        [TestCase(TestName = "C-DEC-01")]
        public void ActivePlayerDepartureStopsGame()
        { var e = Open(); Leave(e, 1); AssertStopped(e); }

        [TestCase(TestName = "C-DEC-03")]
        public void BystanderDepartureStopsGame()
        { var e = Open(); Leave(e, 2); AssertStopped(e); }

        [TestCase(true, 1, TestName = "C-DEC-04")]
        [TestCase(true, 2, TestName = "C-DEC-04 (douteur)")]
        [TestCase(true, 0, TestName = "C-DEC-04 (témoin)")]
        [TestCase(false, 1, TestName = "C-DEC-04 (poseur, doute juste)")]
        [TestCase(false, 2, TestName = "C-DEC-04 (douteur, doute juste)")]
        [TestCase(false, 0, TestName = "C-DEC-04 (témoin, doute juste)")]
        public void DepartureDuringDoubtStopsBeforeAnyVerdict(bool honest, int departing)
        {
            var e = Pending(honest);
            Doubt(e, 2);
            var before = e.State;
            Leave(e, departing);
            AssertStopped(e);
            Assert.That(e.ResolveRevelation(e.State.Revision).Error, Is.EqualTo(CommandError.GameFinished));
            Assert.That(e.State.Pile, Is.EqualTo(before.Pile));
            foreach (int remaining in e.State.TurnOrder)
                Assert.That(e.State.Hands[remaining], Is.EqualTo(before.Hands[remaining]));
        }

        [TestCase(true)]
        [TestCase(false)]
        public void RevelationViewNamesPileRecipientUnlessVictoryIsConfirmed(bool honest)
        {
            var e = Pending(honest); Doubt(e, 2);
            Assert.That(PlayerView.Create(e.State, 0).Revelation.PileRecipientId, Is.EqualTo(honest ? (int?)null : 1));
        }

        private static void AssertStopped(GameEngine e)
        {
            Assert.That(e.State.Phase, Is.EqualTo(GamePhase.Finished));
            Assert.That(e.State.WinnerId, Is.Null);
            Assert.That(e.State.PendingWinnerId, Is.Null);
            Assert.That(e.State.Revelation, Is.Null);
            Assert.That(e.State.IsTimerPaused, Is.True);
            foreach (int remaining in e.State.TurnOrder)
                Assert.That(PlayerView.Create(e.State, remaining).AllowedActions, Is.Empty);
        }

        [Test]
        public void ElapsedTimeAndDepartureSnapshotsRemainFrozen()
        {
            var e = Open(); var before = e.State; var hands = before.Hands.SelectMany(h => h).ToArray();
            Tick(e, 10); Assert.That(before.RemainingTurnSeconds, Is.EqualTo(45));
            Assert.That(e.State, Is.Not.SameAs(before)); // new snapshot, same revision (countdown only)
            Assert.That(before.Revision, Is.EqualTo(e.State.Revision));
            Leave(e, 2); Assert.That(before.TurnOrder, Is.EqualTo(new[] { 0, 1, 2 }));
            Assert.That(before.Hands.SelectMany(h => h), Is.EqualTo(hands));
            Assert.That(before.RemovedCards, Is.Empty); Assert.That(before.SkippedTurns, Is.EqualTo(new[] { 0, 0, 0 }));
            AssertStopped(e);
        }

        [Test]
        public void InvalidHostEventsAndDuplicateDeparturesHaveNoEffect()
        {
            var e = Open(); var before = e.State;
            foreach (double seconds in new[] { -1, double.NaN, double.PositiveInfinity, double.NegativeInfinity })
            {
                Assert.That(e.AdvanceTime(seconds).Error, Is.EqualTo(CommandError.InvalidElapsedTime));
                Assert.That(e.State, Is.SameAs(before)); Invariants(e.State);
            }
            foreach (int p in new[] { -1, 3 })
            {
                Assert.That(e.RemovePlayer(p).Error, Is.EqualTo(CommandError.PlayerNotInGame));
                Assert.That(e.State, Is.SameAs(before)); Invariants(e.State);
            }
            Doubt(e, 1); Leave(e, 0); before = e.State;
            Assert.That(e.RemovePlayer(0).Error, Is.EqualTo(CommandError.GameFinished));
            Assert.That(e.State, Is.SameAs(before)); Invariants(e.State);
        }

        [TestCase(CommandKind.Doubt)]
        [TestCase(CommandKind.Discard)]
        public void EveryConfirmedActionResetsInactivity(CommandKind kind)
        {
            var e = Open(); Tick(e, 45); Tick(e, 45); Tick(e, 45);
            Assert.That(e.State.SkippedTurns[1], Is.EqualTo(1));
            Doubt(e, 1, CommandError.NoDoubtablePlay);
            Assert.That(e.State.SkippedTurns[1], Is.EqualTo(1));
            // Create a new legal doubtable play while preserving the skip counter.
            var s = new GameState(e.State);
            s.LastPlay = new LastPlay(0, 1, CardRank.Seven, s.Pile);
            e = new GameEngine(s);
            Send(e, 1, new GameCommand(Guid.NewGuid(), s.Revision, kind));
            Assert.That(e.State.SkippedTurns[1], Is.Zero);
        }

        [Test]
        public void LargeElapsedDeltaSpansTurnsAndStopsAtFirstExclusion()
        {
            var e = Open(); Tick(e, 100);
            Assert.That(e.State.ActivePlayerId, Is.EqualTo(0));
            Assert.That(e.State.RemainingTurnSeconds, Is.EqualTo(35));
            Assert.That(e.State.SkippedTurns, Is.EqualTo(new[] { 0, 1, 1 }));
            Tick(e, 1000); Assert.That(e.State.Phase, Is.EqualTo(GamePhase.Finished));
            Assert.That(e.State.TurnOrder, Has.Count.EqualTo(2));
            AssertStopped(e);
        }
    }
}
