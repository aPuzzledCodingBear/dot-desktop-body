"""Independent test-cell keepouts only. Run after geometry.py."""
from mass import *
import cadquery as cq
station=cq.Assembly(name='EXCLUSION_ONLY')
def box(n,x,y,z,w,d,h):
    station.add(cq.Workplane().box(w,d,h).translate((x,y,z)),name=n)
def eye(i,a):
    y,z=center(a)
    return np.array([141.*i,y,z-84.5])
def anchor(i):return np.array([145.*i,-25.,615.])
for i in [-1,1]:
    s=str(i)
    box('Side'+s,i*291.5,0,343.5,3,530,723)
    box('End'+s,0,i*266.5,343.5,586,3,723)
    box('Post'+s,266*i,-25,323.5,30,30,683)
    box('Reel_TBD'+s,145*i,-25,640,55,55,50)
    q=eye(i,58);v=anchor(i)-q
    station.add(cq.Solid.makeCylinder(4,np.linalg.norm(v),tuple(q),tuple(v/np.linalg.norm(v))),name='Line_TBD'+s)
box('Top',0,0,706.5,586,536,3)
box('Floor',0,0,-19.5,586,536,3)
box('Beam',0,-25,680,562,30,30)
file='Station-keepout.step'
station.export(file)
ss=cq.importers.importStep(file).solids().vals()
assert len(ss)==13 and all(s.isValid() for s in ss)
boxes={g:np.array([objects[n].bounds for n in names if parts[n]['group']==g and not n.startswith('Eye') and objects[n].bounds[1,2]>215]) for g in groups}
used={g:[n for n in names if parts[n]['group']==g and not n.startswith('Eye') and objects[n].bounds[1,2]>215] for g in groups}
# Convex hulls preserve projection extrema of tessellated components.
from scipy.spatial import ConvexHull
hulls={}
for g in groups:
    pts=np.vstack([objects[n].vertices for n in names if parts[n]['group']==g])
    hulls[g]=pts[ConvexHull(pts).vertices]
extent=np.zeros(3)
hits=set();lengths=[];tilt=[];count=0
for a,b,h,p,f in product(range(43,74,5),range(-30,31,10),range(-30,31,10),[-17,0,17],[0,165]):
    args=b,a,h,p,f
    tr=transform('deck',*args)
    u=np.array([tr[:3,:3]@eye(i,a) for i in (-1,1)])
    v=np.array([anchor(i) for i in (-1,1)])-u
    length=np.linalg.norm(v,axis=1)
    lengths.extend(length);tilt.extend(np.degrees(np.arccos(v[:,2]/length)))
    count+=1
    for g,pts in hulls.items():
        t=transform(g,*args)
        extent=np.maximum(extent,np.abs(pts@t[:3,:3].T+t[:3,3]).max(axis=0))
    for g,B in boxes.items():
        if not len(B):continue
        t=transform(g,*args)
        o=(u-t[:3,3])@t[:3,:3]
        vec=v@t[:3,:3]
        # slab test against expanded local mesh boxes, 4 mm line + 1 mm allowance
        dt=(B[None,:,:,:]+np.array([-5,5])[None,None,:,None]-o[:,None,None,:])/np.where(abs(vec)<1e-10,1e-10,vec)[:,None,None,:]
        lo=np.maximum(0,dt.min(axis=2).max(axis=2))
        hi=np.minimum(1,dt.max(axis=2).min(axis=2))
        for j in np.where(lo<=hi)[1]:hits.add(used[g][j])
result=f"""Station STEP {len(ss)} valid keepouts. No design rating.
{count} poses, two straight lines; local AABB +5 mm hits {sorted(hits)} excluding eye hardware.
Top-of-eye length mm {min(lengths):.2f}..{max(lengths):.2f}; tilt from vertical max {max(tilt):.2f} deg.
Sampled whole including board max abs XYZ mm {extent.round(2).tolist()}.
Fixed board +/-240 x +/-190 rests on floor. Post inner X251. Walls +/-290 x +/-265.
Against moving R203 Z578: post >=48, side >=87, end >=62, reel vertical >=37 mm.
No connectors, slack, clamp bodies, cable exits, fasteners or access door modeled.
"""
Path('results/station.txt').write_text(result)
print(result)
assert not hits and np.all(extent<[251,265,615])
