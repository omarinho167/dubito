using System;
using System.Collections.Generic;
using Dubito.Core;
using TMPro;
using UnityEngine;
using UnityEngine.UI;

namespace Dubito.Presentation
{
    // In-game screen (fiche 5.1, canvas D-100): labels above the heads (name, cards, timer of the active player),
    // announcement bubble from the player who plays, round seal near the pile with the last announcement,
    // and the "À toi de jouer" message. Rules and texts come from the PlayerView only.
    public sealed class TableHud : MonoBehaviour
    {
        [SerializeField] TableSeating seating = null;
        [SerializeField] Camera viewCamera = null;
        [SerializeField] TableCardsView cards = null;
        [SerializeField] UiTheme theme = null;
        [SerializeField] TMP_FontAsset font = null; // fallback when no theme
        [SerializeField] Vector3 opponentLabelOffset = new Vector3(0, 1.62f, 0f); // above the wig (D-99)
        const float BubbleSeconds = 1.8f, YourTurnSeconds = 2f;

        public float TimerDisplayScale { get; set; } = 1f;
        public int DisplaySeconds { get; private set; }

        Canvas canvas;
        RectTransform canvasRect, seal, chip, bubble, yourTurn;
        TextMeshProUGUI sealTop, sealRank, sealPile, chipText, bubbleText;
        float bubbleUntil, yourTurnUntil;
        int bubbleSeat = -1;
        string lastAnnouncementKey = "", lastTurnKey = "";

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

            // Bubble from the player who just announced (canvas rule 3), then it settles on the seal.
            string key = last == null ? "" : $"{last.PlayerId}/{last.CardCount}/{last.AnnouncedRank}/{view.PileCount}";
            if (key != lastAnnouncementKey)
            {
                int seat = last == null ? -1 : IndexOf(seatOrder, last.PlayerId);
                // In hot-seat the author is still the local seat until the view follows the next player: wait for that view.
                if (seat < 0 || seat != localSeatIndex) lastAnnouncementKey = key;
                if (seat >= 0 && seat != localSeatIndex) { bubbleSeat = seat; bubbleText.text = claim; bubbleUntil = Time.unscaledTime + BubbleSeconds; }
            }

            // "À toi de jouer", 2 s at the start of the local player's turn.
            bool yours = playing && view.ActivePlayerId == view.PlayerId;
            string turnKey = yours ? $"{view.PlayerId}/{view.PileCount}/{key}" : "";
            // Hot-seat already announces the next player with a banner (TableMessages): one message at a time.
            if (yours && turnKey != lastTurnKey && !PlayerVoice.HotSeat)
            {
                yourTurn.GetComponentInChildren<TextMeshProUGUI>().text =
                    PlayerVoice.HotSeat ? $"À {CardNames.PlayerName(view.PlayerId)} de jouer" : "À toi de jouer";
                yourTurnUntil = Time.unscaledTime + YourTurnSeconds;
            }
            lastTurnKey = turnKey;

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
                label.Count.color = pendingWinner ? UiStyle.Gold : UiStyle.Brass;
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
            seal = UiStyle.Place(sealImage, new Vector2(.5f, .5f), new Vector2(.5f, .5f), Vector2.zero, new Vector2(170, 170));
            sealTop = UiStyle.Text(seal, "Top", Body, 15, UiStyle.Ink); UiStyle.Place(sealTop, new Vector2(.5f, .5f), new Vector2(.5f, .5f), new Vector2(0, 26), new Vector2(120, 20));
            sealRank = UiStyle.Text(seal, "Rank", Display, 30, UiStyle.Ink); UiStyle.Place(sealRank, new Vector2(.5f, .5f), new Vector2(.5f, .5f), new Vector2(0, 0), new Vector2(130, 36));
            sealPile = UiStyle.Text(seal, "Pile", Body, 14, UiStyle.Gold); UiStyle.Place(sealPile, new Vector2(.5f, .5f), new Vector2(.5f, .5f), new Vector2(0, -26), new Vector2(120, 20));
            sealRank.enableAutoSizing = true; sealRank.fontSizeMin = 18; sealRank.fontSizeMax = 30;

