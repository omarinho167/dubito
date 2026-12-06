using System;
using Dubito.Core;
using TMPro;
using UnityEngine;
using UnityEngine.UI;

namespace Dubito.Presentation
{
    // One message at a time, in one place above the own hand (D-134): the most important wins
    // (event > pending victory > exclusion warning). Key moments outside the revelation (UX §5): pending victory, skipped turn and exclusion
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
        public event Action LobbyRequested;

        GameObject canvas, banner, endScreen;
        TextMeshProUGUI bannerText, bannerSub, resultTitle, resultCause;
        GameObject rematch, lobby;
        bool allowRematch, allowLobby;
        string persistent = "", warning = "", transient = "";
        float transientUntil;
        bool hostWaiting;
        public void SetHostWaiting(bool waiting)
        {
            if (hostWaiting == waiting) return;
            hostWaiting = waiting; EnsureUI(); Refresh();
        }

        public void SetResultActions(bool canRematch, bool canReturnToLobby)
        {
            allowRematch = canRematch;
            allowLobby = canReturnToLobby;
            if (endScreen == null) return;
            rematch.SetActive(allowRematch);
            lobby.SetActive(allowLobby);
        }

        public void Render(PlayerView view)
        {
            EnsureUI();
            persistent = TableMessageText.PendingVictory(view);
            warning = TableMessageText.ExclusionWarning(view);
            resultTitle.text = TableMessageText.ResultTitle(view);
            resultCause.text = TableMessageText.DepartureCause(view);
            endScreen.SetActive(view.Phase == GamePhase.Finished);
            if (view.Phase == GamePhase.Finished) transient = "";
            Refresh();
        }

        public void ShowTransient(string message, float seconds = TransientSeconds)
        {
            if (string.IsNullOrEmpty(message)) return;
            EnsureUI();
            transient = message;
            transientUntil = Time.unscaledTime + seconds;
            Refresh();
        }

        // Shown only when no other message is on screen (a timeout message wins over "Au tour de…").
        public void ShowTransientIfIdle(string message, float seconds = TransientSeconds)
        {
            if (persistent.Length > 0 || warning.Length > 0 || (endScreen != null && endScreen.activeSelf)) return;
            if (transient.Length > 0 && Time.unscaledTime < transientUntil) return;
            ShowTransient(message, seconds);
        }

        public void Clear()
        {
            persistent = warning = transient = "";
            hostWaiting = false;
            if (canvas == null) return;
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
            string text = transient.Length > 0 ? transient : persistent.Length > 0 ? persistent : warning.Length > 0 ? warning : hostWaiting ? "Réponse de l'hôte attendue…" : "";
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

            // Parchment scroll just above the own hand: where the player looks (canvas rule 5, D-134).
            var box = UiStyle.Box(canvas.transform, "Banner", UiStyle.Parchment, UiStyle.Wax, 4, 14);
            banner = box.gameObject;
            // Layout A (D-136): one band between the pile and the own hand, y 292-358 at 1080p.
            UiStyle.Place(box, new Vector2(.5f, 0), new Vector2(.5f, 0), new Vector2(0, HandRankFraming.MessageBandBottom + 16), new Vector2(10, 10));
            var layout = banner.AddComponent<VerticalLayoutGroup>();
            layout.padding = new RectOffset(28, 28, 14, 16); layout.spacing = 2; layout.childAlignment = TextAnchor.MiddleCenter;
            layout.childControlWidth = layout.childControlHeight = true; layout.childForceExpandWidth = layout.childForceExpandHeight = false;
            var fitter = banner.AddComponent<ContentSizeFitter>();
            fitter.horizontalFit = fitter.verticalFit = ContentSizeFitter.FitMode.PreferredSize;
            if (theme != null && theme.Banner != null) { UiStyle.Skin(box, theme.Banner, 66); layout.padding = new RectOffset(56, 56, 10, 10); }
            bannerText = UiStyle.Text(banner.transform, "Title", Display, 32, UiStyle.Wax);
            bannerSub = UiStyle.Text(banner.transform, "Subtitle", Body, 22, UiStyle.DarkInk);

            // End of game: restyled in its own sheet later; colours of the canvas meanwhile.
            var end = UiStyle.Box(canvas.transform, "EndScreen", UiStyle.Parchment, UiStyle.Brass, 3, 16);
            endScreen = end.gameObject;
            end.raycastTarget = true;
            UiStyle.Place(end, new Vector2(.5f, .5f), new Vector2(.5f, .5f), Vector2.zero, new Vector2(840, 330));
            resultTitle = UiStyle.Text(endScreen.transform, "ResultTitle", Display, 60, UiStyle.Wax);
            UiStyle.Place(resultTitle, new Vector2(.5f, .5f), new Vector2(.5f, .5f), new Vector2(0, 100), new Vector2(780, 80));
            resultCause = UiStyle.Text(endScreen.transform, "ResultCause", Body, 32, UiStyle.DarkInk);
            resultCause.richText = false;
            UiStyle.Place(resultCause, new Vector2(.5f, .5f), new Vector2(.5f, .5f), new Vector2(0, 28), new Vector2(760, 70));
            if (theme != null && theme.Panel != null)
            {
                UiStyle.Skin(end, theme.Panel, 330);
                resultTitle.color = resultCause.color = UiStyle.Gold;
            }
            rematch = Button(endScreen.transform, "Revanche", new Vector2(-255, -80), UiStyle.Wax, UiStyle.Ink,
                () => RematchRequested?.Invoke());
            lobby = Button(endScreen.transform, "Retour au salon", new Vector2(0, -80), UiStyle.Brass, UiStyle.DarkInk,
                () => LobbyRequested?.Invoke());
            Button(endScreen.transform, "Quitter", new Vector2(255, -80), UiStyle.Brass, UiStyle.DarkInk,
                () => QuitRequested?.Invoke());
            SetResultActions(allowRematch, allowLobby);
            banner.SetActive(false);
            endScreen.SetActive(false);
        }

        GameObject Button(Transform parent, string label, Vector2 position, Color fill, Color ink, Action clicked)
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
            return box.gameObject;
        }
    }
}
