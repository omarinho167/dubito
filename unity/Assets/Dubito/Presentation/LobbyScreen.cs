using System;
using Dubito.Networking;
using Dubito.Protocol;
using TMPro;
using UnityEngine;
using UnityEngine.InputSystem;
using UnityEngine.UI;

namespace Dubito.Presentation
{
    // UX §6: home screen (A-01, A-02), join (J-01..J-03), connection errors (C-01..C-06), options (O-01),
    // rules (R-01) and the lobby (S-01..S-04), after the mockups U-menu, U-salon and U-regles.
    public sealed class LobbyScreen : MonoBehaviour
    {
        static readonly int[] TimerChoices = { 30, 45, 60, 90 }; // RULES §5
        static readonly Vector2 Top = new Vector2(.5f, 1), Middle = new Vector2(.5f, .5f);
        static readonly Color Walnut = UiStyle.Hex(0x1E1412), Row = UiStyle.Hex(0xE4D5B3), Green = UiStyle.Hex(0x3E7A3A), ErrorInk = UiStyle.Hex(0xF0A08C);

        [SerializeField] DubitoNetworkManager network = null;
        [SerializeField] LocalTableController table = null;
        [SerializeField] TMP_FontAsset font = null;
        [SerializeField] UiTheme theme = null;

        enum Page { Home, Join, Options, Error }
        Page page;
        GameObject canvas, side, home, join, options, error, wait, lobbyPage, rules, quitConfirm, leaveConfirm, devRow;
        TextMeshProUGUI steamLine, joinError, errorHeading, errorText, waitText, lobbyTitle, lobbyCount, lobbyHint, codeLine, seatsValue, leaveText, hideCodeLabel, actionLabel;
        Button retryButton, createButton, joinButton, actionButton, inviteButton, copyButton, hideCodeButton, seatsMinus, seatsPlus;
        readonly Button[] timerButtons = new Button[TimerChoices.Length];
        readonly PlayerRow[] rows = new PlayerRow[6];
        TMP_InputField codeInput;
        bool localMode, tableBound, rulesFromLobby;
        string failure, notice;
        float noticeUntil;
        Action retry;

        sealed class PlayerRow
        {
            public GameObject Root, Filled, Free;
            public Image Strip, Pill;
            public TextMeshProUGUI Name, State;
        }

        TMP_FontAsset Body => theme != null ? theme.Body : font;
        TMP_FontAsset Bold => theme != null ? theme.Bold : font;
        TMP_FontAsset Italic => theme != null ? theme.Italic : font;
        TMP_FontAsset Display => theme != null ? theme.Display : font;

        void Start()
        {
            if (theme == null) theme = FindAnyObjectByType<TableHud>(FindObjectsInactive.Include)?.Theme;
            var soundHost = new GameObject("MenuSounds");
            soundHost.SetActive(false);
            soundHost.transform.SetParent(transform, false);
            soundHost.AddComponent<TableSounds>().TableEvents = false;
            soundHost.SetActive(true);
            BuildUI();
            network.Disconnected += OnDisconnected;
            table.LeaveRequested += Leave;
            table.NetworkRematchRequested += network.Rematch;
            table.NetworkLobbyRequested += network.ReturnToLobby;
            table.Suspend();
        }

        void OnDisconnected(string message)
        {
            failure = message;
            localMode = false;
            tableBound = false;
            table.Suspend();
        }

        void Leave()
        {
            if (!localMode && network.Session?.IsReady == true)
            {
                network.LeaveMatch();
                return;
            }
            if (!localMode) network.StopSession();
            localMode = false;
            tableBound = false;
            failure = null;
            table.Suspend();
        }

        // Every network start goes through here so "Réessayer" (C-01..C-06) can repeat it.
        void Begin(Action start)
        {
            failure = null;
            retry = start;
            start();
        }

