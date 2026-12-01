using TMPro;
using UnityEngine;

namespace Dubito.Presentation
{
    // Fonts and pictures of the in-game interface (fiche 5.1, canvas D-100). Built by DubitoUiBuilder.
    [CreateAssetMenu(menuName = "Dubito/UI Theme")]
    public sealed class UiTheme : ScriptableObject
    {
        public TMP_FontAsset Body;      // Spectral SemiBold
        public TMP_FontAsset Bold;      // Spectral Bold
        public TMP_FontAsset Italic;    // Spectral Italic
        public TMP_FontAsset Display;   // Spectral SC Bold (titles, round rank)
        public Sprite WaxSeal;          // round seal, Nano Banana Pro (D-130)
        // 9-sliced pieces, Nano Banana Pro after the validated mockup (D-131); text is always drawn by the game.
        public Sprite Banner, Panel, ButtonPlay, ButtonDoubt, ButtonDiscard, NamePlate, Bubble;
    }
}
