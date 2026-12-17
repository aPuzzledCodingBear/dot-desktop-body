"""Static interface demand, not capacity. N, mm, MPa, Nm."""
from math import *
from pathlib import Path
lines=[]
for T in (2.4084,5.95943,7.01028,11.2):
    Ft=T*1000/46
    R=Ft/cos(radians(20))
    # reactions and peak bending under mesh load only
    lines.append(f'Wheel {T:.4f} Nm, Ft {Ft:.2f} N, resultant {R:.2f} N')
    for name,x1,x2,d,t in [('main',-84,84,12,T),('jack',46,80,10,T/2)]:
        left=R*(x2-66)/(x2-x1);right=R-left
        M=left*(66-x1)
        vm=hypot(32*M/(pi*d**3),sqrt(3)*16*1000*t/(pi*d**3))
        lines.append(f'  {name} left/right {left:.2f}/{right:.2f} N, mesh-only peak moment {M:.2f} Nmm, nominal VM incl torsion {vm:.2f} MPa')
    for n,t,l,d in [('wheel',T,12,12),('pinion',T/2,12,10),('arm70',.7*T,20,12)]:
        force=t*1000/(8*sqrt(2))
        lines.append(f'  {n} {t:.3f} Nm; clamp total normal demand at mu=.15 {t*2000/(.15*d):.0f} N; M4 one/four active {force:.1f}/{force/4:.1f} N each; one-bolt projected bearing {force/(4*l):.2f} MPa')
Path('results/load.txt').write_text('\n'.join(lines)+'\n')
print(*lines,sep='\n')
