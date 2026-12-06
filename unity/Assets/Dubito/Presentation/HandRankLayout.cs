using System;
using System.Collections.Generic;
using Dubito.Core;

namespace Dubito.Presentation
{
    public readonly struct HandRankGroup
    {
        public readonly CardRank Rank;
        public readonly int First, Count;
        public int BadgeCount => Count >= 2 ? Count : 0;
        public HandRankGroup(CardRank rank, int first, int count) { Rank = rank; First = first; Count = count; }
    }

    // D-141: metres in the hand plane; no dependency on Unity or on the number of cards.
    // Empty ranks retain their slot. Only physical cards received in PlayerView are laid out.
    public sealed class HandRankLayout
    {
        public const int SlotCount = 13;
        public const float SlotSpacing = .030f, ClosedSpacing = .003f, OpenSpacing = .016f, ChosenSpacing = .018f;
        public const float HalfSpan = (SlotCount - 1) * SlotSpacing / 2;
        public const float SelectedDepth = .010f, OpenDepth = .005f;
        // Each rank sits above every card of the rank before it, so a group of 4 never hides the next corner (D-199).
        // Thin on purpose: the stack must not thicken the hand (framing D-136). 3 × CardDepth < RankDepth.
        public const float RankDepth = .0003f, CardDepth = .00008f;
        public Card[] Cards { get; }
        public HandRankGroup[] Groups { get; }
        public HandRankLayout(IReadOnlyList<Card> hand)
        {
            if (hand == null) throw new ArgumentNullException(nameof(hand));
            Cards = HandOrder.Sort(hand);
            Groups = new HandRankGroup[SlotCount];
            int first = 0;
            for (int slot = 0; slot < SlotCount; slot++)
            {
                var rank = (CardRank)(slot + 1);
                int end = first;
                while (end < Cards.Length && Cards[end].Rank == rank) end++;
                if (end - first > 4) throw new ArgumentException("A rank has at most four physical cards.", nameof(hand));
                Groups[slot] = new HandRankGroup(rank, first, end - first);
                first = end;
            }
        }
        public static float SlotX(CardRank rank) => ((int)rank - 7) * SlotSpacing;
        public static float Yaw(CardRank rank) => ((int)rank - 7) * .8f;
        public static float Offset(int ordinal, int count, bool open, bool chosen) =>
            (ordinal - (count - 1) * .5f) * (chosen ? ChosenSpacing : open ? OpenSpacing : ClosedSpacing);
    }
}
