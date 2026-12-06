using Dubito.Core;

namespace Dubito.Presentation
{
    // Pure timing and wording of the doubt revelation (UX §5). The verdict itself comes from Core
    // (RevelationView.IsDoubtCorrect); nothing here decides a rule.
    public static class RevelationScript
    {
        // Intro: the screen darkens and the contested cards slide in face down, then hold a beat (owner, 2026-12-06).
        public const float ZoomIn = 0.8f;
        public const float DealIn = 0.45f;
        public const float FlipEach = 0.35f;
        public const float FlipTime = 0.3f;
        public const float VerdictHold = 1.3f;
        public const float Slide = 0.5f;

        // About 3 s for a usual 2-3 card play.
        public static float Duration(int cardCount) => ZoomIn + FlipEach * cardCount + VerdictHold + Slide;
        public static float FlipsEnd(int cardCount) => ZoomIn + FlipEach * cardCount;
        public static float SlideStart(int cardCount) => Duration(cardCount) - Slide;

        // "MENSONGE" when at least one revealed card is not the round rank (RULES §4.2).
        public static string Verdict(RevelationView revelation) => revelation.IsDoubtCorrect ? "MENSONGE" : "VÉRITÉ";

        public static int? PickerId(RevelationView revelation) => revelation.PileRecipientId;

        // Full-screen revelation wording (D-186, mockups P-13, E-23, E-24): same text on every seat.
        public static string Title(RevelationView revelation) =>
            $"{CardNames.PlayerName(revelation.DoubterId)} doute de {CardNames.PlayerName(revelation.AccusedPlayerId)}";

        public static string Claim(RevelationView revelation, CardRank? announced) =>
            announced.HasValue
                ? $"{CardNames.PlayerName(revelation.AccusedPlayerId)} a annoncé {revelation.Cards.Count} × {CardNames.Rank(announced.Value)}"
                : "";

        // "Hugo ramasse les 7 cartes" / "Victoire confirmée pour Hugo".
        public static string PickUp(RevelationView revelation, int pileCount)
        {
            if (!revelation.PileRecipientId.HasValue)
                return $"Victoire confirmée pour {CardNames.PlayerName(revelation.AccusedPlayerId)}";
            string picker = CardNames.PlayerName(revelation.PileRecipientId.Value);
            return pileCount <= 1 ? $"{picker} ramasse la carte" : $"{picker} ramasse les {pileCount} cartes";
        }

        // The card that proves the lie is marked "Valeur différente".
        public static bool IsOffRank(Card card, CardRank? announced) => announced.HasValue && card.Rank != announced.Value;

        public static string Outcome(RevelationView revelation, int pileCount)
        {
            string accused = CardNames.PlayerName(revelation.AccusedPlayerId);
            string pile = CardNames.CardCount(pileCount);
            if (revelation.IsDoubtCorrect) return $"{accused} a menti et ramasse le tas ({pile})";
            if (!revelation.PileRecipientId.HasValue) return $"{accused} a dit vrai : victoire confirmée";
            string doubter = CardNames.PlayerName(revelation.DoubterId);
            return $"{accused} a dit vrai : {doubter} ramasse le tas ({pile})";
        }
    }

    // Banner and end-of-game wording (UX §5).
    public static class TableMessageText
    {
        public static string PendingVictory(PlayerView view)
        {
            if (!view.PendingWinnerId.HasValue || view.Phase != GamePhase.Playing) return "";
            string winner = CardNames.PlayerName(view.PendingWinnerId.Value);
            string next = PlayerVoice.Addresses(view, view.ActivePlayerId) ? "Tu peux douter…" : $"{CardNames.PlayerName(view.ActivePlayerId)} peut douter…";
            return $"{winner} n'a plus de cartes ! {next}";
        }

        // UX §5: after a first skipped turn, warn the player concerned when it is their turn again.
        public static string ExclusionWarning(PlayerView view) =>
            view.Phase == GamePhase.Playing && view.ActivePlayerId == view.PlayerId && view.OwnSkippedTurns == 1
                ? (PlayerVoice.HotSeat ? $"Encore un tour sauté et {CardNames.PlayerName(view.PlayerId)} sera exclu" : "Encore un tour sauté et tu seras exclu") : "";

        // What happened when a timer tick changed the game, comparing the view before and after.
        public static string AfterTimeout(PlayerView before, PlayerView after)
        {
            if (before == null || before.Phase != GamePhase.Playing || after.Phase == GamePhase.Finished) return "";
            int skipped = before.ActivePlayerId;
            string name = CardNames.PlayerName(skipped);
            string message = $"Temps écoulé : tour de {name} sauté";
            // UX §5: warn at the first skipped turn, by name (the seat shown may change right after).
            if (after.PlayerId == skipped && after.OwnSkippedTurns == 1)
                message += $". Encore un et {name} sera exclu";
            return message;
        }

        public static string ForSkippedTurn(int playerId, int me) =>
            playerId == me && !PlayerVoice.HotSeat
                ? "Temps écoulé : ton tour est sauté. Encore un et tu seras exclu"
                : $"Temps écoulé : tour de {CardNames.PlayerName(playerId)} sauté";

        public static string ResultTitle(PlayerView view)
        {
            if (view.Phase != GamePhase.Finished) return "";
            return view.WinnerId.HasValue
                ? $"{CardNames.PlayerName(view.WinnerId.Value)} gagne !" : "Partie interrompue";
        }

        public static string DepartureCause(PlayerView view)
        {
            var departure = view.Departure;
            if (departure == null) return "";
            string name = CardNames.PlayerName(departure.PlayerId);
            switch (departure.Reason)
            {
                case DepartureReason.Voluntary: return $"{name} a quitté la partie.";
                case DepartureReason.Disconnected: return $"{name} a perdu la connexion.";
                case DepartureReason.Inactivity: return $"{name} a été exclu pour inactivité.";
                default: return "";
            }
        }
    }
}
