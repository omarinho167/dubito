using System;
using System.Collections.Generic;
using System.Linq;
using Dubito.Core;

namespace Dubito.Presentation
{
    // Screen geometry is supplied from the REST poses, never the animated meshes.
    public readonly struct ScreenPoint
    {
        public readonly float X, Y;
        public ScreenPoint(float x, float y) { X = x; Y = y; }
    }

    public readonly struct ScreenCardArea
    {
        readonly ScreenPoint a, b, c, d;
        public ScreenCardArea(ScreenPoint a, ScreenPoint b, ScreenPoint c, ScreenPoint d)
        { this.a = a; this.b = b; this.c = c; this.d = d; }
        static float Cross(ScreenPoint a, ScreenPoint b, float x, float y) =>
            (b.X - a.X) * (y - a.Y) - (b.Y - a.Y) * (x - a.X);
        public bool Contains(float x, float y)
        {
            float ab = Cross(a, b, x, y), bc = Cross(b, c, x, y),
                cd = Cross(c, d, x, y), da = Cross(d, a, x, y);
            // Degenerate/behind-camera quads must not catch the whole screen.
            if (Math.Abs(Cross(a, b, c.X, c.Y)) < .001f) return false;
            return (ab >= 0 && bc >= 0 && cd >= 0 && da >= 0) ||
                (ab <= 0 && bc <= 0 && cd <= 0 && da <= 0);
        }
    }

    public sealed class HandLoupeTarget
    {
        public const float HysteresisPixels = 6, StabilitySeconds = .030f;
        public int Target { get; private set; } = -1;
        int candidate = -1;
        double stableSeconds;
        public static int Pick(IReadOnlyList<ScreenCardArea> areas, float x, float y)
        {
            // Higher fan layers occlude earlier cards, including their selection frames.
            for (int i = areas.Count - 1; i >= 0; i--) if (areas[i].Contains(x, y)) return i;
            return -1;
        }
        public int Tick(IReadOnlyList<ScreenCardArea> areas, float x, float y, float seconds, bool immediate = false)
        {
            int next = Pick(areas, x, y);
            if (immediate || Target < 0 || Target >= areas.Count)
            { Target = next; candidate = -1; stableSeconds = 0; return Target; }
            if (next == Target) { candidate = -1; stableSeconds = 0; return Target; }
            // Retain the old visible region through a 6 px margin in either axis.
            for (int dx = -1; dx <= 1; dx++)
            for (int dy = -1; dy <= 1; dy++)
                if (Pick(areas, x + dx * (HysteresisPixels + .001f), y + dy * (HysteresisPixels + .001f)) == Target)
                { candidate = -1; stableSeconds = 0; return Target; }
            if (next < 0) { Reset(); return Target; }
            if (candidate != next) { candidate = next; stableSeconds = 0; }
            stableSeconds += Math.Max(0, seconds);
            if (stableSeconds + 1e-8 >= StabilitySeconds) { Target = next; candidate = -1; stableSeconds = 0; }
            return Target;
        }
        public void Reset() { Target = candidate = -1; stableSeconds = 0; }
    }

    public readonly struct HandLoupePose
    {
        public readonly float Scale, Lift, Spread;
        HandLoupePose(float scale, float lift, float spread) { Scale = scale; Lift = lift; Spread = spread; }
        // D-140: a chosen card stands clearly above the fan (no outline, no check); the loupe adds at most 1.2 cm.
        public const float SelectedLift = .055f, MaxLift = .067f;
        public static HandLoupePose For(int index, int target, bool selected)
        {
            int distance = target < 0 ? int.MaxValue : Math.Abs(index - target);
            float scale = distance == 0 ? 1.22f : distance == 1 ? 1.10f : distance == 2 ? 1.04f : 1;
            float lift = distance == 0 ? .012f : distance == 1 ? .005f : distance == 2 ? .002f : 0;
            // At most .8 cm per gap and 1.6 cm cumulative on either side; remote cards do not keep spreading.
            float spread = target < 0 ? 0 : Math.Sign(index - target) * Math.Min(distance, 2) * .008f;
            return new HandLoupePose(scale, Math.Min(MaxLift, (selected ? SelectedLift : 0) + lift), spread);
        }
        // D-201 held fan: one card per place, nothing grows or moves sideways (steady target). The card under
        // the pointer peeks out of the fan; a chosen card stands clearly out of it.
        public const float HeldHoverLift = .016f, HeldSelectedLift = .040f;
        public static HandLoupePose Held(bool hovered, bool selected) =>
            new HandLoupePose(1, (selected ? HeldSelectedLift : 0) + (hovered ? HeldHoverLift : 0), 0);
        // Group opening provides the stable spread. Loupe enlargement must not move those targets.
        public static HandLoupePose ForGroup(int ordinal, int targetOrdinal, bool selected, float spread)
        {
            var pose = For(ordinal, targetOrdinal, selected);
            return new HandLoupePose(pose.Scale, pose.Lift, spread);
        }
    }

