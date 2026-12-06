"""Compose the 16 Blender QA views with their measured skinning results.

Run with Python and Pillow after review.py and verify.py.
"""
import json
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

HERE = Path(__file__).resolve().parent
RENDERS = HERE / 'renders'
VIEWS = (('dos', 'Dos'), ('paume', 'Paume'), ('profil', 'Profil'), ('fil', 'Filaire'))
LABELS = {
    'Gauche_TenirEventail': 'Gauche · tenir l’éventail',
    'Droite_Repos': 'Droite · repos',
    'Droite_Pincer': 'Droite · pincer',
    'Droite_Pointer': 'Droite · pointer',
}


def font(size, bold=False):
    candidates = ('C:/Windows/Fonts/segoeuib.ttf', 'DejaVuSans-Bold.ttf') if bold else (
        'C:/Windows/Fonts/segoeui.ttf', 'DejaVuSans.ttf')
    for candidate in candidates:
        try:
            return ImageFont.truetype(candidate, size)
        except OSError:
            continue
    return ImageFont.load_default(size=size)


def compose():
    report = json.loads((RENDERS / 'qa.json').read_text(encoding='utf-8'))
    width, height, padding, gutter, row_h = 480, 390, 24, 10, 438
    top = 117
    sheet = Image.new('RGB', (4*width + 3*gutter + 2*padding, top + 4*row_h + padding), '#10141b')
    draw = ImageDraw.Draw(sheet)
    title, medium, small = font(34, True), font(24, True), font(20)
    draw.text((padding, 16), 'Dubito · Bras du joueur', font=title, fill='#eff4ff')
    draw.text((padding, 59), 'Mains du juge v3 · 17 os par bras · poids normalisés, 4 influences max.',
              font=small, fill='#aebfd1')
    for column, (_, heading) in enumerate(VIEWS):
        x = padding + column*(width + gutter)
        draw.text((x, 91), heading, font=small, fill='#aebfd1')
    for row, (pose, label) in enumerate(LABELS.items()):
        y = top + row*row_h
        stretch = report['poses'][pose]
        stats = f"Allongement P99 {stretch['edge_stretch_p99']:.2f}× · max. {stretch['edge_stretch_max']:.2f}×"
        draw.text((padding, y + 3), label, font=medium, fill='#eff4ff')
        draw.text((padding+width+gutter, y + 7), stats, font=small, fill='#aebfd1')
        for col, (view, _) in enumerate(VIEWS):
            path = RENDERS / f'_{pose}-{view}.png'
            with Image.open(path) as panel:
                assert panel.size == (width, height)
                sheet.paste(panel, (padding + col*(width+gutter), y + 38))
    sheet.save(RENDERS / 'qa-poses.png', optimize=True)


if __name__ == '__main__':
    compose()
