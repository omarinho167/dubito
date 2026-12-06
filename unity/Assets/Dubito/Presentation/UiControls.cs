using System;
using TMPro;
using UnityEngine;
using UnityEngine.UI;

namespace Dubito.Presentation
{
    // Shared controls of the menus (charte DA.7): buttons, the options page (O-01), sliders and check boxes.
    public static class UiControls
    {
        static readonly Vector2 Top = new Vector2(.5f, 1);

        public static TMP_FontAsset BodyFont(UiTheme theme) => theme != null ? theme.Body : null;
        public static TMP_FontAsset BoldFont(UiTheme theme) => theme != null ? theme.Bold : null;

        // A menu button: a 9-sliced picture when given, otherwise a rounded box with a brass edge.
        public static Button Button(Transform parent, UiTheme theme, string label, Vector2 anchor, Vector2 position, Vector2 size,
            Color fill, Color ink, Action clicked, Sprite skin = null, float fontSize = 34)
        {
            var box = UiStyle.Box(parent, label, fill, UiStyle.Brass, skin == null && fill.a > 0 ? 2.5f : 0, 10);
            UiStyle.Place(box, anchor, new Vector2(.5f, .5f), position, size);
            box.raycastTarget = true;
            if (fill.a == 0) box.color = new Color(1, 1, 1, .001f); // invisible but clickable
            UiStyle.Skin(box, skin, size.y);
            var button = box.gameObject.AddComponent<Button>();
            button.targetGraphic = box;
            button.navigation = new Navigation { mode = Navigation.Mode.None };
            var colors = button.colors;
            colors.highlightedColor = new Color(1f, .95f, .85f); colors.pressedColor = new Color(.85f, .8f, .72f);
            colors.disabledColor = new Color(.6f, .6f, .6f, .55f);
            button.colors = colors;
            var text = UiStyle.Text(box.transform, "Label", BoldFont(theme), fontSize, ink);
            UiStyle.Stretch(text); text.text = label;
            text.enableAutoSizing = true; text.fontSizeMin = fontSize * .6f; text.fontSizeMax = fontSize;
            text.margin = new Vector4(16, 0, 16, 0);
            button.onClick.AddListener(() =>
            {
                TableSounds.Cue(TableCue.Click);
                clicked?.Invoke();
            });
            return button;
        }

        public static TextMeshProUGUI Label(Button button) => button.GetComponentInChildren<TextMeshProUGUI>(true);

        // O-01: the same rows on the main menu and in the Esc menu, stacked from `top` down. Returns the next free y.
        public static float Options(Transform parent, UiTheme theme, float top, float width, Color ink, Color hint)
        {
            float y = top;
            y = Slider(parent, theme, "Volume", y, width, 0, 1, GameSettings.Volume, v => GameSettings.Volume = v, ink);
            y = Slider(parent, theme, "Sensibilité de la souris", y, width, .3f, 2, GameSettings.Sensitivity, v => GameSettings.Sensitivity = v, ink);
            y = Toggle(parent, theme, "Réduction des animations", y, width, GameSettings.ReducedMotion, v => GameSettings.ReducedMotion = v, ink,
                "Garde les cartes révélées, les textes et la jauge.", hint);
            y = Toggle(parent, theme, "Masquer le code du salon", y, width, GameSettings.HideLobbyCode, v => GameSettings.HideLobbyCode = v, ink);
            return y;
        }

        static float Slider(Transform parent, UiTheme theme, string label, float y, float width, float min, float max, float value, Action<float> changed, Color ink)
        {
            var text = UiStyle.Text(parent, label, BodyFont(theme), 28, ink, TextAlignmentOptions.Left);
            UiStyle.Place(text, Top, new Vector2(.5f, 1), new Vector2(0, y), new Vector2(width, 40)); text.text = label;
            var track = UiStyle.Box(parent, label + "Slider", UiStyle.Hex(0x2A1A12), UiStyle.Brass, 1.5f, 8);
            UiStyle.Place(track, Top, new Vector2(.5f, .5f), new Vector2(0, y - 64), new Vector2(width - 32, 16));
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
            return y - 104;
        }

        static float Toggle(Transform parent, UiTheme theme, string label, float y, float width, bool value, Action<bool> changed, Color ink,
            string help = null, Color hint = default)
        {
            var text = UiStyle.Text(parent, label, BodyFont(theme), 28, ink, TextAlignmentOptions.Left);
            UiStyle.Place(text, Top, new Vector2(.5f, 1), new Vector2(-30, y), new Vector2(width - 60, 44)); text.text = label;
            var box = UiStyle.Box(parent, label + "Toggle", UiStyle.Hex(0x2A1A12), UiStyle.Brass, 2, 6);
            UiStyle.Place(box, Top, new Vector2(1, 1), new Vector2(width / 2, y), new Vector2(42, 42)); box.raycastTarget = true;
            var check = UiStyle.Box(box.transform, "Check", UiStyle.Gold, Color.clear, 0, 4); UiStyle.Stretch(check, 9);
            var toggle = box.gameObject.AddComponent<Toggle>();
            toggle.graphic = check; toggle.targetGraphic = box; toggle.isOn = value;
            toggle.navigation = new Navigation { mode = Navigation.Mode.None };
            toggle.onValueChanged.AddListener(v => { TableSounds.Cue(TableCue.Click); changed(v); });
            if (string.IsNullOrEmpty(help)) return y - 66;
            var note = UiStyle.Text(parent, label + "Help", theme != null ? theme.Italic : null, 22, hint, TextAlignmentOptions.Left);
            UiStyle.Place(note, Top, new Vector2(.5f, 1), new Vector2(0, y - 44), new Vector2(width, 32)); note.text = help;
            note.enableAutoSizing = true; note.fontSizeMin = 16; note.fontSizeMax = 22;
            return y - 96;
        }

        // Thin brass rule with a diamond in its middle, as on the in-game panels.
        public static void Rule(Transform parent, Vector2 anchor, Vector2 position, float width, Color color)
        {
            var rule = UiStyle.Box(parent, "Rule", color, Color.clear, 0, 1);
            UiStyle.Place(rule, anchor, new Vector2(.5f, .5f), position, new Vector2(width, 2));
            var mark = UiStyle.Box(parent, "Diamond", color, Color.clear, 0, 1);
            UiStyle.Place(mark, anchor, new Vector2(.5f, .5f), position, new Vector2(12, 12));
            mark.transform.localRotation = Quaternion.Euler(0, 0, 45);
        }
    }
}
