using System.Collections.Generic;
using UnityEngine;

namespace Dubito.Presentation
{
    public readonly struct HandFrame
    {
        public readonly Vector3 Offset;
        // Native pixels, origin at BOTTOM left, including badges and the maximum animated pose.
        public readonly Rect Envelope;
        public readonly bool FitsHandRectangle;
        public HandFrame(Vector3 offset, Rect envelope, bool fits) { Offset = offset; Envelope = envelope; FitsHandRectangle = fits; }
    }

    // Conservative neutral-gaze projection. It never shrinks the cards/lift or moves them below
    // the table to pretend D-136 fits. A failed fit remains a visible trade-off for owner review.
    public static class HandRankFraming
    {
        public const float CardWidth = .063f, CardHeight = .088f;
        public const float TableClearance = .003f;
        // D-136, raised by 30 px with D-199 so the 0.7 hand fits under the message band at 1080p.
        public const float MessageBandBottom = 306;
        public static Pose RestPose(Dubito.Core.CardRank rank, int ordinal, int count, float scale)
        {
            Quaternion yaw = Quaternion.Euler(0, HandRankLayout.Yaw(rank), 0);
            return new Pose(new Vector3(HandRankLayout.SlotX(rank), ((int)rank - 1) * HandRankLayout.RankDepth + ordinal * HandRankLayout.CardDepth, 0) * scale
                + yaw * Vector3.right * (HandRankLayout.Offset(ordinal, count, false, false) * scale), yaw);
        }

        static Vector3[] EnvelopePoints(float tilt, float scale)
        {
            var points = new List<Vector3>();
            var rotation = Quaternion.Euler(tilt, 0, 0);
            // Deliberately independent extrema: selecting during loupe contraction can leave
            // scale, tilt and lift at different stages. Include the whole transition, not just rest.
            for (int rank = 1; rank <= 13; rank++)
            for (int side = -1; side <= 1; side += 2)
            for (int layer = 0; layer < 2; layer++)
            for (int raised = 0; raised < 2; raised++)
            for (int tipped = 0; tipped < 2; tipped++)
            for (int x = -1; x <= 1; x += 2)
            for (int z = -1; z <= 1; z += 2)
            {
                var yaw = Quaternion.Euler(0, HandRankLayout.Yaw((Dubito.Core.CardRank)rank), 0);
                Vector3 group = new Vector3(HandRankLayout.SlotX((Dubito.Core.CardRank)rank), (rank - 1) * HandRankLayout.RankDepth + layer * 3 * HandRankLayout.CardDepth, 0) * scale;
                Vector3 center = new Vector3(side * 1.5f * HandRankLayout.ChosenSpacing * scale, layer * HandRankLayout.SelectedDepth * scale, raised * HandLoupePose.MaxLift);
                Vector3 corner = Quaternion.Euler(-9 * tipped, 0, 0) * new Vector3(x * CardWidth * .5f * 1.22f * scale, 0, z * CardHeight * .5f * 1.22f * scale);
                points.Add(rotation * (group + yaw * (center + corner)));
            }
            return points.ToArray();
        }

        public static HandFrame Fit(float tilt, float scale, Vector3 preferred, float fieldOfView, float aspect, int width, int height)
        {
            scale = Mathf.Clamp(scale, .3f, 1.5f);
            var points = EnvelopePoints(tilt, scale);
            var badges = new Vector3[13];
            for (int i = 0; i < badges.Length; i++) badges[i] = Quaternion.Euler(tilt, 0, 0) * new Vector3((i - 6) * HandRankLayout.SlotSpacing * scale, 0, -.048f * scale);
            float minimumY = float.MaxValue;
            foreach (var p in points) minimumY = Mathf.Min(minimumY, p.y);
            float floor = SeatLayout.TableHeight + TableClearance - minimumY;
            float referenceScale = height / 1080f;
            // Badge circle is 36 px at 1080p and never less than 30 physical px at 720p.
            float badgeRadius = Mathf.Max(18 * referenceScale, 15);
            Rect allowed = Rect.MinMaxRect(width * .5f - 300 * referenceScale, 36 * referenceScale,
                width * .5f + 300 * referenceScale, MessageBandBottom * referenceScale);
            float focalY = height * .5f / Mathf.Tan(fieldOfView * Mathf.Deg2Rad * .5f);
            float focalX = width * .5f / (Mathf.Tan(fieldOfView * Mathf.Deg2Rad * .5f) * aspect);
            var neutralInverse = Quaternion.Inverse(Quaternion.LookRotation(new Vector3(0, SeatLayout.LookTargetHeight - SeatLayout.EyeHeight, SeatLayout.PelvisRadius)));
            Rect Project(Vector3 offset)
            {
                float minX = float.MaxValue, minY = float.MaxValue, maxX = float.MinValue, maxY = float.MinValue;
                void Point(Vector3 point, float pad)
                {
                    Vector3 q = neutralInverse * (point + offset - Vector3.up * SeatLayout.EyeHeight);
                    float depth = Mathf.Max(.01f, q.z);
                    float px = width * .5f + focalX * q.x / depth, py = height * .5f + focalY * q.y / depth;
                    minX = Mathf.Min(minX, px - pad); minY = Mathf.Min(minY, py - pad);
                    maxX = Mathf.Max(maxX, px + pad); maxY = Mathf.Max(maxY, py + pad);
                }
                foreach (var p in points) Point(p, 1 * referenceScale); // subpixel rotation arc / mesh-thickness reserve
                foreach (var p in badges) Point(p, badgeRadius);
                return Rect.MinMaxRect(minX, minY, maxX, maxY);
            }
            var fallback = new Vector3(preferred.x, floor, 1.2f);
            HandFrame best = new HandFrame(fallback, Project(fallback), false);
            float bestOverflow = float.MaxValue;
            // Find the closest readable placement respecting the table and bottom/side bounds.
            // Recompute only on seat, projection or tuning changes, never from animated positions.
            for (float depth = .18f; depth <= 1.2f; depth += .005f)
            {
                var offset = new Vector3(preferred.x, floor, depth);
                Rect envelope = Project(offset);
                if (envelope.yMin < allowed.yMin)
                {
                    float low = floor, high = Mathf.Max(floor, SeatLayout.EyeHeight);
                    for (int i = 0; i < 10; i++)
                    {
                        offset.y = (low + high) * .5f;
                        if (Project(offset).yMin < allowed.yMin) low = offset.y; else high = offset.y;
                    }
                    offset.y = high; envelope = Project(offset);
                }
                float overflow = Mathf.Max(0, allowed.xMin - envelope.xMin) + Mathf.Max(0, envelope.xMax - allowed.xMax)
                    + Mathf.Max(0, allowed.yMin - envelope.yMin) + Mathf.Max(0, envelope.yMax - allowed.yMax);
                // Preserve the sides even when the height trade-off cannot be satisfied at scale 1.
                if (envelope.xMin < allowed.xMin || envelope.xMax > allowed.xMax) continue;
                if (overflow < bestOverflow)
                {
                    bestOverflow = overflow;
                    best = new HandFrame(offset, envelope, overflow <= .01f);
                    if (best.FitsHandRectangle) break;
                }
            }
            return best;
        }
    }
}
