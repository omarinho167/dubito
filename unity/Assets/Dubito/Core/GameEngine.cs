using System;
using System.Collections.Generic;

namespace Dubito.Core
{
    // Call sequentially on the host. Snapshots stay unchanged after publication.
    // Create one engine per game; command IDs are scoped to that game and player.
    public sealed class GameEngine
    {
        private readonly HashSet<(int PlayerId, Guid CommandId)> processed =
            new HashSet<(int, Guid)>();
        private readonly int? hostPlayerId;
        public GameState State { get; private set; }

        public GameEngine(GameState initialState, int? hostPlayerId = null, long? initialRevision = null)
        {
            State = initialState ?? throw new ArgumentNullException(nameof(initialState));
            this.hostPlayerId = hostPlayerId;
            if (initialRevision.HasValue)
                State = new GameState(initialState) { Revision = initialRevision.Value };
        }

        public CommandResult Execute(int playerId, GameCommand command)
        {
            if (command == null || command.Id == Guid.Empty)
                return Result(CommandError.InvalidCommand);
            if (!processed.Add((playerId, command.Id)))
                return new CommandResult(CommandStatus.Ignored, CommandError.None, State.Revision);

            var error = Validate(playerId, command);
            if (error != CommandError.None) return Result(error);

            var next = new GameState(State);
            next.MutableSkippedTurns[playerId] = 0;
            switch (command.Kind)
            {
                case CommandKind.Play:
                    if (next.PendingWinnerId.HasValue)
                    {
                        Finish(next, next.PendingWinnerId.Value);
                        break;
                    }
                    next.RoundRank = next.RoundRank ?? command.AnnouncedRank;
                    foreach (var card in command.Cards)
                    {
                        next.MutableHands[playerId].Remove(card);
                        next.MutablePile.Add(card);
                    }
                    Activate(next, NextPlayer(next, playerId));
                    next.LastPlay = new LastPlay(playerId, next.ActivePlayerId,
                        next.RoundRank.Value, command.Cards);
                    if (next.Hands[playerId].Count == 0) next.PendingWinnerId = playerId;
                    break;
                case CommandKind.Doubt:
                    next.Revelation = new DoubtRevelation(next.LastPlay, playerId);
                    next.LastPlay = next.LastPlay.CloseDoubtWindow();
                    next.Phase = GamePhase.Revelation;
                    break;
                case CommandKind.Discard:
                    next.MutableRemovedCards.AddRange(next.Pile);
                    ClearRound(next);
                    Activate(next, NextPlayer(next, playerId));
                    break;
            }
            Publish(next);
            return Result(CommandError.None);
        }

        // Host-only continuation, after presenting the revelation. No clock in Core.
        public CommandResult ResolveRevelation(long expectedRevision)
        {
            if (expectedRevision != State.Revision) return Result(CommandError.StaleRevision);
            if (State.Phase == GamePhase.Finished) return Result(CommandError.GameFinished);
            if (State.Phase != GamePhase.Revelation) return Result(CommandError.NoRevelation);
            var next = new GameState(State);
            var reveal = next.Revelation;
            bool correct = reveal.IsDoubtCorrect;
            int? winner = correct ? null : next.PendingWinnerId;
            int recipient = correct ? reveal.AccusedPlayerId : reveal.DoubterId;
            next.MutableHands[recipient].AddRange(next.Pile);
            ClearRound(next);
            if (winner.HasValue) Finish(next, winner.Value);
            else
            {
                next.PendingWinnerId = null;
                next.Phase = GamePhase.Playing;
                Activate(next, correct ? reveal.DoubterId : NextPlayer(next, reveal.DoubterId));
            }
            Publish(next);
            return Result(CommandError.None);
        }

        // Host supplies elapsed game time in message order. A large delta can span
        // several turns; time supplied during revelation is discarded, never banked.
        public CommandResult AdvanceTime(double seconds)
        {
            if (double.IsNaN(seconds) || double.IsInfinity(seconds) || seconds < 0)
                return Result(CommandError.InvalidElapsedTime);
            if (State.Phase == GamePhase.Finished) return Result(CommandError.GameFinished);
            if (State.IsTimerPaused || seconds == 0) return Result(CommandError.None);
            var next = new GameState(State);
            bool turnExpired = false;
            while (next.Phase == GamePhase.Playing && seconds >= next.RemainingTurnSeconds)
            {
                turnExpired = true;
                seconds -= next.RemainingTurnSeconds;
                int player = next.ActivePlayerId;
                next.MutableSkippedTurns[player]++;
                if (next.LastPlay != null && next.LastPlay.RespondentId == player)
                    next.LastPlay = next.LastPlay.CloseDoubtWindow();
                if (next.PendingWinnerId.HasValue) Finish(next, next.PendingWinnerId.Value);
                else if (next.SkippedTurns[player] >= 2) Depart(next, player, DepartureReason.Inactivity);
                else Activate(next, NextPlayer(next, player));
            }
            if (next.Phase == GamePhase.Playing) next.RemainingTurnSeconds -= seconds;
            // A countdown alone keeps the revision: commands prepared before a tick stay valid.
            if (turnExpired) Publish(next);
            else State = next;
            return Result(CommandError.None);
        }

