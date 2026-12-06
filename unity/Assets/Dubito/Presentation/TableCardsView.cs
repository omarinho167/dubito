using System;
using System.Collections.Generic;
using System.Linq;
using Dubito.Core;
using TMPro;
using UnityEngine;
using UnityEngine.Rendering;
using UnityEngine.UI;

namespace Dubito.Presentation
{
    public sealed class TableCardsView : MonoBehaviour
    {
        const float CardWidth = HandRankFraming.CardWidth, CardHeight = HandRankFraming.CardHeight; // ASSETS §2
        // D-140 lift remains in the card plane; D-141 group stacking is a separate depth offset.
        const float SelectedLift = HandLoupePose.SelectedLift;
        const float LastPlayGap = .07f, LastPlaySpread = .035f; // metres on the table
        const float SelectedTilt = 9f;                                    // degrees toward the player (D-140)
        static readonly Color SelectedWarmth = new Color(1.38f, 1.20f, .92f, 1f); // warm candle light on the chosen card (D-140)
        static readonly int BaseColorId = Shader.PropertyToID("_BaseColor");
        [SerializeField] GameObject cardPrefab = null;
        [SerializeField] CardMaterialLibrary materials = null;
        [SerializeField] TableSeating seating = null;
        [SerializeField] Transform pileAnchor = null;
        [SerializeField] Vector3 localHandOffset = new Vector3(0, .845f, .38f); // D-141: x stays tunable; y/z are the old reference. Maximum-pose framing computes y/z above the tabletop.
        [SerializeField] float localHandTilt = -20f; // D-142 (owner, 2026-12-02): -20 deg, the grouped hand fits under the message band; previous -55 deg
        [SerializeField, Range(.3f, 1.5f)] float localHandScale = .7f; // D-199 (was 0.6, D-142): bigger hand, still under the message band
        // D-200/D-201: the hand is a fan held in the player's own left hand, in the 3D world (like Liar's Bar):
        // first-person arms sit at the local seat and the cards hang from their CardSocket. Look down to read.
        [SerializeField] bool heldFan = true;
        [SerializeField] Vector3 armsOffset = Vector3.zero; // metres in the seat frame: right, up, toward the table
        [SerializeField, Range(.3f, 1.5f)] float heldScale = 1.4f; // big cartoon hands: real-size cards look tiny
        [SerializeField] float heldArc = 40f, heldGrip = -.01f, heldStep = 3.5f, heldSpacing = .022f, heldWidth = .30f; // degrees; metres between cards, whole fan // degrees between two cards, narrowed to fit heldArc
        float ChosenLift => heldFan ? HandLoupePose.HeldSelectedLift : SelectedLift;
        float ChosenTilt => heldFan ? 0 : SelectedTilt;
        GameObject arms;
        Transform armsSocket, armsSeat;
        // Opponents hold a tight packet in one hand (D-92): small arc, its thickness follows the count.
        [SerializeField] float opponentFanRadius = .14f;
        [SerializeField] float opponentFanMaxAngle = 16f;
        [SerializeField] float opponentFanSpacing = .008f;
        // Cards stick out of the pinch: the middle card's centre sits this far along the cards (D-110).
        const float OpponentGripOffset = .037f;
        [SerializeField] float cardHalfThickness = .0004f;

        sealed class CardInstance
        {
            public Transform Transform;
            public BoxCollider Hit;
            public Card? LocalCard;
            public Vector3 BasePosition;
            public Quaternion BaseRotation;
            public Vector3 BaseScale;
            public GameObject Frame, Check, Cross;
            public Mesh FrameMesh;
            public float FrameWidth, RefusedUntil, ContactUntil;
            public float Scale = 1, Lift, Spread, FromScale = 1, FromLift, FromSpread, ToScale = 1, ToLift, ToSpread, ChangedAt, Duration;
            public float Chosen; // 0..1 blend of the D-140 selection look (tilt + warm light)
            public MaterialPropertyBlock Block;
            public Renderer[] Renderers;
            public Material[][] Slots;
            public bool[][] Faces;
        }
        readonly List<CardInstance> pool = new List<CardInstance>(52);
        readonly Card[] sortedHand = new Card[52];
        Transform poolRoot;
        int used, pileStart, pileEnd;
        Vector3 pileOffset;
        readonly HashSet<Card> selected = new HashSet<Card>();
        readonly List<CardInstance> ownHand = new List<CardInstance>(26);
        readonly List<ScreenCardArea> stableAreas = new List<ScreenCardArea>(26);
        readonly HandLoupeTarget loupe = new HandLoupeTarget();
        readonly List<CardInstance> pointerOrder = new List<CardInstance>(52);
        HandRankLayout groupedHand = new HandRankLayout(Array.Empty<Card>());
        CardRank? openRank;
        Transform localAnchor;
        Vector3 handOrigin;
        Quaternion handRotation;
        Transform framedAnchor;
        float framedTilt = float.NaN, framedScale, framedFov, framedAspect;
        Vector3 framedPreference;
        int framedWidth, framedHeight;
        public HandFrame CurrentHandFrame { get; private set; }
        float HandScale => Mathf.Clamp(heldFan ? heldScale : localHandScale, .3f, 1.5f);
        Canvas badgeCanvas;
        bool handUiBound;
        readonly Image[] badges = new Image[13];
        readonly TextMeshProUGUI[] badgeTexts = new TextMeshProUGUI[13];
        readonly Vector2[] badgeCenters = new Vector2[13];
        readonly bool[] badgeVisible = new bool[13];
        float badgeRadius;
        public CardRank? HoveredRank { get; private set; }
        public string HandHoverHelp { get; private set; } = "";
        Material markerMaterial;
        PlayerView lastView;
        sealed class Flight
        {
            public CardInstance Card;
            public Vector3 From, To;
            public Quaternion Rotation;
            public float Started;
            public int PileIndex;
        }
        readonly List<Flight> flights = new List<Flight>(4);
        public void SetSelection(IReadOnlyList<Card> values)
        {
            if (!selected.SetEquals(values)) loupe.Reset();
            selected.Clear();
            foreach (var card in values) selected.Add(card);
        }
        public void Refuse(Card value)
        { foreach (var card in ownHand) if (card.LocalCard == value) card.RefusedUntil = Time.unscaledTime + .180f; }
        public void Contact(Card value)
        { foreach (var card in ownHand) if (card.LocalCard == value) card.ContactUntil = Time.unscaledTime + .060f; }

