from PIL import Image,ImageDraw,ImageFont
import os
def font(size):
    return ImageFont.truetype(os.getenv('B4_FONT','HelveticaNeue.ttc'),size)
page=Image.new('RGB',(1680,3750),'#f9f5ef')
d=ImageDraw.Draw(page)
d.text((30,22),'DOT    /    B4',font=font(70),fill='#352e2b')
d.text((890,53),'KINEMATIC STUDY     +     THREE AXES',font=font(34),fill='#352e2b')
for i,(file,label) in enumerate(zip(['left','right','low','high','up','down','inside','section'],['01    YAW     −30°','01    YAW     +30°','02    LIFT     43°','02    LIFT     73°','03    PITCH     −14°    /    UP','03    PITCH     +14°    /    DOWN','04    DRIVE TRAIN   /   COVERS REMOVED','05    SECTION    /    Y = 0'])):
    name='images/'+file+'.png'
    im=Image.open(name).convert('RGB')
    im.info.clear()
    im.save(name)
    x,y=30+820*(i%2),144+898*(i//2)
    page.paste(im,(x,y))
    d.text((x,y+810),label,font=font(32),fill='#352e2b')
page.save('images/B4.png')
frames=[]
for i in range(48):
    im=Image.open('.scratch/f%02d.png'%i).convert('RGB')
    im.info.clear()
    d=ImageDraw.Draw(im)
    d.text((15,12),'B4    /    '+['YAW','LIFT','PITCH','ALL'][i//12],font=font(19),fill='#fff6ea')
    frames.append(im)
frames[0].save('images/B4.gif',save_all=True,append_images=frames[1:],duration=150,loop=0)

