using System;
using System.Collections.Generic;
using Dubito.Core;
using TMPro;
using UnityEngine;
using UnityEngine.UI;

namespace Dubito.Presentation
{
    // Full-screen revelation shared by every seat (D-186, D-187; mockups P-13, E-23, E-24 in art/style/ui/da7):
    // darkened courtroom, big cards turned one by one, verdict in the same place, then back to the table.
    // No zoom (D-165). Same duration as before (RevelationScript), so local and network timings are unchanged.
    // Calls `finished` at the end; the session then applies the verdict Core already computed.
    public sealed class RevelationPresenter : MonoBehaviour
    {
        const int MaxCards = 4;
        const float CardHeight = 440f, CardWidth = CardHeight * 504f / 704f, CardGap = 72f;

        [SerializeField] CardMaterialLibrary materials = null;
        [SerializeField] TMP_FontAsset font = null;
        [SerializeField] UiTheme theme = null;

        Action finished;
        RevelationView revelation;
        long playingRevision = -1;
        float elapsed;
        int cardCount;
        bool reduced;

        Canvas canvas;
        CanvasGroup group;
        TextMeshProUGUI title, claim, pileText, timerText, plateTitle, plateLine;
        Image plate, plateRule;
        readonly RectTransform[] slots = new RectTransform[MaxCards];
        readonly RawImage[] faces = new RawImage[MaxCards];
        readonly GameObject[] offRank = new GameObject[MaxCards];
        readonly bool[] isOff = new bool[MaxCards];
        readonly float[] baseX = new float[MaxCards];
        Texture[] faceTextures = new Texture[MaxCards];

        public bool IsPlaying => playingRevision >= 0;
        // The table interface steps aside while the shared revelation is on screen (mockups P-13, E-23, E-24).
        public static bool AnyPlaying { get; private set; }
        // The Escape menu and confirmations close when a revelation starts (D-191).
        public static event Action Started;
        // Sound hooks (UX §7): each card turning over, and the verdict landing (true = lie).
        public static event Action CardFlipped;
        public static event Action<bool> VerdictShown;
        int flippedSent; bool verdictSent;

        TMP_FontAsset Body => theme != null && theme.Body != null ? theme.Body : font;
        TMP_FontAsset Bold => theme != null && theme.Bold != null ? theme.Bold : font;
        TMP_FontAsset Display => theme != null && theme.Display != null ? theme.Display : Bold;

        public void Show(PlayerView view, IReadOnlyList<int> seatOrder, Action onFinished)
        {
            if (view.Phase != GamePhase.Revelation || view.Revelation == null)
            {
                if (IsPlaying) Stop();
                return;
            }
            if (IsPlaying) return;

            finished = onFinished;
            revelation = view.Revelation;
            playingRevision = view.Revision;
            elapsed = 0f;
            flippedSent = 0; verdictSent = false;
            reduced = UiStyle.ReducedMotion;
            cardCount = Mathf.Min(revelation.Cards.Count, MaxCards);
            if (theme == null) { var hud = FindAnyObjectByType<TableHud>(); if (hud != null) theme = hud.Theme; }
            EnsureCanvas();

            title.text = RevelationScript.Title(revelation);
            claim.text = RevelationScript.Claim(revelation, view.RoundRank);
            pileText.text = "Tas · " + CardNames.CardCount(view.PileCount);
            timerText.text = "Chrono en pause";
            float total = cardCount * CardWidth + (cardCount - 1) * CardGap;
            for (int i = 0; i < MaxCards; i++)
            {
                bool used = i < cardCount;
                slots[i].gameObject.SetActive(used);
                if (!used) continue;
                baseX[i] = -total / 2 + CardWidth / 2 + i * (CardWidth + CardGap);
                faceTextures[i] = materials != null ? materials.Face(revelation.Cards[i]).mainTexture : null;
                isOff[i] = RevelationScript.IsOffRank(revelation.Cards[i], view.RoundRank);
            }
            plateLine.text = RevelationScript.PickUp(revelation, view.PileCount);
            canvas.gameObject.SetActive(true);
            AnyPlaying = true;
            Started?.Invoke();
            Animate();
        }

        void Update()
        {
            if (!IsPlaying) return;
            elapsed += Time.deltaTime;
            if (elapsed >= RevelationScript.Duration(cardCount))
            {
                var done = finished;
                Stop();
                done?.Invoke();
                return;
            }
            Animate();
        }