        void Update()
        {
            if (canvas == null) return;
            var session = network.Session;
            // An invitation can replace a hot-seat game or an already bound online session.
            if (localMode && network.IsBusy)
            {
                localMode = false;
                table.Suspend();
            }
            bool inGame = localMode || session?.IsReady == true;
            if (session?.IsReady == true && !tableBound)
            {
                table.UseNetworkSession(session);
                tableBound = true;
                retry = null; // a later disconnection is not a failed attempt to repeat
            }
            else if (session?.IsReady != true && tableBound)
            {
                table.Suspend();
                tableBound = false;
            }

            if (session?.IsReady == true) table.SetNetworkResultActions(network.CanRematch, network.CanReturnToLobby);
            canvas.SetActive(!inGame);
            if (inGame) return;

            bool busy = network.IsBusy;
            var lobby = session?.Lobby;
            if (!busy && failure != null && page != Page.Error) ShowError();
            if (busy) failure = null;
            bool inLobby = busy && lobby != null;
            side.SetActive(!inLobby);
            lobbyPage.SetActive(inLobby);
            wait.SetActive(busy && lobby == null);
            home.SetActive(!busy && page == Page.Home);
            join.SetActive(!busy && page == Page.Join);
            options.SetActive(!busy && page == Page.Options);
            error.SetActive(!busy && page == Page.Error);
            devRow.SetActive(!busy);
            if (!inLobby) leaveConfirm.SetActive(false);

            bool steam = network.IsSteamReady;
            createButton.interactable = joinButton.interactable = steam;
            string name = network.SteamPlayerName;
            steamLine.text = steam ? (string.IsNullOrEmpty(name) ? "Connecté à Steam" : $"Connecté à Steam · {name}") : SteamLobbyRules.SteamUnavailable;
            steamLine.color = steam ? UiStyle.Brass : ErrorInk;

            if (busy && lobby == null) waitText.text = network.Status;
            if (inLobby) RenderLobby(lobby);
            ReadKeys();
        }

        void ReadKeys()
        {
            var keyboard = Keyboard.current;
            if (keyboard == null || !keyboard.escapeKey.wasPressedThisFrame) return;
            // Esc closes the topmost layer (A-02, J-01, O-01, R-01, S-04 all return where they came from).
            if (quitConfirm.activeSelf) quitConfirm.SetActive(false);
            else if (leaveConfirm.activeSelf) leaveConfirm.SetActive(false);
            else if (rules.activeSelf) ShowRules(false);
            else if (wait.activeSelf) Leave();
            else if (page == Page.Options) ShowPage(Page.Home);
            else if (page == Page.Join || page == Page.Error) BackHome();
            else if (lobbyPage.activeSelf) leaveConfirm.SetActive(true);
            else quitConfirm.SetActive(true);
        }

        void ShowPage(Page next)
        {
            if (page == Page.Options && next != Page.Options) PlayerPrefs.Save();
            page = next;
            if (next == Page.Join) { joinError.text = ""; codeInput.ActivateInputField(); }
        }

        void ShowError()
        {
            errorText.text = failure;
            // After a game the message explains a departure (RULES §7): nothing to retry then.
            errorHeading.text = retry != null ? "Connexion impossible" : "Retour à l’accueil";
            retryButton.gameObject.SetActive(retry != null);
            page = Page.Error;
        }

        void BackHome()
        {
            failure = null;
            ShowPage(Page.Home);
        }

        void ShowRules(bool show)
        {
            rulesFromLobby = show && lobbyPage.activeSelf;
            rules.SetActive(show);
            TableSounds.Cue(show ? TableCue.MenuOpen : TableCue.MenuClose);
        }

        void SubmitCode()
        {
            string problem = LobbyText.CodeError(codeInput.text);
            if (problem != null) { joinError.text = problem; codeInput.ActivateInputField(); return; }
            string code = codeInput.text;
            Begin(() => network.JoinSteamCode(code));
        }

        void RenderLobby(LobbyStateMessage lobby)
        {
            bool host = network.IsHosting;
            lobbyTitle.text = LobbyText.Title(lobby);
            lobbyCount.text = LobbyText.Count(lobby);
            for (int i = 0; i < rows.Length; i++)
            {
                var row = rows[i];
                row.Root.SetActive(i < lobby.MaxPlayers);
                bool used = i < lobby.Players.Count;
                row.Filled.SetActive(used); row.Free.SetActive(!used);
                if (!used) continue;
                var p = lobby.Players[i];
                bool isHost = p.PlayerId == lobby.HostPlayerId;
                row.Name.text = p.PlayerName + (p.PlayerId == lobby.YourPlayerId ? " (toi)" : "");
                row.Strip.color = SeatPalette.Get(i);
                row.State.text = isHost ? "Hôte" : p.IsReady ? "Prêt" : "Pas prêt";
                row.Pill.color = isHost ? UiStyle.Brass : p.IsReady ? Green : UiStyle.Wax;
                row.State.color = isHost ? UiStyle.DarkInk : UiStyle.Ink;
            }

            for (int i = 0; i < TimerChoices.Length; i++)
            {
                bool chosen = lobby.TurnDurationSeconds == TimerChoices[i];
                timerButtons[i].interactable = host;
                ((Image)timerButtons[i].targetGraphic).color = chosen ? UiStyle.Wax : UiStyle.Parchment;
                UiControls.Label(timerButtons[i]).color = chosen ? UiStyle.Ink : UiStyle.DarkInk;
            }
            seatsValue.text = lobby.MaxPlayers.ToString();
            seatsMinus.interactable = seatsPlus.interactable = host;

            bool steam = network.IsSteam;
            inviteButton.gameObject.SetActive(steam);
            copyButton.gameObject.SetActive(steam);
            hideCodeButton.gameObject.SetActive(steam);
            bool hidden = GameSettings.HideLobbyCode;
            hideCodeLabel.text = hidden ? "Afficher le code" : "Masquer le code";
            bool showNotice = notice != null && Time.unscaledTime < noticeUntil;
            codeLine.text = showNotice ? notice
                : steam ? "Code du salon : " + LobbyText.MaskedCode(network.SteamLobbyId, hidden)
                : "Salon local (développement)";

            actionButton.interactable = !host || network.CanStartMatch;
            actionLabel.text = host ? "Lancer la partie" : LobbyText.IsMeReady(lobby) ? "Annuler mon prêt" : "Prêt";
            ((Image)actionButton.targetGraphic).color = host || !LobbyText.IsMeReady(lobby) ? UiStyle.Wax : UiStyle.Hex(0x5E3B26);
            lobbyHint.text = !string.IsNullOrEmpty(network.LobbyNotice) ? network.LobbyNotice : LobbyText.Hint(lobby, host);
            leaveText.text = LobbyText.LeaveQuestion(lobby, host);
        }