        public void ConfigureHandUi(UiTheme theme, TMP_FontAsset fallback, bool bound = true)
        {
            if (badgeCanvas == null)
            {
                // Manual stable-circle hit tests share the card input route; no second click handler.
                badgeCanvas = UiStyle.OverlayCanvas(transform, "HandCounts", 9, false);
                for (int i = 0; i < badges.Length; i++)
                {
                    badges[i] = UiStyle.Box(badgeCanvas.transform, $"Rank_{i + 1}", UiStyle.Parchment, UiStyle.Brass, 2, 20);
                    badgeTexts[i] = UiStyle.Text(badges[i].transform, "Count", fallback, 27, UiStyle.DarkInk);
                    UiStyle.Stretch(badgeTexts[i]);
                    badges[i].gameObject.SetActive(false);
                }
            }
            handUiBound = bound;
            badgeCanvas.gameObject.SetActive(bound && isActiveAndEnabled);
            foreach (var text in badgeTexts) text.font = theme != null && theme.Bold != null ? theme.Bold : fallback != null ? fallback : TMP_Settings.defaultFontAsset;
        }

        void UpdateBadges(Camera camera, float maximumDistance, int selectableLayers)
        {
            if (badgeCanvas == null) return;
            if (heldFan) { for (int i = 0; i < 13; i++) { badgeVisible[i] = false; badges[i].gameObject.SetActive(false); } return; }
            float scale = Mathf.Max(.001f, badgeCanvas.scaleFactor);
            // At 720p keep 18 physical text pixels; do not let the reference canvas shrink them to 12.
            float diameter = Mathf.Max(36, 30 / scale);
            badgeRadius = diameter * scale * .5f;
            for (int i = 0; i < 13; i++)
            {
                var group = groupedHand.Groups[i];
                var world = BadgePoint(group.Rank);
                Vector3 p = camera != null ? camera.WorldToScreenPoint(world) : Vector3.zero;
                badgeVisible[i] = camera != null && p.z > camera.nearClipPlane && group.BadgeCount > 0;
                // Counts are part of the private hand, not an x-ray overlay through the room.
                if (badgeVisible[i])
                {
                    Vector3 delta = world - camera.transform.position;
                    badgeVisible[i] = delta.magnitude <= maximumDistance && !Physics.Raycast(camera.transform.position, delta.normalized,
                        Mathf.Max(0, delta.magnitude - .02f), ~selectableLayers, QueryTriggerInteraction.Ignore);
                }
                badges[i].gameObject.SetActive(badgeVisible[i]);
                badgeCenters[i] = p;
                if (!badgeVisible[i]) continue;
                RectTransformUtility.ScreenPointToLocalPointInRectangle((RectTransform)badgeCanvas.transform, p, null, out Vector2 point);
                UiStyle.Place(badges[i], new Vector2(.5f, .5f), new Vector2(.5f, .5f), point, Vector2.one * diameter);
                badgeTexts[i].fontSize = Mathf.Max(27, 18 / scale);
                badgeTexts[i].text = $"×{group.Count}";
            }
        }

        float GroupSpread(CardInstance card)
        {
            if (heldFan) return 0;
            var group = groupedHand.Groups[(int)card.LocalCard.Value.Rank - 1];
            int ordinal = Array.IndexOf(groupedHand.Cards, card.LocalCard.Value) - group.First;
            return (HandRankLayout.Offset(ordinal, group.Count, openRank == group.Rank, selected.Contains(card.LocalCard.Value))
                - HandRankLayout.Offset(ordinal, group.Count, false, false)) * HandScale;
        }
        float GroupDepth(CardInstance card) => heldFan ? 0 : (selected.Contains(card.LocalCard.Value) ? HandRankLayout.SelectedDepth : openRank == card.LocalCard.Value.Rank ? HandRankLayout.OpenDepth : 0) * HandScale;

        // Hand-space pose of one card: the held arc (D-200) or the old grouped row on the table (D-141).
        Pose HandPose(CardRank rank, int ordinal, int count)
        {
            if (!heldFan) return HandRankFraming.RestPose(rank, ordinal, count, HandScale);
            return HeldPose(0, 1);
        }

        // D-201 (owner, 2026-12-06): no grouping in the held fan. Every card has its own place, sorted by value,
        // Each card lies in front of the previous one, slightly turned, so every top-left index stays uncovered
        // (like a real hand). A narrow step keeps the right-hand cards upright enough to read.
        Pose HeldPose(int index, int count)
        {
            float step = count > 1 ? Mathf.Min(heldStep, heldArc / (count - 1)) : 0;
            float spacing = count > 1 ? Mathf.Min(heldSpacing, heldWidth / (count - 1)) : 0;
            float k = index - (count - 1) * .5f;
            var yaw = Quaternion.Euler(0, k * step, 0);
            // Opened sideways like a real hand, plus a slight turn: each top-left index clears the next card.
            return new Pose(new Vector3(k * spacing, index * .0004f, 0) + yaw * new Vector3(0, 0, (CardHeight * .5f - heldGrip) * HandScale), yaw);
        }

