using System;
using System.Collections.Generic;
using System.Linq;
using Dubito.Core;
using Dubito.Networking;
using TMPro;
using UnityEngine;
using UnityEngine.EventSystems;
using UnityEngine.InputSystem;
using UnityEngine.UI;

namespace Dubito.Presentation
{
    public sealed class TableActionPanel : MonoBehaviour
    {
        [SerializeField] TableCardsView cards = null;
        [SerializeField] Camera viewCamera = null;
        [SerializeField] TMP_FontAsset font = null; // fallback when no theme
        [SerializeField] UiTheme theme = null;
        [SerializeField] TableHud hud = null;       // turn timer shown in the panel
        [SerializeField] LayerMask selectableMask = 0;
        const string Shortcuts = "Entrée jouer · D maintenir pour douter · Échap annuler";
        [SerializeField] float rayDistance = 3f;
        readonly CardSelection selection = new CardSelection();
        readonly DoubtHoldGesture hold = new DoubtHoldGesture();
        readonly List<RaycastResult> uiHits = new List<RaycastResult>();
        IGameSession session;
        PlayerView view;
        ActionPanelModel model;
        CardRank chosenRank = CardRank.Ace;
        bool pending, pointerHeld, confirm;
        PendingTableCommand awaiting;
        CommandKind pendingKind;
        double pendingAt;
        public TableMessages Messages { private get; set; }
        // Escape menu (D-181, D-183): centred over a dark veil; "Quitter la partie" leaves like the end screen's Quit.
        public event Action QuitRequested;
        public bool MenuOpen => menu != null && menu.activeSelf;
        GameObject menu;
        string hoverReason = "", idleHint = Shortcuts;
        int ownTurns;            // shortcut reminders during the first 3 own turns of a game (D-135)
        const int ReminderTurns = 3;
        GameObject root, confirmation, timer;
        TextMeshProUGUI announcement, heading, status, confirmationText, seconds, discardLabel;
        Button play, doubt, discard, previous, next;
        ActionButtonFeedback playFeedback, doubtFeedback, discardFeedback;
        Image gauge, panelBox;
        TMP_FontAsset Body => theme != null && theme.Body != null ? theme.Body : font;
        TMP_FontAsset Bold => theme != null && theme.Bold != null ? theme.Bold : font;
        InputActionMap gameInputs, menuInputs;
        InputAction selectInput, playInput, doubtInput, cancelInput;

        public static bool TextFieldFocused
        {
            get
            {
                var go = EventSystem.current == null ? null : EventSystem.current.currentSelectedGameObject;
                return go != null && (go.GetComponent<TMP_InputField>() != null || go.GetComponent<InputField>() != null);
            }
        }

        public void Bind(IGameSession value)
        {
            if (session != null) { session.ViewChanged -= Render; session.CommandRejected -= Rejected; }
            session = value;
            selection.Reset(); view = null; chosenRank = CardRank.Ace; ownTurns = 0;
            pending = false; awaiting = null; Messages?.SetHostWaiting(false); CancelHold(); confirm = false; hoverReason = "";
            EnsureUI();
            cards.ConfigureHandUi(theme, Bold, session != null);
            root.transform.parent.gameObject.SetActive(session != null);
            if (session == null) { root.SetActive(false); return; }
            session.ViewChanged += Render;
            session.CommandRejected += Rejected;
            if (session.IsReady) Render(session.CurrentView);
        }

        void Render(PlayerView incoming)
        {
            bool accepted = pending && awaiting != null && awaiting.AppliedBy(incoming);
            if (accepted) { pending = false; awaiting = null; Messages?.SetHostWaiting(false); }
            bool handChanged = view == null || incoming.PlayerId != view.PlayerId ||
                !new HashSet<Card>(incoming.Hand).SetEquals(view.Hand);
            // An unrelated view does not erase the choices frozen by the in-flight command.
            if (!pending && (handChanged || incoming.Phase != GamePhase.Playing || incoming.ActivePlayerId != incoming.PlayerId)) selection.Reset();
            if (view != null && incoming.PlayerId != view.PlayerId) chosenRank = CardRank.Ace; // a new seat never inherits the previous choice
            if (incoming.Phase == GamePhase.Playing && incoming.ActivePlayerId == incoming.PlayerId &&
                (view == null || view.PlayerId != incoming.PlayerId || view.ActivePlayerId != incoming.ActivePlayerId)) ownTurns++;
            if (view == null || view.PlayerId != incoming.PlayerId || !incoming.AllowedActions.Contains(CommandKind.Doubt)) CancelHold();
            if (view == null || view.Revision != incoming.Revision || view.PlayerId != incoming.PlayerId) { confirm = false; hoverReason = ""; }
            view = incoming;
            Refresh();
        }

