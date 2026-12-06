using System;
using System.Collections.Generic;
using Dubito.Core;
using TMPro;
using UnityEngine;
using UnityEngine.UI;

namespace Dubito.Presentation
{
    // In-game screen (fiche 5.1, canvas D-100, UX pass D-133): labels above the heads (name, cards, timer of the
    // active player) and the round seal near the pile with the announcement to judge. One place per information:
    // messages are TableMessages' job. Rules and texts come from the PlayerView only.
    public sealed class TableHud : MonoBehaviour
    {
        [SerializeField] TableSeating seating = null;
        [SerializeField] Camera viewCamera = null;
        [SerializeField] TableCardsView cards = null;
        [SerializeField] UiTheme theme = null;
        [SerializeField] TMP_FontAsset font = null; // fallback when no theme
        [SerializeField] Vector3 opponentLabelOffset = new Vector3(0, 1.62f, 0f); // above the wig (D-99)

        public UiTheme Theme => theme;
        public float TimerDisplayScale { get; set; } = 1f;
        public int DisplaySeconds { get; private set; }

        Canvas canvas;
        RectTransform canvasRect, seal, chip;
        TextMeshProUGUI sealTop, sealRank, sealPile, chipText, barClaim, barTurn;

        sealed class Label
        {
            public Image Box; public RectTransform Rect; public GameObject Timer;
            public TextMeshProUGUI Name, Count, Seconds;
        }
        readonly Label[] labels = new Label[6];
        readonly Transform[] anchors = new Transform[6];
        readonly Transform[] heads = new Transform[6];
        // Seen from a seat, the wig top is about .37 m above the head bone; the label sits just above it.
        const float HeadClearance = .40f;

        TMP_FontAsset Body => theme != null && theme.Body != null ? theme.Body : font;
        TMP_FontAsset Bold => theme != null && theme.Bold != null ? theme.Bold : font;
        TMP_FontAsset Italic => theme != null && theme.Italic != null ? theme.Italic : font;
        TMP_FontAsset Display => theme != null && theme.Display != null ? theme.Display : font;

        public void Render(PlayerView view, IReadOnlyList<int> seatOrder, int localSeatIndex, double? remainingTurnSeconds = null)
        {
            ViewSeats.Validate(view, seatOrder, localSeatIndex);
            if (seating == null) throw new InvalidOperationException("Assign seating before Render.");
            EnsureCanvas();
            bool playing = view.Phase == GamePhase.Playing;
            DisplaySeconds = Math.Max(0, (int)Math.Ceiling((remainingTurnSeconds ?? view.RemainingTurnSeconds) / TimerDisplayScale));

            // Round seal + last announcement chip.
            sealTop.text = view.RoundRank.HasValue ? "Manche" : "Ouverture";
            sealRank.text = view.RoundRank.HasValue ? CardNames.Rank(view.RoundRank.Value) : "libre";
            sealPile.text = "Tas : " + (view.PileCount == 0 ? "vide" : view.PileCount.ToString());
            var last = view.LastAnnouncement;
            string author = last == null ? "" : PlayerVoice.Addresses(view, last.PlayerId) ? "Toi" : CardNames.PlayerName(last.PlayerId);
            string claim = last == null ? "" : $"{last.CardCount} × {CardNames.Rank(last.AnnouncedRank)}";
            // Mockup E-18: no seal on the table; the pile says its size, the announcement goes to the desk bar.
            seal.gameObject.SetActive(false);
            chipText.text = "Tas · " + CardNames.CardCount(view.PileCount);
            chip.gameObject.SetActive(view.PileCount > 0);
            barClaim.text = last != null && view.PileCount > 0
                ? (author == "Toi" ? $"Tu as annoncé {claim}" : $"{author} a annoncé {claim}")
                : view.RoundRank.HasValue ? $"Manche : {CardNames.Rank(view.RoundRank.Value)}" : "Ouverture libre";
            string active = PlayerVoice.Addresses(view, view.ActivePlayerId) ? "À toi de jouer" : $"À {CardNames.PlayerName(view.ActivePlayerId)} de jouer";
            barTurn.text = !playing ? "" : view.IsTimerPaused ? active : $"{active} · {DisplaySeconds} s";
            barTurn.color = PlayerVoice.Addresses(view, view.ActivePlayerId) ? UiStyle.Gold : UiStyle.Ink;

            for (int i = 0; i < labels.Length; i++)
            {
                bool visible = i < seatOrder.Count && i != localSeatIndex;
                if (!visible) { if (labels[i] != null) labels[i].Rect.gameObject.SetActive(false); continue; }
                if (anchors[i] != seating.SeatAnchor(i)) { anchors[i] = seating.SeatAnchor(i); heads[i] = null; }
                if (heads[i] == null) heads[i] = FindHead(anchors[i]);
                if (labels[i] == null) labels[i] = CreateLabel(i);
                var label = labels[i];
                int id = seatOrder[i];
                int count = view.CardCounts[id];
                bool turn = id == view.ActivePlayerId && playing;
                bool pendingWinner = view.PendingWinnerId == id && playing;
                label.Name.text = CardNames.PlayerName(id);
                label.Count.text = CardNames.CardCount(count);
                // Text only above the heads (D-175): the active player's name in gold, the timer stays in the desk (D-158).
                label.Name.color = turn ? UiStyle.Gold : UiStyle.Ink;
                label.Count.color = pendingWinner ? UiStyle.Gold : UiStyle.Muted;
                label.Count.font = pendingWinner ? Bold : Body;
                label.Timer.SetActive(false);
                label.Rect.gameObject.SetActive(true);
            }
            LateUpdate();
        }

