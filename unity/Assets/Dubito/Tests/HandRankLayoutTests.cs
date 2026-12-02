using System.Linq;
using Dubito.Core;
using Dubito.Presentation;
using NUnit.Framework;

namespace Dubito.Tests
{
    public sealed class HandRankLayoutTests
    {
        internal static Card[] Hand(int count) => Enumerable.Range(0, count)
            .Select(i => new Card((CardRank)(i % 13 + 1), (CardSuit)(i / 13))).Reverse().ToArray();

        [TestCase(8)] [TestCase(13)] [TestCase(26)] [TestCase(40)] [TestCase(51)]
        public void FixedSlotsPreserveEveryPhysicalCardAndStableSuitOrder(int count)
        {
            var hand = Hand(count);
            var layout = new HandRankLayout(hand);
            Assert.That(layout.Groups.Length, Is.EqualTo(13));
            Assert.That(layout.Cards, Is.EquivalentTo(hand));
            Assert.That(layout.Cards, Is.EqualTo(HandOrder.Sort(hand.Reverse().ToArray())));
            Assert.That(layout.Groups.Sum(g => g.Count), Is.EqualTo(count));
            for (int i = 0; i < 13; i++)
            {
                var group = layout.Groups[i];
                Assert.That(group.Rank, Is.EqualTo((CardRank)(i + 1)));
                Assert.That(group.Count, Is.InRange(0, 4));
                Assert.That(group.BadgeCount, Is.EqualTo(group.Count >= 2 ? group.Count : 0));
                Assert.That(layout.Cards.Skip(group.First).Take(group.Count).All(c => c.Rank == group.Rank));
                Assert.That(HandRankLayout.SlotX(group.Rank), Is.EqualTo((i - 6) * .030f).Within(.00001));
            }
            Assert.That(hand, Is.EqualTo(Hand(count)), "Layout never mutates the snapshot");
        }

        [TestCase(26)] [TestCase(40)] [TestCase(51)]
        public void MissingRankLeavesGapWithoutMovingItsNeighbours(int count)
        {
            var full = new HandRankLayout(Hand(count));
            var missing = new HandRankLayout(Hand(count).Where(c => c.Rank != CardRank.Seven).ToArray());
            Assert.That(missing.Groups[6].Count, Is.Zero);
            Assert.That(missing.Groups[6].BadgeCount, Is.Zero);
            Assert.That(missing.Groups[5].Rank, Is.EqualTo(full.Groups[5].Rank));
            Assert.That(HandRankLayout.SlotX(missing.Groups[7].Rank) - HandRankLayout.SlotX(missing.Groups[5].Rank),
                Is.EqualTo(2 * HandRankLayout.SlotSpacing).Within(.00001));
        }

        [TestCase(26)] [TestCase(40)] [TestCase(51)]
        public void OpeningAndClosingNeverMovesChosenCardsOrChangesCounts(int count)
        {
            var layout = new HandRankLayout(Hand(count));
            foreach (var group in layout.Groups.Where(g => g.Count > 0))
            for (int i = 0; i < group.Count; i++)
            {
                Assert.That(HandRankLayout.Offset(i, group.Count, true, true),
                    Is.EqualTo(HandRankLayout.Offset(i, group.Count, false, true)));
                if (i > 0)
                {
                    Assert.That(HandRankLayout.Offset(i, group.Count, true, false) - HandRankLayout.Offset(i - 1, group.Count, true, false),
                        Is.EqualTo(.016f).Within(.00001));
                    Assert.That(HandRankLayout.Offset(i, group.Count, false, true) - HandRankLayout.Offset(i - 1, group.Count, false, true),
                        Is.EqualTo(.018f).Within(.00001));
                }
            }
            Assert.That(layout.Groups.Sum(g => g.Count), Is.EqualTo(count));
        }

