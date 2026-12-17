"""Check nominal gear and B arm outer envelopes against retained R2 solids.
Generate R2 in a temporary directory. No writes in the R2 tree.
"""
import sys,os,tempfile
from pathlib import Path
from math import *
import csv
home=Path.cwd()
sys.path.insert(0,str(home.parent/'R2'))
with tempfile.TemporaryDirectory() as td:
    try:
        os.chdir(td)
        import model as m
    finally:os.chdir(home)
out=[]
def move(s,ops):
    for a,v,t in ops:
        if a=='T':s=s.translate(v)
        elif t:s=s.rotate(v,(v[0]+(a=='X'),v[1],v[2]+(a=='Z')),t)
    return s
def gap(s1,s2):
    a,b=s1.BoundingBox(),s2.BoundingBox()
    return max(max(getattr(a,k+'min')-getattr(b,k+'max'),getattr(b,k+'min')-getattr(a,k+'max')) for k in 'xyz')
def inspect(name,obj,against,pose):
    checks=0;hits=[]
    for n,s in against.items():
        if gap(obj,s)>8:continue
        if gap(obj,s)>.01:
            assert obj.distance(s)>0
            continue
        checks+=1
        vol=obj.intersect(s).Volume()
        if vol>.01:hits.append((n,round(vol,3)))
    out.append([pose,name,checks,str(hits)])
# Centres of pinion and supports relocated, replacement deck holes not simulated.
omit=('L_wheel','L_belt','Jack_key','Spline57','L_live','Jack_10')
shift=('Jack_stand','Jack_6900','Jack_coupler','L_riser','L_mount','L_PG','L_D8')
from itertools import combinations
for z in [22,23,25]:
    cy=24-3*z
    adj={n:s.translate((0,cy-m.drive,0)) if n.startswith(shift) else s for n,s in m.objects.items() if not n.startswith(omit)}
    fixed={n:s for n,s in adj.items() if not n.startswith(shift)}
    for n,s in adj.items():
        if n.startswith(shift):inspect(n,s,fixed,z)
    for name,y,r in [('small',cy,z+2),('large',24,2*z+2)]:
        w=m.rod(r,14,57,y,171).val()
        inspect(name,w,adj,z)
        for n in ('L_hood','Y_turntable','Jack_stand46','Jack_stand70'):
            print(z,name,n,round(w.distance(adj[n]),4),'mm')

# Side link replacement, X outside +/-106. Ignore removed pins/keys, re-supported shaft and old stop dog.
remove=('Link','TopPin','TopBush','Key','RearBush','RearStud','L_lug')
for a in range(43,74,5):
    for pan,pitch in [(0,0),(-30,17),(30,17),(-30,-17),(30,-17)]:
        pose=(a,pan,pitch)
        retained={n:move(o,m.pose(m.parts[n]['group'],0,a,pan,pitch,0)) for n,o in adj.items() if not n.startswith(remove)}
        for sign in (-1,1):
            for y,x,b,h in [(24,116,20,38),(68,140,16,32)]:
                cap=m.block(b,130+h,h,x*sign,y-65,171,h/2-.02,'X').val().rotate((0,y,171),(1,y,171),-a)
                inspect(str(sign)+'_'+str(y),cap,retained,pose)
                if pose==(58,0,0):
                    print(sign,y,'gap to deck',round(cap.distance(retained['Y_turntable']),2))
with open('fit.csv','w',newline='') as fp:
    w=csv.writer(fp,lineterminator='\n')
    w.writerow(['pose','candidate','narrow_pairs','intersections_mm3'])
    w.writerows(out)
print('rows',len(out),'positive',sum(q[-1]!='[]' for q in out),'boolean pairs',sum(q[2] for q in out))