            var chipBox = UiStyle.Box(canvas.transform, "LastAnnouncement", UiStyle.WithAlpha(UiStyle.Parchment, .92f), Color.clear, 0, 8);
            chip = UiStyle.Place(chipBox, new Vector2(.5f, .5f), new Vector2(0, .5f), Vector2.zero, new Vector2(10, 38));
            Fit(chipBox.gameObject, theme != null && theme.Banner != null ? 26 : 14, 7);
            if (theme != null) UiStyle.Skin(chipBox, theme.Banner, 44);
            chipText = UiStyle.Text(chip, "Text", Italic, 20, UiStyle.DarkInk);

            // Announcement bubble (parchment, wax border).
            var bubbleBox = UiStyle.Box(canvas.transform, "AnnouncementBubble", UiStyle.Parchment, UiStyle.Wax, 3, 16);
            bubble = UiStyle.Place(bubbleBox, new Vector2(.5f, .5f), new Vector2(0, 1), Vector2.zero, new Vector2(10, 56));
            Fit(bubbleBox.gameObject, 24, 8);
            if (theme != null && theme.Bubble != null)
            {
                bubbleBox.color = Color.clear; UiStyle.SetBorder(bubbleBox, Color.clear);
                var skin = new GameObject("Skin", typeof(RectTransform)).AddComponent<Image>();
                skin.transform.SetParent(bubble, false); skin.transform.SetAsFirstSibling(); skin.raycastTarget = false;
                skin.gameObject.AddComponent<LayoutElement>().ignoreLayout = true;
                UiStyle.Stretch(skin, 0);
                ((RectTransform)skin.transform).offsetMin = new Vector2(-6, -6); ((RectTransform)skin.transform).offsetMax = new Vector2(6, 22);
                skin.transform.localScale = new Vector3(1, -1, 1); // tail at the top-left, towards the speaker
                UiStyle.Skin(skin, theme.Bubble, 84);
                bubbleBox.GetComponent<HorizontalLayoutGroup>().padding = new RectOffset(30, 30, 26, 12);
            }
            bubbleText = UiStyle.Text(bubble, "Text", Bold, 34, UiStyle.DarkInk);
            bubble.gameObject.SetActive(false);

            // Message of the moment above the own hand.
            var turnBox = UiStyle.Box(canvas.transform, "YourTurn", UiStyle.Parchment, UiStyle.Brass, 2, 6);
            yourTurn = UiStyle.Place(turnBox, new Vector2(.5f, 0), new Vector2(.5f, 0), new Vector2(0, 250), new Vector2(10, 64));
            Fit(turnBox.gameObject, theme != null && theme.Banner != null ? 70 : 34, 12);
            if (theme != null) UiStyle.Skin(turnBox, theme.Banner, 70);
            UiStyle.Text(yourTurn, "Text", Display, 38, UiStyle.Wax);
            yourTurn.gameObject.SetActive(false);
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
            label.Seconds = UiStyle.Text(ring.transform, "Seconds", Bold, 16, UiStyle.Ink); UiStyle.Stretch(label.Seconds);

            var column = new GameObject("Text", typeof(RectTransform));
            column.transform.SetParent(label.Rect, false);
            var vertical = column.AddComponent<VerticalLayoutGroup>();
            vertical.childAlignment = TextAnchor.MiddleCenter; vertical.spacing = -4;
            vertical.childControlWidth = vertical.childControlHeight = true; vertical.childForceExpandWidth = vertical.childForceExpandHeight = false;
            label.Name = UiStyle.Text(column.transform, "Name", Body, 24, UiStyle.Ink);
            label.Count = UiStyle.Text(column.transform, "Count", Body, 17, UiStyle.Brass);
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
                    seal.anchoredPosition = pile + new Vector2(-250, -10);
                    chip.anchoredPosition = seal.anchoredPosition + new Vector2(seal.rect.width * .5f + 8, 0);
                }
            }
            bool showBubble = bubbleSeat >= 0 && Time.unscaledTime < bubbleUntil && labels[bubbleSeat] != null && labels[bubbleSeat].Rect.gameObject.activeSelf;
            bubble.gameObject.SetActive(showBubble);
            if (showBubble)
            {
                var anchor = labels[bubbleSeat].Rect;
                Vector2 p = anchor.anchoredPosition + new Vector2(anchor.rect.width * .5f + 16, -12);
                p.x = Mathf.Min(p.x, bounds.xMax - bubble.rect.width - 16);
                bubble.anchoredPosition = p;
            }
            yourTurn.gameObject.SetActive(Time.unscaledTime < yourTurnUntil);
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
