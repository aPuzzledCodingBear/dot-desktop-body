from PIL import Image,ImageDraw,ImageFont
from pathlib import Path
import os
def font(sz):
    return ImageFont.truetype(os.getenv('B3_FONT','HelveticaNeue.ttc'),sz)
page=Image.new('RGB',(1840,2090),'#faf5ed')
draw=ImageDraw.Draw(page)
def label(x,y,t,size,c='#292629'):
    draw.text((x,y),t,font=font(size),fill=c)
label(40,24,'DOT   /   B3',66)
label(1180,53,'DESKTOP BODY     /     CAD STUDY',31)
for i,(n,desc) in enumerate([('closed','01    CLOSED     /     40°'),('open','02    OPEN     /     165° FLAP'),('raised','03    RAISED     /     76°'),('exploded','04    ASSEMBLY     /     32 ITEMS')]):
    p=Path('images',n+'.png')
    im=Image.open(p).convert('RGB')
    im.info.clear()
    im.save(p)
    x=40+890*(i%2)
    y=132+968*(i//2)
    page.paste(im.resize((870,870),Image.Resampling.LANCZOS),(x,y))
    label(x,y+885,desc,32)
page.save('images/B3.png')