        void Animate()
        {
            float fadeIn = Smooth(elapsed / .3f);
            float fadeOut = Smooth((elapsed - RevelationScript.SlideStart(cardCount)) / RevelationScript.Slide);
            group.alpha = reduced ? (fadeOut < 1 ? 1 : 0) : fadeIn * (1f - fadeOut);
            float flipsEnd = RevelationScript.FlipsEnd(cardCount);
            bool verdict = elapsed >= flipsEnd;

            for (int i = 0; i < cardCount; i++)
            {
                // 1. Deal-in: each card rises face down from below the screen, a little after the previous one.
                float deal = reduced ? 1 : EaseOutBack(Mathf.Clamp01((elapsed - .08f * i) / RevelationScript.DealIn));
                // 2. Flip one by one on the vertical axis, lifted while it turns, with a small landing bounce.
                float start = RevelationScript.ZoomIn + RevelationScript.FlipEach * i;
                float t = (elapsed - start) / RevelationScript.FlipTime;
                float flip = reduced ? (verdict ? 1 : 0) : Smooth(t);
                bool faceUp = flip >= .5f;
                float lift = reduced ? 0 : Mathf.Sin(Mathf.Clamp01(t) * Mathf.PI) * .1f;
                float land = reduced || t < 1 ? 0 : Mathf.Exp(-(t - 1) * 6) * Mathf.Sin((t - 1) * 18) * .035f;
                // 3. The card that proves the lie gives a short shake when the verdict falls.
                float shake = !reduced && verdict && isOff[i] ? Mathf.Exp(-(elapsed - flipsEnd) * 7) * Mathf.Sin((elapsed - flipsEnd) * 55) * 9 : 0;

                faces[i].texture = faceUp ? faceTextures[i] : materials != null ? materials.Back.mainTexture : null;
                float size = 1 + lift + land;
                slots[i].localScale = new Vector3(Mathf.Max(.02f, Mathf.Abs(Mathf.Cos(flip * Mathf.PI))) * size, size, 1);
                slots[i].anchoredPosition = new Vector2(baseX[i] + shake, 30 + Mathf.LerpUnclamped(-720, 0, deal) + lift * 120);
                offRank[i].SetActive(faceUp && isOff[i] && verdict);
                if (faceUp && i >= flippedSent && !reduced) { flippedSent = i + 1; CardFlipped?.Invoke(); }
            }

            if (verdict && !verdictSent) { verdictSent = true; VerdictShown?.Invoke(revelation.IsDoubtCorrect); }
            plateTitle.text = verdict ? RevelationScript.Verdict(revelation) : "Révélation en cours…";
            plateTitle.font = verdict ? Display : Bold;
            plateTitle.rectTransform.anchoredPosition = new Vector2(0, verdict ? 28 : 0);
            plateLine.gameObject.SetActive(verdict);
            plateRule.gameObject.SetActive(verdict);
            plate.color = verdict && revelation.IsDoubtCorrect ? UiStyle.Hex(0x5E1A22) : UiStyle.Hex(0x3A2418);
            // The verdict lands like a stamp: big, then settles.
            float stamp = reduced || !verdict ? 1 : Mathf.Lerp(1.6f, 1f, EaseOutBack(Mathf.Clamp01((elapsed - flipsEnd) / .3f)));
            plateTitle.fontSize = verdict ? 66 : 46;
            plateTitle.rectTransform.localScale = Vector3.one * stamp;
            // While the cards wait face down, "Révélation en cours…" breathes gently.
            plateTitle.alpha = verdict || reduced ? 1 : .75f + .25f * Mathf.Cos(elapsed * 6);
        }

        static float EaseOutBack(float t)
        {
            const float c = 1.4f;
            t -= 1;
            return 1 + (c + 1) * t * t * t + c * t * t;
        }

        public void Cancel() { if (IsPlaying) Stop(); }

        void OnDisable() => Cancel();

        void Stop()
        {
            playingRevision = -1;
            finished = null;
            AnyPlaying = false;
            if (canvas != null) canvas.gameObject.SetActive(false);
        }