        void Refresh()
        {
            if (view == null || root == null) return;
            model = ActionPanelModel.From(view, selection.Count, chosenRank);
            root.SetActive(model.Visible);
            // The announcement is what the others will believe: say it plainly (owner feedback 2026-11-27).
            string speaker = PlayerVoice.HotSeat ? CardNames.PlayerName(view.PlayerId) : null;
            bool urgent = view.PendingWinnerId.HasValue && model.CanDoubt;
            string winner = view.PendingWinnerId.HasValue ? CardNames.PlayerName(view.PendingWinnerId.Value) : "";
            bool none = selection.Count == 0;
            heading.text = urgent ? $"Doute ou laisse {winner} gagner"
                : none ? "Choisis 1 à 4 cartes"
                : speaker == null ? (model.ChooseRank ? "Tu ouvres" : "Ton annonce en préparation")
                : $"{speaker} {(model.ChooseRank ? "ouvre" : "annonce")}";
            heading.color = urgent ? UiStyle.Gold : none ? UiStyle.Ink : UiStyle.Muted;
            // Opening: the rank to announce stays visible and adjustable even before choosing cards.
            announcement.text = none ? (model.ChooseRank ? CardNames.Rank(model.Rank) : "") : model.Announcement;
            UiStyle.SetBorder(panelBox, urgent ? UiStyle.Gold : theme != null && theme.Panel != null ? Color.clear : UiStyle.Brass);
            play.interactable = model.CanPlay && !pending && !confirm;
            doubt.interactable = model.CanDoubt && !pending && !confirm;
            discard.interactable = model.CanDiscard && !pending && !confirm;
            previous.gameObject.SetActive(model.ChooseRank);
            next.gameObject.SetActive(model.ChooseRank);
            previous.interactable = next.interactable = !pending && !confirm;
            idleHint = urgent ? $"Jouer confirme la victoire de {winner} · Défausser interdit" : ownTurns <= ReminderTurns ? Shortcuts : "";
            confirmation.SetActive(confirm);
            // "Défausser le tas" says how many cards would leave (mockup E-18).
            discardFeedback.SetRestingLabel(view.PileCount > 0 ? $"Défausser le tas\n<size=70%>{CardNames.CardCount(view.PileCount)}</size>" : "Défausser le tas");
            // Two short lines that fit between the scroll's rolled ends (bug seen by the owner 2026-12-01).
            confirmationText.text = $"Retirer {(view.PileCount > 1 ? "les " : "")}{CardNames.CardCount(view.PileCount)} du tas\net passer ton tour ?";
            cards.SetSelection(selection.Cards);
        }

        void Awake()
        {
            gameInputs = new InputActionMap("Jeu");
            selectInput = gameInputs.AddAction("Selectionner", InputActionType.Button, "<Mouse>/leftButton");
            playInput = gameInputs.AddAction("Jouer", InputActionType.Button, "<Keyboard>/enter");
            playInput.AddBinding("<Keyboard>/numpadEnter");
            doubtInput = gameInputs.AddAction("Douter", InputActionType.Button, "<Keyboard>/d");
            menuInputs = new InputActionMap("Menus");
            cancelInput = menuInputs.AddAction("Annuler", InputActionType.Button, "<Keyboard>/escape");
        }
        void OnEnable() { gameInputs?.Enable(); menuInputs?.Enable(); RevelationPresenter.Started += CloseForRevelation; }
        // D-191: the shared revelation closes the menu and any open confirmation, for the whole table at once.
        void CloseForRevelation() { SetMenu(false); confirm = false; CancelHold(); Refresh(); }
        void SetMenu(bool open)
        {
            if (menu == null) return;
            if (menu.activeSelf != open) TableSounds.Cue(open ? TableCue.MenuOpen : TableCue.MenuClose);
            menu.SetActive(open);
            if (menuPage != null) { menuPage.SetActive(true); optionsPage.SetActive(false); title.text = "Partie en cours"; }
            if (open) CancelHold(HoldCancelReason.Escape);
        }
        GameObject menuPage, optionsPage;
        TextMeshProUGUI title;
        void OnDisable()
        {
            gameInputs?.Disable(); menuInputs?.Disable(); CancelHold(); RevelationPresenter.Started -= CloseForRevelation; SetMenu(false);
            if (root != null) root.transform.parent.gameObject.SetActive(false);
        }
        void OnApplicationFocus(bool focused) { if (!focused) CancelHold(HoldCancelReason.FocusLoss); }
        // A cancelled hold needs a fresh press: a D held across a seat switch must not doubt for the next player.
        void CancelHold(HoldCancelReason reason = HoldCancelReason.Unavailable) { pointerHeld = false; hold.Cancel(reason); if (gauge != null) gauge.fillAmount = 0; }