        static int IndexOf(IReadOnlyList<int> order, int id) { for (int i = 0; i < order.Count; i++) if (order[i] == id) return i; return -1; }

        void EnsureCanvas()
        {
            if (canvas != null) return;
            canvas = UiStyle.OverlayCanvas(transform, "TableHudCanvas", 5, false);
            canvasRect = (RectTransform)canvas.transform;

            // Round seal (wax, D-130) with three lines, near the pile.
            var sealImage = new GameObject("RoundSeal", typeof(RectTransform)).AddComponent<Image>();
            sealImage.transform.SetParent(canvas.transform, false);
            sealImage.raycastTarget = false;
            if (theme != null && theme.WaxSeal != null) { sealImage.sprite = theme.WaxSeal; sealImage.preserveAspect = true; }
            else { sealImage.sprite = UiStyle.Rounded(); sealImage.type = Image.Type.Sliced; sealImage.color = UiStyle.Wax; sealImage.pixelsPerUnitMultiplier = 32f / 75f; }
            // Compact seal left of the pile (layout A, D-136): the pile and its reveal stay uncovered.
            seal = UiStyle.Place(sealImage, new Vector2(.5f, .5f), new Vector2(.5f, .5f), Vector2.zero, new Vector2(140, 140));
            sealTop = UiStyle.Text(seal, "Top", Body, 18, UiStyle.Ink); UiStyle.Place(sealTop, new Vector2(.5f, .5f), new Vector2(.5f, .5f), new Vector2(0, 25), new Vector2(100, 22));
            sealRank = UiStyle.Text(seal, "Rank", Display, 30, UiStyle.Ink); UiStyle.Place(sealRank, new Vector2(.5f, .5f), new Vector2(.5f, .5f), new Vector2(0, 0), new Vector2(100, 34));
            sealPile = UiStyle.Text(seal, "Pile", Bold, 18, UiStyle.Gold); UiStyle.Place(sealPile, new Vector2(.5f, .5f), new Vector2(.5f, .5f), new Vector2(0, -25), new Vector2(100, 22));
            sealRank.enableAutoSizing = true; sealRank.fontSizeMin = 20; sealRank.fontSizeMax = 30;
            sealPile.enableAutoSizing = sealTop.enableAutoSizing = true; sealPile.fontSizeMin = sealTop.fontSizeMin = 15; sealPile.fontSizeMax = sealTop.fontSizeMax = 18;
            ((RectTransform)sealPile.transform).sizeDelta = ((RectTransform)sealTop.transform).sizeDelta = new Vector2(84, 22);

            var chipBox = UiStyle.Box(canvas.transform, "PileCount", UiStyle.WithAlpha(UiStyle.Hex(0x1E1512), .88f), Color.clear, 0, 8);
            chip = UiStyle.Place(chipBox, new Vector2(.5f, .5f), new Vector2(.5f, 1), Vector2.zero, new Vector2(10, 38));
            Fit(chipBox.gameObject, 14, 5);
            chipText = UiStyle.Text(chip, "Text", Body, 27, UiStyle.Ink);

            // Desk bar along the bottom (mockup E-18): the announcement to judge on the left, whose turn and the timer on the right.
            var bar = UiStyle.Box(canvas.transform, "DeskBar", UiStyle.Hex(0x3B151B, .94f), Color.clear, 0, 2);
            var barRect = (RectTransform)bar.transform;
            barRect.anchorMin = new Vector2(0, 0); barRect.anchorMax = new Vector2(1, 0); barRect.pivot = new Vector2(.5f, 0);
            barRect.offsetMin = new Vector2(12, 2); barRect.offsetMax = new Vector2(-12, 2); barRect.sizeDelta = new Vector2(-24, 44);
            foreach (float y in new[] { 1f, 0f })
            {
                var edge = UiStyle.Box(bar.transform, "Edge", UiStyle.WithAlpha(UiStyle.Brass, .85f), Color.clear, 0, 1);
                var er = (RectTransform)edge.transform; er.anchorMin = new Vector2(0, y); er.anchorMax = new Vector2(1, y); er.pivot = new Vector2(.5f, y); er.sizeDelta = new Vector2(0, 2); er.anchoredPosition = Vector2.zero;
            }
            var mid = UiStyle.Box(bar.transform, "Diamond", UiStyle.Brass, Color.clear, 0, 1);
            UiStyle.Place(mid, new Vector2(.5f, .5f), new Vector2(.5f, .5f), Vector2.zero, new Vector2(9, 9)); mid.transform.localRotation = Quaternion.Euler(0, 0, 45);
            foreach (float x in new[] { -95f, 95f })
            {
                var rule = UiStyle.Box(bar.transform, "Rule", UiStyle.WithAlpha(UiStyle.Brass, .6f), Color.clear, 0, 1);
                UiStyle.Place(rule, new Vector2(.5f, .5f), new Vector2(.5f, .5f), new Vector2(x, 0), new Vector2(150, 1.5f));
            }
            barClaim = UiStyle.Text(bar.transform, "Claim", Body, 31, UiStyle.Ink, TextAlignmentOptions.Left);
            UiStyle.Place(barClaim, new Vector2(0, .5f), new Vector2(0, .5f), new Vector2(42, 0), new Vector2(760, 46));
            barTurn = UiStyle.Text(bar.transform, "Turn", Body, 31, UiStyle.Ink, TextAlignmentOptions.Right);
            UiStyle.Place(barTurn, new Vector2(1, .5f), new Vector2(1, .5f), new Vector2(-42, 0), new Vector2(760, 46));

        }

