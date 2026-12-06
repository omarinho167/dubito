using Dubito.Networking;
using Dubito.Presentation;
using Dubito.Protocol;
using NUnit.Framework;
using UnityEngine;

namespace Dubito.Tests
{
    // Catalogue DA.7 J-01, S-01, S-02 and R-01 wording.
    public sealed class LobbyTextTests
    {
        static LobbyStateMessage Lobby(int you, params (int id, string name, bool ready)[] players)
        {
            var list = new System.Collections.Generic.List<LobbyPlayer>();
            foreach (var p in players) list.Add(new LobbyPlayer(p.id, p.name, p.ready));
            return new LobbyStateMessage(list, 45, 6, you, players[0].id);
        }

        [Test]
        public void JoinCodeIsCheckedBeforeAnySteamCall()
        {
            Assert.That(LobbyText.CodeError("  "), Is.EqualTo(LobbyText.EnterCode));
            Assert.That(LobbyText.CodeError("12a4"), Is.EqualTo(SteamLobbyRules.CodeDigitsOnly));
            Assert.That(LobbyText.CodeError("109775241234567890"), Is.Null);
        }

        [Test]
        public void HostSeesWhoTheLobbyWaitsFor()
        {
            var alone = Lobby(1, (1, "Léa", false));
            Assert.That(LobbyText.Hint(alone, true), Is.EqualTo("Il faut au moins 2 joueurs."));
            var lobby = Lobby(1, (1, "Léa", false), (2, "Hugo", true), (3, "Max", false));
            Assert.That(LobbyText.Title(lobby), Is.EqualTo("Salon de Léa"));
            Assert.That(LobbyText.Count(lobby), Is.EqualTo("3 / 6 joueurs"));
            Assert.That(LobbyText.Hint(lobby, true), Is.EqualTo("En attente de Max."));
            Assert.That(LobbyText.Hint(Lobby(1, (1, "Léa", false), (2, "Hugo", true)), true), Is.EqualTo("Tout le monde est prêt."));
        }

        [Test]
        public void GuestWaitsForOthersThenForTheHost()
        {
            Assert.That(LobbyText.Hint(Lobby(2, (1, "Léa", false), (2, "Hugo", false)), false), Does.Contain("Prêt"));
            Assert.That(LobbyText.Hint(Lobby(2, (1, "Léa", false), (2, "Hugo", true), (3, "Max", false)), false), Is.EqualTo("En attente de Max."));
            Assert.That(LobbyText.Hint(Lobby(2, (1, "Léa", false), (2, "Hugo", true)), false), Is.EqualTo("En attente de l’hôte."));
            Assert.That(LobbyText.LeaveQuestion(Lobby(2, (1, "Léa", false), (2, "Hugo", true)), false), Is.EqualTo("Quitter le salon de Léa ?"));
        }

        [Test]
        public void HiddenCodeKeepsItsLength()
        {
            Assert.That(LobbyText.MaskedCode(1234, false), Is.EqualTo("1234"));
            Assert.That(LobbyText.MaskedCode(1234, true), Is.EqualTo("••••"));
        }

        [Test]
        public void RulesPageHasThreeIllustratedExamples()
        {
            Assert.That(RulesText.Cards.Count, Is.EqualTo(3));
            foreach (var card in RulesText.Cards)
            {
                Assert.That(card.Example, Is.Not.Empty);
                Assert.That(Resources.Load<Texture2D>(card.Picture), Is.Not.Null, card.Picture);
            }
            // RULES §1: the letter is always written ("3 × Q").
            StringAssert.Contains("3 × Q", RulesText.Cards[0].Example);
        }
    }
}
