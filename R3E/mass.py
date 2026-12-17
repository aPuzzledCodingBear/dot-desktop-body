"""Mass scenarios. CAD solids with engineering allowances. No slicer or measured weights."""
from pathlib import Path
from motion import *
import numpy as np,json,trimesh
from itertools import product
from math import *
report=[]
def out(*s):report.append(' '.join(map(str,s)))
parts=json.loads(Path('.scratch/scene.json').read_text())
objects={k:trimesh.load(v['file']) for k,v in parts.items()}
out('PLA gross g',sum(s.volume*.00124 for n,s in objects.items() if parts[n]['route']=='PLA'))
out('4 arms g',sum(s.volume*.00124 for n,s in objects.items() if n.startswith('Link')))
# component mass assumptions in grams: first matching prefix, others by gross cylinder volume
gross={'Hub':10,'ArmFlange':10,'05_LCD':220,'07_UVC':35,'P_XC':23,'H_XC':23,'L_PG':510,'Y_PG':510,
'P_6804':23,'H_6805':27,'Y_6816':145,'L_6001':22,'Jack_6900':9,'LoomCore':85,
'Audio_fixed':28,'Mic':16,'ClampZone':0,'CatchPath':0,'Jack_coupler':32,'Brake_hub':0,'Smile':0}
rho={'PLA':1.24,'TBD':7.85,'BUY':7.85}
names=list(parts)
def mass(n,brake):
    if n=='Brake_space':return brake
    for prefix,value in gross.items():
        if n.startswith(prefix):return value
    density=rho[parts[n]['route']]
    if n.startswith(('02_','03_','Audio_seal','Limited','Brake_buffer')):
        density=1.20
    if n.startswith(('P_saddle','H_saddle','Brake_post','Brake_blank')):density=1.24
    if n.startswith(('ArmFlange','Hub')):density=2.7
    if n.startswith('SideGuard'):density=1.2
    if n=='Board':density=.65
    return objects[n].volume/1000*density
upper=['head','lid','wrist','fork']
def transform(g,b,a,h,p,f):
    mat=np.eye(4)
    for axis,xyz,t in pose(g,b,a,h,p,f):
        A=np.eye(4)
        if axis=='T':A[:3,3]=xyz
        else:
            c,s=cos(radians(t)),sin(radians(t))
            A[:3,:3]=[[1,0,0],[0,c,-s],[0,s,c]] if axis=='X' else [[c,-s,0],[s,c,0],[0,0,1]]
            A[:3,3]=xyz-A[:3,:3]@xyz
        mat=A@mat
    return mat
groups=sorted(set(p['group'] for p in parts.values()))
for brake in (500,1200):
    values={}
    for g in groups:
        values[g]=sum(np.array([*objects[n].center_mass,1.])*mass(n,brake) for n in names if parts[n]['group']==g)
    payload=sum(values[g][3] for g in upper)/1000
    out('Brake assumption g',brake,'mass by group g', {g:round(float(v[3]),2) for g,v in values.items()})
    out('Upper kg',payload,'upper + 150 g harness and unmodelled hardware kg',payload+.15)
    R=[];tip=[];lift=[];cross=[];pitch=[];zs=[]
    arms=sum(mass(n,brake) for n in names if n.startswith('Link'))/1000+.100
    for a,h,p,f,b in product(range(43,74,5),range(-30,31,10),[-17,0,17],[0,165],[-30,0,30]):
        q={g:transform(g,b,a,h,p,f)@values[g] for g in groups}
        y,z=center(a)
        extra=transform('deck',b,a,h,p,f)@np.array([0,y,z,1])*150
        total=sum(q.values())+extra
        x0,y0,z0=total[:3]/total[3];r=hypot(x0,y0)
        R.append(r);zs.append(z0)
        tip.append((total[3]*.00981*(190-r)-(payload+.15+arms)*.13*6.25*hypot(z+100,220))/608)
        head=q['head']+q['lid']
        cp=transform('head',b,a,h,p,f)@np.array([0,Y,Z,1])
        pitch.append(.00981*np.linalg.norm(head[:2]-cp[:2]*head[3])/1000)
        cross.append(abs(sum(transform(g,0,a,h,p,f)@values[g] for g in upper)[0])/(1000*payload))
        lift.append((payload+.15+arms/2)*9.81*.13*cos(radians(a)))
    out('sample count',len(R),'total kg',total[3]/1000,'max COM radial mm',max(R),'Z range',min(zs),max(zs),'min tip N at 608, board unrestrained',min(tip))
    out('Max upper lateral offset mm',max(cross),'head gravity moment upper bound Nm',max(pitch))
    out('Max lift static Nm',max(lift),'horizontal x2 Nm',2*(payload+.15+arms/2)*9.81*.13)

for load in [payload+.15,2.108,2.52]:
    T=(load+arms/2)*9.81*.13
    I=(load+arms/3)*.13**2
    E=T*(sin(radians(73))-sin(radians(38.937)))+.5*I*.5**2
    demand=T*cos(radians(43))+I*6
    out('upper kg',load,'shoulder stop Nm',demand,'PG27 Nm',demand/1.8,'double static Nm',2*T,'free angle in 20ms deg',degrees(.5*.02+T*.02**2/(2*I)),'fall J',E,'4.8 linear one post N',2*E/.0048)
Path('results/mass.txt').write_text('\n'.join(report)+'\n')
print(*report,sep='\n')