        [TestCase(26)] [TestCase(40)] [TestCase(51)]
        public void RankCommandAddsMissingCardsAndTogglesOffOnlyThatRank(int count)
        {
            var hand = Hand(count);
            var selection = new CardSelection();
            var group = hand.Where(c => c.Rank == CardRank.Two).ToArray();
            selection.Toggle(group[0]);
            Assert.That(selection.ToggleRank(hand, CardRank.Two), Is.True);
            Assert.That(selection.Cards, Is.EquivalentTo(group));
            Assert.That(selection.ContainsRank(hand, CardRank.Two), Is.True);
            Assert.That(selection.ToggleRank(hand, CardRank.Two), Is.True);
            Assert.That(selection.Count, Is.Zero);
        }

        [TestCase(26)] [TestCase(40)] [TestCase(51)]
        public void TwentyOverLimitRankCommandsHaveNoPartialEffect(int count)
        {
            var hand = Hand(count);
            var selection = new CardSelection();
            var chosen = hand.Where(c => c.Rank != CardRank.Ace).Take(3).ToArray();
            foreach (var c in chosen) selection.Toggle(c);
            for (int i = 0; i < 20; i++)
            {
                Assert.That(selection.ToggleRank(hand, CardRank.Ace), Is.False);
                Assert.That(selection.Cards, Is.EqualTo(chosen));
            }
        }

        [TestCase(26)] [TestCase(40)] [TestCase(51)]
        public void TwentyFifthCardRefusalsThenTwoClickSwapKeepOtherThree(int count)
        {
            var hand = Hand(count);
            var selection = new CardSelection();
            var chosen = hand.Take(4).ToArray();
            foreach (var c in chosen) selection.Toggle(c);
            for (int i = 0; i < 20; i++)
            {
                Assert.That(selection.Toggle(hand[4]), Is.False);
                Assert.That(selection.Cards, Is.EqualTo(chosen));
            }
            Assert.That(selection.Toggle(chosen[1]), Is.True);
            Assert.That(selection.Toggle(hand[4]), Is.True);
            Assert.That(selection.Cards, Is.EquivalentTo(new[] { chosen[0], chosen[2], chosen[3], hand[4] }));
            selection.Reset(); Assert.That(selection.Count, Is.Zero);
        }

        [TestCase(26)] [TestCase(40)] [TestCase(51)]
        public void RankCanFillExactlyFourAndToggleOffPreservesOtherRanks(int count)
        {
            var hand = Hand(count);
            var group = hand.Where(c => c.Rank == CardRank.Two).ToArray();
            var others = hand.Where(c => c.Rank != CardRank.Two).Take(4 - group.Length).ToArray();
            var selection = new CardSelection();
            foreach (var c in others) selection.Toggle(c);
            Assert.That(selection.ToggleRank(hand, CardRank.Two), Is.True);
            Assert.That(selection.Count, Is.EqualTo(4));
            Assert.That(selection.ToggleRank(hand, CardRank.Two), Is.True);
            Assert.That(selection.Cards, Is.EqualTo(others));
            Assert.That(new HandRankLayout(hand).Groups[1].BadgeCount, Is.EqualTo(group.Length), "Badge includes selected cards");
        }

        [TestCase(26)] [TestCase(40)] [TestCase(51)]
        public void ClosingLoupeKeepsChosenLiftAndStableSpread(int count)
        {
            var layout = new HandRankLayout(Hand(count));
            var group = layout.Groups[0];
            for (int i = 0; i < group.Count; i++)
            {
                float spread = HandRankLayout.Offset(i, group.Count, false, true);
                var open = HandLoupePose.ForGroup(i, i, true, spread);
                var closed = HandLoupePose.ForGroup(i, -1, true, spread);
                Assert.That(open.Lift, Is.EqualTo(.067f));
                Assert.That(closed.Lift, Is.EqualTo(.055f));
                Assert.That(closed.Spread, Is.EqualTo(open.Spread));
                Assert.That(closed.Scale, Is.EqualTo(1));
            }
        }

