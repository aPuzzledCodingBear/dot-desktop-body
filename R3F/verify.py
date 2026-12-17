"""Check delivered STEP curves, mesh and parts. Run from this directory."""
import cadquery as cq, csv, numpy as np, trimesh
from pathlib import Path
with open("routes.csv") as f:
    names=[r["part"] for r in csv.DictReader(f)]
raw=Path("B5-R3F.step").read_bytes()
assert len(names)==201 and b"SideGuard" not in raw and all('SideGuard' not in n for n in names)
solids=cq.importers.importStep("B5-R3F.step").solids().vals()
assert len(solids)==len(names)
out=[]
for r in (91.5,92):
    circles=[e for s in solids for e in s.Edges() if e.geomType()=="CIRCLE" and abs(e.radius()-r)<1e-5 and abs(e.Length()-2*np.pi*r)<.01]
    assert circles
    out.append(f"STEP complete circle D{2*r:.1f}, circumference {circles[0].Length():.3f} mm")
out.append(f"STEP {len(solids)} solids. No old guard components.")
with open('bench/print.csv') as f:
    table=list(csv.DictReader(f))
    assert {p.stem for p in Path("bench").glob("*.stl")}=={r['part'] for r in table}
    for r in table:
        m=trimesh.load("bench/"+r["part"]+".stl")
        assert m.is_volume and len(m.split(only_watertight=False))==1 and max(m.extents)<245
out.append(f"{len(table)} connected volume meshes within 245 mm per dimension.")
with open("BOM.csv",encoding="utf-8-sig") as f:
    rows=list(csv.reader(f))[1:]
    assert all(len(r)==10 and r[5] and r[6] and (r[0] in 'AB' or r[4]=='0') for r in rows)
out.append(f"Bilingual purchasing rows {len(rows)}.")
print(*out,sep='\n')
Path("results/delivery.txt").write_text("\n".join(out)+"\n")
