"""Compose the actual current renders, preserving references without editing them."""
from pathlib import Path
from PIL import Image,ImageOps,ImageDraw,ImageFont
root=Path(__file__).resolve().parents[1]
font=ImageFont.truetype('C:/Windows/Fonts/arial.ttf',24)
import sys
for kind in (sys.argv[1:] or ['chaise','banc-juge','marteau','horloge','lampe']):
    folder=root/kind/'review'
    panels=[('Reference',root/'ref'/(kind+'.png')),('Face (+Z Unity)',folder/'front.png'),('Dos',folder/'back.png'),('Profil',folder/'right.png'),('Volume',folder/'three_quarter.png'),('Dessous',folder/'bottom.png')]
    out=Image.new('RGB',(1800,1280),(55,55,58));d=ImageDraw.Draw(out)
    for i,(label,path) in enumerate(panels):
        im=ImageOps.contain(Image.open(path).convert('RGB'),(590,580));x=(i%3)*600;y=(i//3)*640
        out.paste(im,(x+(600-im.width)//2,y+50+(580-im.height)//2));d.text((x+15,y+12),label,font=font,fill='white')
    out.save(folder/'comparison.png')
    out=Image.new('RGB',(1536,1104),(55,55,58));d=ImageDraw.Draw(out)
    for i,v in enumerate(['front','right','back','top','bottom','wire']):
        im=Image.open(folder/(v+'.png')).convert('RGB').resize((512,512));x=(i%3)*512;y=(i//3)*552
        out.paste(im,(x,y+40));d.text((x+12,y+6),v,font=font,fill='white')
    out.save(folder/'technical-sheet.png')
