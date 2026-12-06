using TMPro;
using UnityEngine;
using UnityEngine.UI;

namespace Dubito.Presentation
{
    // The root Image/Button is a fixed hit area. Only Visual moves, and all its graphics ignore raycasts.
    [DefaultExecutionOrder(100)]
    public sealed class ActionButtonFeedback : MonoBehaviour
    {
        Button button;
        ActionButtonPointer pointer;
        RectTransform visual;
        Image veil, edge, urgentEdge, picture;
        Color pictureColor;
        Image edgeStroke, urgentStroke;
        TextMeshProUGUI label;
        GameObject hourglass, refused;
        string restingLabel, pendingLabel;
        bool arrow, doubt, pending, highlight, urgent, held;
        double pendingAt;
        float refusedUntil, transitionAt, duration, fromScale = 1, toScale = 1, fromY, toY;
        ButtonFeedbackState state = ButtonFeedbackState.Rest;
        Canvas canvas;
        float restingFontSize;
        public Transform Visual => visual;

        public void SetRestingLabel(string text) => restingLabel = text;

        public void Initialize(Button value, TextMeshProUGUI text, string title)
        {
            button = value; label = text; restingLabel = text.text; restingFontSize = text.fontSize; pendingLabel = title + "…";
            arrow = title == "‹" || title == "›"; doubt = title == "Douter";
            pointer = GetComponent<ActionButtonPointer>() ?? gameObject.AddComponent<ActionButtonPointer>();
            canvas = GetComponentInParent<Canvas>();
            button.transition = Selectable.Transition.None; // this component alone resolves every visual state
            var source = button.image;
            var body = new GameObject("Visual", typeof(RectTransform)).AddComponent<Image>();
            body.transform.SetParent(transform, false); UiStyle.Stretch(body);
            body.sprite = source.sprite; body.type = source.type; body.color = source.color;
            body.pixelsPerUnitMultiplier = source.pixelsPerUnitMultiplier; body.raycastTarget = false;
            visual = body.rectTransform; picture = body; pictureColor = body.color;
            // Keep the existing skinned image, border and label together.
            var border = transform.Find("Border");
            if (border != null) border.SetParent(visual, false);
            source.color = new Color(1, 1, 1, .001f);
            veil = UiStyle.Box(visual, "Veil", Color.clear, Color.clear, 0, 10); UiStyle.Stretch(veil);
            label.transform.SetParent(visual, false); UiStyle.Stretch(label); label.alpha = 1;
            edge = UiStyle.Box(visual, "HoverEdge", Color.clear, UiStyle.Ink, 2, 10); UiStyle.Stretch(edge);
            urgentEdge = UiStyle.Box(visual, "UrgentEdge", Color.clear, UiStyle.Ink, 3, 10); UiStyle.Stretch(urgentEdge);
            edgeStroke = edge.transform.Find("Border").GetComponent<Image>();
            urgentStroke = urgentEdge.transform.Find("Border").GetComponent<Image>();
            // Exact 2/3 canvas-unit strokes at 1080p (8/12 texture pixels divided by 4).
            edgeStroke.sprite = UiStyle.Rounded(8); urgentStroke.sprite = UiStyle.Rounded(12);
            hourglass = new GameObject("Hourglass", typeof(RectTransform));
            hourglass.transform.SetParent(visual, false);
            UiStyle.Place(hourglass.transform, new Vector2(1, .5f), new Vector2(.5f, .5f), new Vector2(-14, 0), new Vector2(10, 16));
            Bar(hourglass.transform, new Vector2(0, 7), new Vector2(10, 2), 0);
            Bar(hourglass.transform, new Vector2(0, -7), new Vector2(10, 2), 0);
            Bar(hourglass.transform, Vector2.zero, new Vector2(2, 16), 32);
            Bar(hourglass.transform, Vector2.zero, new Vector2(2, 16), -32);
            refused = new GameObject("Refused", typeof(RectTransform)); refused.transform.SetParent(visual, false);
            UiStyle.Place(refused.transform, new Vector2(1, 1), Vector2.one, new Vector2(-8, -8), new Vector2(10, 10));
            Bar(refused.transform, Vector2.zero, new Vector2(12, 2), 45);
            Bar(refused.transform, Vector2.zero, new Vector2(12, 2), -45);
            hourglass.SetActive(false); refused.SetActive(false); edge.gameObject.SetActive(false); urgentEdge.gameObject.SetActive(false);
        }