        static void Fit(GameObject box, int horizontal, int vertical)
        {
            var layout = box.AddComponent<HorizontalLayoutGroup>();
            layout.padding = new RectOffset(horizontal, horizontal, vertical, vertical);
            layout.spacing = 10; layout.childAlignment = TextAnchor.MiddleCenter;
            layout.childControlWidth = layout.childControlHeight = true; layout.childForceExpandWidth = layout.childForceExpandHeight = false;
            var fitter = box.AddComponent<ContentSizeFitter>();
            fitter.horizontalFit = fitter.verticalFit = ContentSizeFitter.FitMode.PreferredSize;
        }

        Label CreateLabel(int seat)
        {
            var label = new Label();
            label.Box = UiStyle.Box(canvas.transform, $"OpponentLabel_{seat}", Color.clear, Color.clear, 0, 30);
            label.Rect = UiStyle.Place(label.Box, new Vector2(.5f, .5f), new Vector2(.5f, 0), Vector2.zero, new Vector2(10, 60));
            var layout = label.Box.gameObject.AddComponent<HorizontalLayoutGroup>();
            layout.padding = new RectOffset(14, 20, 7, 7); layout.spacing = 10; layout.childAlignment = TextAnchor.MiddleCenter;
            layout.childControlWidth = layout.childControlHeight = true; layout.childForceExpandWidth = layout.childForceExpandHeight = false;
            var fitter = label.Box.gameObject.AddComponent<ContentSizeFitter>();
            fitter.horizontalFit = fitter.verticalFit = ContentSizeFitter.FitMode.PreferredSize;

            // Timer of the active player: wax ring with the seconds.
            var ring = UiStyle.Box(label.Rect, "Timer", Color.clear, UiStyle.Wax, 4, 19);
            var ringSize = ring.gameObject.AddComponent<LayoutElement>(); ringSize.preferredWidth = ringSize.preferredHeight = 38;
            label.Timer = ring.gameObject;
            label.Seconds = UiStyle.Text(ring.transform, "Seconds", Bold, 19, UiStyle.Ink); UiStyle.Stretch(label.Seconds);

            var column = new GameObject("Text", typeof(RectTransform));
            column.transform.SetParent(label.Rect, false);
            var vertical = column.AddComponent<VerticalLayoutGroup>();
            vertical.childAlignment = TextAnchor.MiddleCenter; vertical.spacing = -4;
            vertical.childControlWidth = vertical.childControlHeight = true; vertical.childForceExpandWidth = vertical.childForceExpandHeight = false;
            label.Name = UiStyle.Text(column.transform, "Name", Bold, 34, UiStyle.Ink);
            label.Count = UiStyle.Text(column.transform, "Count", Body, 24, UiStyle.Muted);
            foreach (var t in new[] { label.Name, label.Count }) { t.outlineWidth = .18f; t.outlineColor = new Color32(20, 12, 10, 200); }
            return label;
        }