        // A departure is an authenticated host event, ordered with gameplay commands.
        public CommandResult RemovePlayer(int playerId, DepartureReason reason = DepartureReason.Disconnected)
        {
            if (State.Phase == GamePhase.Finished) return Result(CommandError.GameFinished);
            if (!State.MutableTurnOrder.Contains(playerId)) return Result(CommandError.PlayerNotInGame);
            var next = new GameState(State);
            Depart(next, playerId, reason);
            Publish(next);
            return Result(CommandError.None);
        }

        private void Depart(GameState state, int player, DepartureReason reason)
        {
            state.MutableRemovedCards.AddRange(state.Hands[player]);
            state.MutableHands[player].Clear();
            state.MutableTurnOrder.Remove(player);
            state.Departure = new GameDeparture(player, reason, player == hostPlayerId);
            state.ActivePlayerId = -1;
            state.Revelation = null;
            state.PendingWinnerId = null;
            state.Phase = GamePhase.Finished;
            if (state.LastPlay != null) state.LastPlay = state.LastPlay.CloseDoubtWindow();
        }

        private CommandError Validate(int playerId, GameCommand c)
        {
            if (c.ExpectedRevision != State.Revision) return CommandError.StaleRevision;
            if (State.Phase == GamePhase.Finished) return CommandError.GameFinished;
            if (State.Phase == GamePhase.Revelation) return CommandError.RevelationInProgress;
            if (playerId != State.ActivePlayerId) return CommandError.NotYourTurn;
            switch (c.Kind)
            {
                case CommandKind.Play:
                    if (c.Cards.Count < 1 || c.Cards.Count > 4) return CommandError.InvalidCardCount;
                    var distinct = new HashSet<Card>();
                    foreach (var card in c.Cards)
                    {
                        if (!distinct.Add(card)) return CommandError.DuplicateCard;
                        if (!State.MutableHands[playerId].Contains(card)) return CommandError.CardNotInHand;
                    }
                    if (c.AnnouncedRank.HasValue &&
                        (c.AnnouncedRank < CardRank.Ace || c.AnnouncedRank > CardRank.King))
                        return CommandError.InvalidAnnouncement;
                    if (!State.RoundRank.HasValue && !c.AnnouncedRank.HasValue)
                        return CommandError.OpeningAnnouncementRequired;
                    if (State.RoundRank.HasValue && c.AnnouncedRank.HasValue && c.AnnouncedRank != State.RoundRank)
                        return CommandError.AnnouncementMustMatchRound;
                    return CommandError.None;
                case CommandKind.Doubt:
                    var play = State.LastPlay;
                    return play != null && play.IsDoubtWindowOpen && play.RespondentId == playerId
                        ? CommandError.None : CommandError.NoDoubtablePlay;
                case CommandKind.Discard:
                    if (State.PendingWinnerId.HasValue) return CommandError.PendingVictory;
                    return State.Pile.Count == 0 ? CommandError.EmptyPile : CommandError.None;
                default:
                    return CommandError.InvalidCommand;
            }
        }

        private CommandResult Result(CommandError error) => new CommandResult(
            error == CommandError.None ? CommandStatus.Applied : CommandStatus.Rejected, error, State.Revision);
        private void Publish(GameState next)
        {
            next.Revision = State.Revision + 1;
            State = next;
        }
        private static int NextPlayer(GameState s, int id)
        {
            for (int i = 0; i < s.TurnOrder.Count; i++)
                if (s.TurnOrder[i] == id) return s.TurnOrder[(i + 1) % s.TurnOrder.Count];
            throw new InvalidOperationException("Player is absent from turn order.");
        }
        private static void Activate(GameState s, int id)
        {
            s.ActivePlayerId = id;
            s.RemainingTurnSeconds = s.Config.TurnDurationSeconds;
        }
        private static void ClearRound(GameState s)
        {
            s.MutablePile.Clear();
            s.RoundRank = null;
            s.LastPlay = null;
            s.Revelation = null;
        }
        private static void Finish(GameState s, int winnerId)
        {
            s.WinnerId = winnerId;
            s.PendingWinnerId = null;
            s.Phase = GamePhase.Finished;
            if (s.LastPlay != null) s.LastPlay = s.LastPlay.CloseDoubtWindow();
        }
    }
}
