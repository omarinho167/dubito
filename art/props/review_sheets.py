from pathlib import Path
from PIL import Image,ImageOps,ImageDraw,ImageFont
root=Path(__file__).resolve().parent
font=ImageFont.truetype('C:/Windows/Fonts/arial.ttf',22)
for kind in ['chaise','lampe']:
    folder=root/kind/'review'
    paths=[('Reference validee',root/'ref'/(kind+'.png')),('Meshy nettoye - EEVEE',folder/'three_quarter.png'),('Dos',folder/'back.png'),('Profil',folder/'right.png')]
    out=Image.new('RGB',(1200,1320),(42,42,45));draw=ImageDraw.Draw(out)
    for i,(label,path) in enumerate(paths):
        im=Image.open(path).convert('RGB');im=ImageOps.contain(im,(590,610))
        x=(i%2)*600;y=(i//2)*660
        out.paste(im,(x+(600-im.width)//2,y+40+(610-im.height)//2));draw.text((x+14,y+8),label,font=font,fill='white')
    out.save(folder/'comparison.png')
    views=['front','right','back','top','bottom','wire']
    out=Image.new('RGB',(1536,1104),(42,42,45));draw=ImageDraw.Draw(out)
    for i,v in enumerate(views):
        im=Image.open(folder/(v+'.png')).convert('RGB').resize((512,512))
        x=(i%3)*512;y=(i//3)*552
        out.paste(im,(x,y+40));draw.text((x+14,y+8),v,font=font,fill='white')
    out.save(folder/'technical-sheet.png')
