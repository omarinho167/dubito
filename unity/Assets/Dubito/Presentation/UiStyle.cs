using System.Collections.Generic;
using TMPro;
using UnityEngine;
using UnityEngine.UI;

namespace Dubito.Presentation
{
    // Colours and shapes of the validated in-game interface (canvas D-100, fiche 5.1):
    // small touches of brass, parchment and wax; rounded pills and panels drawn by code.
    public static class UiStyle
    {
        // Static fallback until the options screen exists. Necessary hold progress remains animated.
        public static bool ReducedMotion = false;
        public static readonly Color Ground = Hex(0x1A1316);
        public static readonly Color Ink = Hex(0xEDE6DA);
        public static readonly Color Muted = Hex(0xC9B9A0);
        public static readonly Color Hint = Hex(0xA8998A);
        public static readonly Color Brass = Hex(0xC9A24A);
        public static readonly Color Gold = Hex(0xF2C27B);
        public static readonly Color Wax = Hex(0x9E2A2B);
        public static readonly Color WaxDark = Hex(0x7A1F20);
        public static readonly Color Parchment = Hex(0xEDE2C8);
        public static readonly Color DarkInk = Hex(0x2A1A16);
        public static readonly Color Leather = Hex(0x8B5A3C);

        public static Color Hex(int rgb, float alpha = 1f) =>
            new Color(((rgb >> 16) & 255) / 255f, ((rgb >> 8) & 255) / 255f, (rgb & 255) / 255f, alpha);
        public static Color WithAlpha(Color c, float a) => new Color(c.r, c.g, c.b, a);

        const int Radius = 32;                       // texture corner radius in pixels
        static readonly Dictionary<string, Sprite> cache = new Dictionary<string, Sprite>();

        // White rounded-rectangle sprite, 9-sliced; ring = border only (width in texture pixels).
        public static Sprite Rounded(int ring = 0)
        {
            string key = "r" + ring;
            if (cache.TryGetValue(key, out var s) && s != null) return s;
            const int size = Radius * 2 + 4;
            var tex = new Texture2D(size, size, TextureFormat.RGBA32, false) { wrapMode = TextureWrapMode.Clamp, filterMode = FilterMode.Bilinear, hideFlags = HideFlags.DontSave };
            var px = new Color32[size * size];
            for (int y = 0; y < size; y++)
            for (int x = 0; x < size; x++)
            {
                float d = RoundedDistance(x + .5f, y + .5f, size, size, Radius); // <0 inside
                float a = Mathf.Clamp01(.5f - d);
                if (ring > 0) a = Mathf.Min(a, Mathf.Clamp01(d + ring + .5f));
                px[y * size + x] = new Color32(255, 255, 255, (byte)(a * 255));
            }
            tex.SetPixels32(px); tex.Apply(false, true);
            s = Sprite.Create(tex, new Rect(0, 0, size, size), new Vector2(.5f, .5f), 100, 0, SpriteMeshType.FullRect,
                new Vector4(Radius + 1, Radius + 1, Radius + 1, Radius + 1));
            s.hideFlags = HideFlags.DontSave;
            return cache[key] = s;
        }

        static float RoundedDistance(float x, float y, float w, float h, float r)
        {
            float qx = Mathf.Abs(x - w * .5f) - (w * .5f - 2 - r);
            float qy = Mathf.Abs(y - h * .5f) - (h * .5f - 2 - r);
            float outside = new Vector2(Mathf.Max(qx, 0), Mathf.Max(qy, 0)).magnitude;
            return outside + Mathf.Min(Mathf.Max(qx, qy), 0) - r;
        }

