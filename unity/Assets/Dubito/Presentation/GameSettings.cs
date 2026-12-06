using UnityEngine;

namespace Dubito.Presentation
{
    // Player options (UX §6.4): volume, mouse sensitivity, reduced motion. Saved on this PC (PlayerPrefs).
    public static class GameSettings
    {
        const string VolumeKey = "dubito.volume", SensitivityKey = "dubito.sensitivity", ReducedKey = "dubito.reducedMotion", HideCodeKey = "dubito.hideLobbyCode";

        public static float Volume
        {
            get => PlayerPrefs.GetFloat(VolumeKey, .8f);
            set { PlayerPrefs.SetFloat(VolumeKey, Mathf.Clamp01(value)); AudioListener.volume = Mathf.Clamp01(value); }
        }

        // Multiplier of the camera's base sensitivity, 0.3 to 2.
        public static float Sensitivity
        {
            get => PlayerPrefs.GetFloat(SensitivityKey, 1f);
            set => PlayerPrefs.SetFloat(SensitivityKey, Mathf.Clamp(value, .3f, 2f));
        }

        public static bool ReducedMotion
        {
            get => PlayerPrefs.GetInt(ReducedKey, 0) == 1;
            set { PlayerPrefs.SetInt(ReducedKey, value ? 1 : 0); UiStyle.ReducedMotion = value; }
        }

        // O-01, S-03: hide the Steam lobby code on screen (streams); copying still works.
        public static bool HideLobbyCode
        {
            get => PlayerPrefs.GetInt(HideCodeKey, 0) == 1;
            set => PlayerPrefs.SetInt(HideCodeKey, value ? 1 : 0);
        }

        [RuntimeInitializeOnLoadMethod(RuntimeInitializeLoadType.BeforeSceneLoad)]
        public static void Load()
        {
            AudioListener.volume = Volume;
            UiStyle.ReducedMotion = ReducedMotion;
        }
    }
}
