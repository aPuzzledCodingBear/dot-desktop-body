from math import *
L,A=130,58
def center(a):
    return 46-L*cos(radians(a)),202+L*sin(radians(a))
Y,Z=center(A)
# exact external common tangent, HTD 3M
r,Rp=45/pi,90/pi
def belt(C):
    h=asin((Rp-r)/C)
    return 2*sqrt(C*C-(Rp-r)**2)+pi*(r+Rp)+2*h*(Rp-r)
C=63
for _ in range(12):C+=(264-belt(C))/2
drive=24-C
def pose(g,yaw,lift,pitch,flap=0):
    # (axis, point, angle); rotations in global reference assembly before yaw
    y,z=center(lift)
    actions=[]
    if g=='lid':actions.append(('X',(0,Y-52,Z+95),-flap))
    if g in ('head','lid'):actions.append(('X',(0,Y,Z),pitch))
    if g in ('head','lid','wrist'):actions.append(('T',(0,y-Y,z-Z),0))
    if g.startswith('arm'):actions.append(('X',(0,int(g[3:]),154),A-lift))
    if g=='pinion':actions.append(('X',(0,drive,154),2*(A-lift)))
    if g!='fixed':actions.append(('Z',(0,0,0),yaw))
    return actions

# Ø14 braided loom. Sliding fairlead. Top elbow exact circular bend.
def loom(a,p):
    y,z=center(a)
    t=radians(p)
    y+=32*cos(t)+5*sin(t)
    z+=32*sin(t)-5*cos(t)
    R=20
    d=(72-R*(1+sin(t))-y)/cos(t)
    h=z+d*sin(t)-R*cos(t)
    assert d>0
    return [(-40,72,114),(-40,72,h)]+[(-40,72-R+R*cos(v),h+R*sin(v)) for v in [(pi/2+t)*j/30 for j in range(1,31)]]+[(-40,y,z)]