        // A rounded box: fill + optional border. cornerRadius in canvas units (a pill: half its height).
        public static Image Box(Transform parent, string name, Color fill, Color border, float borderWidth, float cornerRadius)
        {
            var go = new GameObject(name, typeof(RectTransform));
            go.transform.SetParent(parent, false);
            var image = go.AddComponent<Image>();
            image.sprite = Rounded(); image.type = Image.Type.Sliced; image.color = fill; image.raycastTarget = false;
            image.pixelsPerUnitMultiplier = Radius / Mathf.Max(1f, cornerRadius);
            if (borderWidth > 0)
            {
                var ring = new GameObject("Border", typeof(RectTransform));
                ring.transform.SetParent(go.transform, false);
                var rt = (RectTransform)ring.transform; rt.anchorMin = Vector2.zero; rt.anchorMax = Vector2.one; rt.offsetMin = rt.offsetMax = Vector2.zero;
                ring.AddComponent<LayoutElement>().ignoreLayout = true;
                var ri = ring.AddComponent<Image>();
                int texRing = Mathf.Max(1, Mathf.RoundToInt(borderWidth * Radius / Mathf.Max(1f, cornerRadius)));
                ri.sprite = Rounded(texRing); ri.type = Image.Type.Sliced; ri.color = border; ri.raycastTarget = false;
                ri.pixelsPerUnitMultiplier = image.pixelsPerUnitMultiplier;
            }
            return image;
        }

        // Dress a box with a 9-sliced picture: the slices keep the picture's proportions at the given height.
        public static void Skin(Image box, Sprite sprite, float height)
        {
            if (sprite == null) return;
            SetBorder(box, Color.clear);
            var target = box;
            if (box.GetComponent<LayoutGroup>() != null)
            {
                // A laid-out box sizes itself from its content: the picture goes on a child that layout ignores,
                // otherwise the picture's own pixel size would win.
                var go = new GameObject("Skin", typeof(RectTransform));
                go.transform.SetParent(box.transform, false); go.transform.SetAsFirstSibling();
                go.AddComponent<LayoutElement>().ignoreLayout = true;
                target = go.AddComponent<Image>(); target.raycastTarget = false;
                Stretch(target);
                box.sprite = null; box.color = new Color(1, 1, 1, 0);
            }
            target.sprite = sprite; target.type = Image.Type.Sliced; target.color = Color.white;
            target.pixelsPerUnitMultiplier = sprite.rect.height / Mathf.Max(1f, height);
        }

        public static void SetBorder(Image box, Color color)
        {
            var ring = box.transform.Find("Border");
            if (ring != null) ring.GetComponent<Image>().color = color;
        }

        public static TextMeshProUGUI Text(Transform parent, string name, TMP_FontAsset font, float size, Color color,
            TextAlignmentOptions align = TextAlignmentOptions.Center)
        {
            var go = new GameObject(name, typeof(RectTransform));
            go.transform.SetParent(parent, false);
            var text = go.AddComponent<TextMeshProUGUI>();
            text.font = font != null ? font : TMP_Settings.defaultFontAsset;
            text.fontSize = size; text.color = color; text.alignment = align; text.raycastTarget = false;
            text.textWrappingMode = TextWrappingModes.NoWrap; text.overflowMode = TextOverflowModes.Overflow;
            return text;
        }

        public static RectTransform Place(Component c, Vector2 anchor, Vector2 pivot, Vector2 position, Vector2 size)
        {
            var rt = (RectTransform)c.transform;
            rt.anchorMin = rt.anchorMax = anchor; rt.pivot = pivot; rt.anchoredPosition = position; rt.sizeDelta = size;
            return rt;
        }

        public static void Stretch(Component c, float inset = 0)
        {
            var rt = (RectTransform)c.transform;
            rt.anchorMin = Vector2.zero; rt.anchorMax = Vector2.one; rt.offsetMin = new Vector2(inset, inset); rt.offsetMax = new Vector2(-inset, -inset);
        }

        public static Canvas OverlayCanvas(Transform parent, string name, int order, bool raycasts)
        {
            var go = raycasts
                ? new GameObject(name, typeof(RectTransform), typeof(Canvas), typeof(CanvasScaler), typeof(GraphicRaycaster))
                : new GameObject(name, typeof(RectTransform), typeof(Canvas), typeof(CanvasScaler));
            go.transform.SetParent(parent, false);
            var canvas = go.GetComponent<Canvas>();
            canvas.renderMode = RenderMode.ScreenSpaceOverlay; canvas.sortingOrder = order;
            var scaler = go.GetComponent<CanvasScaler>();
            scaler.uiScaleMode = CanvasScaler.ScaleMode.ScaleWithScreenSize;
            scaler.referenceResolution = new Vector2(1920, 1080); scaler.matchWidthOrHeight = .5f;
            return canvas;
        }
    }
}
