"""Same 26 mm plate and identical forces for material comparisons, mm N MPa."""
import csv
from pathlib import Path
from math import cos,radians
import numpy as np
import trimesh
from fea import solve
p=Path('results')
links=[trimesh.load(s) for s in sorted(Path('parts').glob('Link*.stl'))]
assert len(links)==4 and all(m.is_volume for m in links)
V=sum(m.volume for m in links)/1000
with (p/'cases.csv').open() as f: rows=list(csv.DictReader(f))
gravity=[a for a in rows if a['case']=='low']
assert len(gravity)==3
loads=[('gravity'+a['CGy_mm'],float(a['axial_N']),float(a['transverse_N'])) for a in gravity]
loads.append(('brake',-max(abs(float(a['axial_N'])) for a in rows),.7*11200/130))
with (p/'pi.csv').open('w',newline='') as fp:
    w=csv.writer(fp,lineterminator='\n')
    w.writerow(['load','E_MPa','nu']+(p/'mesh.csv').read_text().splitlines()[0].split(','))
    for name,x,y in loads:
        for tag,E in [('Al',69000),('PI',3600)]:
            for h in [.45,.32]:
                a=solve(26,h,E,.33,np.array([x,y]),tag+'_'+name)
                w.writerow([name,E,.33]+a)
                print(name,tag,h,*[round(a[i],6) for i in [6,8,9]])
                if name=='brake' and h==.32 and tag=='Al':assert abs(a[6]-.07426073)<1e-6
                if tag=='Al' and h==.32:u=a[6]
                if tag=='PI' and h==.32:assert abs(a[6]/u-69000/3600)<1e-5
with (p/'pi_mass.csv').open('w',newline='') as fp:
    w=csv.writer(fp,lineterminator='\n')
    w.writerow('material volume_cm3 stock_g links_with_fittings_kg payload_kg torque_43_Nm horizontal_double_Nm'.split())
    for tag,rho in [('Al',2.70),('PI',1.38)]:
        m=.4+(rho-2.70)*V/1000
        for payload in [2.1,2.52]:
            T=(payload+m/2)*.13*9.81
            data=[tag,V,V*rho,m,payload,T*cos(radians(43)),2*T]
            print(*data)
            w.writerow(data)