        static void Bar(Transform parent, Vector2 position, Vector2 size, float angle)
        {
            var image = new GameObject("Stroke", typeof(RectTransform)).AddComponent<Image>();
            image.transform.SetParent(parent, false); image.color = UiStyle.Ink; image.raycastTarget = false;
            UiStyle.Place(image, Vector2.one * .5f, Vector2.one * .5f, position, size).localRotation = Quaternion.Euler(0, 0, angle);
        }
        public void SetState(bool isPending, double sentAt, bool availableHighlight = false, bool urgentHighlight = false, bool isHeld = false)
        { pending = isPending; pendingAt = sentAt; highlight = availableHighlight; urgent = urgentHighlight; held = isHeld; }
        public void ShowRefused() => refusedUntil = Time.unscaledTime + .180f;

        void LateUpdate()
        {
            if (button == null) return;
            bool focused = Application.isFocused;
            var next = ButtonFeedbackResolver.Resolve(pending, button.interactable, focused && (held || pointer.Pressed), focused && pointer.Hovered);
            if (next != state)
            {
                bool releasing = state == ButtonFeedbackState.Press;
                state = next; fromScale = visual.localScale.x; fromY = visual.anchoredPosition.y; transitionAt = Time.unscaledTime;
                toScale = state == ButtonFeedbackState.Press ? (arrow ? .95f : doubt ? .97f : .98f) : state == ButtonFeedbackState.Hover ? (arrow ? 1.05f : 1.02f) : 1;
                toY = state == ButtonFeedbackState.Press ? -1 : 0;
                duration = state == ButtonFeedbackState.Press ? (arrow ? .040f : .050f) : releasing ? (arrow ? .080f : .090f) : state == ButtonFeedbackState.Hover ? (arrow ? .080f : .090f) : arrow ? .080f : .120f;
            }
            float t = Mathf.Clamp01((Time.unscaledTime - transitionAt) / Mathf.Max(.001f, duration));
            float eased = 1 - (1 - t) * (1 - t) * (1 - t);
            visual.localScale = Vector3.one * (UiStyle.ReducedMotion ? 1 : Mathf.Lerp(fromScale, toScale, eased));
            visual.anchoredPosition = new Vector2(0, UiStyle.ReducedMotion ? 0 : Mathf.Lerp(fromY, toY, eased));
            bool off = state == ButtonFeedbackState.Disabled || state == ButtonFeedbackState.Pending;
            // Tint the picture itself (the veil box would not follow the wax shape): unavailable clearly dimmed (D-135), press slightly darker.
            veil.color = Color.clear;
            float shade = off ? .42f : state == ButtonFeedbackState.Press ? (doubt ? .90f : .88f) : 1f;
            picture.color = new Color(pictureColor.r * shade, pictureColor.g * shade * .98f, pictureColor.b * shade * .96f, pictureColor.a);
            label.alpha = off && !pending ? .72f : 1f;
            bool border = !off && (highlight || state == ButtonFeedbackState.Hover || state == ButtonFeedbackState.Press);
            float pixelScale = canvas != null ? Mathf.Min(1, canvas.scaleFactor) : 1;
            edgeStroke.pixelsPerUnitMultiplier = 4f * Mathf.Max(.1f, pixelScale);
            urgentStroke.pixelsPerUnitMultiplier = 4f * Mathf.Max(.1f, pixelScale);
            edge.gameObject.SetActive(border && !urgent); urgentEdge.gameObject.SetActive(border && urgent);
            bool waiting = pending && Time.unscaledTimeAsDouble - pendingAt >= .150;
            label.text = waiting ? pendingLabel : restingLabel;
            label.margin = waiting ? new Vector4(2, 0, 24, 0) : Vector4.zero;
            label.enableAutoSizing = waiting;
            label.fontSizeMin = 18; label.fontSizeMax = restingFontSize;
            if (!waiting) label.fontSize = restingFontSize;
            hourglass.SetActive(waiting);
            refused.SetActive(Time.unscaledTime < refusedUntil);
        }
    }
}
