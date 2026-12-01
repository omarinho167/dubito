using System;
using Dubito.Core;
using TMPro;
using UnityEngine;
using UnityEngine.UI;

namespace Dubito.Presentation
{
    // Key moments outside the revelation (UX §5): pending victory banner, skipped turn and exclusion
    // messages, exclusion warning, end-of-game screen with Revanche / Quitter.
    public sealed class TableMessages : MonoBehaviour
    {
        const float TransientSeconds = 3.5f;

        [SerializeField] TMP_FontAsset font = null; // fallback when no theme
        [SerializeField] UiTheme theme = null;
        TMP_FontAsset Body => theme != null && theme.Body != null ? theme.Body : font;
        TMP_FontAsset Display => theme != null && theme.Display != null ? theme.Display : font;

        public event Action RematchRequested;
        public event Action QuitRequested;
        public bool AllowRematch { get; set; } = true;

        GameObject canvas, banner, endScreen;
        TextMeshProUGUI bannerText, bannerSub, warningText, winnerText;
        GameObject rematch;
        string persistent = "", transient = "";
        float transientUntil;

        public void Render(PlayerView view)
        {
            EnsureUI();
            rematch.SetActive(AllowRematch);
            persistent = TableMessageText.PendingVictory(view);
            warningText.text = TableMessageText.ExclusionWarning(view);
            string winner = TableMessageText.Winner(view);
            endScreen.SetActive(winner.Length > 0);
            winnerText.text = winner;
            Refresh();
        }

        public void ShowTransient(string message)
        {
            if (string.IsNullOrEmpty(message)) return;
            EnsureUI();
            transient = message;
            transientUntil = Time.unscaledTime + TransientSeconds;
            Refresh();
        }

        // Shown only when no other message is on screen (a timeout message wins over "Au tour de…").
        public void ShowTransientIfIdle(string message)
        {
            if (transient.Length > 0 && Time.unscaledTime < transientUntil) return;
            ShowTransient(message);
        }

        public void Clear()
        {
            persistent = transient = "";
            if (canvas == null) return;
            warningText.text = "";
            endScreen.SetActive(false);
            Refresh();
        }

        void Update()
        {
            if (transient.Length > 0 && Time.unscaledTime >= transientUntil)
            {
                transient = "";
                Refresh();
            }
        }

        void Refresh()
        {
            string text = transient.Length > 0 ? transient : persistent;
            // "Léa n'a plus de cartes ! Tu peux douter…": title, then what it means (canvas D-100).
            int cut = text.IndexOf("! ", StringComparison.Ordinal);
            bannerText.text = cut > 0 ? text.Substring(0, cut + 1) : text;
            bannerSub.text = cut > 0 ? text.Substring(cut + 2) : "";
            bannerSub.gameObject.SetActive(bannerSub.text.Length > 0);
            banner.SetActive(text.Length > 0);
        }

        void EnsureUI()
        {
            if (canvas != null) return;
            canvas = UiStyle.OverlayCanvas(transform, "MessagesCanvas", 15, true).gameObject;

            // Parchment banner in the upper middle, under the opposite player's label (canvas D-100).
            var box = UiStyle.Box(canvas.transform, "Banner", UiStyle.Parchment, UiStyle.Wax, 4, 14);
            banner = box.gameObject;
            UiStyle.Place(box, new Vector2(.5f, 1), new Vector2(.5f, 1), new Vector2(0, -150), new Vector2(10, 10));
            var layout = banner.AddComponent<VerticalLayoutGroup>();
            layout.padding = new RectOffset(28, 28, 14, 16); layout.spacing = 2; layout.childAlignment = TextAnchor.MiddleCenter;
            layout.childControlWidth = layout.childControlHeight = true; layout.childForceExpandWidth = layout.childForceExpandHeight = false;
            var fitter = banner.AddComponent<ContentSizeFitter>();
            fitter.horizontalFit = fitter.verticalFit = ContentSizeFitter.FitMode.PreferredSize;
            if (theme != null && theme.Banner != null) { UiStyle.Skin(box, theme.Banner, 120); layout.padding = new RectOffset(80, 80, 18, 20); }
            bannerText = UiStyle.Text(banner.transform, "Title", Display, 38, UiStyle.Wax);
            bannerSub = UiStyle.Text(banner.transform, "Subtitle", Body, 26, UiStyle.DarkInk);
            warningText = UiStyle.Text(canvas.transform, "Warning", Body, 28, UiStyle.Gold);
            UiStyle.Place(warningText, new Vector2(.5f, 0), new Vector2(.5f, 0), new Vector2(0, 330), new Vector2(1100, 44));

            // End of game: restyled in its own sheet later; colours of the canvas meanwhile.
            var end = UiStyle.Box(canvas.transform, "EndScreen", UiStyle.Parchment, UiStyle.Brass, 3, 16);
            endScreen = end.gameObject;
            end.raycastTarget = true;
            UiStyle.Place(end, new Vector2(.5f, .5f), new Vector2(.5f, .5f), Vector2.zero, new Vector2(720, 330));
            winnerText = UiStyle.Text(endScreen.transform, "Winner", Display, 60, UiStyle.Wax);
            UiStyle.Place(winnerText, new Vector2(.5f, .5f), new Vector2(.5f, .5f), new Vector2(0, 70), new Vector2(680, 90));
            if (theme != null && theme.Panel != null) { UiStyle.Skin(end, theme.Panel, 330); winnerText.color = UiStyle.Gold; }
            Button(endScreen.transform, "Revanche", new Vector2(-150, -70), UiStyle.Wax, UiStyle.Ink, () => RematchRequested?.Invoke());
            rematch = endScreen.transform.Find("Revanche").gameObject;
            Button(endScreen.transform, "Quitter", new Vector2(150, -70), UiStyle.Brass, UiStyle.DarkInk, () => QuitRequested?.Invoke());
            banner.SetActive(false);
            endScreen.SetActive(false);
        }

        void Button(Transform parent, string label, Vector2 position, Color fill, Color ink, Action clicked)
        {
            var box = UiStyle.Box(parent, label, fill, Color.clear, 0, 10);
            box.raycastTarget = true;
            UiStyle.Place(box, new Vector2(.5f, .5f), new Vector2(.5f, .5f), position, new Vector2(240, 66));
            if (theme != null) UiStyle.Skin(box, label == "Revanche" ? theme.ButtonDoubt : theme.ButtonPlay, 66);
            var button = box.gameObject.AddComponent<Button>();
            button.navigation = new Navigation { mode = Navigation.Mode.None };
            button.onClick.AddListener(() => clicked());
            var text = UiStyle.Text(box.transform, "Label", Display, 28, ink);
            text.text = label; UiStyle.Stretch(text);
        }
    }
}