        // Count badge of a rank, just under its card.
        Vector3 BadgePoint(CardRank rank)
        {
            if (!heldFan) return handOrigin + handRotation * (new Vector3(HandRankLayout.SlotX(rank), 0, -.048f) * HandScale);
            var pose = HandPose(rank, 0, 1);
            return handOrigin + handRotation * (pose.position + pose.rotation * new Vector3(0, .004f, CardHeight * .5f * HandScale + .010f));
        }

        // Builds the first-person arms once at the local seat and holds them in their card poses.
        bool EnsureArms(Transform seat)
        {
            if (seat == null) return false;
            if (arms == null)
            {
                var prefab = Resources.Load<GameObject>("bras-joueur");
                if (prefab == null) return false;
                arms = Instantiate(prefab);
                arms.name = "PlayerArms";
                foreach (var part in arms.GetComponentsInChildren<Transform>(true)) if (part.name == "CardSocket") armsSocket = part;
                // The faces turn toward the player, away from the lamp above the table: a warm low light on the
                // player's side keeps them readable (like a candle in front of you).
                var glow = new GameObject("HandLight").AddComponent<Light>();
                glow.transform.SetParent(arms.transform, false);
                glow.transform.localPosition = new Vector3(0, 1.10f, .15f);
                glow.type = LightType.Point; glow.range = 1.2f; glow.intensity = .5f;
                glow.color = new Color(1f, .85f, .65f); glow.shadows = LightShadows.None;
            }
            if (armsSeat != seat)
            {
                arms.transform.SetParent(seat, false);
                arms.transform.localRotation = Quaternion.identity;
                armsSeat = seat;
            }
            arms.transform.localPosition = armsOffset;
            if (!arms.activeSelf) arms.SetActive(true);
            foreach (var clip in Resources.LoadAll<AnimationClip>("bras-joueur"))
                if (!clip.name.StartsWith("__", StringComparison.Ordinal) &&
                    (clip.name.EndsWith("Gauche_TenirEventail", StringComparison.Ordinal) || clip.name.EndsWith("Droite_Repos", StringComparison.Ordinal)))
                    clip.SampleAnimation(arms, 0);
            return armsSocket != null;
        }

        void ApplyHeldFrame()
        {
            if (armsSocket == null) return;
            // Socket axes (Blender export, D-201): +Z toward the top of the cards, +Y out of the faces toward the eyes.
            handOrigin = armsSocket.position;
            handRotation = armsSocket.rotation;
            for (int i = 0; i < ownHand.Count; i++)
            {
                var card = ownHand[i];
                var pose = HeldPose(i, ownHand.Count);
                card.BasePosition = handOrigin + handRotation * pose.position;
                card.BaseRotation = handRotation * pose.rotation;
            }
        }

        // The view moves in its own LateUpdate: re-seat the held cards right before the frame is drawn.
        void BeforeCameraRenders(ScriptableRenderContext context, Camera view)
        {
            if (!heldFan || armsSocket == null || view != Camera.main) return;
            ApplyHeldFrame();
            foreach (var card in ownHand)
            {
                card.Transform.position = card.BasePosition + card.BaseRotation * new Vector3(card.Spread, GroupDepth(card), card.Lift);
                card.Transform.rotation = card.BaseRotation * Quaternion.Euler(-ChosenTilt * card.Chosen, 0, 0);
            }
        }

        void UpdateHandFraming(Camera camera)
        {
            if (heldFan) { if (EnsureArms(localAnchor)) ApplyHeldFrame(); return; }
            if (camera == null || localAnchor == null) return;
            if (framedAnchor != null && lastView != null && lastView.Phase != GamePhase.Playing) return; // revelation zoom is not a new neutral camera
            if (framedAnchor == localAnchor && framedTilt == localHandTilt && framedScale == HandScale && framedFov == camera.fieldOfView &&
                framedAspect == camera.aspect && framedWidth == camera.pixelWidth && framedHeight == camera.pixelHeight && framedPreference == localHandOffset) return;
            CurrentHandFrame = HandRankFraming.Fit(localHandTilt, HandScale, localHandOffset, camera.fieldOfView, camera.aspect, camera.pixelWidth, camera.pixelHeight);
            framedAnchor = localAnchor; framedTilt = localHandTilt; framedScale = HandScale; framedFov = camera.fieldOfView;
            framedAspect = camera.aspect; framedWidth = camera.pixelWidth; framedHeight = camera.pixelHeight; framedPreference = localHandOffset;
            handOrigin = localAnchor.TransformPoint(CurrentHandFrame.Offset);
            handRotation = localAnchor.rotation * Quaternion.Euler(localHandTilt, 0, 0);
            for (int i = 0; i < ownHand.Count; i++)
            {
                var card = ownHand[i];
                var group = groupedHand.Groups[(int)card.LocalCard.Value.Rank - 1];
                var pose = HandRankFraming.RestPose(group.Rank, i - group.First, group.Count, HandScale);
                card.BasePosition = handOrigin + handRotation * pose.position;
                card.BaseRotation = handRotation * pose.rotation;
            }
        }

