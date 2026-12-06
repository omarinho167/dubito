using System.Collections.Generic;
using Dubito.Networking;
using Dubito.Protocol;

namespace Dubito.Presentation
{
    // Pure wording of the screens outside a game (catalogue DA.7: A-01, J-01, S-01, S-02, R-01). Tested in EditMode.
    public static class LobbyText
    {
        public const string Tagline = "Je doute, donc je gagne.";
        public const string EnterCode = "Saisis un code.";

        // J-01: checked before any Steam call; null when the code can be sent.
        public static string CodeError(string code)
        {
            if (string.IsNullOrWhiteSpace(code)) return EnterCode;
            return SteamLobbyRules.TryParseLobbyCode(code, out _) ? null : SteamLobbyRules.CodeDigitsOnly;
        }

        public static string HostName(LobbyStateMessage lobby)
        {
            foreach (var p in lobby.Players) if (p.PlayerId == lobby.HostPlayerId) return p.PlayerName;
            return "l’hôte";
        }

        public static string Title(LobbyStateMessage lobby) => $"Salon de {HostName(lobby)}";
        public static string Count(LobbyStateMessage lobby) => $"{lobby.Players.Count} / {lobby.MaxPlayers} joueurs";

        static LobbyPlayer FirstNotReady(LobbyStateMessage lobby)
        {
            foreach (var p in lobby.Players)
                if (p.PlayerId != lobby.HostPlayerId && !p.IsReady) return p;
            return null;
        }

        public static bool IsMeReady(LobbyStateMessage lobby)
        {
            foreach (var p in lobby.Players) if (p.PlayerId == lobby.YourPlayerId) return p.IsReady;
            return false;
        }

        // S-01 (host) and S-02 (guest): why the game cannot start yet, or who it waits for.
        public static string Hint(LobbyStateMessage lobby, bool host)
        {
            if (lobby.Players.Count < 2) return "Il faut au moins 2 joueurs.";
            var waiting = FirstNotReady(lobby);
            if (host) return waiting != null ? $"En attente de {waiting.PlayerName}." : "Tout le monde est prêt.";
            if (!IsMeReady(lobby)) return "Clique sur « Prêt » quand tu es prêt.";
            return waiting != null ? $"En attente de {waiting.PlayerName}." : "En attente de l’hôte.";
        }

        public static string SeatsBlocked(int present) => $"Il y a déjà {present} joueurs dans le salon.";

        public static string LeaveQuestion(LobbyStateMessage lobby, bool host) =>
            host ? "Quitter ferme le salon pour les autres joueurs." : $"Quitter le salon de {HostName(lobby)} ?";

        public static string MaskedCode(ulong code, bool hidden)
        {
            string digits = code.ToString(System.Globalization.CultureInfo.InvariantCulture);
            return hidden ? new string('•', digits.Length) : digits;
        }
    }

    // R-01: one page, four autonomous examples, checked against RULES §1, §4 and §6.
    public static class RulesText
    {
        public const string Title = "Règles de Dubito";
        public const string Goal = "Le but : vide ta main et survis au dernier doute.";

        public struct Card
        {
            public string Heading, Rule, Example, Picture;
            public Card(string heading, string rule, string example, string picture)
            { Heading = heading; Rule = rule; Example = example; Picture = picture; }
        }

        public static readonly IReadOnlyList<Card> Cards = new[]
        {
            new Card("1 · Poser",
                "Pose 1 à 4 cartes face cachée et annonce leur valeur. Le nombre est vrai, la valeur peut mentir.",
                "Hugo pose trois cartes face cachée et annonce 3 × Q.", "Rules/regle-1"),
            new Card("2 · Douter",
                "Seul le joueur suivant peut douter, avant d’agir. Les cartes posées sont révélées.",
                "Léa doute. Un 9 apparaît. Verdict : MENSONGE. Hugo ramasse le tas.", "Rules/regle-2"),
            new Card("3 · Défausser le tas",
                "À ton tour, tu peux retirer le tas du jeu sans le révéler. Tu passes ton tour.",
                "Léa retire le tas face cachée. Le joueur suivant ouvre une nouvelle manche.", "Rules/regle-3"),
            new Card("4 · Le dernier doute",
                "Qui vide sa main doit encore survivre au doute du joueur suivant.",
                "Hugo n’a plus de cartes. Léa doute, et Hugo a dit vrai. Hugo gagne.", "Rules/regle-4"),
        };
    }
}