        void Notice(string text)
        {
            notice = text;
            noticeUntil = Time.unscaledTime + 2f;
        }

        void ChangeTimer(int seconds) => network.SetLobbySettings(seconds, network.MaxPlayers);

        void ChangeSeats(int direction)
        {
            int present = network.Session?.Lobby?.Players.Count ?? 1;
            int wanted = network.MaxPlayers + direction;
            if (wanted < present && present > 2) Notice(LobbyText.SeatsBlocked(present));
            int seats = Mathf.Clamp(wanted, Mathf.Max(2, present), 6);
            network.SetLobbySettings(network.TurnSeconds, seats);
        }

        void LobbyAction()
        {
            if (network.IsHosting) { network.StartMatch(); return; }
            var lobby = network.Session?.Lobby;
            if (lobby != null) network.Session.SetReady(!LobbyText.IsMeReady(lobby));
        }

        void CopyCode()
        {
            try
            {
                GUIUtility.systemCopyBuffer = network.SteamLobbyId.ToString(System.Globalization.CultureInfo.InvariantCulture);
                Notice("Code copié");
            }
            catch (Exception) { Notice("Impossible de copier le code."); }
        }

        // ---------- UI ----------

        void BuildUI()
        {
            var c = UiStyle.OverlayCanvas(transform, "LobbyCanvas", 100, true);
            canvas = c.gameObject;
            BuildSide(c.transform);
            BuildDevRow(c.transform);
            BuildLobby(c.transform);
            BuildRules(c.transform);
            quitConfirm = Confirm(c.transform, "Quitter Dubito ?", "Quitter le jeu", QuitApplication, out _);
            leaveConfirm = Confirm(c.transform, "Quitter le salon ?", "Quitter le salon", () => { leaveConfirm.SetActive(false); Leave(); }, out leaveText);
        }