        void BuildStableAreas(Camera camera)
        {
            stableAreas.Clear(); pointerOrder.Clear();
            // Match depth order: closed groups, then open group, then all raised cards.
            for (int pass = 0; pass < 3; pass++)
            for (int k = 0; k < ownHand.Count; k++)
            {
                var card = ownHand[k];
                bool chosen = selected.Contains(card.LocalCard.Value);
                int priority = heldFan ? 0 : chosen ? 2 : openRank == card.LocalCard.Value.Rank ? 1 : 0; // held fan: picking follows the visible stacking
                if (priority != pass) continue;
                pointerOrder.Add(card);
                Vector3 center = card.BasePosition + card.BaseRotation * new Vector3(GroupSpread(card), GroupDepth(card), chosen ? ChosenLift : 0);
                Quaternion rotation = card.BaseRotation * Quaternion.Euler(chosen ? -ChosenTilt : 0, 0, 0);
                Vector3 Project(float x, float z) => camera != null ? camera.WorldToScreenPoint(center + rotation * (new Vector3(x, 0, z) * HandScale)) : Vector3.zero;
                Vector3 a = Project(-CardWidth / 2, -CardHeight / 2), b = Project(-CardWidth / 2, CardHeight / 2),
                    c = Project(CardWidth / 2, CardHeight / 2), d = Project(CardWidth / 2, -CardHeight / 2);
                float near = camera != null ? camera.nearClipPlane : 0;
                stableAreas.Add(a.z > near && b.z > near && c.z > near && d.z > near
                    ? new ScreenCardArea(new ScreenPoint(a.x, a.y), new ScreenPoint(b.x, b.y), new ScreenPoint(c.x, c.y), new ScreenPoint(d.x, d.y)) : default);
            }
        }

        // Called after the EventSystem, even outside the player's turn (inspection is still useful).
        public bool UpdateHandPointer(Camera camera, Vector2 position, bool suspended, float seconds, bool clicked,
            float maximumDistance, int selectableLayers, out Card value)
        {
            UpdateHandFraming(camera);
            UpdateBadges(camera, maximumDistance, selectableLayers);
            HoveredRank = null; HandHoverHelp = "";
            if (!suspended)
                for (int i = 0; i < badges.Length; i++)
                    if (badgeVisible[i] && (position - badgeCenters[i]).sqrMagnitude <= badgeRadius * badgeRadius)
                    {
                        HoveredRank = (CardRank)(i + 1);
                        int count = groupedHand.Groups[i].Count;
                        bool all = groupedHand.Cards.Where(c => c.Rank == HoveredRank.Value).All(selected.Contains);
                        HandHoverHelp = all ? $"Retirer ces {count} cartes" : $"Choisir les {count} cartes";
                        break;
                    }
            BuildStableAreas(camera);
            // Apply the same 6 px / 30 ms hysteresis BEFORE switching/opening ranks.
            int picked = suspended || camera == null ? -1 : loupe.Tick(stableAreas, position.x, position.y, seconds, clicked);
            // A click that opens a closed group still acts on the physical card originally hit.
            CardInstance clickedCard = clicked && picked >= 0 && !HoveredRank.HasValue ? pointerOrder[picked] : null;
            CardRank? nextRank = suspended || heldFan ? null : HoveredRank ?? (picked >= 0 ? pointerOrder[picked].LocalCard.Value.Rank : (CardRank?)null);
            bool rankChanged = nextRank != openRank;
            if (rankChanged)
            {
                openRank = nextRank; loupe.Reset(); BuildStableAreas(camera);
            }
            if (!suspended && camera != null && !HoveredRank.HasValue)
            {
                int candidate = HandLoupeTarget.Pick(stableAreas, position.x, position.y);
                if (candidate >= 0)
                {
                    var card = pointerOrder[candidate]; var ray = camera.ScreenPointToRay(position);
                    Vector3 center = card.BasePosition + card.BaseRotation * new Vector3(GroupSpread(card), GroupDepth(card), selected.Contains(card.LocalCard.Value) ? ChosenLift : 0);
                    var plane = new Plane(card.BaseRotation * Vector3.up, center);
                    // Occlusion/range still matter, but the animated hand colliders cannot choose the target.
                    if (!plane.Raycast(ray, out float distance) || distance > maximumDistance ||
                        Physics.Raycast(ray, Mathf.Max(0, distance - .002f), ~selectableLayers, QueryTriggerInteraction.Ignore)) suspended = true;
                }
            }
            if (suspended || camera == null || HoveredRank.HasValue) loupe.Reset();
            else if (rankChanged) loupe.Tick(stableAreas, position.x, position.y, 0, clicked);
            CardInstance target = loupe.Target >= 0 && loupe.Target < pointerOrder.Count ? pointerOrder[loupe.Target] : null;
            if (!suspended && clickedCard != null) target = clickedCard;
            foreach (var card in ownHand)
            {
                var group = groupedHand.Groups[(int)card.LocalCard.Value.Rank - 1];
                int index = Array.IndexOf(groupedHand.Cards, card.LocalCard.Value) - group.First;
                int targetIndex = target != null && target.LocalCard.Value.Rank == group.Rank ? Array.IndexOf(groupedHand.Cards, target.LocalCard.Value) - group.First : -1;
                AnimateCard(card, heldFan ? HandLoupePose.Held(card == target, selected.Contains(card.LocalCard.Value))
                    : HandLoupePose.ForGroup(index, targetIndex, selected.Contains(card.LocalCard.Value), GroupSpread(card)), camera);
            }
            value = target != null ? target.LocalCard.Value : default;
            return !suspended && !HoveredRank.HasValue && target != null;
        }