        void Update()
        {
            if (view == null) return;
            if (cancelInput.WasPressedThisFrame())
            {
                // Priority (P-22): close the menu, else drop the selection, else cancel the confirmation, else open the menu.
                if (MenuOpen) SetMenu(false);
                else if (!pending && selection.Count > 0) selection.Reset();
                else if (!pending && confirm) confirm = false;
                else if (view.Phase != GamePhase.Revelation) SetMenu(true);
                CancelHold(HoldCancelReason.Escape); Refresh();
                return; // A held D cannot re-arm on the cancellation frame.
            }
            if (MenuOpen) { CancelHold(); return; }
            bool keyboardAllowed = !TextFieldFocused && Application.isFocused;
            if (keyboardAllowed && !confirm && playInput.WasPressedThisFrame()) Play();
            bool allowed = model.CanDoubt && !pending && !confirm && Application.isFocused;
            if (keyboardAllowed && allowed && doubtInput.WasPressedThisFrame()) hold.Press(HoldSource.Keyboard, Time.unscaledTimeAsDouble);
            if (doubtInput.WasReleasedThisFrame()) { hold.Release(HoldSource.Keyboard); if (!hold.Held) pointerHeld = false; }
            if (!keyboardAllowed && !pointerHeld) CancelHold();
            string state = hoverReason.Length > 0 ? hoverReason : cards.HandHoverHelp;
            status.text = state.Length > 0 ? state : idleHint;
            status.color = state.Length > 0 ? UiStyle.Gold : UiStyle.Hint;
            bool timed = hud != null && view.Phase == GamePhase.Playing && !view.IsTimerPaused;
            timer.SetActive(false); // the timer is in the desk bar (TableHud), once
            if (timed) seconds.text = hud.DisplaySeconds.ToString();
        }

