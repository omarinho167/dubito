using Dubito.Core;
using Dubito.Presentation;
using NUnit.Framework;
using UnityEngine;

namespace Dubito.Tests
{
    public sealed class HandRankFramingTests
    {
        [TestCase(-55, 1)] [TestCase(-20, 1)]
        [TestCase(-55, .8f)] [TestCase(-20, .8f)]
        [TestCase(-55, .7f)] [TestCase(-20, .7f)]
        [TestCase(-55, .6f)] [TestCase(-20, .6f)]
        public void FramingUsesMaximumPoseAndNeverPutsCardsBelowTable(float tilt, float scale)
        {
            // The same thirteen reserved slots must work for the two-player deal and pickups.
            foreach (int count in new[] { 26, 40, 51 })
            {
                var layout = new HandRankLayout(HandRankLayoutTests.Hand(count));
                var frame = HandRankFraming.Fit(tilt, scale, new Vector3(0, .845f, .38f), 68, 16f / 9, 1920, 1080);
                Assert.That(frame.Envelope.xMin, Is.GreaterThanOrEqualTo(660));
                Assert.That(frame.Envelope.xMax, Is.LessThanOrEqualTo(1260));
                Assert.That(frame.Envelope.yMin, Is.GreaterThanOrEqualTo(36));
                foreach (var group in layout.Groups)
                for (int i = 0; i < group.Count; i++)
                foreach (bool chosen in new[] { false, true })
                foreach (bool hover in new[] { false, true })
                {
                    var rest = HandRankFraming.RestPose(group.Rank, i, group.Count, scale);
                    float spread = (HandRankLayout.Offset(i, group.Count, true, chosen) - HandRankLayout.Offset(i, group.Count, false, false)) * scale;
                    var pose = HandLoupePose.ForGroup(i, hover ? i : -1, chosen, spread);
                    Vector3 center = rest.position + rest.rotation * new Vector3(spread, (chosen ? HandRankLayout.SelectedDepth : HandRankLayout.OpenDepth) * scale, pose.Lift);
                    Quaternion rotation = Quaternion.Euler(tilt, 0, 0);
                    foreach (float x in new[] { -.0315f, .0315f })
                    foreach (float z in new[] { -.044f, .044f })
                    {
                        Vector3 corner = rest.rotation * Quaternion.Euler(chosen ? -9 : 0, 0, 0) * new Vector3(x * scale * pose.Scale, 0, z * scale * pose.Scale);
                        Vector3 p = frame.Offset + rotation * (center + corner);
                        Assert.That(p.y, Is.GreaterThanOrEqualTo(SeatLayout.TableHeight + HandRankFraming.TableClearance - .00001f));
                    }
                }
            }
        }

        [TestCase(1920, 1080)] [TestCase(1280, 720)]
        public void CompactProposalFitsButDefaultReportsTheRealHeightTradeOff(int width, int height)
        {
            // Count-independent framing is identical at 26 and 40–51: never compact just small hands.
            foreach (int count in new[] { 26, 40, 51 })
            {
                Assert.That(new HandRankLayout(HandRankLayoutTests.Hand(count)).Groups.Length, Is.EqualTo(13));
                var compact = HandRankFraming.Fit(-20, .7f, new Vector3(0, .845f, .38f), 68, 16f / 9, width, height);
                Assert.That(compact.FitsHandRectangle, Is.True);
                Assert.That(compact.Envelope.yMax, Is.LessThanOrEqualTo(HandRankFraming.MessageBandBottom * height / 1080));
                var physical = HandRankFraming.Fit(-20, 1, new Vector3(0, .845f, .38f), 68, 16f / 9, width, height);
                Assert.That(physical.FitsHandRectangle, Is.False, "Do not solve D-136 by clipping through the table or silently shrinking D-140");
                Assert.That(HandLoupePose.SelectedLift, Is.EqualTo(.055f));
                Assert.That(HandLoupePose.MaxLift, Is.EqualTo(.067f));
            }
        }

        [Test]
        public void ScaleChangesOnlyOwnHandGeometryNotLiftOrRankSlots()
        {
            var a = HandRankFraming.RestPose(CardRank.Queen, 3, 4, 1);
            var b = HandRankFraming.RestPose(CardRank.Queen, 3, 4, .6f);
            Assert.That(Vector3.Distance(b.position, a.position * .6f), Is.LessThan(.000001f));
            Assert.That(Quaternion.Angle(a.rotation, b.rotation), Is.LessThan(.001f));
            Assert.That(HandLoupePose.ForGroup(3, 3, true, 0).Lift, Is.EqualTo(.067f));
        }
    }
}