        void LateUpdate()
        {
            if (canvas == null) return;
            canvas.enabled = !RevelationPresenter.AnyPlaying;
            if (viewCamera == null) viewCamera = Camera.main;
            var bounds = canvasRect.rect;
            for (int i = 0; i < labels.Length; i++)
            {
                var label = labels[i];
                if (label == null || !label.Rect.gameObject.activeSelf || anchors[i] == null) continue;
                // Follows the judge's head every frame (it leans and turns); the seat offset is only a fallback.
                Vector3 top = heads[i] != null ? heads[i].position + Vector3.up * HeadClearance : anchors[i].TransformPoint(opponentLabelOffset);
                Vector2 local = Project(top, out bool behind);
                float w = label.Rect.rect.width, h = label.Rect.rect.height;
                if (behind) local = new Vector2(local.x < 0 ? bounds.xMin : bounds.xMax, bounds.yMax);
                // A neighbour cut by the frame keeps his label at the top of the screen (canvas rule 2).
                local.x = Mathf.Clamp(local.x, bounds.xMin + w * .5f + 16, bounds.xMax - w * .5f - 16);
                local.y = Mathf.Min(local.y, bounds.yMax - h - 16);
                label.Rect.anchoredPosition = local;
            }

            if (cards != null && seal != null)
            {
                Vector2 pile = Project(cards.PileCenter, out bool pileBehind);
                if (!pileBehind)
                {
                    // Layout A (D-136): seal left of the pile, announcement label under the pile, both clear of its cards.
                    seal.anchoredPosition = pile + new Vector2(-240, -40);
                    chip.anchoredPosition = pile + new Vector2(0, -45);
                }
            }
        }

        static Transform FindHead(Transform seat)
        {
            if (seat == null) return null;
            foreach (var animator in seat.GetComponentsInChildren<Animator>())
                if (animator.isHuman && animator.avatar != null)
                {
                    var head = animator.GetBoneTransform(HumanBodyBones.Head);
                    if (head != null) return head;
                }
            return null;
        }

        Vector2 Project(Vector3 world, out bool behind)
        {
            behind = false;
            if (viewCamera == null) return Vector2.zero;
            Vector3 screen = viewCamera.WorldToScreenPoint(world);
            behind = screen.z < 0;
            if (behind) screen = new Vector3(Screen.width - screen.x, Screen.height - screen.y, 0);
            RectTransformUtility.ScreenPointToLocalPointInRectangle(canvasRect, screen, null, out var local);
            return local;
        }

        void OnDisable()
        {
            if (canvas != null) canvas.gameObject.SetActive(false);
        }
        void OnEnable() { if (canvas != null) canvas.gameObject.SetActive(true); }
    }
}