    public enum HoldSource { Mouse, Keyboard }
    public enum HoldCancelReason { Release, Exit, Escape, FocusLoss, Unavailable, SeatChange }
    public sealed class DoubtHoldGesture
    {
        bool mouse, keyboard, fired;
        double started;
        public bool Held => mouse || keyboard;
        public float Progress { get; private set; }
        public void Press(HoldSource source, double now)
        {
            if (!Held) { started = now; fired = false; Progress = 0; }
            if (source == HoldSource.Mouse) mouse = true; else keyboard = true;
        }
        public void Release(HoldSource source)
        { if (source == HoldSource.Mouse ? mouse : keyboard) Cancel(HoldCancelReason.Release); }
        public void Cancel(HoldCancelReason reason)
        { mouse = keyboard = fired = false; Progress = 0; }
        public bool Tick(double now, bool allowed)
        {
            if (!allowed) { Cancel(HoldCancelReason.Unavailable); return false; }
            if (!Held || fired) return false;
            double elapsed = Math.Max(0, now - started);
            Progress = (float)Math.Min(1, elapsed / .6);
            if (elapsed + 1e-9 < .6) return false;
            fired = true; return true;
        }
    }

    public enum ButtonFeedbackState { Rest, Hover, Press, Disabled, Pending }
    public static class ButtonFeedbackResolver
    {
        public static ButtonFeedbackState Resolve(bool pending, bool enabled, bool pressed, bool hovered) =>
            pending ? ButtonFeedbackState.Pending : !enabled ? ButtonFeedbackState.Disabled :
            pressed ? ButtonFeedbackState.Press : hovered ? ButtonFeedbackState.Hover : ButtonFeedbackState.Rest;
    }

    // IGameSession has no acknowledgement ID. Only accept the immediate successor revision with
    // the exact visible effect of this command. A timer tick, departure or resync is not an ack.
    public sealed class PendingTableCommand
    {
        readonly PlayerView before;
        readonly Card[] cards;
        readonly CardRank rank;
        public CommandKind Kind { get; }
        public PendingTableCommand(PlayerView before, CommandKind kind, IEnumerable<Card> cards = null, CardRank rank = CardRank.Ace)
        { this.before = before; Kind = kind; this.cards = cards?.ToArray() ?? Array.Empty<Card>(); this.rank = rank; }
        public bool AppliedBy(PlayerView after)
        {
            if (after.PlayerId != before.PlayerId || after.Revision != before.Revision + 1 ||
                !before.TurnOrder.SequenceEqual(after.TurnOrder) || after.OwnSkippedTurns != 0) return false;
            switch (Kind)
            {
                case CommandKind.Play:
                    // RULES §6: answering a pending winner ends the game before moving our cards.
                    if (before.PendingWinnerId.HasValue)
                        return after.Phase == GamePhase.Finished && after.WinnerId == before.PendingWinnerId &&
                            new HashSet<Card>(before.Hand).SetEquals(after.Hand);
                    var remaining = new HashSet<Card>(before.Hand);
                    if (cards.Length == 0 || cards.Any(card => !remaining.Remove(card))) return false;
                    return remaining.SetEquals(after.Hand) && after.PileCount == before.PileCount + cards.Length &&
                        after.LastAnnouncement != null && after.LastAnnouncement.PlayerId == before.PlayerId &&
                        after.LastAnnouncement.CardCount == cards.Length && after.LastAnnouncement.AnnouncedRank == rank;
                case CommandKind.Doubt:
                    return after.Phase == GamePhase.Revelation && after.Revelation != null &&
                        after.Revelation.DoubterId == before.PlayerId &&
                        before.LastAnnouncement != null && after.Revelation.AccusedPlayerId == before.LastAnnouncement.PlayerId;
                case CommandKind.Discard:
                    return before.PileCount > 0 && after.PileCount == 0 && after.RoundRank == null &&
                        after.LastAnnouncement == null && after.Phase == GamePhase.Playing &&
                        after.ActivePlayerId != before.PlayerId && new HashSet<Card>(before.Hand).SetEquals(after.Hand);
                default: return false;
            }
        }
    }
}
