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

        public float TimerDisplayScale { get; set; } = 1f;
        public int DisplaySeconds { get; private set; }

        Canvas canvas;
        RectTransform canvasRect, seal, chip;
        TextMeshProUGUI sealTop, sealRank, sealPile, chipText;

        sealed class Label
        {
            public Image Box; public RectTransform Rect; public GameObject Timer;
            public TextMeshProUGUI Name, Count, Seconds;
        }
        readonly Label[] labels = new Label[6];
        readonly Transform[] anchors = new Transform[6];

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
            chipText.text = last == null ? "" : $"{author} : {claim}";
            chip.gameObject.SetActive(last != null && view.PileCount > 0);

            for (int i = 0; i < labels.Length; i++)
            {
                bool visible = i < seatOrder.Count && i != localSeatIndex;
                if (!visible) { if (labels[i] != null) labels[i].Rect.gameObject.SetActive(false); continue; }
                anchors[i] = seating.SeatAnchor(i);
                if (labels[i] == null) labels[i] = CreateLabel(i);
                var label = labels[i];
                int id = seatOrder[i];
                int count = view.CardCounts[id];
                bool turn = id == view.ActivePlayerId && playing;
                bool pendingWinner = view.PendingWinnerId == id && playing;
                label.Name.text = CardNames.PlayerName(id);
                label.Count.text = CardNames.CardCount(count);
                label.Count.color = UiStyle.Gold;
                label.Count.font = pendingWinner ? Bold : Body;
                label.Timer.SetActive(turn && !view.IsTimerPaused);
                label.Seconds.text = DisplaySeconds.ToString();
                bool plate = theme != null && theme.NamePlate != null;
                label.Box.color = plate ? new Color(1, 1, 1, 0) : UiStyle.WithAlpha(UiStyle.Ground, turn || pendingWinner ? .85f : .7f);
                UiStyle.SetBorder(label.Box, pendingWinner ? UiStyle.Gold : turn ? (plate ? UiStyle.WithAlpha(UiStyle.Gold, .8f) : UiStyle.Brass)
                    : plate ? Color.clear : UiStyle.WithAlpha(UiStyle.Brass, .6f));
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

            var chipBox = UiStyle.Box(canvas.transform, "LastAnnouncement", UiStyle.WithAlpha(UiStyle.Parchment, .92f), Color.clear, 0, 8);
            chip = UiStyle.Place(chipBox, new Vector2(.5f, .5f), new Vector2(0, .5f), Vector2.zero, new Vector2(10, 38));
            Fit(chipBox.gameObject, theme != null && theme.Banner != null ? 26 : 14, 7);
            if (theme != null) UiStyle.Skin(chipBox, theme.Banner, 50);
            chipText = UiStyle.Text(chip, "Text", Italic, 24, UiStyle.DarkInk);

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
            label.Box = UiStyle.Box(canvas.transform, $"OpponentLabel_{seat}", UiStyle.WithAlpha(UiStyle.Ground, .7f), UiStyle.WithAlpha(UiStyle.Brass, .6f), 1.5f, 30);
            label.Rect = UiStyle.Place(label.Box, new Vector2(.5f, .5f), new Vector2(.5f, 0), Vector2.zero, new Vector2(10, 60));
            var layout = label.Box.gameObject.AddComponent<HorizontalLayoutGroup>();
            layout.padding = new RectOffset(14, 20, 7, 7); layout.spacing = 10; layout.childAlignment = TextAnchor.MiddleCenter;
            layout.childControlWidth = layout.childControlHeight = true; layout.childForceExpandWidth = layout.childForceExpandHeight = false;
            var fitter = label.Box.gameObject.AddComponent<ContentSizeFitter>();
            fitter.horizontalFit = fitter.verticalFit = ContentSizeFitter.FitMode.PreferredSize;
            if (theme != null && theme.NamePlate != null) { UiStyle.Skin(label.Box, theme.NamePlate, 62); layout.padding = new RectOffset(16, 26, 8, 8); }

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
            label.Name = UiStyle.Text(column.transform, "Name", Body, 26, UiStyle.Ink);
            label.Count = UiStyle.Text(column.transform, "Count", Body, 20, UiStyle.Gold);
            return label;
        }

        void LateUpdate()
        {
            if (canvas == null) return;
            if (viewCamera == null) viewCamera = Camera.main;
            var bounds = canvasRect.rect;
            for (int i = 0; i < labels.Length; i++)
            {
                var label = labels[i];
                if (label == null || !label.Rect.gameObject.activeSelf || anchors[i] == null) continue;
                Vector2 local = Project(anchors[i].TransformPoint(opponentLabelOffset), out bool behind);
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
                    chip.anchoredPosition = pile + new Vector2(-150, -80);
                }
            }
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
