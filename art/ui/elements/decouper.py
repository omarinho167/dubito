"""Cut out the Nano Banana UI elements (D-131): flood-fill the flat background from the borders,
erode 2 px, soft edge, push interior colours outward (no background fringe). Writes unity/Assets/Dubito/UI/T_<name>.png."""
import sys, glob, os
import numpy as np
from PIL import Image, ImageDraw, ImageFilter
ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))))
NAMES = {'banniere': 'T_Banniere', 'panneau': 'T_Panneau', 'bouton-jouer': 'T_BoutonJouer', 'bouton-douter': 'T_BoutonDouter',
         'bouton-defausser': 'T_BoutonDefausser', 'plaque-nom': 'T_PlaqueNom', 'bulle': 'T_Bulle'}

def cut(path, out):
    im = Image.open(path).convert('RGB'); W, H = im.size
    a = np.asarray(im).astype(np.float32) / 255
    border = np.concatenate([a[0], a[-1], a[:, 0], a[:, -1]])
    bg = np.median(border, 0)
    # flood fill from many border points on a marker copy
    marker = im.copy()
    for x in range(0, W, 16):
        for y in (0, H - 1):
            if np.abs(a[y, x] - bg).max() < .12: ImageDraw.floodfill(marker, (x, y), (255, 0, 255), thresh=40)
    for y in range(0, H, 16):
        for x in (0, W - 1):
            if np.abs(a[y, x] - bg).max() < .12: ImageDraw.floodfill(marker, (x, y), (255, 0, 255), thresh=40)
    m = np.asarray(marker)
    fg = ~((m[..., 0] == 255) & (m[..., 1] == 0) & (m[..., 2] == 255))
    mask = Image.fromarray((fg * 255).astype(np.uint8), 'L')
    alpha = np.asarray(mask.filter(ImageFilter.MinFilter(5)).filter(ImageFilter.GaussianBlur(1.0))).astype(np.float32) / 255
    inner = np.asarray(mask.filter(ImageFilter.MinFilter(9))) > 0
    rgb = a * inner[..., None]; w = inner.astype(np.float32)
    for _ in range(12):
        acc = np.zeros_like(rgb); cnt = np.zeros_like(w)
        for dy in (-1, 0, 1):
            for dx in (-1, 0, 1):
                acc += np.roll(np.roll(rgb * w[..., None], dy, 0), dx, 1); cnt += np.roll(np.roll(w, dy, 0), dx, 1)
        grow = (w == 0) & (cnt > 0); rgb[grow] = acc[grow] / cnt[grow][:, None]; w[grow] = 1
    img = Image.fromarray((np.dstack([np.clip(rgb, 0, 1), alpha]) * 255).astype(np.uint8), 'RGBA')
    img = img.crop(img.getbbox())
    img.save(out)
    return img.size

for f in sorted(glob.glob(os.path.join(os.path.dirname(os.path.abspath(__file__)), '*-1.jpg'))):
    key = os.path.basename(f).rsplit('-', 2)[0]
    if key not in NAMES: continue
    size = cut(f, os.path.join(ROOT, 'unity/Assets/Dubito/UI', NAMES[key] + '.png'))
    print(NAMES[key], size)
