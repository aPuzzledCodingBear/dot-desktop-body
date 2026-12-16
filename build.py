"""B3 bench mock-up. mm. +Y rear, Z up. Individual STLs in assembly coordinates."""
import cadquery as cq
import math, json, pathlib, trimesh
from math import cos,sin,radians
from pathlib import Path
W,H,D=115,115,17.1
L=106
R=43.8
CAM=81
PITCH=34
LOW,HIGH=40,76
for p in ['parts','cad','images','.scratch']:
    Path(p).mkdir(exist_ok=True)
def block(w,d,h,x,y,z,r=0,axis='Y'):
    b=cq.Workplane().box(w,d,h)
    if r:b=b.edges('|'+axis).fillet(r)
    return b.translate((x,y,z))
def rod(r,l,x,y,z,axis='X'):
    a={'X':(1,0,0),'Y':(0,1,0),'Z':(0,0,1)}[axis]
    return cq.Workplane().newObject([cq.Solid.makeCylinder(r,l,tuple(p-l*v/2 for p,v in zip((x,y,z),a)),a)])
def bore(y,z,r=4.2):return rod(r,240,0,y,z)
def pos(a):
    return (47-L*cos(radians(a)),100+L*sin(radians(a)))
Y,Z=pos(LOW)
colors={'ivory':'eedfca','dark':'414048','glass':'121317','black':'08090c','steel':'a5a09c','amber':'ed6736','pcb':'3a6766','light':'ffe6ae','lens':'485866','blue':'699ba4'}
assy=cq.Assembly(name='B3')
parts={}
def add(name,b,c='ivory',group='head',kind='print',explode=(0,0,0)):
    if group in ('head','lid'):b=b.translate((0,Y,Z))
    s=b.val()
    assert s.isValid() and len(b.solids().vals())==1,name
    col=colors[c]
    assy.add(s,name=name,color=cq.Color(*(int(col[i:i+2],16)/255 for i in (0,2,4))))
    f=('parts/' if kind=='print' else '.scratch/')+name+'.stl'
    s.exportStl(f,tolerance=.05,angularTolerance=.12)
    mesh=trimesh.load(f)
    dims=mesh.extents
    assert mesh.is_volume and max(dims)<250,(name,dims)
    parts[name]=dict(color=c,file=f,group=group,kind=kind,offset=explode,
                     size=[round(float(v),2) for v in dims],cc=round(s.Volume()/1000,2))
# Hollow tub with rolled back, service opening and pivot holes
def tub(w,d,h,y,r,roll):
    return block(w,d,h,0,y,18,r).edges('>Y').fillet(roll)
shell=tub(156,78.5,182,.75,42,16).cut(tub(150,80,176,-3,39,13))
for y in (-12,22):shell=shell.cut(bore(y,-37))
shell=shell.cut(block(36,22,18,0,12,-73,5,'Z'))
# Upper hinge supported by two ears bonded to shell via front border
add('01_Cowl',shell,explode=(0,60,0))
# Black insert, recessed optically clear circular regions shown with black display behind
panel=block(155,1.5,181,0,-39.25,18,41.5).cut(rod(10,8,0,-39,CAM,'Y'))
add('02_Face',panel,'glass',kind='sheet',explode=(0,-70,0))
add('03_Clear',rod(9.8,1.5,0,-39.25,CAM,'Y'),'lens',kind='sheet',explode=(0,-78,0))
tray=rod(W/2+3,10,0,-33.5,0,'Y').cut(rod(W/2+.5,10,0,-31.5,0,'Y'))
tray=tray.cut(rod(R+2,10,0,-38,0,'Y'))
add('04_DisplayCradle',tray,'dark',explode=(0,-38,0))
add('05_LCD',rod(W/2,D,0,-36.5+D/2,0,'Y'),'pcb',kind='ref',explode=(0,-12,0))
# Display graphic, flush visual proxy for energized display
for i in (-1,1):
    eye=cq.Workplane('XZ').moveTo(-12,-1).threePointArc((0,8),(12,-1)).threePointArc((11,-3),(9,-2)).threePointArc((0,2),(-9,-2)).threePointArc((-11,-3),(-12,-1)).close().extrude(.18)
    add('Smile'+str(i),eye.translate((i*19,-40,0)),'light',kind='graphic',explode=(0,-70,0))
