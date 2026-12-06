using System.Linq;
using Dubito.Core;
using Dubito.Networking;
using Dubito.Presentation;
using NUnit.Framework;

namespace Dubito.Tests
{
    // Step 2.5 wording and timing, on real games (no rule is re-implemented here).
    public sealed class RevelationScriptTests
    {
        static LocalGameSession NewSession() => new LocalGameSession(new GameConfig(3), new SystemRandomSource(7));

        // The controlled player opens with one card announced as `announced`, the next player doubts.
        static PlayerView PlayThenDoubt(LocalGameSession session, Card card, CardRank announced)
        {
            int accused = session.ControlledPlayerId;
            session.Play(new[] { card }, announced);
            int next = session.CurrentView.ActivePlayerId;
            Assert.That(next, Is.Not.EqualTo(accused));
            session.SetControlledPlayer(next);
            session.Doubt();
            Assert.That(session.CurrentView.Phase, Is.EqualTo(GamePhase.Revelation));
            return session.CurrentView;
        }

        [Test]
        public void LieIsMensongeAndTheLiarPicksUp()
        {
            var session = NewSession();
            int liar = session.ControlledPlayerId;
            var card = session.CurrentView.Hand[0];
            var announced = card.Rank == CardRank.King ? CardRank.Queen : CardRank.King;
            var view = PlayThenDoubt(session, card, announced);

            Assert.That(RevelationScript.Verdict(view.Revelation), Is.EqualTo("MENSONGE"));
            Assert.That(RevelationScript.PickerId(view.Revelation), Is.EqualTo(liar));
            Assert.That(RevelationScript.Outcome(view.Revelation, view.PileCount),
                Is.EqualTo($"{CardNames.PlayerName(liar)} a menti et ramasse le tas (1 carte)"));
        }

        [Test]
        public void TruthIsVeriteAndTheDoubterPicksUp()
        {
            var session = NewSession();
            var card = session.CurrentView.Hand[0];
            var view = PlayThenDoubt(session, card, card.Rank);

            Assert.That(RevelationScript.Verdict(view.Revelation), Is.EqualTo("VÉRITÉ"));
            Assert.That(RevelationScript.PickerId(view.Revelation), Is.EqualTo(view.Revelation.DoubterId));
            StringAssert.Contains("ramasse le tas", RevelationScript.Outcome(view.Revelation, view.PileCount));
        }

        [Test]
        public void FullScreenWordingNamesBothPlayersAndThePicker()
        {
            var session = NewSession();
            int liar = session.ControlledPlayerId;
            var card = session.CurrentView.Hand[0];
            var announced = card.Rank == CardRank.King ? CardRank.Queen : CardRank.King;
            var view = PlayThenDoubt(session, card, announced);
            var r = view.Revelation;

            Assert.That(RevelationScript.Title(r), Is.EqualTo($"{CardNames.PlayerName(r.DoubterId)} doute de {CardNames.PlayerName(liar)}"));
            Assert.That(RevelationScript.Claim(r, view.RoundRank), Is.EqualTo($"{CardNames.PlayerName(liar)} a annoncé 1 × {CardNames.Rank(announced)}"));
            Assert.That(RevelationScript.PickUp(r, view.PileCount), Is.EqualTo($"{CardNames.PlayerName(liar)} ramasse la carte"));
            Assert.That(RevelationScript.IsOffRank(r.Cards[0], view.RoundRank), Is.True);
        }

        [Test]
        public void RevelationLastsAboutThreeSeconds()
        {
            Assert.That(RevelationScript.Duration(2), Is.InRange(2.5f, 3.5f));
            Assert.That(RevelationScript.FlipsEnd(4), Is.LessThan(RevelationScript.SlideStart(4)));
            // The network host resolves after a fixed delay: the presentation of 4 cards must fit in it.
            Assert.That(RevelationScript.Duration(4), Is.LessThanOrEqualTo((float)HostAuthority.RevelationDelaySeconds));
        }

        [Test]
        public void TimeoutMessageNamesTheSkippedPlayer()
        {
            var session = NewSession();
            var before = session.CurrentView;
            session.Tick(45);
            var after = session.CurrentView;
            string name = CardNames.PlayerName(before.ActivePlayerId);
            // First skipped turn of the player shown: the warning comes with the message (UX §5).
            Assert.That(TableMessageText.AfterTimeout(before, after),
                Is.EqualTo($"Temps écoulé : tour de {name} sauté. Encore un et {name} sera exclu"));
        }

        [Test]
        public void ExclusionWarningOnlyAfterOneSkippedTurnOnOwnTurn()
        {
            var session = NewSession();
            int first = session.ControlledPlayerId;
            Assert.That(TableMessageText.ExclusionWarning(session.CurrentView), Is.Empty);
            // Everyone times out once: the turn comes back to the first player with one skipped turn.
            for (int i = 0; i < 3; i++) session.Tick(45);
            var view = session.CurrentView;
            Assert.That(view.ActivePlayerId, Is.EqualTo(first));
            Assert.That(TableMessageText.ExclusionWarning(view), Is.EqualTo("Encore un tour sauté et tu seras exclu"));
        }

        [Test]
        public void HotSeatNamesThePlayerInsteadOfTu()
        {
            var session = NewSession();
            int first = session.ControlledPlayerId;
            for (int i = 0; i < 3; i++) session.Tick(45);
            var view = session.CurrentView;
            try
            {
                PlayerVoice.HotSeat = true;
                Assert.That(PlayerVoice.Addresses(view, first), Is.False);
                Assert.That(TableMessageText.ExclusionWarning(view),
                    Is.EqualTo($"Encore un tour sauté et {CardNames.PlayerName(first)} sera exclu"));
            }
            finally { PlayerVoice.HotSeat = false; }
            Assert.That(PlayerVoice.Addresses(view, first), Is.True);
        }

        [Test]
        public void StoppedGameShowsWhoLeftWithoutAWinner()
        {
            var session = NewSession();
            int player = session.ControlledPlayerId;
            session.RemovePlayer(player);

            Assert.That(TableMessageText.ResultTitle(session.CurrentView), Is.EqualTo("Partie interrompue"));
            Assert.That(TableMessageText.DepartureCause(session.CurrentView),
                Is.EqualTo($"{CardNames.PlayerName(player)} a perdu la connexion."));
        }

        [Test]
        public void NoBannerOrWinnerAtTheStart()
        {
            var view = NewSession().CurrentView;
            Assert.That(TableMessageText.PendingVictory(view), Is.Empty);
            Assert.That(TableMessageText.ResultTitle(view), Is.Empty);
        }
    }
}
