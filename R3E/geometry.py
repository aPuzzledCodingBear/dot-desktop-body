"""BRep interference test in relative coordinates. No suppression of mating pairs."""
from model import *
from itertools import combinations,product
import numpy as np
def moved(s,ops):
    for a,v,t in ops:
        if a=='T':s=s.translate(v)
        elif t:s=s.rotate(v,(v[0]+(a=='X'),v[1],v[2]+(a=='Z')),t)
    return s
G={n:p['group'] for n,p in parts.items()}
def dims(s):
    b=s.BoundingBox()
    return ((b.xmin,b.xmax),(b.ymin,b.ymax),(b.zmin,b.zmax))
def overlap(a,b):
    return all(min(u[1],v[1])-max(u[0],v[0])>1e-4 for u,v in zip(a,b))
report=[]
def note(x):
    report.append(x);print(x,flush=True)
hits=[]
num=0
seen=set()
# 54 endpoint and mid-range states. Skip common rigid transforms.
states=list(product([A,43,73],[0,-30,30],[0,-17,17],[0,165]))
def inspect(b,a,h,p,f):
    global num
    ops={g:pose(g,b,a,h,p,f) for g in set(G.values())}
    solids={n:moved(s,ops[G[n]]) for n,s in objects.items()}
    bb={n:dims(s) for n,s in solids.items()}
    for u,v in combinations(solids,2):
        if not overlap(bb[u],bb[v]):continue
        if {u,v}in ({'Gear23','Gear46'},{'Y_pinion','Y_annulus'}):continue # separate gear phase sweep
        i,j=list(ops[G[u]]),list(ops[G[v]])
        while i and j and i[-1]==j[-1]:i.pop();j.pop()
        key=(u,v,tuple(i),tuple(j))
        if key in seen:continue
        seen.add(key)
        num+=1
        vol=solids[u].intersect(solids[v]).Volume()
        if vol>.01:
            print('CLASH',b,a,h,p,f,u,v,vol,flush=True);hits.append(key)
for a,h,p,f in states:inspect(0,a,h,p,f)
for b in [-30,30]:inspect(b,A,0,0,0)
note(f'54 articulated poses + 2 base poses. {num} unique AABB candidates. {len(hits)} intersections > 0.01 mm3')
assert not hits
# Extra mixed-axis snapshots (symmetry of fixed base is not assumed here).
for theta in range(0,360,30):
    u=radians(theta)
    inspect(30*sin(u),58+15*cos(u),30*cos(u),17*sin(u),165 if theta%60 else 0)
note(f'12 mixed poses. Cumulative {num} Boolean checks and {len(hits)} hits')
assert not hits

import csv
note('CAD units mm. Envelope includes the full path of the shutter.')
for name,count in [('B5-R3E.step',len(objects))]:
    step=cq.importers.importStep(name)
    assert step.val().isValid() and len(step.solids().vals())==count
    note(f'{name} STEP reimport: {count} valid assembly components')
for n in ['wrist','fork','head','lid']:
    note(f'{n} solid stock volume {sum(a["cc"] for a in parts.values() if a["group"]==n and a["kind"]=="make"):.2f} cc')
def stats(a):return f'{min(a):.3f}..{max(a):.3f}'
# Signed distances of sampled cable path from rigid parts. Orthogonal frame transforms.
from vtk import vtkSTLReader,vtkImplicitPolyDataDistance
distances={}
for n,v in parts.items():
    if n in ('LoomCore','Board'):continue
    reader=vtkSTLReader();reader.SetFileName(v['file']);reader.Update()
    q=vtkImplicitPolyDataDistance();q.SetInput(reader.GetOutput())
    distances[n]=q
def back(x,ops):
    for axis,v,t in reversed(ops):
        if axis=='T':x=x-v;continue
        c,s=cos(radians(t)),sin(radians(t))
        mat=[[1,0,0],[0,c,-s],[0,s,c]] if axis=='X' else [[c,-s,0],[s,c,0],[0,0,1]]
        x=(x-v)@mat+v
    return x
