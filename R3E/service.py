"""Run a separate CAD build to protect the inspected assembly and STL set."""
from pathlib import Path
import tempfile,os,sys
project_dir=Path.cwd()
sys.path.insert(0,str(project_dir))
with tempfile.TemporaryDirectory() as d:
    try:
        os.chdir(d)
        from screen import *
        assert (project_dir/'routes.csv').read_bytes()==Path('routes.csv').read_bytes()
        report=[]
        def check(a,b):
            d=objects[a].distance(objects[b])
            report.append(f'{a} / {b} gap mm {d:.4f}')
        for a in ('Gear23','Gear46'):
            for b in ('Jack_stand46','Jack_stand80','L_hood','Y_turntable'):check(a,b)
        for a in ['TopPin1_68','RearStud1','WristFork1','L_pillar1']:check(a,'SideGuard1')
        for a,b in [('L_live','ArmFlange1'),('WristFork1','H_bridge'),('Jack_10','Jack_coupler'),('Jack_10','Jack_6900_80')]:check(a,b)
        for a,b in [('Jack_10','Brake_post1'),('Jack_stand80','L_hood'),('Jack_stand80','Brake_post1'),('L_hood','Brake_post1'),('Hub23','Jack_stand46'),('GearM4_46_45','L_hood'),('GearM4_23_45','Jack_stand80')]:check(a,b)
        report.append('Main shaft span -125 to +125, plain D12, bearing centres +/-84, arms outer face +/-126.')
        report.append('Jack D10 X29.5..83.5, centres 46/80, coupler end 42; projection beyond last bearing 0.5.')
        for n in ['Gear23','Gear46','HandJig','Clevis16','Clevis20','Sleeve16','Sleeve20','FrontOuter','FrontInner','FrontLeftInner','RearOuter','RearInner']:
            m=trimesh.load(project_dir/'bench'/(n+'.stl'))
            assert m.is_volume and len(m.split(only_watertight=False))==1 and m.bounds[0,2]>-.001
            report.append(n+' checked closed mesh, one connected body')
        (project_dir/'results/service.txt').write_text('\n'.join(report)+'\n')
        (project_dir/'results/screen.txt').write_bytes(Path('results/screen.txt').read_bytes())
    finally:os.chdir(project_dir)