        void AnimateCard(CardInstance card, HandLoupePose pose, Camera camera)
        {
            if (pose.Scale != card.ToScale || pose.Lift != card.ToLift || pose.Spread != card.ToSpread)
            {
                card.FromScale = card.Scale; card.FromLift = card.Lift; card.FromSpread = card.Spread;
                card.Duration = pose.Scale < card.ToScale ? .140f : pose.Scale > card.ToScale ? .110f : .100f;
                card.ToScale = pose.Scale; card.ToLift = pose.Lift; card.ToSpread = pose.Spread; card.ChangedAt = Time.unscaledTime;
            }
            float t = UiStyle.ReducedMotion ? 1 : Mathf.Clamp01((Time.unscaledTime - card.ChangedAt) / Mathf.Max(.001f, card.Duration));
            t = 1 - Mathf.Pow(1 - t, 3);
            card.Scale = Mathf.Lerp(card.FromScale, card.ToScale, t); card.Lift = Mathf.Lerp(card.FromLift, card.ToLift, t); card.Spread = Mathf.Lerp(card.FromSpread, card.ToSpread, t);
            bool chosen = selected.Contains(card.LocalCard.Value);
            card.Chosen = UiStyle.ReducedMotion ? (chosen ? 1 : 0) : Mathf.MoveTowards(card.Chosen, chosen ? 1 : 0, Time.unscaledDeltaTime / .12f);
            card.Transform.position = card.BasePosition + card.BaseRotation * new Vector3(card.Spread, GroupDepth(card), card.Lift);
            card.Transform.rotation = card.BaseRotation * Quaternion.Euler(-ChosenTilt * card.Chosen, 0, 0);
            card.Transform.localScale = card.BaseScale * (card.Scale * HandScale);
            ApplyWarmth(card);
            // D-140: no outline and no check on a chosen card; only the short contact flash stays.
            card.Frame.SetActive(Time.unscaledTime < card.ContactUntil); card.Check.SetActive(false);
            card.Cross.SetActive(Time.unscaledTime < card.RefusedUntil);
            if (camera != null && card.Frame.activeSelf)
            {
                // Convert 2 real screen pixels to card-plane metres at this distance. Depth-tested mesh,
                // not a screen overlay or x-ray outline. Keep at least 2 px also at 720p.
                Vector3 p = card.Transform.position;
                Vector2 screen = camera.WorldToScreenPoint(p);
                float pixels = Mathf.Min(Vector2.Distance(screen, camera.WorldToScreenPoint(p + card.BaseRotation * Vector3.right * .01f)),
                    Vector2.Distance(screen, camera.WorldToScreenPoint(p + card.BaseRotation * Vector3.forward * .01f)));
                float width = Mathf.Clamp(.02f / Mathf.Max(1, pixels) / (card.Scale * HandScale), .0002f, .003f);
                if (Time.unscaledTime < card.ContactUntil) width *= 1.25f;
                if (Mathf.Abs(width - card.FrameWidth) > .00002f) { card.FrameWidth = width; BuildFrame(card.FrameMesh, width); }
            }
        }
        void ApplyWarmth(CardInstance card)
        {
            if (card.Renderers == null) return;
            card.Block ??= new MaterialPropertyBlock();
            Color tint = Color.Lerp(Color.white, SelectedWarmth, card.Chosen);
            foreach (var renderer in card.Renderers)
            {
                if (renderer == null) continue;
                renderer.GetPropertyBlock(card.Block);
                card.Block.SetColor(BaseColorId, tint);
                renderer.SetPropertyBlock(card.Block);
            }
        }

        public bool TryGetLocalCard(Collider collider, out Card value)
        {
            foreach (var card in pool)
                if (card.Hit == collider && card.LocalCard.HasValue && card.Transform.gameObject.activeInHierarchy)
                { value = card.LocalCard.Value; return true; }
            value = default; return false;
        }