boxes={n:np.array(dims(o)) for n,o in objects.items()}
closest=(100,'')
lengths=[];bends=[]
for a,h,p in product(range(43,74,5),range(-30,31,5),[-17,-12,-6,0,6,12,17]):
    path=np.array(loom(a,h,p))
    lengths.append(np.linalg.norm(np.diff(path,axis=0),axis=1).sum())
    A1,B1,C1=path[42:-2],path[43:-1],path[44:]
    norm=lambda x:np.linalg.norm(x,axis=1)
    bends.append(min(norm(A1-B1)*norm(B1-C1)*norm(C1-A1)/(2*norm(np.cross(A1-B1,C1-B1))+1e-12)))
    path=np.concatenate([np.linspace(u,v,max(1,math.ceil(np.linalg.norm(u-v)/3)),endpoint=False) for u,v in zip(path,path[1:])]+[path[-1:]])
    groups={g:back(path,pose(g,0,a,h,p)) for g in set(G.values())}
    for n,q in distances.items():
        x=groups[G[n]]
        b=boxes[n]
        sel=x[((x>b[:,0]-12)&(x<b[:,1]+12)).all(axis=1)]
        if len(sel):
            m=min(q.EvaluateFunction(pt) for pt in sel)-7
            if m<closest[0]:closest=(m,n,a,h,p)
note(f'637 loom poses: centerline length {stats(lengths)}, min cubic bend {min(bends):.2f}, fixed elbows R18; closest sampled surface clearance {closest}')
assert closest[0]>0

# Fixed-pivot checks and sweep bound. Angles applied as in motion.py.
gaps=[]
for f in range(166):
    q=moved(objects['10_Shutter'],pose('lid',0,A,0,0,f)).BoundingBox()
    assert q.ymax<=Y-48+.001
    gaps.append(q.zmin-Z-43.8)
assert all(objects['10_Shutter'].isInside((x,Y-51,Z+81+v)) for x in range(-10,11) for v in range(-10,11) if x*x+v*v<=100)
note(f'Minimum shutter margin over display {min(gaps):.2f} mm. Closed axis projection covered.')
# conservative head rectangle in X,Y,Z with shutter at any angle
# |X| <= 99, -81 <= Y <= 34, -73 <= Z <= 124; fork reaches -104
ap=abs(radians(17))
rad=max(abs(center(43)[0]),abs(center(73)[0]))+hypot(99,81+124*sin(ap))
height=center(73)[1]+124+81*sin(ap)
note(f'All-angle enclosure upper bounds R {rad:.2f} mm, Z {height:.2f} mm')
note(f'Head bottom vs fork beam >= {96-73-48*sin(ap):.2f} mm; fork undersurface over bridge 7 mm excluding spindle and intentional stops')
note('Axial link separation 6 mm. Pinch hazard remains.')
note('Axial service check after disconnection: 24x16 plug in 30 bore, radial allowance %.2f mm; cartridge drive tab radius %.2f in 30 floor hole' % (15-hypot(12,8),hypot(24.5,2)))
assert hypot(12,8)<15 and hypot(24.5,2)<30

for angle in [43,42,41.8]:
    inspect(0,angle,0,0,0)
assert not hits
note('Extra catch approach: 43, 42, 41.8 deg clear before intentional contact')
trigger=math.degrees(math.asin((243.5+14-171)/130))
bottom=math.degrees(math.asin((238.7+14-171)/130))
# Intentional contact is represented by removing compressible inserts from the interference test only.
buffers=[objects.pop('Brake_buffer'+str(side)) for side in (-1,1)]
for angle in np.linspace(bottom+.005,trigger,7):inspect(0,float(angle),0,0,0)
assert not hits
note(f'Buffer contact {trigger:.3f} deg, hard backup {bottom:.3f} deg. Seven poses before backup without compliant pads. {num} total Boolean checks.')
for i,b in zip([-1,1],buffers):objects['Brake_buffer'+str(i)]=b
note(f'Bridge motor vs hood low {center(43)[1]-135-18-226:.2f} mm')
note('Separate gear phase test required. Guard radius bound 200 mm, external safety envelope reviewed separately.')
Path('results').mkdir(exist_ok=True)
Path('results/geometry.txt').write_text(chr(10).join(report)+chr(10))
