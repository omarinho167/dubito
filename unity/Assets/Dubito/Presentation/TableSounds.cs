using System.Collections.Generic;
using Dubito.Core;
using UnityEngine;

namespace Dubito.Presentation
{
    // Simple V1 sounds (UX §7): play, turn over, doubt verdict, pick up, discard, victory, last 10 seconds.
    // Clips: Kenney Casino Audio and Interface Sounds (CC0) and a synthesized gavel, in Audio/Resources/Sounds (ASSETS §9).
    public enum TableCue { Shuffle, Place, Flip, Gavel, PickUp, Discard, Victory, Tick, LastTick, Refused, Click, MenuOpen, MenuClose }

    // What the public part of two successive views says happened. Pure: tested in EditMode.
    public static class TableSoundCues
    {
        public static List<TableCue> For(PlayerView before, PlayerView after)
        {
            var cues = new List<TableCue>();
            if (after == null) return cues;
            if (before == null || (before.Phase == GamePhase.Finished && after.Phase == GamePhase.Playing))
            {
                if (after.Phase == GamePhase.Playing) cues.Add(TableCue.Shuffle);
                return cues;
            }
            if (after.Revision == before.Revision) return cues;
            if (after.PileCount > before.PileCount) cues.Add(TableCue.Place);
            if (before.Phase == GamePhase.Revelation && after.Phase != GamePhase.Revelation && after.PileCount < before.PileCount)
                cues.Add(TableCue.PickUp);
            else if (before.Phase == GamePhase.Playing && after.Phase == GamePhase.Playing && before.PileCount > 0 && after.PileCount == 0)
                cues.Add(TableCue.Discard);
            if (before.Phase != GamePhase.Finished && after.Phase == GamePhase.Finished && after.WinnerId.HasValue)
                cues.Add(TableCue.Victory);
            return cues;
        }

        // UX §7: a tick each of the last 10 seconds of your own turn.
        public static TableCue? ForSecond(PlayerView view, int secondsLeft)
        {
            if (view == null || view.Phase != GamePhase.Playing || view.IsTimerPaused) return null;
            if (view.ActivePlayerId != view.PlayerId || secondsLeft <= 0 || secondsLeft > 10) return null;
            return secondsLeft <= 3 ? TableCue.LastTick : TableCue.Tick;
        }
    }

    public sealed class TableSounds : MonoBehaviour
    {
        static readonly Dictionary<TableCue, string[]> Files = new Dictionary<TableCue, string[]>
        {
            { TableCue.Shuffle, new[] { "card-shuffle" } },
            { TableCue.Place, new[] { "card-place-1", "card-place-2", "card-place-3", "card-place-4" } },
            { TableCue.Flip, new[] { "card-slide-5", "card-slide-6", "card-slide-7" } },
            { TableCue.Gavel, new[] { "gavel" } },
            { TableCue.PickUp, new[] { "card-shove-1", "card-shove-2" } },
            { TableCue.Discard, new[] { "card-fan-1" } },
            { TableCue.Victory, new[] { "confirmation-004" } },
            { TableCue.Tick, new[] { "tick-001" } },
            { TableCue.LastTick, new[] { "tick-002" } },
            { TableCue.Refused, new[] { "error-004" } },
            { TableCue.Click, new[] { "click-002" } },
            { TableCue.MenuOpen, new[] { "open-002" } },
            { TableCue.MenuClose, new[] { "close-002" } },
        };
        readonly Dictionary<TableCue, AudioClip[]> clips = new Dictionary<TableCue, AudioClip[]>();
        AudioSource source;
        // The menus (lobby, rules) have their own instance without table events: the table's one is inactive there.
        public bool TableEvents = true;
        static readonly List<TableSounds> active = new List<TableSounds>();

        void Awake()
        {
            source = gameObject.AddComponent<AudioSource>();
            source.playOnAwake = false; source.spatialBlend = 0;
            AudioListener.volume = GameSettings.Volume;
            foreach (var pair in Files)
            {
                var list = new List<AudioClip>();
                foreach (var name in pair.Value)
                {
                    var clip = Resources.Load<AudioClip>("Sounds/" + name);
                    if (clip != null) list.Add(clip); else Debug.LogWarning($"[Dubito] Missing sound {name}");
                }
                clips[pair.Key] = list.ToArray();
            }
        }

        void OnEnable()
        {
            active.Add(this);
            if (!TableEvents) return;
            RevelationPresenter.CardFlipped += OnFlip;
            RevelationPresenter.VerdictShown += OnVerdict;
        }

        void OnDisable()
        {
            active.Remove(this);
            RevelationPresenter.CardFlipped -= OnFlip;
            RevelationPresenter.VerdictShown -= OnVerdict;
        }

        void OnFlip() => Play(TableCue.Flip);
        void OnVerdict(bool lie) => Play(TableCue.Gavel, lie ? 1f : .8f);

        // The most recently enabled instance plays: the table's during a game, the menu's otherwise.
        public static void Cue(TableCue cue) { if (active.Count > 0) active[active.Count - 1].Play(cue); }

        public void OnView(PlayerView before, PlayerView after)
        {
            foreach (var cue in TableSoundCues.For(before, after)) Play(cue);
        }

        public void OnSecond(PlayerView view, int secondsLeft)
        {
            var cue = TableSoundCues.ForSecond(view, secondsLeft);
            if (cue.HasValue) Play(cue.Value);
        }

        void Play(TableCue cue, float volume = 1f)
        {
            if (source == null || !clips.TryGetValue(cue, out var pool) || pool.Length == 0) return;
            // Small pitch and choice variation so repeated plays do not sound mechanical.
            source.pitch = cue == TableCue.Tick || cue == TableCue.LastTick ? 1f : Random.Range(.95f, 1.05f);
            source.PlayOneShot(pool[Random.Range(0, pool.Length)], volume);
        }
    }
}
