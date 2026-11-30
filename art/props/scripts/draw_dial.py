"""Original clock artwork, no photographed hands or baked light. Pillow only."""
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont
import math
root=Path(__file__).resolve().parents[1]/'horloge'/'textures'
root.mkdir(parents=True,exist_ok=True)
size=2048;im=Image.new('RGB',(size,size),'#E8DCC0');d=ImageDraw.Draw(im)
ink='#463528';c=size/2
# Tall radial Roman numerals, matching the reference; original clean dial.
font=ImageFont.truetype('C:/Windows/Fonts/times.ttf',350)
for i,t in enumerate(['XII','I','II','III','IV','V','VI','VII','VIII','IX','X','XI']):
    a=i*math.tau/12;x=c+math.sin(a)*780;y=c-math.cos(a)*780
    tile=Image.new('RGBA',(760,500),(0,0,0,0));td=ImageDraw.Draw(tile)
    td.text((380,250),t,font=font,fill=ink,anchor='mm')
    tile=tile.resize((420,500),Image.Resampling.LANCZOS)
    tile=tile.rotate(-i*30,resample=Image.Resampling.BICUBIC,expand=True)
    im.paste(tile,(round(x-tile.width/2),round(y-tile.height/2)),tile)
im.save(root/'T_Horloge_Cadran.png')
