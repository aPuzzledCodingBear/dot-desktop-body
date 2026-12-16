"""Compose unaltered CAD views and overlay engineering callouts."""
from PIL import Image,ImageDraw,ImageFont
from motion import *
import os
ink='#27272c'
brick='#bf481e'
paper='#f7f4eb'
def ft(n):return ImageFont.truetype(os.getenv('B5_FONT','HelveticaNeue.ttc'),n)
def sheet(w,h,title,caption):
    global page,d
    page=Image.new('RGB',(w,h),paper)
    d=ImageDraw.Draw(page)
    d.text((36,23),title,font=ft(58),fill=ink)
    d.text((40,108),caption,font=ft(30),fill=brick)
def label(x,y,t,sz=31,c=ink):d.text((x,y),t,font=ft(sz),fill=c)
names='baseL baseR low high panL panR up down covered inside baseCut headCut'.split()
labels=['01    BASE    −30°','01    BASE    +30°','02    LIFT    43°','02    LIFT    73°','03    HEAD ONLY    −30°','03    HEAD ONLY    +30°','04    PITCH    −17°','04    PITCH    +17°','05    SHUTTER CLOSED','06    DRIVE TRAIN','07    BASE SECTION','08    HEAD SECTION']
sheet(2230,2060,'DOT   /   B5      Four-axis mechanism','Single-axis comparisons   /   58° neutral lift   /   Separate section scales')
for i,n in enumerate(names):
    file='images/'+n+'.png'
    im=Image.open(file).convert('RGB')
    im.info.clear()
    im.save(file)
    x,y=35+545*(i%4),180+625*(i//4)
    page.paste(im.resize((525,525),Image.Resampling.LANCZOS),(x,y))
    label(x,y+540,labels[i],28)
page.save('images/B5.png')
sheet(1880,1920,'DOT   /   B5      Axial sections','Dimensions in mm    /    Cut planes pass through the two vertical axes    /    Bearing seats shown nominal')
for top in [False,True]:
    y=174+860*top
    zc= -20 if top else 60
    scale=800/(310 if top else 287)
    page.paste(Image.open('images/'+('headCut' if top else 'baseCut')+'.png'),(40,y))
    label(888,y+18,('B   /   Pan, then pitch' if top else 'A   /   Offset base drive'),46)
    rows=([(71,0,'6804   /   bilateral pitch support'),(45,0,'XC330   /   body reacts against fork'),(-88,-40,'Rotating fork   /   194 overall'),(0,-100,'Pan beam   /   8 thick'),(16,-116,'6805   /   vertical journal'),(0,-140,'XC330   /   bridge mounted')] if top else [(37,99,'126T   /   Ø44 signal passage'),(-46,83,'6816   /   80 × 100 × 10'),(79,97,'32T   /   D8 at X = 79'),(79,43,'PG27   /   fixed chassis'),(-15,50,'Removable keyed cable guide'),(20,3,'Ø80 service flange   /   extract down')])
    for j,(x,z,t) in enumerate(rows):
        px,py=round(440+x*scale),round(y+400-(z-zc)*scale)
        d.ellipse((px-18,py-18,px+18,py+18),fill=brick,outline='white',width=2)
        d.text((px,py),str(j+1),font=ft(24),anchor='mm',fill='white')
        label(890,y+133+j*92,str(j+1).zfill(2),30,brick)
        label(960,y+130+j*92,t,32)
    label(890,y+700,'Horn drilling and retention pending fit test' if top else 'Wired insert fitted   /   no continuous rotation',28,brick)
page.save('images/sections.png')
sheet(1580,1340,'DOT   /   B5      Near-field tracking','Plan view   /   lift 43°   /   target (0, −400, 400)   /   pivot changes position')
for i,yaw in enumerate([-24,0,24]):
    x=280+510*i
    h,p=aim(yaw,43,(0,-400,400))
    y,z=center(43)
    X=x-1.78*y*sin(radians(yaw))
    Y0=370+1.78*y*cos(radians(yaw))
    d.ellipse((x-190,180,x+190,560),outline='#aaa297',width=3)
    d.line((x,370,X,Y0),width=10,fill=ink)
    d.line((X,Y0,X,1082),fill='#aaa297',width=3)
    d.line((X,Y0,x,1082),fill=brick,width=4)
    for a,b in [(x,370),(X,Y0),(x,1082)]:d.ellipse((a-10,b-10,a+10,b+10),fill=ink)
    label(x-140,1130,'Base    %+d°'%yaw)
    label(x-140,1180,'Head    %+.2f°'%h,34,brick)
    label(x-140,1235,'Pitch    %+.2f°'%p)
page.save('images/target.png')
frames=[]
for i in range(96):
    im=Image.open('.scratch/f%02d.png'%i).convert('RGB')
    im.info.clear()
    d=ImageDraw.Draw(im)
    d.text((12,10),'B5   /   '+['BASE','LIFT','HEAD PAN','PITCH','COMBINED','FIXED TARGET'][i//16],font=ft(18),fill='white')
    frames.append(im.quantize(colors=96,dither=Image.Dither.NONE))
frames[0].save('images/B5.gif',save_all=True,append_images=frames[1:],duration=130,loop=0)