        // A-01 and its pages share the left column of the mockup U-menu; the court room stays visible on the right.
        void BuildSide(Transform parent)
        {
            var root = new GameObject("Side", typeof(RectTransform)); root.transform.SetParent(parent, false);
            UiStyle.Stretch(root.GetComponent<RectTransform>());
            side = root;
            var veil = UiStyle.Box(root.transform, "Veil", UiStyle.WithAlpha(UiStyle.Hex(0x0E0A0B), .25f), Color.clear, 0, 1);
            UiStyle.Stretch(veil);
            var panel = UiStyle.Box(root.transform, "Panel", UiStyle.WithAlpha(Walnut, .93f), Color.clear, 0, 1);
            var rt = (RectTransform)panel.transform;
            rt.anchorMin = new Vector2(0, 0); rt.anchorMax = new Vector2(0, 1); rt.pivot = new Vector2(0, .5f);
            rt.anchoredPosition = new Vector2(70, 0); rt.sizeDelta = new Vector2(560, 0);
            panel.raycastTarget = true;
            foreach (float x in new[] { 0f, 1f })
            {
                var edge = UiStyle.Box(panel.transform, "Edge", UiStyle.Brass, Color.clear, 0, 1);
                var e = (RectTransform)edge.transform;
                e.anchorMin = new Vector2(x, 0); e.anchorMax = new Vector2(x, 1); e.pivot = new Vector2(.5f, .5f);
                e.anchoredPosition = new Vector2(x == 0 ? 10 : -10, 0); e.sizeDelta = new Vector2(2, 0);
            }
            var p = panel.transform;
            Text(p, "Title", Display, 118, UiStyle.Gold, new Vector2(0, -170), new Vector2(520, 140)).text = "DUBITO";
            Text(p, "Tagline", Italic, 34, UiStyle.Muted, new Vector2(0, -262), new Vector2(520, 50)).text = LobbyText.Tagline;
            UiControls.Rule(p, Top, new Vector2(0, -318), 400, UiStyle.WithAlpha(UiStyle.Brass, .7f));
            steamLine = Text(p, "Steam", Body, 24, UiStyle.Brass, Vector2.zero, new Vector2(500, 40));
            UiStyle.Place(steamLine, new Vector2(.5f, 0), Middle, new Vector2(0, 56), new Vector2(500, 40));
            steamLine.richText = false; // Steam persona names are untrusted text.
            steamLine.enableAutoSizing = true; steamLine.fontSizeMin = 16; steamLine.fontSizeMax = 24;
            ((RectTransform)steamLine.transform).sizeDelta = new Vector2(470, 40);

            // A-01
            home = Section(p, "Home");
            var h = home.transform;
            Sprite wax = theme != null ? theme.ButtonDoubt : null, paper = theme != null ? theme.ButtonPlay : null;
            createButton = MenuButton(h, "Créer une partie", -420, () => Begin(network.HostSteam), wax, UiStyle.Wax, UiStyle.Ink);
            joinButton = MenuButton(h, "Rejoindre", -530, () => ShowPage(Page.Join), paper, UiStyle.Parchment, UiStyle.DarkInk);
            MenuButton(h, "Règles", -640, () => ShowRules(true), paper, UiStyle.Parchment, UiStyle.DarkInk);
            MenuButton(h, "Options", -750, () => ShowPage(Page.Options), paper, UiStyle.Parchment, UiStyle.DarkInk);
            MenuButton(h, "Quitter", -850, () => quitConfirm.SetActive(true), null, Color.clear, UiStyle.Ink);

            // J-01
            join = Section(p, "Join");
            var j = join.transform;
            Text(j, "Heading", Bold, 42, UiStyle.Gold, new Vector2(0, -400), new Vector2(500, 60)).text = "Rejoindre une partie";
            codeInput = CodeInput(j, new Vector2(0, -492));
            var help = Text(j, "Help", Italic, 24, UiStyle.Muted, new Vector2(0, -562), new Vector2(440, 40));
            help.text = "Saisis ou colle le code numérique reçu.";
            joinError = Wrapped(j, "Error", Body, 24, ErrorInk, new Vector2(0, -630), new Vector2(440, 80));
            MenuButton(j, "Rejoindre ", -740, SubmitCode, wax, UiStyle.Wax, UiStyle.Ink, "Rejoindre");
            MenuButton(j, "Retour", -850, BackHome, paper, UiStyle.Parchment, UiStyle.DarkInk);

            // O-01
            options = Section(p, "Options");
            var o = options.transform;
            Text(o, "Heading", Bold, 46, UiStyle.Gold, new Vector2(0, -400), new Vector2(500, 60)).text = "Options";
            UiControls.Options(o, theme, -470, 440, UiStyle.Ink, UiStyle.Muted);
            MenuButton(o, "Retour", -910, () => ShowPage(Page.Home), paper, UiStyle.Parchment, UiStyle.DarkInk);

            // C-01..C-06: the message replaces the buttons, with "Réessayer" and "Retour".
            error = Section(p, "Error");
            var er = error.transform;
            errorHeading = Text(er, "Heading", Bold, 42, UiStyle.Gold, new Vector2(0, -400), new Vector2(500, 60));
            errorText = Wrapped(er, "Message", Body, 30, UiStyle.Ink, new Vector2(0, -540), new Vector2(460, 200));
            retryButton = MenuButton(er, "Réessayer", -720, () => { if (retry != null) Begin(retry); else BackHome(); }, wax, UiStyle.Wax, UiStyle.Ink);
            MenuButton(er, "Retour ", -830, BackHome, paper, UiStyle.Parchment, UiStyle.DarkInk, "Retour");

            // J-02, J-03: bounded wait, "Annuler" drops a late answer (handled by the network manager).
            wait = Section(p, "Wait");
            var w = wait.transform;
            waitText = Wrapped(w, "Status", Bold, 36, UiStyle.Ink, new Vector2(0, -500), new Vector2(460, 160));
            MenuButton(w, "Annuler", -680, Leave, paper, UiStyle.Parchment, UiStyle.DarkInk);
        }

