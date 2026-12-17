"""Nominal display plug fit gauges. Does not redistribute vendor models."""
from model import *
report=[]
for name,x,z,d,w,L in [('HDMI',-10.8,31,1,22,34),('TypeC_top',-28,30,1,13,21),('TypeC_low',18,-37,-1,13,21)]:
    for length in [L,18]:
        for extra in [0,10]:
            h=length+extra
            gauge=block(w,12,h,x,-23,z+d*h/2)
            old=originalTray.intersect(gauge).val()
            overlap=old.Volume() if old else 0
            hit=[]
            for n,o in objects.items():
                if parts[n]['group']!='head' or n=='05_LCD':continue
                vol=o.intersect(gauge.translate((0,Y-8,Z)).val()).Volume()
                if vol>.01:hit.append((n,round(vol,2)))
            report.append(f'{name} body={length} withdrawal={extra} oldTray={overlap:.3f} R1 collisions mm3={hit}')
for x in [-37.5,37.5]:
    for z in [-37.5,37.5]:
        probe=rod(4,47,x,-19.4+23.5,z,'Y').translate((0,Y-8,Z)).val()
        hits=[n for n,o in objects.items() if parts[n]['group']=='head' and n!='05_LCD' and o.intersect(probe).Volume()>.01]
        report.append(f'M4 service gauge D8 L47 at X{x} Z{z}: {hits}')
Path('results/screen.txt').write_text(chr(10).join(report)+chr(10))
print(*report,sep=chr(10))

