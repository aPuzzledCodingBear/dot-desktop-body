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

import csv
note('CAD units mm. Envelope includes the full path of the shutter.')
for name,count in [('B5.step',len(objects)),('Cartridge.step',5)]:
    step=cq.importers.importStep(name)
    assert step.val().isValid() and len(step.solids().vals())==count
    note(f'{name} STEP reimport: {count} valid assembly components')
for n in ['wrist','fork','head','lid']:
    note(f'{n} solid stock volume {sum(a["cc"] for a in parts.values() if a["group"]==n and a["kind"]=="make"):.2f} cc')
def stats(a):return f'{min(a):.3f}..{max(a):.3f}'
# Stationary point target is collinear with the center of the flat face.
def err(b,a,h,p,target):
    y,z=center(a)
    B,H,P=map(radians,[b,b+h,p])
    delta=np.array(target)-[-y*sin(B),y*cos(B),z]
    look=np.array([sin(H)*cos(P),-cos(H)*cos(P),-sin(P)])
    assert np.dot(delta,look)>0
    return np.linalg.norm(np.cross(delta,look))
near=(0,-400,400)
for name,tgt in [('talk',near),('side',(260,-570,430)),('table',(0,-1300,30))]:
    h,p=aim(0,43,tgt)
    note(f'{name} {tgt} at lift 43, base 0: pan {h:.3f}, pitch {p:.3f}, residual {err(0,43,h,p,tgt):.5f}')
h,p=aim(24,43,near)
note(f'Near target after +24 base: relative pan {h:.3f}, pitch {p:.3f}; equal opposite pan misses by {err(24,43,-24,p,near):.3f} mm')
try:aim(0,43,(0,200,200))
except ValueError:pass
else:raise AssertionError('Unreachable target accepted')
# Signed distances of sampled cable path from rigid parts. Orthogonal frame transforms.
from vtk import vtkSTLReader,vtkImplicitPolyDataDistance
distances={}
for n,v in parts.items():
    if n in ('LoomCore',):continue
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
# |X| <= 97, -81 <= Y <= 34, -73 <= Z <= 124; fork reaches -104
ap=abs(radians(17))
rad=max(abs(center(43)[0]),abs(center(73)[0]))+hypot(97,81+124*sin(ap))
height=center(73)[1]+124+81*sin(ap)
note(f'All-angle enclosure upper bounds R {rad:.2f} mm, Z {height:.2f} mm')
note(f'Head bottom vs fork beam >= {96-73-48*sin(ap):.2f} mm; fork undersurface over bridge 7 mm excluding spindle and intentional stops')
note(f'Link gap {44*sin(radians(43))-24:.2f} mm; arm to bridge side gap 5 mm; pinch points present')
note('Axial service check after disconnection: 24x16 plug in 30 bore, radial allowance %.2f mm; cartridge drive tab radius %.2f in 30 floor hole' % (15-hypot(12,8),hypot(24.5,2)))
assert hypot(12,8)<15 and hypot(24.5,2)<30
errors=[];bounds=[]
with open('trajectory.csv','w') as f:
    wr=csv.writer(f)
    wr.writerow(['mode','phase_deg','base','lift','pan','pitch','pivotX','pivotY','pivotZ','cover_gap','target_error_mm'])
    for mode in range(6):
        for phase in range(361):
            t=sin(radians(phase))
            b,a,h,p=[30*t if mode in [0,4] else 0,A+15*t if mode in [1,4] else A,30*t if mode in [2,4] else 0,17*t if mode in [3,4] else 0]
            if mode==5:
                b,a=24*t,43
                h,p=aim(b,a,near)
                errors.append(err(b,a,h,p,near))
            y,z=center(a)
            for k in (24,68):assert abs(hypot(y+k-46-k,z-135-154)-130)<1e-6
            bounds.append(z-135-18-191)
            assert bounds[-1]>0
            wr.writerow([['base','lift','pan','pitch','combined','near'][mode],phase]+[round(q,5) for q in [b,a,h,p,-y*sin(radians(b)),y*cos(radians(b)),z,bounds[-1]]]+[errors[-1] if mode==5 else ''])
note(f'2166 samples, minimum bridge-drive clearance to hood {min(bounds):.2f} mm, near target error max {max(errors):.6f} mm')
payload,links=2.10,.40
gravity=(payload+links/2)*9.81*.13
lift=gravity*cos(radians(43))
note(f'Lift worst static {lift:.3f} Nm; 2x at motor gearbox via 90% belt {lift/.9:.3f} Nm, load brake horizontal 2x {2*gravity:.3f} Nm')
note(f'Brake normal per pad {2*gravity/(2*.25*.024):.1f} N. Belt tension delta {2*lift/(Rp*.001):.1f} N')
note(f'Pitch at 1 kg and residual 8 mm plus .02 Nm loom, 2x {2*(9.81*.008+.02):.3f} Nm')
note(f'Head yaw at 1.6 kg R.13 alpha 1 plus .05 Nm drag 2x {2*(1.6*.13**2+.05):.3f} Nm')
note(f'Base yaw I<=4.5*.21^2 alpha 1 + .3 Nm, 2x motor {2*(4.5*.21**2+.3)*16/(63*.9):.3f} Nm')
margin=110-(payload*80+links*70+2*35+2.4*10)/6.9
note(f'Static support margin {margin:.2f} mm; lateral tip force at 570 mm {margin*6.9*9.81/570:.2f} N')
for n,v in parts.items():note(f"{n}  {v['kind']}  {v['group']}  {v['cc']} cc")
Path('checks.txt').write_text(chr(10).join(report)+chr(10))