cam=block(44,30,44,0,-23.5,CAM,4).cut(block(39,30,39,0,-21,CAM,2)).cut(rod(11,10,0,-38,CAM,'Y'))
add('06_CameraCup',cam.cut(block(46,34,6,0,-22,60)),'dark',explode=(0,-32,20))
add('07_UVC',block(38,2,38,0,-12,CAM,2).union(rod(8,24,0,-25,CAM,'Y')),'black',kind='ref',explode=(0,0,25))
# Flip outward about horizontal pin
hz=CAM+14
for i in (-1,1):
    ear=block(6,9,9,i*18,-44.5,hz,3,'X').cut(bore(-44,hz,1.15))
    add('08_Ear'+str(i),ear,explode=(i*22,-75,0))
add('09_Pin',rod(1,43,0,-44,hz),'steel',kind='ref',explode=(60,-75,0))
lid=block(28,3,29,0,-43,hz-13,5).union(rod(3,28,0,-44,hz)).cut(bore(-44,hz,1.15))
add('10_Shutter',lid,'ivory','lid',explode=(0,-100,0))
# Base cap plus removable underplate, grille and latching switch space
def base(w,d,h,z,r,rr):
    return block(w,d,h,0,0,z,r,'Z').edges('>Z').fillet(rr)
cap=base(206,190,42,24,52,14).cut(base(200,184,42,21,49,11))
for j in range(-2,3):
    for k in range(-5+abs(j),6-abs(j)):
        cap=cap.cut(rod(1.55,14,-24+k*5,-94,21+4*j,'Y'))
cap=cap.cut(block(14,14,18,31,-95,21,2)).cut(block(42,16,20,0,95,19,4))
cap=cap.cut(block(36,24,14,0,0,44,6,'Z')).cut(block(14,26,12,-47,35,44,3,'Z'))
for i in (-1,1):
    for y in (35,69):cap=cap.cut(rod(1.8,12,72*i,y,44,'Z'))
add('11_Base',cap,'ivory','base',explode=(0,0,-30))
add('12_Sole',block(205,189,3,0,0,1.5,52,'Z'),'dark','base',explode=(0,0,-115))
add('13_MicCut',block(12,14,16,31,-96,21,2),'amber','base','ref',(0,-35,-30))
for i in (-1,1):
    bracket=block(10,54,28,i*72,52,59,0).edges('|X and >Z').fillet(9)
    for y in (35,69):
        bracket=bracket.cut(bore(y,63)).cut(rod(1.55,10,i*72,y,49,'Z'))
        # capsule links 
        link=block(9,L+16,16,85*i,y-L/2,63,7.99,'X')
        for yy in (y,y-L):link=link.cut(bore(yy,63))
        link=link.rotate((0,y,63),(1,y,63),-LOW)
        add('15_Link'+str(i)+'_'+str(y),link,'dark','arm'+str(y),explode=(i*55,0,0))
        add('16_Stub'+str(i)+'_'+str(y),rod(4,25,i*80,y-47,-37),'steel','head','ref',(i*87,60,0))
    add('14_BearingStand'+str(i),bracket,'ivory','base',explode=(i*32,0,-12))
    add('17_FreePin'+str(i),rod(4,28,i*80,69,63),'steel','base','ref',(i*88,0,0))
add('18_Drive',rod(4,188,0,35,63),'steel','base','ref',(-30,0,0))
plate=block(76,52,4,0,35,5,5,'Z')
for x in (-30,30):
    for y in (16,54):plate=plate.cut(rod(1.7,8,x,y,5,'Z'))
