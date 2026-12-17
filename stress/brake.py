"""Static sensitivity only. Run from stress after fea.py. No manufacturer CAD."""
import csv, math
from pathlib import Path
import numpy as np
from fea import solve
r=Path('results')
def rows(file):
    with (r/file).open() as f:return list(csv.DictReader(f))
M=max(float(a['main_M']) for a in rows('shafts.csv') if a['build']=='R1')
ax=max(abs(float(a['axial_N'])) for a in rows('cases.csv'))
print('Maximum retained R1 bending moment, N mm',M)
print('R1 PCD, mm',52*math.sqrt(2),'direct PCD, mm',72)
with (r/'brake.csv').open('w',newline='') as f:
    w=csv.writer(f)
    w.writerow('Nm payload_limit_kg ratio_2.1 ratio_2.52 ratio_3 face_each_N face_MPa foot_N plate_MPa shaft_VM_MPa ratio_Kt2.5 hub_shear_MPa hub_bearing_MPa arm_shear_MPa arm_bearing_MPa'.split())
    for T in (6.4,8,11.2):
        t=T*1000
        face=t/(3*36)
        foot=t/68
        vm=math.hypot(32*M/(math.pi*12**3),math.sqrt(3)*16*t/(math.pi*12**3))
        hub=2*t/12
        vals=[T,T/(2*9.81*.13)-.2,*[T/(2*9.81*.13*(m+.2)) for m in (2.1,2.52,3)],
              face,face/8.78,foot,foot/(8*5),vm,355/(2.5*vm),hub/40,hub/20,.7*hub/40,.7*hub/20]
        w.writerow(vals)
        print(*[round(i,4) for i in vals])
with (r/'brake_mesh.csv').open('w',newline='') as f:
    w=csv.writer(f)
    w.writerow((r/'mesh.csv').read_text().splitlines()[0].split(','))
    for h in [.75,.45,.32]:
        a=solve(26,h,69000,.33,np.array([-ax,.7*11200/130]),'brake26')
        w.writerow(a)
        print(a[1],a[6:10],a[14:16])

