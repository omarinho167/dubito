using System;
using UnityEngine;
using UnityEngine.EventSystems;

namespace Dubito.Presentation
{
    // Receives hover even when the Button itself is disabled.
    public sealed class ActionButtonPointer : MonoBehaviour, IPointerEnterHandler, IPointerExitHandler, IPointerDownHandler, IPointerUpHandler
    {
        public Action<bool> Hover;
        public Action<bool> Hold;
        public bool Hovered { get; private set; }
        public bool Pressed { get; private set; }
        public void OnPointerEnter(PointerEventData e) { Hovered = true; Hover?.Invoke(true); }
        public void OnPointerExit(PointerEventData e) { ResetPointer(); }
        public void OnPointerDown(PointerEventData e)
        {
            if (e.button != PointerEventData.InputButton.Left) return;
            Pressed = true; Hold?.Invoke(true);
        }
        public void OnPointerUp(PointerEventData e)
        {
            if (e.button != PointerEventData.InputButton.Left) return;
            Pressed = false; Hold?.Invoke(false);
        }
        void ResetPointer() { Hovered = Pressed = false; Hover?.Invoke(false); Hold?.Invoke(false); }
        void OnApplicationFocus(bool focused) { if (!focused) ResetPointer(); }
        void OnDisable() { ResetPointer(); }
    }
}
