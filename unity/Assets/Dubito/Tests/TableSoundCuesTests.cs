using System.Linq;
using Dubito.Core;
using Dubito.Networking;
using Dubito.Presentation;
using NUnit.Framework;

namespace Dubito.Tests
{
    // UX §7: which sound each public change of the table plays, on real local games.
    public sealed class TableSoundCuesTests
    {
        static LocalGameSession NewSession() => new LocalGameSession(new GameConfig(3), new SystemRandomSource(7));

        [Test]
        public void NewGameShufflesAndAPlayPlacesCards()
        {
            var session = NewSession();
            var start = session.CurrentView;
            Assert.That(TableSoundCues.For(null, start), Is.EqualTo(new[] { TableCue.Shuffle }));
            session.Play(new[] { start.Hand[0] }, start.Hand[0].Rank);
            Assert.That(TableSoundCues.For(start, session.CurrentView), Does.Contain(TableCue.Place));
        }

        [Test]
        public void ResolvedDoubtPicksUpThePile()
        {
            var session = NewSession();
            var card = session.CurrentView.Hand[0];
            session.Play(new[] { card }, card.Rank);
            session.SetControlledPlayer(session.CurrentView.ActivePlayerId);
            session.Doubt();
            var during = session.CurrentView;
            Assert.That(during.Phase, Is.EqualTo(GamePhase.Revelation));
            session.ResolveRevelation();
            Assert.That(TableSoundCues.For(during, session.CurrentView), Does.Contain(TableCue.PickUp));
        }

        [Test]
        public void DiscardEmptiesThePileWithItsOwnSound()
        {
            var session = NewSession();
            var card = session.CurrentView.Hand[0];
            session.Play(new[] { card }, card.Rank);
            session.SetControlledPlayer(session.CurrentView.ActivePlayerId);
            var before = session.CurrentView;
            session.Discard();
            var after = session.CurrentView;
            Assume.That(after.PileCount, Is.EqualTo(0));
            Assert.That(TableSoundCues.For(before, after), Is.EqualTo(new[] { TableCue.Discard }));
        }

        [Test]
        public void TicksOnlyInTheLastTenSecondsOfYourOwnTurn()
        {
            var view = NewSession().CurrentView;
            Assume.That(view.ActivePlayerId, Is.EqualTo(view.PlayerId));
            Assert.That(TableSoundCues.ForSecond(view, 11), Is.Null);
            Assert.That(TableSoundCues.ForSecond(view, 10), Is.EqualTo(TableCue.Tick));
            Assert.That(TableSoundCues.ForSecond(view, 3), Is.EqualTo(TableCue.LastTick));
            Assert.That(TableSoundCues.ForSecond(view, 0), Is.Null);
        }
    }
}