        public void Render(PlayerView view, IReadOnlyList<int> seatOrder, int localSeatIndex)
        {
            ViewSeats.Validate(view, seatOrder, localSeatIndex);
            if (cardPrefab == null || materials == null || seating == null)
                throw new InvalidOperationException("Assign cardPrefab, materials and seating before Render.");
            if (poolRoot == null)
            {
                poolRoot = new GameObject("RenderedCards").transform;
                poolRoot.SetParent(transform, false);
            }
            // Same-revision refreshes (including a hot-seat switch) preserve this accepted flight.
            // A newer authoritative state supersedes it; never replay an obsolete trajectory.
            if (lastView == null || view.Revision != lastView.Revision || view.Phase != GamePhase.Playing) CancelFlights();
            // Only a published accepted Play changes both the public announcement and the counts.
            // Never move selected cards optimistically at send time or on CommandRejected.
            var departure = new List<(Vector3 position, Quaternion rotation)>();
            bool acceptedPlay = lastView != null && view.PlayerId == lastView.PlayerId && view.Revision == lastView.Revision + 1 &&
                view.LastAnnouncement != null && view.PileCount == lastView.PileCount + view.LastAnnouncement.CardCount &&
                view.LastAnnouncement.PlayerId == lastView.ActivePlayerId && view.Phase == GamePhase.Playing;
            if (acceptedPlay && !UiStyle.ReducedMotion)
            {
                int actor = view.LastAnnouncement.PlayerId;
                if (actor == lastView.PlayerId)
                {
                    foreach (var card in ownHand)
                        if (!view.Hand.Contains(card.LocalCard.Value)) departure.Add((card.Transform.position, card.Transform.rotation));
                }
                else if (actor < lastView.CardCounts.Count && lastView.CardCounts[actor] - view.CardCounts[actor] == view.LastAnnouncement.CardCount)
                {
                    int actorSeat = -1; for (int s = 0; s < seatOrder.Count; s++) if (seatOrder[s] == actor) actorSeat = s;
                    Transform hand = actorSeat >= 0 ? seating.SeatAnchor(actorSeat).Find("Opponent/HandFan") : null;
                    if (hand != null) for (int i = 0; i < view.LastAnnouncement.CardCount; i++) departure.Add((hand.TransformPoint(0, 0, OpponentGripOffset), hand.rotation));
                }
            }
            if (lastView == null || lastView.PlayerId != view.PlayerId || !new HashSet<Card>(lastView.Hand).SetEquals(view.Hand))
            { loupe.Reset(); openRank = null; }
            ownHand.Clear();
            used = 0;
            HandOrder.CopySorted(view.Hand, sortedHand);
            groupedHand = new HandRankLayout(view.Hand);
            for (int seat = 0; seat < seatOrder.Count; seat++)
            {
                Transform anchor = seating.SeatAnchor(seat);
                if (anchor == null) throw new InvalidOperationException("Build TableSeating before Render.");
                bool local = seat == localSeatIndex;
                Transform hand = local ? anchor : anchor.Find("Opponent/HandFan");
                if (hand == null) throw new InvalidOperationException("Opponent requires HandFan anchor.");
                int count = local ? view.Hand.Count : view.CardCounts[seatOrder[seat]];
                if (!local)
                {
                    var hands = hand.parent.GetComponentInChildren<SeatedOpponentHands>();
                    if (hands != null) hands.SetFan(count, opponentFanRadius, opponentFanMaxAngle, opponentFanSpacing);
                }
                Vector3 origin = local ? anchor.TransformPoint(framedAnchor == anchor ? CurrentHandFrame.Offset : localHandOffset) : hand.TransformPoint(0, 0, OpponentGripOffset);
                // Opponents: the HandFan anchor follows the card socket of the hand, already in the card frame.
                Quaternion rotation = local ? anchor.rotation * Quaternion.Euler(localHandTilt, 0, 0) : hand.rotation;
                if (local) { localAnchor = anchor; handOrigin = origin; handRotation = rotation; }
                if (local && heldFan && EnsureArms(anchor))
                { ApplyHeldFrame(); origin = handOrigin; rotation = handRotation; }
                for (int i = 0; i < count; i++)
                {
                    var group = local ? groupedHand.Groups[(int)sortedHand[i].Rank - 1] : default;
                    Pose pose = local && heldFan ? HeldPose(i, count) : local ? HandPose(group.Rank, i - group.First, group.Count)
                        : HandFanLayout.CardPose(i, count, opponentFanRadius, opponentFanMaxAngle, opponentFanSpacing);
                    Place(origin + rotation * pose.position, rotation * pose.rotation,
                        local ? materials.Face(sortedHand[i]) : materials.Back, local ? sortedHand[i] : (Card?)null,
                        local ? null : hand);
                }
            }
            Vector3 pile = pileAnchor != null ? pileAnchor.position : new Vector3(0, SeatLayout.TableHeight, 0);
            pileStart = used;
            // Research 2026-12-04 (CARTES §5, D-199): the last play stays apart, fanned a little in front of the pile,
            // so everyone sees how many cards it was and what a doubt would turn over.
            int lastCount = view.Phase == GamePhase.Playing && view.LastAnnouncement != null ? Mathf.Min(view.LastAnnouncement.CardCount, view.PileCount) : 0;
            Vector3 toward = seating.SeatAnchor(localSeatIndex).position - pile; toward.y = 0;
            toward = toward.sqrMagnitude > .0001f ? toward.normalized : Vector3.back;
            Vector3 side = Vector3.Cross(Vector3.up, toward);
            float facing = Quaternion.LookRotation(-toward).eulerAngles.y;
            int under = view.PileCount - lastCount;
            for (int i = 0; i < view.PileCount; i++)
            {
                if (i < under)
                {
                    Place(pile + Vector3.up * (cardHalfThickness + i * .0008f), Quaternion.Euler(0, ((i * 37) % 17) - 8, 0), materials.Back);
                    continue;
                }
                float k = (i - under) - (lastCount - 1) * .5f;
                Place(pile + toward * LastPlayGap + side * (k * LastPlaySpread) + Vector3.up * (cardHalfThickness + (under + 2 + (i - under)) * .0008f),
                    Quaternion.Euler(0, facing + k * 7f, 0), materials.Back);
            }
            pileEnd = used;
            pileOffset = Vector3.zero;
            for (int i = used; i < pool.Count; i++) pool[i].Transform.gameObject.SetActive(false);
            for (int i = 0; i < departure.Count; i++)
            {
                var ghost = CreateCard(); ghost.Transform.SetPositionAndRotation(departure[i].position, departure[i].rotation);
                ghost.Hit.enabled = false; ghost.Frame.SetActive(false); ghost.Check.SetActive(false); ghost.Cross.SetActive(false);
                for (int r = 0; r < ghost.Renderers.Length; r++)
                { for (int s = 0; s < ghost.Slots[r].Length; s++) ghost.Slots[r][s] = materials.Back; ghost.Renderers[r].sharedMaterials = ghost.Slots[r]; }
                int destination = pileEnd - departure.Count + i;
                if (destination < pileStart) { DestroyCard(ghost); continue; }
                flights.Add(new Flight { Card = ghost, From = departure[i].position, Rotation = departure[i].rotation, To = pool[destination].BasePosition,
                    Started = Time.unscaledTime, PileIndex = destination - pileStart });
            }
            UpdatePileVisibility();
            lastView = view;
        }

        public Vector3 PileCenter => pileAnchor != null ? pileAnchor.position : new Vector3(0, SeatLayout.TableHeight, 0);

        // Revelation (UX §5): the whole pile slides towards the player who picks it up.
        public void SetPileOffset(Vector3 offset)
        {
            pileOffset = offset;
            for (int i = pileStart; i < pileEnd && i < pool.Count; i++)
                pool[i].Transform.position = pool[i].BasePosition + offset;
        }

