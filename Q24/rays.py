from math import tan,radians
import cadquery as c,json
a=c.Assembly.load('optical.step')
p={n:o.obj.located(o.loc) for n,o in a.objects.items() if o.obj is not None}
out=[]
for z in [3,3.5,4,4.2]:
 cone=c.Solid.makeCone(0,65*tan(radians(72.5)),65,(0,79,z),(0,0,1))
 for f in (0,120,165,175,180):
  shapes=[s.rotate((0,106,7.8),(1,106,7.8),-f) if n=='camera_flap' else s for n,s in p.items()]
  out.append([z,f,sum(cone.intersect(s).Volume() for s in shapes),min(cone.distance(s) for s in shapes)])
print(out)
assert out[14][2]<.001 and out[14][3]>.2
# aligned card gauges behind the plate. Not an electronics assembly
lcd=c.Solid.makeCylinder(57.5,17.1,(0,0,-18.1))
board=c.Workplane().box(38,38,1.6).translate((0,79,-12)).val()
assert abs(lcd.distance(board)-2.5)<1e-5
json.dump(out,open('rays.json','w'),indent=2)
