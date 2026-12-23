"""Flat, unsupported optical mock-up. Coordinates in mm, front +Z. No electronics fitted."""
import cadquery as c, csv,json,trimesh
from pathlib import Path
def shaft(r,L,x):return c.Solid.makeCylinder(r,L,(x,106,7.8),(1,0,0))
def block(x,y,z,w,d,h):return c.Workplane().box(w,d,h).translate((x,y,z)).val()
face=c.Workplane().circle(116).circle(45).extrude(4).val().cut(c.Solid.makeCylinder(12,7,(0,79,-1)))
for side in [-1,1]:
 face=face.fuse(block(21*side,106,6,7,8,9),shaft(3.5,7,21*side-3.5))
face=face.cut(shaft(2.1,60,-30)).clean()
flap=shaft(3.3,33,-16.5).fuse(block(0,83.5,6.15,33,45,3.3)).cut(shaft(2.1,60,-30)).clean()
pin=shaft(1.7,58,-29).fuse(shaft(3.2,3,-29)).clean()
parts={'round_mask':face,'camera_flap':flap,'loose_pin':pin}
a=c.Assembly(name='OPTICAL_DRY_ONLY')
Path('stl').mkdir(exist_ok=True)
with open('parts.csv','w') as fp:
 w=csv.writer(fp,lineterminator='\n');w.writerow('name qty volume_ok x y z'.split())
 for n,s in parts.items():
  assert s.isValid() and len(s.Solids())==1
  a.add(s,name=n)
  if n=='loose_pin':s=s.rotate((0,0,0),(1,0,0),90)
  if n=='camera_flap':s=s.rotate((0,0,0),(0,1,0),-90)
  b=s.BoundingBox()
  p='stl/'+n+'.stl';s.translate((-b.xmin,-b.ymin,-b.zmin)).exportStl(p,tolerance=.025,angularTolerance=.08)
  m=trimesh.load(p)
  assert m.is_volume and len(m.split(only_watertight=False))==1
  w.writerow([n,1,True,*m.extents])
a.export('optical.step')
assert len([s for s in c.importers.importStep('optical.step').solids().vals() if s.isValid()])==3
res=[]
for f in range(0,181,2):
 s=flap.rotate((0,106,7.8),(1,106,7.8),-f)
 res.append([f,s.distance(face),s.distance(pin),s.BoundingBox().ymin-43.8])
print('minima',list(map(min,zip(*res))),flush=True)
assert min(min(x[1:]) for x in res)>.3
for i in range(0,81,2):
 assert pin.translate((-i,0,0)).distance(face)>.35
 assert pin.translate((-i,0,0)).distance(flap)>.35
 assert flap.translate((0,0,i)).distance(face)>.45
Path('optical.json').write_text(json.dumps(res,indent=1))

