"""Offline only. Run with an empty temporary directory as argument."""
from pathlib import Path
import sys,subprocess as sp,zipfile,json,csv,hashlib
A=Path('/Applications/BambuStudio.app/Contents/MacOS/BambuStudio')
P=A.parents[1]/'Resources/profiles/BBL'
tmp=Path(sys.argv[1]).resolve()
tmp.mkdir(exist_ok=True)
def flat(p):
 j=json.loads(p.read_text());parent=j.pop('inherits',None)
 return {**(flat(p.parent/(parent+'.json')) if parent else {}),**j}
def config(name,data):
 p=tmp/(name+'.json');p.write_text(json.dumps(data));return str(p)
m=config('p1s',flat(P/'machine/Bambu Lab P1S 0.4 nozzle.json'))
f=config('pla',flat(P/'filament/Bambu PLA Basic @BBL P1S 0.4 nozzle.json'))
pr=config('draft',dict(flat(P/'process/0.20mm Standard @BBL X1C.json'),wall_loops='6',sparse_infill_density='35%',enable_support='1',support_on_build_plate_only='0',support_type='normal(auto)',brim_type='no_brim'))
import shutil
out=Path("review_3mf");out.mkdir(exist_ok=True)
rows=[]
for s in sorted(Path('stl').glob('*.stl')):
 d=tmp/s.stem;d.mkdir(exist_ok=True)
 target=d/(s.stem+'.3mf')
 with (d/'offline.log').open('w') as log:
  def studio(args):
   return sp.run([str(A),'--datadir',str(tmp/'local'),'--outputdir',str(d)]+args,stdout=log,stderr=sp.STDOUT,timeout=420).returncode
  a=studio(['--load-settings',m+';'+pr,'--load-filaments',str(f),'--arrange','1','--export-3mf',target.name,str(s.resolve())])
  assert not a and target.exists(),(s,a)
  with zipfile.ZipFile(target) as z:
   assert not z.testzip() and not any(n.endswith('.gcode') for n in z.namelist())
   cfg=json.loads(z.read('Metadata/project_settings.config'))
   assert cfg['printer_model']=='Bambu Lab P1S'
   assert all(not any(tag in z.read(n) for tag in (b'/Users/',b'/home/',b'/private/var/')) for n in z.namelist())
  shutil.copyfile(target,out/target.name)
  code=studio(['--slice','0',str(target)])
  info=json.loads((d/'result.json').read_text())
  ps=info.get('sliced_plates') or [{}]
  ok=code==0 and (d/'plate_1.gcode').exists() and len(ps)==1
  fil=ps[0].get('filaments',[{}])[0]
  rows.append([s.stem,hashlib.sha256(s.read_bytes()).hexdigest(),hashlib.sha256(target.read_bytes()).hexdigest(),int(ok),code,len(ps[0].get('warning_message',[])),round(fil.get('main_used_g',0),3),round(fil.get('total_used_g',0),3)])
  print(s.stem,rows[-1][3:],flush=True)
with open('slicing.csv','w') as fp:
 w=csv.writer(fp,lineterminator='\n');w.writerow('part stl_sha256 project_sha256 resliced exit warnings main_g total_g'.split());w.writerows(rows)
assert len(rows)==49 and all(r[3] for r in rows)

