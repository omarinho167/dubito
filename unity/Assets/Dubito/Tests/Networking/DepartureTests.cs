using System;
using System.Collections.Generic;
using System.Linq;
using Dubito.Core;
using Dubito.Networking;
using Dubito.Protocol;
using NUnit.Framework;

namespace Dubito.Tests.Networking
{
    // Step 3.5 (RULES §5 and §7): departures, skipped turns and exclusions over the real byte path.
    // The rules themselves are covered by the Core C-DEC/C-CHR tests; here we check what every client receives.
    public class DepartureTests
    {
        sealed class Table
        {
            public readonly HostAuthority Host = new HostAuthority();
            public readonly Dictionary<int, NetworkGameSession> Clients = new Dictionary<int, NetworkGameSession>();
            public readonly Dictionary<int, List<TableEventMessage>> Events = new Dictionary<int, List<TableEventMessage>>();

            public Table(int players, int seed = 11)
            {
                Host.SetHostConnection(0);
                for (int c = 0; c < players; c++)
                {
                    int connection = c;
                    var session = new NetworkGameSession(bytes => Deliver(Host.Receive(connection, bytes)));
                    Clients[connection] = session;
                    Events[connection] = new List<TableEventMessage>();
                    session.TableEvent += e => Events[connection].Add(e);
                    Deliver(Host.Receive(connection, ProtocolCodec.Encode(new HelloMessage(ProtocolInfo.Version, $"Joueur {c + 1}"))));
                }
                Deliver(Host.StartGame(new SystemRandomSource(seed)));
            }

            public void Deliver(IReadOnlyList<OutgoingPacket> packets)
            {
                foreach (var p in packets)
                    if (p.Payload != null && Clients.TryGetValue(p.ConnectionId, out var client)) client.Receive(p.Payload);
            }

            // Connection ids equal player ids here (joined in order 0, 1, 2…).
            public PlayerView View(int player) => Clients[player].CurrentView;
            public int Active => Clients.Values.First().CurrentView.ActivePlayerId;

            public void Leave(int player)
            {
                Clients.Remove(player);
                Deliver(Host.Disconnect(player));
            }
        }

        [TestCase(TestName = "C-DEC-01 (réseau)")]
        public void ActiveGuestDisconnectStopsEveryRemainingClient()
        {
            var t = new Table(3);
            if (t.Active == 0) t.Deliver(t.Host.Tick(45));
            int active = t.Active;
            t.Leave(active);
            AssertStopped(t, active);
        }

        [TestCase(TestName = "C-DEC-03 (réseau)")]
        public void BystanderDepartureStopsEveryRemainingClient()
        {
            var t = new Table(4);
            var order = t.View(0).TurnOrder;
            int bystander = order.Skip(2).First(p => p != 0);
            t.Leave(bystander);
            AssertStopped(t, bystander);
        }

        static void AssertStopped(Table t, int departed, DepartureReason reason = DepartureReason.Disconnected, bool host = false)
        {
            foreach (var client in t.Clients.Values)
            {
                var view = client.CurrentView;
                Assert.That(view.Phase, Is.EqualTo(GamePhase.Finished));
                Assert.That(view.WinnerId, Is.Null);
                Assert.That(view.Departure.PlayerId, Is.EqualTo(departed));
                Assert.That(view.Departure.Reason, Is.EqualTo(reason));
                Assert.That(view.Departure.IsHost, Is.EqualTo(host));
                Assert.That(view.Revelation, Is.Null);
                Assert.That(view.PendingWinnerId, Is.Null);
                Assert.That(view.TurnOrder, Has.No.Member(departed));
                Assert.That(view.AllowedActions, Is.Empty);
            }
        }

        [Test]
        public void TimeoutIsAnnouncedThenSecondTimeoutStopsTheGame()
        {
            var t = new Table(3);
            int first = t.Active;
            t.Deliver(t.Host.Tick(45));
            Assert.That(t.Events.Values.All(list => list.Single().Kind == TableEventKind.TurnSkipped &&
                list.Single().PlayerId == first), Is.True);
            for (int i = 0; i < 3; i++) t.Deliver(t.Host.Tick(45));
            AssertStopped(t, first, DepartureReason.Inactivity, first == 0);
        }

        [TestCase(TestName = "C-DEC-04 (réseau)")]
        public void DepartureDuringRevelationStopsBeforeVerdict()
        {
            var t = new Table(4);
            int accused = t.Active;
            var hand = t.View(accused).Hand;
            var card = hand[0];
            t.Clients[accused].Play(new[] { card }, card.Rank == CardRank.King ? CardRank.Queen : CardRank.King);
            int doubter = t.Active;
            t.Clients[doubter].Doubt();
            Assert.That(t.View(doubter).Phase, Is.EqualTo(GamePhase.Revelation));
            int bystander = t.View(doubter).TurnOrder.First(p => p != accused && p != doubter && p != 0);
            t.Leave(bystander);
            AssertStopped(t, bystander);
            Assert.That(t.Host.Tick(HostAuthority.RevelationDelaySeconds), Is.Empty);
            Assert.That(t.View(accused).Hand, Is.EqualTo(hand.Skip(1)));
        }