        // Poll after the EventSystem has updated, and raycast UI explicitly at the current pointer.
        void LateUpdate()
        {
            if (view == null) return;
            if (root != null) root.SetActive(model.Visible && !RevelationPresenter.AnyPlaying);
            // EventSystem has now delivered mouse release/exit before testing the threshold.
            bool allowed = model.CanDoubt && !pending && !confirm && Application.isFocused;
            if (hold.Tick(Time.unscaledTimeAsDouble, allowed)) Send(CommandKind.Doubt, () => session.Doubt());
            gauge.fillAmount = hold.Progress;
            playFeedback.SetState(pending && pendingKind == CommandKind.Play, pendingAt);
            doubtFeedback.SetState(pending && pendingKind == CommandKind.Doubt, pendingAt, model.CanDoubt, model.UrgentDoubt, hold.Held);
            discardFeedback.SetState(pending && pendingKind == CommandKind.Discard, pendingAt);
            Messages?.SetHostWaiting(pending && Time.unscaledTimeAsDouble - pendingAt >= 2);
            var mouse = Mouse.current;
            bool suspended = pending || confirm || !Application.isFocused || mouse == null ||
                mouse.rightButton.isPressed || Cursor.lockState == CursorLockMode.Locked;
            Vector2 position = mouse == null ? Vector2.zero : mouse.position.ReadValue();
            if (EventSystem.current != null)
            {
                uiHits.Clear();
                EventSystem.current.RaycastAll(new PointerEventData(EventSystem.current) { position = position }, uiHits);
                if (uiHits.Any(hit => hit.module is GraphicRaycaster)) suspended = true;
            }
            bool clicked = !suspended && model.Visible && selectInput.WasPressedThisFrame();
            bool cardTarget = cards.UpdateHandPointer(viewCamera, position, suspended, Time.unscaledDeltaTime, clicked, rayDistance, selectableMask, out var card);
            if (clicked && cards.HoveredRank.HasValue)
            {
                var rank = cards.HoveredRank.Value;
                if (!selection.ToggleRank(view.Hand, rank))
                {
                    ShowMessage("4 cartes maximum : retire une carte");
                    foreach (var c in view.Hand) if (c.Rank == rank) cards.Refuse(c);
                }
                else foreach (var c in view.Hand) if (c.Rank == rank) cards.Contact(c);
                Refresh();
            }
            else if (cardTarget && clicked)
            {
                cards.Contact(card);
                if (!selection.Toggle(card)) { ShowMessage("4 cartes maximum : retire une carte"); cards.Refuse(card); }
                Refresh();
            }
        }
        void Play()
        {
            if (pending || confirm || !model.CanPlay) return;
            var selected = selection.Cards.ToArray();
            CardRank rank = model.Rank;
            Send(CommandKind.Play, () => session.Play(selected, rank), selected, rank);
        }
        void Send(CommandKind kind, Action command, Card[] selectedCards = null, CardRank rank = CardRank.Ace)
        {
            if (pending) return;
            awaiting = new PendingTableCommand(view, kind, selectedCards, rank); pendingKind = kind; pendingAt = Time.unscaledTimeAsDouble;
            pending = true; confirm = false; CancelHold(); Refresh();
            command(); // Set pending before calling: the local session responds synchronously.
        }
        void Rejected(CommandError error)
        {
            if (pending) (pendingKind == CommandKind.Play ? playFeedback : pendingKind == CommandKind.Doubt ? doubtFeedback : discardFeedback).ShowRefused();
            pending = false; awaiting = null; Messages?.SetHostWaiting(false); CancelHold();
            var remaining = selection.Cards.Where(card => view.Hand.Contains(card)).ToArray();
            selection.Reset(); foreach (var card in remaining) selection.Toggle(card);
            TableSounds.Cue(TableCue.Refused);
            ShowMessage(ErrorMessage(error)); Refresh();
        }
        void ShowMessage(string text) { Messages?.ShowTransient(text); }
        public static string ErrorMessage(CommandError error)
        {
            switch (error)
            {
                case CommandError.NotYourTurn: return "Ce n'est pas ton tour";
                case CommandError.StaleRevision: return "La partie a changé, réessaie";
                case CommandError.GameFinished: return "Partie terminée";
                case CommandError.RevelationInProgress: return "Révélation en cours";
                case CommandError.InvalidCardCount: return "Sélectionne 1 à 4 cartes";
                case CommandError.DuplicateCard: return "Cette carte est déjà sélectionnée";
                case CommandError.CardNotInHand: return "Cette carte n'est plus dans ta main";
                case CommandError.OpeningAnnouncementRequired: return "Choisis une valeur pour ouvrir";
                case CommandError.InvalidAnnouncement: return "Valeur annoncée invalide";
                case CommandError.AnnouncementMustMatchRound: return "Utilise la valeur de manche";
                case CommandError.NoDoubtablePlay: return "Aucun coup à douter";
                case CommandError.EmptyPile: return "Le tas est vide";
                case CommandError.PendingVictory: return "Défausse interdite : victoire en attente";
                case CommandError.PlayerNotInGame: return "Tu n'es plus dans la partie";
                default: return "Action refusée, réessaie";
            }
        }