        // Development modes (D-56, UX §9): kept small, bottom right, away from the player's path.
        void BuildDevRow(Transform parent)
        {
            devRow = new GameObject("Dev", typeof(RectTransform)); devRow.transform.SetParent(parent, false);
            UiStyle.Place(devRow.GetComponent<RectTransform>(), new Vector2(1, 0), new Vector2(1, 0), new Vector2(-40, 30), new Vector2(900, 110));
            var label = Text(devRow.transform, "Label", Italic, 22, UiStyle.Hint, Vector2.zero, new Vector2(900, 30));
            UiStyle.Place(label, new Vector2(1, 1), new Vector2(1, 1), Vector2.zero, new Vector2(900, 30));
            label.alignment = TextAlignmentOptions.Right; label.text = "Développement";
            string[] names = { "Créer en local", "Rejoindre 127.0.0.1", "Jeu local (hot-seat)" };
            Action[] actions =
            {
                () => Begin(network.HostLocal),
                () => Begin(network.JoinLocal),
                () => { failure = null; network.StopSession(); localMode = true; table.StartLocal(); },
            };
            for (int i = 0; i < names.Length; i++)
            {
                var b = UiControls.Button(devRow.transform, theme, names[i], new Vector2(1, 0), new Vector2(-150 - (2 - i) * 300, 30),
                    new Vector2(280, 52), UiStyle.WithAlpha(Walnut, .85f), UiStyle.Muted, actions[i], null, 24);
                ((RectTransform)b.transform).pivot = Middle;
            }
        }

        // S-01, S-02, S-03 after the mockup U-salon: a parchment sheet with the players on the left and the host settings on the right.
        void BuildLobby(Transform parent)
        {
            lobbyPage = new GameObject("Lobby", typeof(RectTransform)); lobbyPage.transform.SetParent(parent, false);
            UiStyle.Stretch(lobbyPage.GetComponent<RectTransform>());
            var veil = UiStyle.Box(lobbyPage.transform, "Veil", UiStyle.WithAlpha(UiStyle.Hex(0x0E0A0B), .55f), Color.clear, 0, 1);
            UiStyle.Stretch(veil); veil.raycastTarget = true;
            var sheet = UiStyle.Box(lobbyPage.transform, "Sheet", UiStyle.Parchment, UiStyle.Wax, 5, 12);
            UiStyle.Place(sheet, Middle, Middle, new Vector2(0, 0), new Vector2(1240, 830));
            var inner = UiStyle.Box(sheet.transform, "Inner", Color.clear, UiStyle.WithAlpha(UiStyle.Wax, .55f), 1.5f, 8);
            UiStyle.Stretch(inner, 16);
            var s = sheet.transform;
            lobbyTitle = Text(s, "Title", Display, 52, UiStyle.Wax, new Vector2(0, -70), new Vector2(760, 70));
            lobbyTitle.richText = false;
            lobbyCount = Text(s, "Count", Body, 26, UiStyle.DarkInk, Vector2.zero, new Vector2(300, 40));
            UiStyle.Place(lobbyCount, new Vector2(1, 1), new Vector2(1, .5f), new Vector2(-60, -70), new Vector2(300, 40));
            lobbyCount.alignment = TextAlignmentOptions.Right;
            UiControls.Rule(s, Top, new Vector2(0, -118), 1140, UiStyle.WithAlpha(UiStyle.Wax, .6f));

            // Players
            Text(s, "PlayersHeading", Bold, 34, UiStyle.DarkInk, new Vector2(-290, -160), new Vector2(540, 50)).text = "Joueurs";
            for (int i = 0; i < rows.Length; i++) rows[i] = MakeRow(s, new Vector2(-290, -222 - i * 70));

            // Host settings
            Text(s, "SettingsHeading", Bold, 34, UiStyle.DarkInk, new Vector2(300, -160), new Vector2(520, 50)).text = "Réglages de l’hôte";
            var box = UiStyle.Box(s, "Settings", Row, UiStyle.WithAlpha(UiStyle.Leather, .7f), 1.5f, 10);
            UiStyle.Place(box, Top, new Vector2(.5f, 1), new Vector2(300, -192), new Vector2(520, 452));
            Text(s, "TimerLabel", Body, 26, UiStyle.DarkInk, new Vector2(300, -226), new Vector2(480, 40)).text = "Durée du chrono";
            for (int i = 0; i < TimerChoices.Length; i++)
            {
                int seconds = TimerChoices[i];
                timerButtons[i] = UiControls.Button(s, theme, $"{seconds} s", Top, new Vector2(300 + (i - 1.5f) * 116, -282),
                    new Vector2(104, 54), UiStyle.Parchment, UiStyle.DarkInk, () => ChangeTimer(seconds), null, 26);
            }
            Text(s, "SeatsLabel", Body, 26, UiStyle.DarkInk, new Vector2(300, -346), new Vector2(480, 40)).text = "Places maximum";
            seatsMinus = UiControls.Button(s, theme, "−", Top, new Vector2(190, -402), new Vector2(64, 56), UiStyle.Parchment, UiStyle.DarkInk, () => ChangeSeats(-1), null, 36);
            seatsPlus = UiControls.Button(s, theme, "+", Top, new Vector2(410, -402), new Vector2(64, 56), UiStyle.Parchment, UiStyle.DarkInk, () => ChangeSeats(1), null, 36);
            seatsValue = Text(s, "Seats", Bold, 52, UiStyle.DarkInk, new Vector2(300, -402), new Vector2(120, 64));
            codeLine = Text(s, "Code", Body, 24, UiStyle.DarkInk, new Vector2(300, -470), new Vector2(480, 40));
            copyButton = UiControls.Button(s, theme, "Copier le code", Top, new Vector2(178, -524), new Vector2(232, 52), UiStyle.Parchment, UiStyle.DarkInk, CopyCode, null, 24);
            hideCodeButton = UiControls.Button(s, theme, "Masquer le code", Top, new Vector2(422, -524), new Vector2(232, 52), UiStyle.Parchment, UiStyle.DarkInk,
                () => GameSettings.HideLobbyCode = !GameSettings.HideLobbyCode, null, 24);
            hideCodeLabel = UiControls.Label(hideCodeButton);
            inviteButton = UiControls.Button(s, theme, "Inviter des amis (Steam)", Top, new Vector2(300, -592), new Vector2(476, 56), UiStyle.Parchment, UiStyle.DarkInk,
                network.InviteSteamFriends, null, 28);

            // Bottom bar
            UiControls.Rule(s, Top, new Vector2(0, -680), 1140, UiStyle.WithAlpha(UiStyle.Wax, .35f));
            UiControls.Button(s, theme, "Quitter le salon", Top, new Vector2(-430, -748), new Vector2(300, 64), UiStyle.Parchment, UiStyle.DarkInk,
                () => leaveConfirm.SetActive(true), null, 28);
            UiControls.Button(s, theme, "Règles", Top, new Vector2(-180, -748), new Vector2(170, 64), UiStyle.Parchment, UiStyle.DarkInk, () => ShowRules(true), null, 28);
            lobbyHint = Text(s, "Hint", Italic, 26, UiStyle.DarkInk, Vector2.zero, new Vector2(420, 64));
            UiStyle.Place(lobbyHint, Top, new Vector2(1, .5f), new Vector2(250, -748), new Vector2(420, 64));
            lobbyHint.alignment = TextAlignmentOptions.Right; lobbyHint.richText = false;
            lobbyHint.enableAutoSizing = true; lobbyHint.fontSizeMin = 18; lobbyHint.fontSizeMax = 26;
            actionButton = UiControls.Button(s, theme, "Lancer la partie", Top, new Vector2(430, -748), new Vector2(320, 70), UiStyle.Wax, UiStyle.Ink, LobbyAction, null, 32);
            actionLabel = UiControls.Label(actionButton);
            lobbyPage.SetActive(false);
        }