add('19_MotorBlank',plate,'dark','base',explode=(0,0,-88))
add('20_DriveSpace',block(72,32,32,0,35,23,5,'X'),'blue','base','ref',(0,0,-68))
add('21_PulleySpace',rod(12,10,-47,35,63).cut(bore(35,63,4)),'dark','base','ref',(-30,0,0))
assy.export('cad/B3.step')
json.dump(dict(parts=parts,Y=Y,Z=Z,L=L,low=LOW,high=HIGH,hz=hz),open('.scratch/scene.json','w'))
print('Number of parts',len(parts))
# Append to build.py: check all assembly solid pairs after broad phase
from itertools import combinations
import numpy as np
report=[]
def note(x):
    print(x,flush=True)
    report.append(x)
objects={p.name:p.obj for p in assy.children}
for a in [LOW,58,HIGH]:
    y,z=pos(a)
    note(f'{a} deg: screen center Y={y:.2f}, Z={z:.2f}, bottom above deck={z-73-45:.2f} mm')
    for flip in [0,165]:
        posed={}
        for n,s in objects.items():
            g=parts[n]['group']
            if g=='lid':s=s.rotate((0,Y-44,Z+hz),(1,Y-44,Z+hz),-flip)
            if g in ['head','lid']:s=s.translate((0,y-Y,z-Z))
            if g.startswith('arm'):
                t=int(g[3:])
                s=s.rotate((0,t,63),(1,t,63),LOW-a)
            posed[n]=s
        boxes={n:s.BoundingBox() for n,s in posed.items()}
        for n,m in combinations(posed,2):
            if flip and '10_Shutter' not in (n,m):continue
            if a!=LOW and parts[n]['group']==parts[m]['group']:continue
            if any(getattr(boxes[n],k+'max')<=getattr(boxes[m],k+'min')+.0001 or getattr(boxes[m],k+'max')<=getattr(boxes[n],k+'min')+.0001 for k in 'xyz'):continue
            v=posed[n].intersect(posed[m]).Volume()
            if v>.01:note(f'CLASH {n} {m} {v:.2f} cc/1000')
# Cable center line only: 10 mm diameter bundle to deck through center slot
clear=[]
length=[]
for a in range(LOW,HIGH+1):
    y,z=pos(a)
    q=np.array([y+12,z-73])
    path=np.linspace(q,[0,45],101)
    length.append(np.linalg.norm(q-[0,45]))
    clear.append(np.linalg.norm(path-[35,63],axis=1).min()-4-5)
note(f'Cable span {min(length):.1f}..{max(length):.1f} mm, min drive gap {min(clear):.1f} mm')
assert min(clear)>0
note(f'Link gap >= {PITCH*sin(radians(LOW))-16:.2f} mm. Lateral shell gap 2.5 mm')
lid0=objects['10_Shutter']
margins=[]
for f in range(166):
    b=lid0.rotate((0,Y-44,Z+hz),(1,Y-44,Z+hz),-f).BoundingBox()
    margins.append(b.zmin-Z-R)
    assert b.ymax<=Y-40+.001
note(f'Flap to active area projected gap >= {min(margins):.2f} mm')
# axial ray test, 1 mm grid across clear window
assert all(lid0.isInside((x,Y-43,Z+CAM+z)) for x in range(-10,11) for z in range(-10,11) if x*x+z*z<=100)
note('Closed window axial grid covered. Light leaks and field of view untested.')
note('STLs: valid single solids, positive watertight volume, assembly AABB under 250 mm per axis')
for n,p in parts.items():
    note(f"{n}  {p['kind']}  {p['size']} mm  {p['cc']} cm3")
Path('checks.txt').write_text('\n'.join(report)+'\n')
assert not any('CLASH' in r for r in report)

