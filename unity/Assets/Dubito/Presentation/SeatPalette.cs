using System;
using UnityEngine;

namespace Dubito.Presentation
{
    public static class SeatPalette
    {
        static readonly Color32[] Colors =
        {
            // Jacket colours of D-103 (art/style/2-tribunal/V-variantes.png): red, navy, green, plum, ochre, slate grey.
            new Color32(0x7A, 0x1F, 0x24, 255), new Color32(0x26, 0x38, 0x62, 255),
            new Color32(0x2A, 0x4A, 0x28, 255), new Color32(0x5E, 0x2A, 0x48, 255),
            new Color32(0xB0, 0x7A, 0x28, 255), new Color32(0x6A, 0x70, 0x78, 255)
        };

        public static Color Get(int seat)
        {
            if (seat < 0 || seat >= Colors.Length) throw new ArgumentOutOfRangeException(nameof(seat));
            return Colors[seat];
        }
    }
}