        PlayerRow MakeRow(Transform parent, Vector2 position)
        {
            var row = new PlayerRow();
            var root = new GameObject("Row", typeof(RectTransform)); root.transform.SetParent(parent, false);
            UiStyle.Place(root.GetComponent<RectTransform>(), Top, Middle, position, new Vector2(540, 58));
            row.Root = root;
            var filled = UiStyle.Box(root.transform, "Filled", Row, UiStyle.WithAlpha(UiStyle.Leather, .7f), 1.5f, 8);
            UiStyle.Stretch(filled);
            row.Filled = filled.gameObject;
            row.Strip = UiStyle.Box(filled.transform, "Strip", UiStyle.Wax, Color.clear, 0, 3);
            UiStyle.Place(row.Strip, new Vector2(0, .5f), new Vector2(0, .5f), new Vector2(6, 0), new Vector2(10, 46));
            row.Name = UiStyle.Text(filled.transform, "Name", Bold, 30, UiStyle.DarkInk, TextAlignmentOptions.Left);
            UiStyle.Place(row.Name, new Vector2(0, .5f), new Vector2(0, .5f), new Vector2(30, 0), new Vector2(330, 50));
            row.Name.richText = false; // Steam persona names are untrusted text.
            row.Name.overflowMode = TextOverflowModes.Ellipsis;
            row.Pill = UiStyle.Box(filled.transform, "Pill", Green, Color.clear, 0, 8);
            UiStyle.Place(row.Pill, new Vector2(1, .5f), new Vector2(1, .5f), new Vector2(-12, 0), new Vector2(140, 38));
            row.State = UiStyle.Text(row.Pill.transform, "State", Bold, 24, UiStyle.Ink);
            UiStyle.Stretch(row.State);
            var free = UiStyle.Box(root.transform, "Free", UiStyle.WithAlpha(UiStyle.Leather, .06f), UiStyle.WithAlpha(UiStyle.Leather, .45f), 1.5f, 8);
            UiStyle.Stretch(free);
            row.Free = free.gameObject;
            var label = UiStyle.Text(free.transform, "Label", Italic, 26, UiStyle.WithAlpha(UiStyle.DarkInk, .55f));
            UiStyle.Stretch(label); label.text = "Place libre";
            return row;
        }

