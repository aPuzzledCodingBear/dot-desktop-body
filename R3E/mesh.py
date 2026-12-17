"""Actual assembly STL slice at X=66, axial teeth. Independent of CAD curves."""
import trimesh,csv
from shapely.ops import polygonize
from shapely.affinity import rotate,translate
from pathlib import Path
import numpy as np
def read(z,y):
    a=trimesh.load('.scratch/Gear%d.stl'%z)
    section=trimesh.intersections.mesh_plane(a,[1,0,0],[66,0,0])
    shape=max(polygonize(np.round(section[:,:,1:]-[y,171],6)),key=lambda x:x.area)
    assert shape.is_valid
    return shape
a,b=read(23,-45),read(46,24)
with open('results/mesh.csv','w',newline='') as f:
    w=csv.writer(f,lineterminator='\n')
    w.writerow(['C','pinion_deg','wheel_deg','gap_mm','intersect_mm2'])
    for c in [68.5,68.8,69,69.2]:
        rows=[]
        for j in range(181):
            phi=j*360/(23*180)
            aa=rotate(a,phi,(0,0));bb=translate(rotate(b,-phi/2,(0,0)),c,0)
            rows.append((aa.distance(bb),aa.intersection(bb).area))
            w.writerow([c,phi,-phi/2,*rows[-1]])
        print(c,min(g for g,v in rows),max(v for g,v in rows),flush=True)
        if c==69:assert min(g for g,v in rows)>.05
# Yaw slice. Gear pair interchanges the left and right centres.
def basegear(name,x):
    t=trimesh.load('.scratch/'+name+'.stl')
    edges=trimesh.intersections.mesh_plane(t,[0,0,1],[0,0,97])
    p=max(polygonize(np.round(edges[:,:,:2]-[x,0],6)),key=lambda obj:obj.area)
    assert p.is_valid
    return p
aa=basegear('Y_annulus',0)
bb=basegear('Y_pinion',79)
with open('results/yaw.csv','w',newline='') as f:
    w=csv.writer(f,lineterminator='\n')
    w.writerow(['yaw_deg','pinion_deg','gap_mm','intersect_mm2'])
    low=100
    for j in range(121):
        phi=j*360/(126*120)
        one=rotate(aa,phi,(0,0))
        two=translate(rotate(bb,-phi*126/32,(0,0)),79,0)
        low=min(low,one.distance(two))
        w.writerow([phi,-phi*126/32,one.distance(two),one.intersection(two).area])
    print('min yaw clearance',low)
    assert low>.05