        void Place(Vector3 position, Quaternion rotation, Material face, Card? localCard = null, Transform parent = null)
        {
            if (used == pool.Count) pool.Add(CreateCard());
            CardInstance card = pool[used++];
            bool sameCard = card.LocalCard == localCard && localCard.HasValue;
            card.LocalCard = localCard;
            card.BasePosition = position;
            card.BaseRotation = rotation;
            if (!sameCard) { card.Scale = card.FromScale = card.ToScale = 1; card.Lift = card.FromLift = card.ToLift = 0; card.Spread = card.FromSpread = card.ToSpread = 0; card.Chosen = 0; card.RefusedUntil = card.ContactUntil = 0; }
            card.Hit.enabled = localCard.HasValue;
            int cardLayer = localCard.HasValue ? LayerMask.NameToLayer("SelectableCards") : 0;
            if (card.Transform.gameObject.layer != cardLayer)
                foreach (var part in card.Transform.GetComponentsInChildren<Transform>(true)) part.gameObject.layer = cardLayer;
            card.Transform.SetPositionAndRotation(position + (localCard.HasValue && selected.Contains(localCard.Value) ? rotation * Vector3.forward * ChosenLift : Vector3.zero), rotation);
            card.Transform.localScale = card.BaseScale * (localCard.HasValue ? HandScale : 1);
            card.Frame.SetActive(false); card.Check.SetActive(false); card.Cross.SetActive(false);
            foreach (var renderer in card.Renderers) renderer.enabled = true;
            if (localCard.HasValue) ownHand.Add(card);
            for (int r = 0; r < card.Renderers.Length; r++)
            {
                bool changed = false;
                for (int s = 0; s < card.Slots[r].Length; s++)
                {
                    Material next = card.Faces[r][s] ? face : materials.Back;
                    if (card.Slots[r][s] == next) continue;
                    card.Slots[r][s] = next;
                    changed = true;
                }
                if (changed) card.Renderers[r].sharedMaterials = card.Slots[r];
            }
            // Opponent cards follow the hand that holds them (D-110); the others stay in the pool.
            if (card.Transform.parent != (parent ? parent : poolRoot)) card.Transform.SetParent(parent ? parent : poolRoot, true);
            card.Transform.gameObject.SetActive(true);
        }

        CardInstance CreateCard()
        {
            GameObject instance = Instantiate(cardPrefab, poolRoot);
            // Only this root collider is selectable. Other prefab colliders do not participate.
            foreach (var collider in instance.GetComponentsInChildren<Collider>(true)) collider.enabled = false;
            instance.layer = 0;
            var hit = instance.AddComponent<BoxCollider>();
            // Card size from ASSETS §2 (the imported mesh is not readable at runtime); a bit thicker to click easily.
            hit.center = Vector3.zero;
            hit.size = new Vector3(CardWidth, .002f, CardHeight);
            var card = new CardInstance { Transform = instance.transform, BaseScale = instance.transform.localScale, Hit = hit, Renderers = instance.GetComponentsInChildren<Renderer>(true) };
            card.Slots = new Material[card.Renderers.Length][];
            card.Faces = new bool[card.Renderers.Length][];
            for (int r = 0; r < card.Renderers.Length; r++)
            {
                card.Slots[r] = card.Renderers[r].sharedMaterials;
                card.Faces[r] = new bool[card.Slots[r].Length];
                for (int s = 0; s < card.Slots[r].Length; s++)
                    card.Faces[r][s] = card.Slots[r][s] != null && card.Slots[r][s].name.StartsWith("M_Card_", StringComparison.Ordinal);
            }
            card.FrameMesh = new Mesh { name = "SelectionFrame", hideFlags = HideFlags.DontSave };
            BuildFrame(card.FrameMesh, .0008f);
            card.Frame = Marker(instance.transform, "SelectionFrame", card.FrameMesh);
            card.Check = Marker(instance.transform, "SelectedCheck", MarkMesh(false));
            card.Cross = Marker(instance.transform, "RefusedCross", MarkMesh(true));
            card.Frame.SetActive(false); card.Check.SetActive(false); card.Cross.SetActive(false);
            return card;
        }