        [TestCase(4, TestName = "C-DEC-11")]
        [TestCase(3, TestName = "C-DEC-11 (revanche à deux)")]
        [TestCase(2, TestName = "C-DEC-11 (un seul restant)")]
        public void VoluntaryDepartureStopsTheGameAndOnlySurvivorsCanRematch(int players)
        {
            var t = new Table(players);
            t.Clients[1].Leave();
            t.Clients.Remove(1);
            AssertStopped(t, 1, DepartureReason.Voluntary);
            foreach (var client in t.Clients.Values)
                Assert.That(client.PlayerNames[client.CurrentView.Departure.PlayerId], Is.EqualTo("Joueur 2"));

            Assert.That(t.Host.Disconnect(1), Is.Empty, "transport closure must not replace the cause");
            var ended = t.View(0);
            Assert.That(t.Host.CanRematch, Is.EqualTo(players > 2));
            t.Deliver(t.Host.Rematch(new SystemRandomSource(812)));
            if (players == 2)
            {
                Assert.That(t.View(0), Is.SameAs(ended));
                return;
            }

            var expectedNames = t.Clients.Keys.Select(c => $"Joueur {c + 1}").ToArray();
            foreach (var client in t.Clients.Values)
            {
                Assert.That(client.Lobby, Is.Null);
                Assert.That(client.CurrentView.Phase, Is.EqualTo(GamePhase.Playing));
                Assert.That(client.CurrentView.Departure, Is.Null);
                Assert.That(client.CurrentView.Revision, Is.GreaterThan(ended.Revision));
                Assert.That(client.SeatOrder, Has.Count.EqualTo(players - 1));
                Assert.That(client.PlayerNames.Values, Is.EquivalentTo(expectedNames));
            }

            var stale = new CommandMessage(Guid.NewGuid(), ended.Revision, CommandKind.Doubt);
            var reply = t.Host.Receive(0, ProtocolCodec.Encode(stale));
            var rejection = (CommandRejectedMessage)ProtocolCodec.Decode(reply[0].Payload).Message;
            Assert.That(rejection.Error, Is.EqualTo(CommandError.StaleRevision));
        }

        [TestCase(false, TestName = "C-DEC-06 (réseau)")]
        [TestCase(true, TestName = "C-DEC-06 (exclusion de l’hôte)")]
        public void HostDepartureEndsTheMatchWithItsCause(bool idle)
        {
            var t = new Table(2);
            if (idle)
            {
                if (t.Active != 0)
                {
                    var card = t.View(t.Active).Hand[0];
                    t.Clients[t.Active].Play(new[] { card }, card.Rank);
                }
                for (int i = 0; i < 3; i++) t.Deliver(t.Host.Tick(45));
            }
            else t.Clients[0].Leave();

            AssertStopped(t, 0, idle ? DepartureReason.Inactivity : DepartureReason.Voluntary, true);
            Assert.That(t.Host.CanRematch, Is.False);
        }

        [TestCase(TestName = "C-CHR-09 (réseau, hôte répondant)")]
        public void HostsSecondSkipConfirmsVictoryAndKeepsBothPlayersConnected()
        {
            var t = new Table(2);
            while (t.View(1).Hand.Count > 4)
            {
                int active = t.Active;
                var view = t.View(active);
                var cards = view.Hand.Take(active == 1 ? 4 : 1).ToArray();
                t.Clients[active].Play(cards, view.RoundRank ?? cards[0].Rank);
            }
            Assert.That(t.Active, Is.Zero);
            t.Deliver(t.Host.Tick(45));
            Assert.That(t.View(0).OwnSkippedTurns, Is.EqualTo(1));
            t.Clients[1].Play(t.View(1).Hand, t.View(1).RoundRank.Value);
            Assert.That(t.View(0).PendingWinnerId, Is.EqualTo(1));

            t.Deliver(t.Host.Tick(45));

            foreach (var client in t.Clients.Values)
            {
                Assert.That(client.CurrentView.Phase, Is.EqualTo(GamePhase.Finished));
                Assert.That(client.CurrentView.WinnerId, Is.EqualTo(1));
                Assert.That(client.CurrentView.Departure, Is.Null);
                Assert.That(client.CurrentView.TurnOrder, Has.Count.EqualTo(2));
            }
            Assert.That(t.Host.PlayerCount, Is.EqualTo(2));
            Assert.That(t.Host.CanRematch, Is.True);
        }

        [Test]
        public void LeaveObservedDuringRevelationTakesPriorityOverItsDelayedContinuation()
        {
            var t = new Table(3);
            int accused = t.Active;
            var card = t.View(accused).Hand[0];
            t.Clients[accused].Play(new[] { card }, card.Rank);
            t.Clients[t.Active].Doubt();
            t.Clients.Remove(1);

            t.Deliver(t.Host.Receive(1, ProtocolCodec.Encode(new LeaveMessage()), HostAuthority.RevelationDelaySeconds));

            AssertStopped(t, 1, DepartureReason.Voluntary);
        }

        [TestCase(TestName = "C-DEC-07 (réseau)")]
        public void JoiningAGameInProgressIsRefusedWithAReason()
        {
            var t = new Table(2);
            var refusals = new List<JoinRefusal>();
            var late = new NetworkGameSession(_ => { });
            late.JoinRefused += refusals.Add;
            t.Clients[9] = late;
            var packets = t.Host.Receive(9, ProtocolCodec.Encode(new HelloMessage(ProtocolInfo.Version, "Retardataire")));
            t.Deliver(packets);
            Assert.That(refusals, Is.EqualTo(new[] { JoinRefusal.GameStarted }));
            Assert.That(packets.Single().DisconnectAfterSend, Is.True);
        }
    }
}