        void EnsureUI()
        {
            if (root != null) { root.transform.parent.gameObject.SetActive(true); return; }
            var canvas = UiStyle.OverlayCanvas(transform, "ActionCanvas", 10, true);
            // Bottom right, only during your turn (canvas D-100): the own hand stays visible and clickable.
            panelBox = UiStyle.Box(canvas.transform, "ActionPanel", UiStyle.WithAlpha(UiStyle.Ground, .9f), UiStyle.Brass, 2, 16);
            root = panelBox.gameObject;
            // Layout A (D-136): (1380,864)-(1872,1032) at 1080p, give or take the texts' needs.
            UiStyle.Place(panelBox, new Vector2(1, 0), new Vector2(1, 0), new Vector2(-24, 66), new Vector2(560, 192));
            panelBox.raycastTarget = true; // clicks on the panel never select a card behind it
            if (theme != null) UiStyle.Skin(panelBox, theme.Panel, 186);

            var ring = UiStyle.Box(root.transform, "Timer", Color.clear, UiStyle.Wax, 4, 19);
            UiStyle.Place(ring, new Vector2(0, 1), new Vector2(0, 1), new Vector2(20, -14), new Vector2(42, 42));
            timer = ring.gameObject;
            seconds = UiStyle.Text(ring.transform, "Seconds", Bold, 19, UiStyle.Ink); UiStyle.Stretch(seconds);
            heading = UiStyle.Text(root.transform, "Heading", Body, 22, UiStyle.Muted, TextAlignmentOptions.Left);
            UiStyle.Place(heading, new Vector2(0, 1), new Vector2(0, 1), new Vector2(24, -13), new Vector2(300, 44));
            heading.enableAutoSizing = true; heading.fontSizeMin = 18; heading.fontSizeMax = 25; // never runs into the rank arrows
            announcement = UiStyle.Text(root.transform, "Announcement", Bold, 32, UiStyle.Ink);
            UiStyle.Place(announcement, new Vector2(1, 1), new Vector2(1, 1), new Vector2(-60, -10), new Vector2(130, 50));
            previous = MakeButton("‹", root.transform, new Vector2(1, 1), new Vector2(-180, -16), new Vector2(40, 40), Color.clear, UiStyle.Brass, UiStyle.Ink, () => ChangeRank(-1));
            next = MakeButton("›", root.transform, new Vector2(1, 1), new Vector2(-18, -16), new Vector2(40, 40), Color.clear, UiStyle.Brass, UiStyle.Ink, () => ChangeRank(1));

            const float w = 166, h = 70, y = 44;
            play = MakeButton("Jouer", root.transform, new Vector2(0, 0), new Vector2(20, y), new Vector2(w, h), UiStyle.Brass, Color.clear, UiStyle.DarkInk, Play, theme != null ? theme.ButtonPlay : null);
            doubt = MakeButton("Douter", root.transform, new Vector2(.5f, 0), new Vector2(0, y - 4), new Vector2(w, h + 8), UiStyle.Wax, Color.clear, UiStyle.Ink, null, theme != null ? theme.ButtonDoubt : null);
            discard = MakeButton("Défausser le tas", root.transform, new Vector2(1, 0), new Vector2(-20, y), new Vector2(w, h), Color.clear, UiStyle.Leather, UiStyle.Ink,
                () => { if (model.CanDiscard && !pending) { confirm = true; CancelHold(); Refresh(); } }, theme != null ? theme.ButtonDiscard : null);
            discardLabel = discard.GetComponentInChildren<TextMeshProUGUI>(true);
            discardLabel.lineSpacing = -24; discardLabel.fontSize = 23;
            Hook(play, () => model.PlayReason); Hook(doubt, () => model.DoubtReason); Hook(discard, () => model.DiscardReason);
            playFeedback = play.GetComponent<ActionButtonFeedback>(); doubtFeedback = doubt.GetComponent<ActionButtonFeedback>(); discardFeedback = discard.GetComponent<ActionButtonFeedback>();
            doubt.GetComponent<ActionButtonPointer>().Hold = value =>
            {
                if (value && doubt.interactable && Application.isFocused)
                { pointerHeld = true; hold.Press(HoldSource.Mouse, Time.unscaledTimeAsDouble); }
                else if (pointerHeld) CancelHold(HoldCancelReason.Exit);
            };
            var track = UiStyle.Box(doubtFeedback.Visual, "HoldTrack", UiStyle.Ground, Color.clear, 0, 3);
            UiStyle.Place(track, new Vector2(.5f, 0), new Vector2(.5f, 0), new Vector2(0, 5), new Vector2(w - 20, 6));
            gauge = new GameObject("HoldGauge", typeof(RectTransform)).AddComponent<Image>();
            gauge.transform.SetParent(track.transform, false); UiStyle.Stretch(gauge);
            gauge.sprite = Sprite.Create(Texture2D.whiteTexture, new Rect(0, 0, Texture2D.whiteTexture.width, Texture2D.whiteTexture.height), Vector2.one * .5f);
            gauge.type = Image.Type.Filled; gauge.fillMethod = Image.FillMethod.Horizontal; gauge.fillAmount = 0; gauge.raycastTarget = false; gauge.color = UiStyle.Gold;
            status = UiStyle.Text(root.transform, "Status", Body, 15, UiStyle.Hint);
            UiStyle.Place(status, new Vector2(.5f, 0), new Vector2(.5f, 0), new Vector2(0, 14), new Vector2(460, 26));
            status.fontSize = 18; status.textWrappingMode = TextWrappingModes.NoWrap;

            var confirmBox = UiStyle.Box(root.transform, "DiscardConfirmation", UiStyle.Parchment, UiStyle.Brass, 2, 12);
            confirmation = confirmBox.gameObject;
            confirmBox.raycastTarget = true;
            UiStyle.Place(confirmBox, new Vector2(.5f, 1), new Vector2(.5f, 0), new Vector2(0, 12), new Vector2(500, 150));
            confirmationText = UiStyle.Text(confirmation.transform, "Question", Body, 22, UiStyle.DarkInk);
            UiStyle.Place(confirmationText, new Vector2(.5f, 1), new Vector2(.5f, 1), new Vector2(0, -16), new Vector2(340, 64));
            confirmationText.enableAutoSizing = true; confirmationText.fontSizeMin = 18; confirmationText.fontSizeMax = 22;
            confirmationText.lineSpacing = -12;
            MakeButton("Oui", confirmation.transform, new Vector2(.5f, 0), new Vector2(-95, 14), new Vector2(170, 48), UiStyle.Brass, Color.clear, UiStyle.DarkInk,
                () => { if (confirm && model.CanDiscard && !pending) Send(CommandKind.Discard, () => session.Discard()); }, theme != null ? theme.ButtonPlay : null);
            MakeButton("Non", confirmation.transform, new Vector2(.5f, 0), new Vector2(95, 14), new Vector2(170, 48), Color.clear, UiStyle.Leather,
                theme != null && theme.ButtonDiscard != null ? UiStyle.Ink : UiStyle.DarkInk, () => { confirm = false; Refresh(); }, theme != null ? theme.ButtonDiscard : null);
            if (theme != null) UiStyle.Skin(confirmBox, theme.Banner, 150);
            // Own canvas above the desk (order 15), under the shared revelation (20): the veil dims the whole table.
            BuildMenu(UiStyle.OverlayCanvas(transform, "MenuCanvas", 15, true).transform);
        }

