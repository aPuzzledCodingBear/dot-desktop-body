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
states=list(product([0,-30,30],[A,43,73],[0,-14,14],[0,165]))
# yaw cancels within the turntable assembly
for yaw,a,p,f in states:
    if yaw and (p or f or a!=A):continue
    solids={n:moved(s,pose(G[n],yaw,a,p,f)) for n,s in objects.items() if G[n]!='flex' or (not a-A and not p)}
    bb={n:dims(s) for n,s in solids.items()}
    for u,v in combinations(solids,2):
        if not overlap(bb[u],bb[v]):continue
        groups={G[u],G[v]}
        if yaw and 'fixed' not in groups:continue
        key=(u,v,yaw,a if len(groups)>1 and not groups<={'head','lid','wrist'} else 0,p if groups&{'head','lid'} and not groups<={'head','lid'} else 0,f if 'lid' in groups and len(groups)>1 else 0)
        if key in seen:continue
        seen.add(key)
        num+=1
        vol=solids[u].intersect(solids[v]).Volume()
        if vol>.01:
            print('INTERSECTION',key,round(vol,3),flush=True);hits.append(key)
note(f'BRep Boolean intersections run {num}, overlaps >0.01 mm3: {len(hits)}')

assert not hits
# Independent envelope check incl. change of direction of head, load assumptions and loom
note(f'HTD 3M 30:60T centers {C:.3f} mm, pitch length {belt(C):.3f} mm')
note('Yaw ±30, lift 43..73, pitch ±14 degrees. Hard stops ±35 / 40..76 / ±17.')
# Head bounds in local wrist frame include raised flap, side cheeks and pins.
# Use actual triangular mesh vertices to get worst-case projected envelope.
cloud=np.vstack([trimesh.load(p['file']).vertices for p in parts.values() if p['group'] in ('head','lid')])-[0,Y,Z]
# rectangular bound for all intermediate flap angles: x ±14 y -81..-48 z 67..124
cloud=np.vstack([cloud,list(product([-14,14],[-81,-48],[67,124]))])
def stats(v):return f'{min(v):.2f}..{max(v):.2f}'
ext=[]; lengths=[];decks=[]; gaps=[];margins=[]
for p in range(-14,15):
    t=radians(p)
    cy=cloud[:,1]*cos(t)-cloud[:,2]*sin(t)
    cz=cloud[:,1]*sin(t)+cloud[:,2]*cos(t)
    for a in range(43,74):
        y,z=center(a)
        ext.append((np.hypot(cloud[:,0],cy+y).max(),z+cz.max()))
        decks.append(z+cz.min()-191)
        line=np.array(loom(a,p))
        lengths.append(np.linalg.norm(np.diff(line,axis=0),axis=1).sum())
        # vertical cable at y=72 until h, then circular elbow and straight into rear wall
        gaps.append(min(72-60-7,line[1,2]-191-7,72-(y+32*cos(t)+73*abs(sin(t)))-7))
        # 1.80 kg payload, 0.40 kg arms, 1.8 kg centered turntable, 2.4 kg plinth
        # Conservative radial COM bound. 15 mm lateral + 30 mm longitudinal eccentricity.
        cm=(1.80*(abs(y)+34)+.40*70+1.8*35+2.4*10)/6.4
        margins.append(110-cm)
