from pathlib import Path
import cadquery as cq,sys
out=Path(sys.argv[1]);out.mkdir(exist_ok=True)
for n,o in cq.Assembly.load('Q23-review.step').objects.items():
 if o.obj is not None:o.obj.located(o.loc).exportStl(str(out/(n+'.stl')),tolerance=.04,angularTolerance=.1)