        // R-01 after the mockup U-regles: illustrated cards, one autonomous example each.
        void BuildRules(Transform parent)
        {
            var veil = UiStyle.Box(parent, "Rules", UiStyle.Hex(0x120C0E), Color.clear, 0, 1);
            UiStyle.Stretch(veil); veil.raycastTarget = true;
            rules = veil.gameObject;
            var r = rules.transform;
            var title = UiStyle.Text(r, "Title", Display, 66, UiStyle.Gold, TextAlignmentOptions.Left);
            UiStyle.Place(title, new Vector2(0, 1), new Vector2(0, .5f), new Vector2(120, -110), new Vector2(1200, 90));
            title.text = RulesText.Title;
            var goal = UiStyle.Text(r, "Goal", Body, 32, UiStyle.Ink, TextAlignmentOptions.Left);
            UiStyle.Place(goal, new Vector2(0, 1), new Vector2(0, .5f), new Vector2(122, -182), new Vector2(1400, 50));
            goal.text = RulesText.Goal;
            var back = UiControls.Button(r, theme, "Retour", new Vector2(1, 1), new Vector2(-230, -112), new Vector2(240, 76), UiStyle.Wax, UiStyle.Ink,
                () => ShowRules(false), theme != null ? theme.ButtonDoubt : null, 32);
            for (int i = 0; i < RulesText.Cards.Count; i++)
            {
                var data = RulesText.Cards[i];
                var card = UiStyle.Box(r, "Card" + (i + 1), UiStyle.Parchment, UiStyle.Wax, 3, 12);
                UiStyle.Place(card, Middle, Middle, new Vector2((i - (RulesText.Cards.Count - 1) / 2f) * 440, -70), new Vector2(390, 720));
                var frame = UiStyle.Box(card.transform, "Inner", Color.clear, UiStyle.WithAlpha(UiStyle.Wax, .55f), 1.5f, 8);
                UiStyle.Stretch(frame, 10);
                var picture = new GameObject("Picture", typeof(RectTransform), typeof(RawImage));
                picture.transform.SetParent(card.transform, false);
                var image = picture.GetComponent<RawImage>();
                image.texture = Resources.Load<Texture2D>(data.Picture); image.raycastTarget = false;
                UiStyle.Place(image, Top, new Vector2(.5f, 1), new Vector2(0, -30), new Vector2(310, 397));
                var heading = UiStyle.Text(card.transform, "Heading", Bold, 36, UiStyle.Wax);
                UiStyle.Place(heading, Top, new Vector2(.5f, 1), new Vector2(0, -440), new Vector2(360, 50));
                heading.text = data.Heading; heading.enableAutoSizing = true; heading.fontSizeMin = 26; heading.fontSizeMax = 36;
                var rule = UiStyle.Text(card.transform, "Rule", Body, 22, UiStyle.DarkInk);
                UiStyle.Place(rule, Top, new Vector2(.5f, 1), new Vector2(0, -494), new Vector2(344, 110));
                rule.textWrappingMode = TextWrappingModes.Normal; rule.text = data.Rule;
                rule.alignment = TextAlignmentOptions.Top;
                var example = UiStyle.Text(card.transform, "Example", Italic, 22, UiStyle.Hex(0x6A3A22));
                UiStyle.Place(example, Top, new Vector2(.5f, 1), new Vector2(0, -606), new Vector2(344, 100));
                example.textWrappingMode = TextWrappingModes.Normal; example.text = data.Example;
                example.alignment = TextAlignmentOptions.Top;
            }
            rules.SetActive(false);
        }

