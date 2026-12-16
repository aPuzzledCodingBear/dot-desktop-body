from model import *
# The two center planes are different: yaw at Y=0, head at Y=Y58.
for n,s in objects.items():
    y=Y if parts[n]['group'] in ('head','fork','wrist','lid') else 0
    clip=s.intersect(block(400,300,700,0,y+150,280).val())
    if clip.Volume()>.001:clip.exportStl('.scratch/section_'+n+'.stl',tolerance=.05,angularTolerance=.12)

