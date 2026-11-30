"""Assemble existing GPU renders and measured ratios into diagnostic contact sheets."""
import json
from pathlib import Path
from PIL import Image,ImageDraw,ImageFont
HERE=Path(__file__).resolve().parent; REVIEW=HERE/'review'
METHODS=[('baseline','Meshy source'),('heat_smooth5','Blender chaleur / lissage 5'),('surface_smooth5','Surface 128 / lissage 5'),('surface_r256_smooth20','Surface 256 / lissage 20')]
FONT=ImageFont.truetype('C:/Windows/Fonts/arial.ttf',18)
SMALL=ImageFont.truetype('C:/Windows/Fonts/arial.ttf',16)
TITLE=ImageFont.truetype('C:/Windows/Fonts/arialbd.ttf',25)

def thumbnail(path,w=400,h=320):
    im=Image.open(path).convert('RGB'); im.thumbnail((w,h))
    cell=Image.new('RGB',(w,h),(235,235,235)); cell.paste(im,((w-im.width)//2,(h-im.height)//2)); return cell

sheet=Image.new('RGB',(1600,1220),'#f4f1ec'); d=ImageDraw.Draw(sheet)
d.text((18,10),'Juge v3 — diagnostic mains / seuil maximum 1,50x / RTX 3070 OptiX',font=TITLE,fill='#222222')
d.text((18,44),'ÉCHEC de toutes les méthodes testées. Même maillage et mêmes poses. Shader neutre sans normal map.',font=FONT,fill='#8b2424')
for col,(method,label) in enumerate(METHODS):
    d.text((col*400+8,78),label,font=FONT,fill='#222222')
    data=json.loads((REVIEW/method/'deformation.json').read_text())
    for row,(pose,title) in enumerate([('rest','Repos gauche'),('poing','Poing gauche'),('pointe','Index pointé gauche')]):
        y=110+row*365
        sheet.paste(thumbnail(REVIEW/method/'renders'/(pose+'_Left.png')),(col*400,y))
        if pose=='rest': text=title
        else:
            a=data[pose]['Left']; text=f"{title} : max {a['max_ratio']:.2f}x ; {a['edges_stretched_over_1_5x']} >1,5x"
        d.text((col*400+8,y+324),text,font=SMALL,fill='#222222')
sheet.save(REVIEW/'hands-method-comparison.png')

method='surface_r256_smooth20'; data=json.loads((REVIEW/method/'deformation.json').read_text())
sheet=Image.new('RGB',(1000,2685),'#f4f1ec'); d=ImageDraw.Draw(sheet)
d.text((16,12),'Surface 256 / 20 lissages — six poses D-110 : ÉCHEC',font=TITLE,fill='#8b2424')
d.text((16,48),'Rendus GPU OptiX 48 échantillons ; maillage intact ; contrôle >0,5 mm au repos.',font=FONT,fill='#222222')
for row,pose in enumerate(data):
    for col,side in enumerate(('Left','Right')):
        y=86+row*432
        sheet.paste(thumbnail(REVIEW/method/'renders'/(pose+'_'+side+'.png'),500,400),(col*500,y))
        a=data[pose][side]; label='gauche' if side=='Left' else 'droite'
        d.text((col*500+8,y+402),f"{pose}, {label} : max {a['max_ratio']:.2f}x ; {a['edges_stretched_over_1_5x']} >1,5x",font=SMALL,fill='#222222')
sheet.save(REVIEW/'hands-six-poses-surface256.png')

summary={method:json.loads((REVIEW/method/'deformation.json').read_text()) for method,_ in METHODS}
for method,data in summary.items():
    for pose,sides in data.items():
        for side,stats in sides.items(): stats.pop('examples',None)
(REVIEW/'hand-method-summary.json').write_text(json.dumps(summary,indent=2))
print('Written hands-method-comparison.png, hands-six-poses-surface256.png, hand-method-summary.json')