        GameObject Confirm(Transform parent, string question, string confirm, Action confirmed, out TextMeshProUGUI questionText)
        {
            var veil = UiStyle.Box(parent, "Confirm", UiStyle.WithAlpha(UiStyle.Hex(0x0E0A0B), .7f), Color.clear, 0, 1);
            UiStyle.Stretch(veil); veil.raycastTarget = true;
            var go = veil.gameObject;
            var panel = UiStyle.Box(go.transform, "Panel", Walnut, UiStyle.Brass, 3, 10);
            UiStyle.Place(panel, Middle, Middle, Vector2.zero, new Vector2(720, 320));
            panel.raycastTarget = true;
            var inner = UiStyle.Box(panel.transform, "Inner", Color.clear, UiStyle.WithAlpha(UiStyle.Brass, .6f), 1.5f, 6);
            UiStyle.Stretch(inner, 12);
            questionText = Wrapped(panel.transform, "Question", Bold, 40, UiStyle.Gold, new Vector2(0, -110), new Vector2(620, 120));
            questionText.text = question; questionText.richText = false;
            UiControls.Button(panel.transform, theme, confirm, Top, new Vector2(-150, -240), new Vector2(270, 72), UiStyle.Wax, UiStyle.Ink, confirmed,
                theme != null ? theme.ButtonDoubt : null, 30);
            UiControls.Button(panel.transform, theme, "Annuler", Top, new Vector2(150, -240), new Vector2(270, 72), UiStyle.Parchment, UiStyle.DarkInk,
                () => go.SetActive(false), theme != null ? theme.ButtonPlay : null, 30);
            go.SetActive(false);
            return go;
        }

        GameObject Section(Transform parent, string name)
        {
            var go = new GameObject(name, typeof(RectTransform)); go.transform.SetParent(parent, false);
            UiStyle.Stretch(go.GetComponent<RectTransform>());
            return go;
        }

        Button MenuButton(Transform parent, string name, float y, Action clicked, Sprite skin, Color fill, Color ink, string label = null)
        {
            var b = UiControls.Button(parent, theme, label ?? name, Top, new Vector2(0, y), new Vector2(440, 84), fill, ink, clicked, skin, skin != null || fill.a > 0 ? 36 : 34);
            b.name = name;
            return b;
        }

        TextMeshProUGUI Text(Transform parent, string name, TMP_FontAsset face, float size, Color color, Vector2 position, Vector2 dimensions)
        {
            var text = UiStyle.Text(parent, name, face, size, color);
            UiStyle.Place(text, Top, Middle, position, dimensions);
            return text;
        }

        TextMeshProUGUI Wrapped(Transform parent, string name, TMP_FontAsset face, float size, Color color, Vector2 position, Vector2 dimensions)
        {
            var text = Text(parent, name, face, size, color, position, dimensions);
            text.textWrappingMode = TextWrappingModes.Normal;
            text.richText = false; // network and Steam messages are shown as plain text
            return text;
        }

        TMP_InputField CodeInput(Transform parent, Vector2 position)
        {
            var box = UiStyle.Box(parent, "LobbyCodeInput", UiStyle.Hex(0x2A1A12), UiStyle.Brass, 2, 8);
            UiStyle.Place(box, Top, Middle, position, new Vector2(440, 72));
            box.raycastTarget = true;
            var input = box.gameObject.AddComponent<TMP_InputField>();
            input.targetGraphic = box;
            var viewport = new GameObject("Viewport", typeof(RectTransform), typeof(RectMask2D));
            viewport.transform.SetParent(box.transform, false);
            var rt = (RectTransform)viewport.transform;
            rt.anchorMin = Vector2.zero; rt.anchorMax = Vector2.one;
            rt.offsetMin = new Vector2(18, 0); rt.offsetMax = new Vector2(-18, 0);
            input.textViewport = rt;
            var text = UiStyle.Text(viewport.transform, "Text", Body, 30, UiStyle.Ink, TextAlignmentOptions.MidlineLeft);
            UiStyle.Stretch(text); text.richText = false;
            input.textComponent = text;
            var placeholder = UiStyle.Text(viewport.transform, "Placeholder", Italic, 30, UiStyle.Hint, TextAlignmentOptions.MidlineLeft);
            UiStyle.Stretch(placeholder); placeholder.text = "Code du salon";
            input.placeholder = placeholder;
            input.characterLimit = 24; // validated (digits only) before the Steam call
            input.lineType = TMP_InputField.LineType.SingleLine;
            input.navigation = new Navigation { mode = Navigation.Mode.None };
            input.onSubmit.AddListener(_ => SubmitCode());
            return input;
        }

        void QuitApplication()
        {
#if UNITY_EDITOR
            UnityEditor.EditorApplication.isPlaying = false;
#else
            Application.Quit();
#endif
        }

        void OnDestroy()
        {
            if (network != null) network.Disconnected -= OnDisconnected;
            if (table != null)
            {
                table.LeaveRequested -= Leave;
                if (network != null)
                {
                    table.NetworkRematchRequested -= network.Rematch;
                    table.NetworkLobbyRequested -= network.ReturnToLobby;
                }
            }
        }
    }
}
