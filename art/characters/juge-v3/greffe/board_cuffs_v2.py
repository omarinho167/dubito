"""Assemble existing EEVEE renders; no image resynthesis."""
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont
import json

HERE=Path(__file__).resolve().parent
OUT=HERE/'renders/manchettes-v2'
font=ImageFont.truetype('C:/Windows/Fonts/arial.ttf',20)
small=ImageFont.truetype('C:/Windows/Fonts/arial.ttf',16)
cases=['flex+00','flex-30','flex+30','flex-50','flex+50','tilt-20','tilt+20','poing','index','pince']
cases += [f'{n}-flex{a:+03}' for n in ['poing','index','pince'] for a in [-50,50]]
cases=[n for n in cases if (OUT/f'{n}-R-top.png').exists()]
w=280; h=310
board=Image.new('RGB',(w*6,110+h*len(cases)),(235,236,240)); d=ImageDraw.Draw(board)
d.text((18,10),'Juge / manchettes v2 — Blender EEVEE',font=font,fill='black')
d.text((18,42),'Vues a 30 cm + siege a 1.2 m / yeux 1.15 m | flexion X / inclinaison Z locales',font=small,fill='black')
d.text((18,68),'Bord interieur blanc : jeu 1.49-1.95 mm | doublure sombre | validation visuelle proprietaire en attente',font=small,fill='black')
for row,case in enumerate(cases):
    for col,(side,view) in enumerate([('R','top'),('R','side'),('L','top'),('L','side')]):
        img=Image.open(OUT/f'{case}-{side}-{view}.png').convert('RGB'); img.thumbnail((w,w))
        board.paste(img,(col*w,110+row*h))
        d.text((col*w+7,110+row*h+w+6),f'{case} | {side} {view}',font=small,fill='black')
    seat=Image.open(OUT/f'{case}-seat.png').convert('RGB'); seat.thumbnail((w*2,w))
    board.paste(seat,(w*4,110+row*h))
    d.text((w*4+7,110+row*h+w+6),f'{case} | siege',font=small,fill='black')
board.save(HERE/'planche-manchettes-v2.png')
print(HERE/'planche-manchettes-v2.png')