        void BuildMenu(Transform canvas)
        {
            var veil = UiStyle.Box(canvas, "EscapeMenu", UiStyle.WithAlpha(UiStyle.Hex(0x0E0A0B), .7f), Color.clear, 0, 1);
            UiStyle.Stretch(veil); veil.raycastTarget = true; // nothing behind can be clicked
            menu = veil.gameObject;
            var panel = UiStyle.Box(menu.transform, "Panel", UiStyle.Hex(0x4A2E1E), UiStyle.Brass, 3, 10);
            UiStyle.Place(panel, new Vector2(.5f, .5f), new Vector2(.5f, .5f), new Vector2(0, 40), new Vector2(800, 640));
            panel.raycastTarget = true;
            if (theme != null) UiStyle.Skin(panel, theme.Panel, 640);
            var inner = UiStyle.Box(panel.transform, "Inner", Color.clear, UiStyle.WithAlpha(UiStyle.Brass, .7f), 1.5f, 6);
            UiStyle.Stretch(inner, 12);
            title = UiStyle.Text(panel.transform, "Title", Bold, 52, UiStyle.Gold);
            UiStyle.Place(title, new Vector2(.5f, 1), new Vector2(.5f, 1), new Vector2(0, -96), new Vector2(700, 70));
            title.text = "Partie en cours";
            var rule = UiStyle.Box(panel.transform, "Rule", UiStyle.WithAlpha(UiStyle.Brass, .7f), Color.clear, 0, 1);
            UiStyle.Place(rule, new Vector2(.5f, 1), new Vector2(.5f, .5f), new Vector2(0, -186), new Vector2(660, 2));
            var mark = UiStyle.Box(panel.transform, "Diamond", UiStyle.Brass, Color.clear, 0, 1);
            UiStyle.Place(mark, new Vector2(.5f, 1), new Vector2(.5f, .5f), new Vector2(0, -52), new Vector2(14, 14)); mark.transform.localRotation = Quaternion.Euler(0, 0, 45);
            MenuButton(panel.transform, "Reprendre", -250, UiStyle.Parchment, UiStyle.DarkInk, () => SetMenu(false));
            MenuButton(panel.transform, "Options", -366, UiStyle.Hex(0x5E3B26), UiStyle.Ink, () => { menuPage.SetActive(false); optionsPage.SetActive(true); title.text = "Options"; });
            MenuButton(panel.transform, "Quitter la partie", -482, UiStyle.Hex(0x7A1F2A), UiStyle.Ink, () => { SetMenu(false); QuitRequested?.Invoke(); });
            // The three buttons are the menu page; the options page replaces them in the same frame (UX §6.4).
            menuPage = new GameObject("MenuPage", typeof(RectTransform)); menuPage.transform.SetParent(panel.transform, false); UiStyle.Stretch(menuPage.GetComponent<RectTransform>());
            foreach (var name in new[] { "Reprendre", "Options", "Quitter la partie" }) panel.transform.Find(name).SetParent(menuPage.transform, true);
            optionsPage = new GameObject("OptionsPage", typeof(RectTransform)); optionsPage.transform.SetParent(panel.transform, false); UiStyle.Stretch(optionsPage.GetComponent<RectTransform>());
            OptionSlider(optionsPage.transform, "Volume", -236, 0, 1, GameSettings.Volume, v => GameSettings.Volume = v);
            OptionSlider(optionsPage.transform, "Sensibilité de la souris", -326, .3f, 2, GameSettings.Sensitivity, v => GameSettings.Sensitivity = v);
            OptionToggle(optionsPage.transform, "Réduire les animations", -416, GameSettings.ReducedMotion, v => GameSettings.ReducedMotion = v);
            MenuButton(optionsPage.transform, "Retour", -520, UiStyle.Parchment, UiStyle.DarkInk, () => { optionsPage.SetActive(false); menuPage.SetActive(true); title.text = "Partie en cours"; PlayerPrefs.Save(); });
            optionsPage.SetActive(false);
            menu.SetActive(false);
        }