note(f'899 lift/pitch pairs x 61 yaw settings by cylindrical symmetry = {899*61} envelope states')
note(f'Head sweep R <= {max(v[0] for v in ext):.2f}, peak Z {max(v[1] for v in ext):.2f}, min above hood {min(decks):.2f} mm')
note(f'Upper flex allocation {stats(lengths)} mm; min vertical run free margin {min(gaps):.2f} mm')
assert min(gaps)>0 and min(decks)>0
# base chase: descend to z=61, R20 elbow into tangent, then follow circular channel
R0=math.hypot(40,72)
R1=math.hypot(R0,20)
chase=[53+10*pi+R1*radians(258-(math.degrees(math.atan2(72,-40))+a+math.degrees(math.atan2(20,R0)))) for a in range(-30,31)]
note(f'Lower race to 258 deg (tangent approximation) {stats(chase)} mm, R {R0:.2f}..{R1:.2f}')
note(f'Total sliding allowance >= {max(chase)-min(chase)+max(lengths)-min(lengths):.2f} mm; take-up not validated')
note(f'Conservative support margin {min(margins):.2f} mm; horizontal tip force at 480 mm {6.4*9.81*min(margins)/480:.2f} N')
torque=2.0*9.81*.13*cos(radians(43))
note(f'Lift gravity {torque:.3f} Nm, design 2x {2*torque:.3f} Nm; at PG27 with 90% belt {torque/.9:.3f} Nm')
# Check whole robot sweep, yaw-independent maximum radius and frontal occlusion.
outer=max(np.hypot(*trimesh.load(p['file']).vertices[:,:2].T).max() for p in parts.values() if p['group'] in ('fixed','deck','pinion'))
# Link swept capsule, yokes, pins and brake dog included in x=114, |y|<=85.
note(f'Pedestal/deck R {outer:.2f}; link bound R {math.hypot(114,85):.2f} mm')
note(f'Pitch 35 mm offset, 1.35 kg, 2x = {2*1.35*9.81*.035:.3f} Nm')
note(f'Yaw I <= 4*(.16**2) kg m2; alpha 1, friction+loom 0.3 Nm, doubled = {2*(4*.16**2+.3):.3f} Nm')
note(f'Fault hold 2x horizontal {2*2*9.81*.13:.3f} Nm. Required each pad at mu=.25 radius 24mm: {2*2*9.81*.13/(2*.25*.024):.1f} N')
# Min window clearance in orthographic straight-on view including parallax
# Inner mask in front of display by 2 mm, yaw 30 pitch 14 => net angle theta
theta=math.acos(cos(radians(30))*cos(radians(14)))
note(f'Mask projected edge allowance on screen plane (2 mm spacing): {2-2*math.tan(theta):.2f} mm')
note(f'Links edge gap >= {44*sin(radians(43))-24:.2f} mm; pinch hazard')
# screen and lid projection in head frame at all flap angles
zmin=[]
for f in range(166):
    b=moved(objects['10_Shutter'],pose('lid',0,A,0,f)).BoundingBox()
    zmin.append(b.zmin-Z-43.8)
note(f'Min flap gap in normal projection {min(zmin):.2f} mm')
# Rigid-body closure and mixed sweep. Full-cycle sine matches render.py.
import csv
with open('trajectory.csv','w') as stream:
    out=csv.writer(stream,lineterminator='\n')
    out.writerow(['series','phase_deg','yaw','lift','pitch','pivot_x','pivot_y','pivot_z','hood_clearance','loom_mm'])
    for mode in range(4):
        for phase in range(361):
            t=sin(radians(phase))
            yaw,a,p=[30*t if mode in (0,3) else 0,A+15*t if mode in (1,3) else A,-14*t if mode in (2,3) else 0]
            y,z=center(a)
            for u in (24,68):
                assert abs(math.hypot(y+u-46-u,z-48-154)-L)<1e-6
            margin=z-73*cos(radians(p))-48*abs(sin(radians(p)))-191
            assert margin>0 and 44*sin(radians(a))>24
            span=np.linalg.norm(np.diff(loom(a,p),axis=0),axis=1).sum()
            out.writerow([['yaw','lift','pitch','combined'][mode],phase]+[round(q,4) for q in (yaw,a,p,-y*sin(radians(yaw)),y*cos(radians(yaw)),z,margin,span)])
note('Four sine cycles, 361 samples each, linkage closure and head/hood bound passed')
note('Dimensions of mesh parts in assembly frame. Volumes in cc.')
for n,p in parts.items():note(f"{n}  {p['group']}  {p['kind']}  {trimesh.load(p['file']).extents.round(2)}  {p['cc']}")
Path('checks.txt').write_text('\n'.join(report)+'\n')

