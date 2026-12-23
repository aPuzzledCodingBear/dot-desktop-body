from design import *
import csv,trimesh
a=cq.Assembly(name='Q23_ENGINEERING_REVIEW_ONLY')
Path('stl').mkdir(exist_ok=True)
rows=[]
for n,s in B.items():
 assert s.isValid(),n
 a.add(s,name=n)
 if n.startswith(('K_','05_','07_','Smile','OEM','frame')):continue
 if n==N:s=rot(s,(0,0,0),45,2)
 elif n.startswith(('01_','04_','06_','10_')):s=rot(s,(0,0,0),-90 if n=='01_Back' else 90)
 elif n.startswith('J06_'):s=rot(s,(0,0,0),90,1)
 elif n==F:s=rot(s,(0,0,0),55)
 elif n.startswith('J08_'):s=rot(s,(0,0,0),90)
 loc=bb(s)
 s=s.translate(tuple(-v for v in loc[:3]))
 p='stl/'+n+'.stl'
 s.exportStl(p,tolerance=.035,angularTolerance=.10)
 m=trimesh.load(p)
 good=m.is_volume and len(m.split(only_watertight=False))==1
 rows.append([n,1,'PLA','red' if n.startswith(('K15','10_')) else 'black' if n.startswith(('01_Cowl','04_')) else 'warm white',*[round(i,2) for i in m.extents],bool(good),round(m.volume*.00124,2)])
 print(n,good,m.extents,flush=True)
with open('parts.csv','w') as fp:
 w=csv.writer(fp,lineterminator='\n');w.writerow('name qty material colour x y z volume_ok solid_g'.split());w.writerows(rows)
a.export('Q23-review.step')
v=cq.importers.importStep('Q23-review.step').solids().vals()
print('readback',len(B),len(v),[i for i,s in enumerate(v) if not s.isValid()],flush=True)