        void OptionSlider(Transform parent, string label, float y, float min, float max, float value, Action<float> changed)
        {
            var text = UiStyle.Text(parent, label, Body, 30, UiStyle.Ink, TextAlignmentOptions.Left);
            UiStyle.Place(text, new Vector2(.5f, 1), new Vector2(0, .5f), new Vector2(-330, y), new Vector2(330, 50)); text.text = label;
            text.enableAutoSizing = true; text.fontSizeMin = 22; text.fontSizeMax = 30;
            var track = UiStyle.Box(parent, label + "Slider", UiStyle.Hex(0x2A1A12), UiStyle.Brass, 1.5f, 8);
            UiStyle.Place(track, new Vector2(.5f, 1), new Vector2(0, .5f), new Vector2(20, y), new Vector2(310, 16));
            var fillArea = new GameObject("Fill Area", typeof(RectTransform)); fillArea.transform.SetParent(track.transform, false); UiStyle.Stretch(fillArea.GetComponent<RectTransform>());
            var fill = UiStyle.Box(fillArea.transform, "Fill", UiStyle.Gold, Color.clear, 0, 8); UiStyle.Stretch(fill);
            var handleArea = new GameObject("Handle Area", typeof(RectTransform)); handleArea.transform.SetParent(track.transform, false); UiStyle.Stretch(handleArea.GetComponent<RectTransform>());
            var handle = UiStyle.Box(handleArea.transform, "Handle", UiStyle.Parchment, UiStyle.Brass, 2, 16);
            ((RectTransform)handle.transform).sizeDelta = new Vector2(32, 32); handle.raycastTarget = true;
            var slider = track.gameObject.AddComponent<Slider>();
            slider.fillRect = (RectTransform)fill.transform; slider.handleRect = (RectTransform)handle.transform; slider.targetGraphic = handle;
            slider.minValue = min; slider.maxValue = max; slider.value = value; track.raycastTarget = true;
            slider.navigation = new Navigation { mode = Navigation.Mode.None };
            slider.onValueChanged.AddListener(v => changed(v));
        }

