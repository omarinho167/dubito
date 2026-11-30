from pathlib import Path
from PIL import Image,ImageDraw,ImageFont
OUT=Path(__file__).resolve().parent
def font(size,bold=False):
 return ImageFont.truetype('C:/Windows/Fonts/'+('arialbd.ttf' if bold else 'arial.ttf'),size)
BG='#141c27';PANEL='#202b3a';WHITE='#eff4f9';MUTED='#b4c6d9';GOLD='#ebba69'
poses=[('repos','Repos — pose de la bibliothèque Snow'),('poing','Poing fermé — pouce devant les doigts'),('index','Index pointé — trois doigts repliés'),('pince','Pince pouce / index — commandes FK'),('plat','Main à plat — pose de la bibliothèque Snow')]
angles=[('dessus','Dessus / dos'),('dessous','Dessous / paume'),('profil','Profil / côté du pouce')]
W=2460;tile=400;left=30;header=190;band=52;footer=130
H=header+len(poses)*(band+2*(tile+30))+footer
board=Image.new('RGB',(W,H),BG);d=ImageDraw.Draw(board)
d.text((30,22),'SNOW v4.2 — ÉVALUATION DES MAINS INTACTES',font=font(36,True),fill=WHITE)
d.text((30,73),'5 gestes · gauche et droite · matériau neutre et matériau d’origine · Blender 5.3 / EEVEE GPU',font=font(24),fill=MUTED)
d.text((30,112),'Même cadrage et même éclairage · subdivision 2 native · aucun raccord au juge · validation artistique à faire par le propriétaire',font=font(21),fill=MUTED)
for j in range(6):
 side='GAUCHE' if j<3 else 'DROITE'
 d.text((left+j*tile+12,153),side+' — '+angles[j%3][1],font=font(23,True),fill=GOLD)
y=header
for name,title in poses:
 d.rectangle((left,y,W-30,y+band-4),fill=PANEL);d.text((left+12,y+9),title,font=font(27,True),fill=WHITE);y+=band
 for mat,matlabel in [('neutre','NEUTRE'),('origine','ORIGINE')]:
  for j in range(6):
   side='L' if j<3 else 'R';angle=angles[j%3][0]
   im=Image.open(OUT/'rendus'/f'{name}-{side}-{mat}-{angle}.png').convert('RGB');im.thumbnail((tile-8,tile-8),Image.Resampling.LANCZOS)
   board.paste(im,(left+j*tile,y+29))
   d.text((left+j*tile+8,y+3),matlabel,font=font(19,True),fill=MUTED)
  y+=tile+30
d.text((30,y+17),'Snow Rig (CC) Blender Foundation | studio.blender.org — CC BY 4.0. Mise en scène et poses de test : Dubito / Codex.',font=font(23),fill=MUTED)
d.text((30,y+55),'Images sources : rendus/*.png, 800 × 800 px. Le rendu conserve les B-Bones, les correctifs, Preserve Volume et CorrectiveSmooth.',font=font(22),fill=MUTED)
d.text((30,y+89),'Cette planche évalue le donneur dans Blender ; elle ne certifie pas sa déformation avec le squelette Humanoid du juge.',font=font(22),fill=GOLD)
board.save(OUT/'planche-snow-mains.png')
# More legible per-gesture boards for examination at normal screen size.
for name,title in poses:
 sheet=Image.new('RGB',(1250,1960),BG);q=ImageDraw.Draw(sheet)
 q.text((20,18),'SNOW — '+title,font=font(27,True),fill=WHITE)
 for row,(side,mat,label) in enumerate([('L','neutre','Gauche · neutre'),('L','origine','Gauche · origine'),('R','neutre','Droite · neutre'),('R','origine','Droite · origine')]):
  yy=75+row*455;q.text((22,yy),label,font=font(25,True),fill=GOLD)
  for j,(angle,alabel) in enumerate(angles):
   xx=20+j*405;q.text((xx,yy+32),alabel,font=font(20),fill=MUTED)
   im=Image.open(OUT/'rendus'/f'{name}-{side}-{mat}-{angle}.png').convert('RGB');im.thumbnail((400,400),Image.Resampling.LANCZOS);sheet.paste(im,(xx,yy+58))
 q.text((20,1915),'Donneur intact · EEVEE GPU · Snow Rig (CC) Blender Foundation | studio.blender.org',font=font(20),fill=MUTED)
 sheet.save(OUT/f'planche-{name}.png')
print('Planches enregistrées',board.size)