        void EnsureCanvas()
        {
            if (canvas != null) return;
            canvas = UiStyle.OverlayCanvas(transform, "RevelationCanvas", 20, true);
            group = canvas.gameObject.AddComponent<CanvasGroup>();
            group.blocksRaycasts = true; // the table cannot be clicked during the revelation

            var veil = UiStyle.Box(canvas.transform, "Veil", UiStyle.WithAlpha(UiStyle.Hex(0x120C0E), .8f), Color.clear, 0, 1);
            UiStyle.Stretch(veil); veil.raycastTarget = true;

            // Header: ornament, title, then pile / claim / paused timer, then a rule (P-13).
            Rule(new Vector2(-470, -66), 860); Rule(new Vector2(470, -66), 860);
            Diamond(new Vector2(0, -66), 22, UiStyle.Brass);
            Diamond(new Vector2(-900, -66), 9, UiStyle.Brass); Diamond(new Vector2(900, -66), 9, UiStyle.Brass);
            title = Text("Title", Bold, 58, UiStyle.Gold, new Vector2(0, -150), new Vector2(1600, 80));
            claim = Text("Claim", Bold, 34, UiStyle.Ink, new Vector2(0, -220), new Vector2(900, 50));
            pileText = Text("Pile", Body, 32, UiStyle.Muted, new Vector2(-850, -220), new Vector2(400, 50), TextAlignmentOptions.Left, 0);
            timerText = Text("Timer", Body, 32, UiStyle.Muted, new Vector2(850, -220), new Vector2(400, 50), TextAlignmentOptions.Right, 1);
            Rule(new Vector2(0, -270), 1700);

            for (int i = 0; i < MaxCards; i++)
            {
                var frame = UiStyle.Box(canvas.transform, $"Card_{i}", UiStyle.Brass, Color.clear, 0, 10);
                slots[i] = UiStyle.Place(frame, new Vector2(.5f, .5f), new Vector2(.5f, .5f), Vector2.zero, new Vector2(CardWidth + 8, CardHeight + 8));
                var face = new GameObject("Face", typeof(RectTransform)).AddComponent<RawImage>();
                face.transform.SetParent(frame.transform, false); UiStyle.Stretch(face, 4); face.raycastTarget = false;
                faces[i] = face;
                // "Valeur différente" under the card that proves the lie (E-23).
                var mark = new GameObject("OffRank", typeof(RectTransform));
                mark.transform.SetParent(frame.transform, false);
                UiStyle.Place(mark.GetComponent<RectTransform>(), new Vector2(.5f, 0), new Vector2(.5f, 1), new Vector2(0, -6), new Vector2(360, 70));
                var tick = UiStyle.Box(mark.transform, "Tick", UiStyle.Brass, Color.clear, 0, 1);
                UiStyle.Place(tick, new Vector2(.5f, 1), new Vector2(.5f, 1), Vector2.zero, new Vector2(2, 22));
                var label = UiStyle.Text(mark.transform, "Text", Bold, 30, UiStyle.Gold);
                UiStyle.Place(label, new Vector2(.5f, 1), new Vector2(.5f, 1), new Vector2(0, -24), new Vector2(360, 40));
                label.text = "Valeur différente";
                offRank[i] = mark;
            }

            // Bottom plate: "Révélation en cours…", then the verdict and who picks up (E-23, E-24).
            plate = UiStyle.Box(canvas.transform, "Plate", UiStyle.Hex(0x3A2418), UiStyle.Brass, 3, 8);
            UiStyle.Place(plate, new Vector2(.5f, 0), new Vector2(.5f, 0), new Vector2(0, 62), new Vector2(920, 176));
            var inner = UiStyle.Box(plate.transform, "Inner", Color.clear, UiStyle.WithAlpha(UiStyle.Brass, .7f), 1.5f, 4);
            UiStyle.Stretch(inner, 10);
            plateTitle = UiStyle.Text(plate.transform, "Verdict", Bold, 46, UiStyle.Gold);
            UiStyle.Place(plateTitle, new Vector2(.5f, .5f), new Vector2(.5f, .5f), Vector2.zero, new Vector2(860, 80));
            plateRule = UiStyle.Box(plate.transform, "Rule", UiStyle.WithAlpha(UiStyle.Brass, .8f), Color.clear, 0, 1);
            UiStyle.Place(plateRule, new Vector2(.5f, .5f), new Vector2(.5f, .5f), new Vector2(0, -14), new Vector2(460, 2));
            plateLine = UiStyle.Text(plate.transform, "PickUp", Body, 36, UiStyle.Ink);
            UiStyle.Place(plateLine, new Vector2(.5f, .5f), new Vector2(.5f, .5f), new Vector2(0, -48), new Vector2(860, 50));
            canvas.gameObject.SetActive(false);
        }

        TextMeshProUGUI Text(string name, TMP_FontAsset f, float size, Color color, Vector2 fromTop, Vector2 box,
            TextAlignmentOptions align = TextAlignmentOptions.Center, float pivotX = .5f)
        {
            var t = UiStyle.Text(canvas.transform, name, f, size, color, align);
            UiStyle.Place(t, new Vector2(.5f, 1), new Vector2(pivotX, .5f), fromTop, box);
            return t;
        }

        void Rule(Vector2 fromTop, float width)
        {
            var line = UiStyle.Box(canvas.transform, "Rule", UiStyle.WithAlpha(UiStyle.Brass, .75f), Color.clear, 0, 1);
            UiStyle.Place(line, new Vector2(.5f, 1), new Vector2(.5f, .5f), fromTop, new Vector2(width, 2));
        }

        void Diamond(Vector2 fromTop, float size, Color color)
        {
            var d = UiStyle.Box(canvas.transform, "Diamond", Color.clear, color, 2, 1);
            UiStyle.Place(d, new Vector2(.5f, 1), new Vector2(.5f, .5f), fromTop, new Vector2(size, size));
            d.transform.localRotation = Quaternion.Euler(0, 0, 45);
            if (size < 12) d.color = color;
        }

        static float Smooth(float t) => Mathf.SmoothStep(0f, 1f, Mathf.Clamp01(t));
    }
}
