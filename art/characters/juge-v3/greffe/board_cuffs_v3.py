"""Contact sheet from unretouched Blender renders, including before/after rims."""
from pathlib import Path
from PIL import Image,ImageDraw,ImageFont
import json
HERE=Path(__file__).resolve().parent; OUT=HERE/'renders/manchettes-v3/verified-source'
font=ImageFont.truetype('C:/Windows/Fonts/arial.ttf',26); small=ImageFont.truetype('C:/Windows/Fonts/arial.ttf',20)
cases=['flex+00','flex-30','flex+30','flex-50','flex+50','tilt-20','tilt+20','poing','index','pince']+[f'{n}-flex{a:+03}' for n in ['poing','index','pince'] for a in [-50,50]]
width=1920; top=155; compare_h=520; row_h=230
board=Image.new('RGB',(width,top+compare_h*2+row_h*len(cases)+85),(235,236,240)); d=ImageDraw.Draw(board)
d.text((18,10),'Juge / manchettes v3 — bords noirs lisses et retour interieur 0,7 mm',font=font,fill='black')
d.text((18,48),'EEVEE / toutes les vues de poignet a 30 cm / siege a 1,2 m / eclairage identique avant-apres',font=small,fill='black')
d.text((18,82),'Angle maximal R : 174,94 > 14,37 deg | L : 176,35 > 13,64 deg | aretes < 1 mm : 24/22 > 0/0',font=small,fill='black')
d.text((18,116),'Manchettes blanches inchangees : bord interieur 1,49–1,953 mm, 16 poses, 0 echantillon en penetration',font=small,fill='black')
def tile(path,x,y,w,h,label,fs=small):
    im=Image.open(path).convert('RGB'); im.thumbnail((w,h))
    board.paste(im,(x+(w-im.width)//2,y+(h-im.height)//2)); d.text((x+5,y+h+5),label,font=fs,fill='black')
for row,side in enumerate('RL'):
    for col,(version,view) in enumerate([('before','under-rim'),('after','under-rim'),('before','rim-side'),('after','rim-side')]):
        path=(OUT/'before' if version=='before' else OUT)/f'flex+00-{side}-{view}.png'
        tile(path,col*480,top+row*compare_h,480,480,f'{side} | {version} | {view}')
views=[(s,v) for s in 'RL' for v in ['top','side','under-rim','rim-side']]
for row,case in enumerate(cases):
    y=top+compare_h*2+row*row_h
    for col,(side,view) in enumerate(views): tile(OUT/f'{case}-{side}-{view}.png',col*192,y,192,192,f'{case} {side} {view}',ImageFont.truetype('C:/Windows/Fonts/arial.ttf',12))
    tile(OUT/f'{case}-seat.png',1536,y,384,192,case+' | siege')
y=board.height-70
d.text((18,y),'Boucles du bord : une par poignet, sans branche ni petite ile. 4 influences max, aucune decimation.',font=small,fill='black')
d.text((18,y+28),'Limite conservee : geometrie noire enterree sous le blanc (voir clearance.json). Validation visuelle finale par le proprietaire.',font=small,fill='black')
board.save(HERE/'planche-manchettes-v3.png')
print(HERE/'planche-manchettes-v3.png')
