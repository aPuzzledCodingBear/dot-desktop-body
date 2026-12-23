import zipfile,json,csv,hashlib
from pathlib import Path
rows=list(csv.DictReader(open('slicing.csv')))
assert len(rows)==len(list(Path('stl').glob('*.stl')))==len(list(Path('review_3mf').glob('*.3mf')))==49
assert {i['name'] for i in csv.DictReader(open('parts.csv')) if i['volume_ok']=='True'}=={r['part'] for r in rows}
for r in rows:
 assert [r[i] for i in ('resliced','exit','warnings')]==['1','0','0']
 for folder,ext,col in [('stl','.stl','stl_sha256'),('review_3mf','.3mf','project_sha256')]:
  p=Path(folder)/(r['part']+ext)
  assert hashlib.sha256(p.read_bytes()).hexdigest()==r[col]
 with zipfile.ZipFile(p) as z:
  assert not z.testzip()
  for n in z.namelist():
   assert not n.lower().endswith('.gcode')
   assert not any(s in z.read(n) for s in [b'/Users/',b'/home/',b'/private/var/',b'github_pat_'])
  c=json.loads(z.read('Metadata/project_settings.config'))
  assert c['printer_model']=='Bambu Lab P1S' and c['wall_loops']=='6' and c['sparse_infill_density']=='35%'
print(len(rows),[sum(float(r[k]) for r in rows) for k in ['main_g','total_g']])
