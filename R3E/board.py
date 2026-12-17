"""Composite camera projections exported by render.py."""
from PIL import Image,ImageFont,ImageDraw
import json,os
data=json.load(open('.scratch/axes.json'))
im=Image.new('RGB',(2520,2240),'#e6ebea')
d=ImageDraw.Draw(im)
def label(x,y,s,size=32,col='#142f40',anchor='lm'):
    d.text((x,y),s,font=ImageFont.truetype(os.getenv('CJK_FONT','Hiragino Sans GB.ttc'),size),fill=col,anchor=anchor)
label(60,78,'点仔   /   R3E     四轴运动复核',58)
label(2460,80,'同一机位   ·   仅改变标注轴   ·   角度相对各自安装座',32,anchor='rm')
colors=['#146eb0','#cc5121','#007d6e','#943b92']
for j,(mode,title,desc,k) in enumerate([
 ('ref','基准姿态','底座 0°    肩 58°    头转 0°    俯仰 0°',-1),
 ('low','低位   /   43°','俯仰中心高度 394.7 mm',1),
 ('high','高位   /   73°','较低位升高 35.7 mm，后移 57.1 mm',1),
 ('base','底座偏航   /   -30°','肩座、双臂与头部整体转动',0),
 ('head','头部偏航   /   +30°','肩座与双臂保持基准位置',2),
 ('pitch','屏幕俯仰   /   -17°','绕头部横轴抬头，镜头随屏幕转动',3)]):
    x=42+j%3*820;y=147+j//3*929
    d.rounded_rectangle((x,y,x+798,y+908),28,'#fafbfa')
    label(x+30,y+53,'0'+str(j+1)+'    '+title,39,colors[k] if k>=0 else '#142f40')
    label(x+30,y+110,desc,29)
    pic=Image.open('.scratch/'+mode+'.png').convert('RGBA').resize((792,766),Image.Resampling.LANCZOS)
    im.paste(pic,(x+3,y+139),pic)
    for i,(a,b) in enumerate(data[mode]['axes']):
        if k not in [-1,i]:continue
        def pt(t):
            return x+3+.88*(a[0]+t*(b[0]-a[0])),y+139+.88*(a[1]+t*(b[1]-a[1]))
        for r in range(15):
            for w,c in [(7,'white'),(4,colors[i])]:d.line((pt(r/15),pt((r+.62)/15)),c,w)
        xx,yy=pt(1 if i in [1,2,3] else 0)
        d.rounded_rectangle((xx-30,yy-22,xx+30,yy+22),10,colors[i])
        label(xx,yy,['Z1','X2','Z3','X4'][i],27,'white','mm')
label(60,2055,'Z1  底座 ±30°      /      X2  平行臂 43° 至 73°      /      Z3  头转 ±30°      /      X4  俯仰 ±17°',34)
label(60,2123,'HDMI 传输圆屏图像      ·      头转与俯仰舵机各用独立 ID，经 TTL 总线控制      ·      图中省略夹桌板及外部试验围挡',31)
label(60,2187,'透明侧板仅作局部护板。全行程防夹与独立防坠尚未验证，禁止通电。',34,'#a33b18')
im.save('images/motion.png')
