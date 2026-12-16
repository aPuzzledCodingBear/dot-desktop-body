from model import *
# Front section, remove material ahead of Y=0
half=block(400,300,600,0,150,260)
for n,s in objects.items():
    clip=s.intersect(half.val())
    if clip.Volume()>.001:clip.exportStl('.scratch/section_'+n+'.stl',tolerance=.05,angularTolerance=.12)

