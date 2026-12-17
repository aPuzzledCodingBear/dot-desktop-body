"""Pass folder with locally extracted original STEP files named 10.step, 12.step."""
import sys,cadquery as cq,numpy as np
from pathlib import Path
out=[]
for d in [10,12]:
    a=cq.importers.importStep(str(Path(sys.argv[1])/f'{d}.step')).val()
    faces=[f._geomAdaptor() for f in a.Faces() if f.geomType()=='CYLINDER']
    def centers(r):
        return np.array([f.Axis().Location().Coord()[::2] for f in faces if abs(f.Radius()-r)<1e-4 and abs(f.Axis().Direction().Y())>.999])
    c=centers(7)[0]
    assert np.linalg.norm(centers(d/2)-c,axis=1).min()<.01
    for x in [-8,8]:
        for z in [-8,8]:
            for r in (4,2):assert np.linalg.norm(centers(r)-c-[x,z],axis=1).min()<.01
    pts=np.array([v.toTuple() for v in a.tessellate(.01)[0]])
    radius=np.linalg.norm(pts[:,::2]-c,axis=1).max()
    width=a.BoundingBox().ylen
    out.append(f'1301-0016-{d:04d} bore {d}, pilot 14, 16 square four D4 axes, axial {width:.3f}, sampled radial max {radius:.3f} mm')
    assert radius<20.1 and width<=10.01
print(*out,sep='\n')
Path('results/hub.txt').write_text('\n'.join(out)+'\n')