        GameObject Marker(Transform parent, string name, Mesh mesh)
        {
            if (markerMaterial == null)
            {
                // Reuse a shader already referenced by the card material (also safe from build stripping).
                // Opaque URP material: normal depth testing/writes, no x-ray render pass.
                markerMaterial = new Material(materials.Back) { name = "RuntimeCardIvory", hideFlags = HideFlags.DontSave };
                markerMaterial.SetTexture("_BaseMap", Texture2D.whiteTexture);
                markerMaterial.SetColor("_BaseColor", UiStyle.Ink);
                markerMaterial.SetFloat("_Metallic", 0);
                markerMaterial.SetFloat("_Smoothness", 0);
                markerMaterial.DisableKeyword("_NORMALMAP");
                markerMaterial.SetColor("_EmissionColor", UiStyle.Ink);
                markerMaterial.EnableKeyword("_EMISSION");
            }
            var go = new GameObject(name, typeof(MeshFilter), typeof(MeshRenderer)); go.transform.SetParent(parent, false);
            go.GetComponent<MeshFilter>().sharedMesh = mesh;
            var renderer = go.GetComponent<MeshRenderer>(); renderer.sharedMaterial = markerMaterial;
            renderer.shadowCastingMode = UnityEngine.Rendering.ShadowCastingMode.Off; renderer.receiveShadows = false;
            return go;
        }
        static void Stroke(List<Vector3> vertices, List<int> triangles, Vector2 a, Vector2 b, float width)
        {
            Vector2 n = new Vector2(-(b - a).y, (b - a).x).normalized * width * .5f;
            int start = vertices.Count;
            foreach (var p in new[] { a - n, a + n, b + n, b - n }) vertices.Add(new Vector3(p.x, .0005f, p.y));
            triangles.AddRange(new[] { start, start + 1, start + 2, start, start + 2, start + 3 });
            // Both sides use ordinary depth tests; back-facing winding never makes a marker disappear.
            triangles.AddRange(new[] { start + 2, start + 1, start, start + 3, start + 2, start });
        }
        static void BuildFrame(Mesh mesh, float width)
        {
            var vertices = new List<Vector3>(16); var triangles = new List<int>(48);
            float x = CardWidth / 2 - width / 2, z = CardHeight / 2 - width / 2;
            Stroke(vertices, triangles, new Vector2(-x, -z), new Vector2(-x, z), width);
            Stroke(vertices, triangles, new Vector2(-x, z), new Vector2(x, z), width);
            Stroke(vertices, triangles, new Vector2(x, z), new Vector2(x, -z), width);
            Stroke(vertices, triangles, new Vector2(x, -z), new Vector2(-x, -z), width);
            SetMarkerMesh(mesh, vertices, triangles);
        }
        static Mesh MarkMesh(bool crossed)
        {
            var vertices = new List<Vector3>(); var triangles = new List<int>();
            // Inside the exposed left strip, BELOW the printed value/suit. Adjacent selected cards
            // can still occlude the rest of the face; the mark must not require an x-ray overlay.
            if (crossed)
            {
                Stroke(vertices, triangles, new Vector2(-.029f, .016f), new Vector2(-.024f, .021f), .001f);
                Stroke(vertices, triangles, new Vector2(-.029f, .021f), new Vector2(-.024f, .016f), .001f);
            }
            else
            {
                Stroke(vertices, triangles, new Vector2(-.029f, .019f), new Vector2(-.027f, .017f), .001f);
                Stroke(vertices, triangles, new Vector2(-.027f, .017f), new Vector2(-.024f, .021f), .001f);
            }
            var mesh = new Mesh { name = crossed ? "Cross" : "Check", hideFlags = HideFlags.DontSave };
            SetMarkerMesh(mesh, vertices, triangles); return mesh;
        }
        static void SetMarkerMesh(Mesh mesh, List<Vector3> vertices, List<int> triangles)
        {
            mesh.Clear(); mesh.SetVertices(vertices); mesh.SetTriangles(triangles, 0);
            // Explicit face normals: the two-sided triangles would cancel an averaged normal.
            mesh.normals = Enumerable.Repeat(Vector3.up, vertices.Count).ToArray(); mesh.RecalculateBounds();
        }
        void Update()
        {
            for (int i = flights.Count - 1; i >= 0; i--)
            {
                var flight = flights[i]; float t = UiStyle.ReducedMotion ? 1 : Mathf.Clamp01((Time.unscaledTime - flight.Started) / .220f);
                float ease = 1 - Mathf.Pow(1 - t, 3);
                flight.Card.Transform.SetPositionAndRotation(Vector3.Lerp(flight.From, flight.To, ease) + Vector3.up * (Mathf.Sin(t * Mathf.PI) * .02f),
                    Quaternion.Slerp(flight.Rotation, Quaternion.identity, ease));
                if (t >= 1) { DestroyCard(flight.Card); flights.RemoveAt(i); }
            }
            UpdatePileVisibility();
        }
        void UpdatePileVisibility()
        {
            for (int i = pileStart; i < pileEnd && i < pool.Count; i++)
            {
                bool visible = true;
                foreach (var flight in flights) if (flight.PileIndex == i - pileStart) { visible = false; break; }
                foreach (var renderer in pool[i].Renderers) renderer.enabled = visible;
            }
        }
        void CancelFlights() { foreach (var flight in flights) DestroyCard(flight.Card); flights.Clear(); }
        void DestroyCard(CardInstance card)
        {
            foreach (var marker in new[] { card.Frame, card.Check, card.Cross }) if (marker != null) Destroy(marker.GetComponent<MeshFilter>().sharedMesh);
            Destroy(card.Transform.gameObject);
        }
        void OnDestroy() { RenderPipelineManager.beginCameraRendering -= BeforeCameraRenders; if (arms != null) Destroy(arms); CancelFlights(); foreach (var card in pool) if (card.Transform != null) DestroyCard(card); if (markerMaterial != null) Destroy(markerMaterial); }

        void OnDisable() { loupe.Reset(); openRank = null; HoveredRank = null; HandHoverHelp = ""; CancelFlights(); if (poolRoot != null) poolRoot.gameObject.SetActive(false); if (badgeCanvas != null) badgeCanvas.gameObject.SetActive(false); }
        void Awake() => RenderPipelineManager.beginCameraRendering += BeforeCameraRenders;
        void OnEnable() { if (poolRoot != null) poolRoot.gameObject.SetActive(true); if (badgeCanvas != null) badgeCanvas.gameObject.SetActive(handUiBound); }
    }

    internal static class ViewSeats
    {
        public static void Validate(PlayerView view, IReadOnlyList<int> order, int local)
        {
            if (view == null) throw new ArgumentNullException(nameof(view));
            if (order == null) throw new ArgumentNullException(nameof(order));
            if (order.Count < 2 || order.Count > 6 || local < 0 || local >= order.Count)
                throw new ArgumentOutOfRangeException(nameof(local));
            if (order[local] != view.PlayerId) throw new ArgumentException("Local seat must match PlayerView.PlayerId.");
            for (int i = 0; i < order.Count; i++)
            {
                if (order[i] < 0 || order[i] >= view.CardCounts.Count) throw new ArgumentException("Unknown player in seat order.");
                for (int j = 0; j < i; j++) if (order[j] == order[i]) throw new ArgumentException("Duplicate player in seat order.");
            }
        }
    }
}
