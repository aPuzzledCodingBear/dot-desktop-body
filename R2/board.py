from PIL import Image,ImageDraw,ImageFont
import os
from pathlib import Path
font=os.environ.get('CJK_FONT','Hiragino Sans GB.ttc')
page=Image.new('RGB',(2240,1540),'#f5f5f1')
d=ImageDraw.Draw(page)
ink='#182e43'
def label(x,y,t,size=30,c=ink):
    d.text((x,y),t,font=ImageFont.truetype(font,size),fill=c,anchor='lt')
def place(name,rect):
    im=Image.open('.scratch/'+name+'.png').convert('RGBA')
    im=im.crop(im.getbbox())
    x,y,w,h=rect
    im.thumbnail((w,h),Image.Resampling.LANCZOS)
    page.paste(im,(x+(w-im.width)//2,y+(h-im.height)//2),im)
label(72,60,'DOT    /    B5–R2',34,'#167987')
label(72,125,'四轴桌面机身    制造分件与制动桥',57)
label(1730,73,'DESIGN   REVIEW     /    02',27)
label(1730,131,'设计复核稿   ·   禁加工通电',31,'#b34c24')
d.line((72,229,2168,229),fill='#97aaa9',width=2)
place('layout',(65,276,810,1020))
label(100,1348,'01    四轴机构   /   隐去肩部外罩',34)
label(100,1420,'底座回转    ·    平行臂抬升    ·    头转    ·    俯仰',26)
d.rounded_rectangle((919,270,2170,1130),35,'#e3eaeb')
place('detail',(950,290,1195,695))
label(975,996,'02    肩轴局部   /   移除近侧支座与臂以显示接口',32)
label(975,1058,'橙色仅表示预留空间。金属桥板未开制动器安装孔。',28,'#974326')
for i,(color,title,small) in enumerate([('#f4d397','PLA 外观件','P1S 自打'),('#258f9e','金属打印','承力件及接口坯'),('#34455f','标准件与功能件','含精密轴、光学板与电气件'),('#ff6527','未定制动模块','待厂图、动态数据及防坠验证')]):
    x,y=940+i%2*617,1195+i//2*150
    d.rounded_rectangle((x,y,x+44,y+76),9,color)
    label(x+68,y,title,34)
    label(x+68,y+53,small,25,'#4b6571')
page.save('images/Dot-R2-map.png')
im=Image.open('images/Dot-R2.png').convert('RGB')
im.info.clear()
im.save('images/Dot-R2.png')