        void OptionToggle(Transform parent, string label, float y, bool value, Action<bool> changed)
        {
            var text = UiStyle.Text(parent, label, Body, 30, UiStyle.Ink, TextAlignmentOptions.Left);
            UiStyle.Place(text, new Vector2(.5f, 1), new Vector2(0, .5f), new Vector2(-330, y), new Vector2(420, 50)); text.text = label;
            var box = UiStyle.Box(parent, label + "Toggle", UiStyle.Hex(0x2A1A12), UiStyle.Brass, 2, 6);
            UiStyle.Place(box, new Vector2(.5f, 1), new Vector2(0, .5f), new Vector2(286, y), new Vector2(44, 44)); box.raycastTarget = true;
            var check = UiStyle.Box(box.transform, "Check", UiStyle.Gold, Color.clear, 0, 4); UiStyle.Stretch(check, 9);
            var toggle = box.gameObject.AddComponent<Toggle>();
            toggle.graphic = check; toggle.targetGraphic = box; toggle.isOn = value;
            toggle.navigation = new Navigation { mode = Navigation.Mode.None };
            toggle.onValueChanged.AddListener(v => changed(v));
        }

        Button MenuButton(Transform parent, string label, float y, Color fill, Color ink, Action clicked)
        {
            var box = UiStyle.Box(parent, label, fill, UiStyle.Brass, 2.5f, 8);
            UiStyle.Place(box, new Vector2(.5f, 1), new Vector2(.5f, .5f), new Vector2(0, y), new Vector2(660, 94));
            box.raycastTarget = true;
            var button = box.gameObject.AddComponent<Button>();
            button.targetGraphic = box;
            button.navigation = new Navigation { mode = Navigation.Mode.None };
            var colors = button.colors; colors.disabledColor = new Color(.6f, .6f, .6f, .6f); button.colors = colors;
            var text = UiStyle.Text(box.transform, "Label", Bold, 38, ink); UiStyle.Stretch(text); text.text = label;
            if (clicked != null) button.onClick.AddListener(() => clicked());
            return button;
        }
        void Hook(Button button, Func<string> reason)
        {
            button.GetComponent<ActionButtonPointer>().Hover = entered =>
            {
                if (!entered) { hoverReason = ""; return; }
                string why = reason();
                hoverReason = !string.IsNullOrEmpty(why) ? why
                    : button == play ? "Entrée : jouer" : button == doubt ? "Maintiens Douter, ou la touche D" : "Retire le tas et passe ton tour";
            };
        }
        void ChangeRank(int direction) { chosenRank = (CardRank)(1 + ((int)chosenRank - 1 + direction + 13) % 13); Refresh(); }
        Button MakeButton(string label, Transform parent, Vector2 anchor, Vector2 position, Vector2 size, Color fill, Color border, Color ink, Action clicked, Sprite skin = null)
        {
            var box = UiStyle.Box(parent, label, fill, border, 2, 10);
            UiStyle.Place(box, anchor, anchor, position, size);
            box.raycastTarget = true;
            if (fill.a == 0) box.color = new Color(1, 1, 1, 0.001f); // transparent but still clickable
            UiStyle.Skin(box, skin, size.y);
            box.gameObject.AddComponent<CanvasGroup>();
            var button = box.gameObject.AddComponent<Button>();
            button.targetGraphic = box;
            button.navigation = new Navigation { mode = Navigation.Mode.None }; // Enter is owned by the named Play action, never uGUI submit.
            var text = UiStyle.Text(box.transform, "Label", label.StartsWith("Défausser") || label == "Non" ? Body : Bold, size.y >= 50 ? 24 : 26, ink);
            // Holding is required to doubt: say it on the button itself (D-135).
            text.text = label == "Douter" ? "Douter\n<size=70%>Maintenir</size>" : label; UiStyle.Stretch(text);
            if (label == "Douter") text.lineSpacing = -28;
            button.gameObject.AddComponent<ActionButtonFeedback>().Initialize(button, text, label);
            if (clicked != null) button.onClick.AddListener(() => clicked());
            return button;
        }
        void OnDestroy()
        {
            if (session != null) { session.ViewChanged -= Render; session.CommandRejected -= Rejected; }
            gameInputs?.Dispose(); menuInputs?.Dispose();
        }
    }
}
