"""Load-path geometry against supplied compact-capture STEP. Reference only."""
import cadquery as cq,sys,json,itertools,math
from pathlib import Path
from math import radians as rad,sin,cos,hypot
from itertools import product
A=cq.Assembly.load(sys.argv[1])
B={n:o.obj.located(o.loc) for n,o in A.objects.items() if o.obj is not None}
F="FRONT_YOKE_WITH_COAXIAL_ARMS";N="J10_Neck_yoke";D="DECK_TWIN_CATCH_WITH_ACTUATOR_CRADLE";O="OEM_PADDED_ENVELOPE_NOT_PRINT"
Y=38-78*cos(rad(55)); Z=205+78*sin(rad(55))
def box(x,y,z,w,d,h):return cq.Workplane().box(w,d,h).translate((x,y,z)).val()
def rot(s,p,a,i=0):
 return s.rotate(p,tuple(v+(i==j) for j,v in enumerate(p)),a) if a else s
def act(l):
 y=46-45*cos(rad(l));z=29+45*sin(rad(l));d=hypot(y,z)
 w=cq.Workplane(cq.Plane(origin=(0,-32,76),xDir=(1,0,0),normal=(0,y/d,z/d)))
 return w.workplane(offset=-4.5).rect(17,17).extrude(d+9).val().fuse(w.workplane(offset=-13.5).rect(16,21.2).extrude(62).val()).clean()
def group(n):
 if n==O:return 'ram'
 if n in [N,'L','R'] or n.startswith(('J12_','J13_','K13_','K_Pitch_XC330_housing','K_Pan_XC330_horn')):return 'neck'
 if n.startswith(('K12_','01_','04_','05_','06_','07_UVC','Smile','K17_','K11_','K_Pitch_XC330_horn','09_Shutter')):return 'head'
 if n.startswith('10_Shutter'):return 'lid'
 if n.startswith(('J05_', 'K10_','K_Pan_XC330_housing','J07_Pivot_T','J08_Cross_key_T')):return 'wrist'
 if n.startswith('J06_'):return 'rear'
 if n.startswith('K06_') or n in (F,'beam','K05_Lift_hex_drive','K07_Lift_drive_keeper'):return 'front'
 if n.startswith(('J01_', 'K_Yaw_PG27','K02_Base_floor','K14_','K15_','K16_','K_Speaker','K_USB','K_DM332T','frame')):return 'fixed'
 if n=='K01_Yaw_D8_Pinion':return 'pinion'
 return 'deck'
def move(n,s,l,y=0,a=0,p=0,f=0):
 g=group(n)
 if g=='ram':s=act(l)
 if g=='lid':s=rot(s,(0,Y-52,Z+95),-f)
 if g in ('head','lid'):s=rot(s,(0,Y,Z),p)
 if g in ('neck','head','lid'):s=rot(s,(0,Y,Z),a,2)
 if g in ('neck','head','lid','wrist'):s=s.translate((0,38-78*cos(rad(l))-Y,205+78*sin(rad(l))-Z))
 if g in ('front','rear'):s=rot(s,(0,14 if g=='front' else 62,105),55-l)
 if g=='fixed':return s
 if g=='pinion':return rot(s,(0,-48,0),-3*y,2)
 return rot(s,(0,0,0),y,2)
def bb(s):
 b=s.BoundingBox()
 return [b.xmin,b.ymin,b.zmin,b.xmax,b.ymax,b.zmax]
def overlap(a,b):return all(min(a[i+3],b[i+3])-max(a[i],b[i])>1e-5 for i in range(3))
def inter(s,t):
 if not overlap(bb(s),bb(t)):return 0.
 return s.intersect(t).Volume()
def wing(k):return box(k*116,Y,220,54,29,20)
def frame(k):
 # Open shelf following projected arc footprint. Clamping boundary at z=-92.8.
 return box(k*174,-7,78.6,34,146,342.8).fuse(box(k*149,-7,179,66,146,32)).clean()
if len(sys.argv)>2:
 cam=cq.Assembly.load(sys.argv[2])
 for new,n in zip(['cowl','back','gate','flip_shutter_closed','shutter_pin','Waveshare_14121_simplified_envelope','LCD_27478_simplified_envelope'],['01_Cowl','01_Back','06_CameraGate','10_Shutter','09_ShutterPin_DRY','07_UVC','05_LCD']):
  o=cam.objects[new];B[n]=o.obj.located(o.loc).translate((0,Y-8,Z))
 from base import base
 B['J01_Base']=base.val()
 ext=box(0,7,135,146,15,16).fuse(box(0,9.5,135.5,102,20,20)).clean()
 # 17 mm central depth addition within the link ends, only if clear.
 wings=[wing(-1),wing(1)]
 for n,s in [(F,ext),(N,wings[0]),(N,wings[1])]:
  B[n]=B[n].fuse(s).clean()
  print(n,B[n].isValid(),len(B[n].Solids()),B[n].Volume())
  assert B[n].isValid() and len(B[n].Solids())==1
 for i in [-1,1]:B['frame'+str(i)]=frame(i)
else:
 assert len(B)==67 and F in B and N in B and all(v.isValid() for v in B.values())
# Reuse exact relative transforms across common yaw, lift translations and pan.
from itertools import combinations
cache=set();clashes=[];checks=0
def scan(c,focus=None):
 global checks
 l,y,a,p,f=c
 paths={'fixed':[],'deck':[y],'pinion':[(-3*y,'pin')],'front':[y,('f',l)],'rear':[y,('r',l)],'wrist':[y,l],'neck':[y,l,a],'head':[y,l,a,p],'lid':[y,l,a,p,f],'ram':[y,('ram',l)]}
 shapes={n:move(n,s,*c) for n,s in B.items()}
 bounds={n:bb(s) for n,s in shapes.items()}
 for n,m in combinations(shapes,2):
  if focus and not (n in focus or m in focus):continue
  if focus and not ({n,m}&{F,O} or ({n,m}&{N,'frame-1','frame1'} and (group(n)=='front' or group(m)=='front' or group(m)=='rear' or group(n)=='rear'))):continue
  if not overlap(bounds[n],bounds[m]):continue
  x,z=paths[group(n)][:],paths[group(m)][:]
  while x and z and x[0]==z[0]:x.pop(0);z.pop(0)
  key=(n,m,tuple(x),tuple(z))
  if key in cache:continue
  cache.add(key); checks+=1
  v=shapes[n].intersect(shapes[m]).Volume()
  if v>.015:
   if len(clashes)<15:print('hit',n,m,c,round(v,3),flush=True)
   clashes.append([n,m,c,v])
if __name__=='__main__':
 cases=list(product([51,55,59],[-12,0,12],[-6,0,6],[-4,0,4],[0,60]))
 for j,c in enumerate(cases):
  scan(c)
  if j%27==0:print(j,checks,len(clashes),flush=True)
 for i in range(65):scan((51+i/8,0,0,0,0),{F,N,D,O,'frame1','frame-1'})
 print('DONE',checks,len(clashes))
 Path('scan.json').write_text(json.dumps(dict(grid=len(cases),lift=65,checks=checks,clashes=clashes),indent=1))