        [TestCase(26)] [TestCase(40)] [TestCase(51)]
        public void EveryOpenedAndRaisedCardHasAStableDistinctTarget(int count)
        {
            var layout = new HandRankLayout(Hand(count));
            foreach (var group in layout.Groups.Where(g => g.Count > 0))
            foreach (bool chosen in new[] { false, true })
            {
                // Same priority as the view: other closed groups, then this opened/raised group.
                var order = layout.Cards.Where(c => c.Rank != group.Rank).Concat(layout.Cards.Where(c => c.Rank == group.Rank)).ToArray();
                var areas = order.Select(c =>
                {
                    var g = layout.Groups[(int)c.Rank - 1];
                    int ordinal = System.Array.IndexOf(layout.Cards, c) - g.First;
                    bool current = c.Rank == group.Rank;
                    float x = 1000 * (HandRankLayout.SlotX(c.Rank) + HandRankLayout.Offset(ordinal, g.Count, current, current && chosen));
                    float y = current && chosen ? 55 : 0;
                    return new ScreenCardArea(new ScreenPoint(x - 31.5f, y - 44), new ScreenPoint(x - 31.5f, y + 44),
                        new ScreenPoint(x + 31.5f, y + 44), new ScreenPoint(x + 31.5f, y - 44));
                }).ToArray();
                var loupe = new HandLoupeTarget();
                for (int i = 0; i < group.Count; i++)
                {
                    float x = 1000 * (HandRankLayout.SlotX(group.Rank) + HandRankLayout.Offset(i, group.Count, true, chosen)) - 31.5f + 10;
                    float y = chosen ? 55 : 0;
                    int expected = order.Length - group.Count + i;
                    Assert.That(loupe.Tick(areas, x, y, .030f), Is.EqualTo(expected));
                    for (int frame = 0; frame < 120; frame++) Assert.That(loupe.Tick(areas, x, y, 1f / 60), Is.EqualTo(expected), "Stationary for two seconds");
                    Assert.That(loupe.Tick(areas, x, y, 0, true), Is.EqualTo(expected), "No click delay during transition");
                }
            }
        }

        [TestCase(26)] [TestCase(40)] [TestCase(51)]
        public void PartiallyChosenRankRefusalDoesNotRemoveOrAddAnyCard(int count)
        {
            var hand = Hand(count);
            var selection = new CardSelection();
            var chosen = new[] { hand.First(c => c.Rank == CardRank.Two) }
                .Concat(hand.Where(c => c.Rank != CardRank.Two).Take(3)).ToArray();
            foreach (var c in chosen) selection.Toggle(c);
            for (int attempt = 0; attempt < 20; attempt++)
            {
                Assert.That(selection.ToggleRank(hand, CardRank.Two), Is.False);
                Assert.That(selection.Cards, Is.EqualTo(chosen));
            }
        }

        [TestCase(26)] [TestCase(40)] [TestCase(51)]
        public void FourOfOneRankRetainDistinctOffsetsAndBadgeCountsFour(int count)
        {
            var aces = Enumerable.Range(0, 4).Select(s => new Card(CardRank.Ace, (CardSuit)s)).ToArray();
            var hand = Hand(count).Where(c => c.Rank != CardRank.Ace).Take(count - 4).Concat(aces).ToArray();
            var layout = new HandRankLayout(hand);
            var selection = new CardSelection();
            Assert.That(selection.ToggleRank(hand, CardRank.Ace), Is.True);
            Assert.That(selection.Cards, Is.EquivalentTo(aces));
            Assert.That(layout.Groups[0].BadgeCount, Is.EqualTo(4));
            for (int i = 1; i < 4; i++)
                Assert.That(HandRankLayout.Offset(i, 4, false, true) - HandRankLayout.Offset(i - 1, 4, false, true),
                    Is.EqualTo(.018f).Within(.00001), "Exposed strips retain the printed left corners");
            Assert.That(selection.Toggle(aces[1]), Is.True);
            var replacement = hand.First(c => c.Rank != CardRank.Ace);
            Assert.That(selection.Toggle(replacement), Is.True);
            Assert.That(selection.Cards, Is.EquivalentTo(new[] { aces[0], aces[2], aces[3], replacement }));
        }
    }
}
