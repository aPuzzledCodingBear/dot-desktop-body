from math import *
L,A=130,58
def center(a):
    return 46-L*cos(radians(a)),306+L*sin(radians(a))
Y,Z=center(A)
# exact external common tangent, HTD 3M
r,Rp=45/pi,90/pi
def belt(C):
    h=asin((Rp-r)/C)
    return 2*sqrt(C*C-(Rp-r)**2)+pi*(r+Rp)+2*h*(Rp-r)
C=63
for _ in range(12):C+=(288-belt(C))/2
drive=24-C
def pose(g,yaw,lift,pan,pitch,flap=0):
    # (axis, point, angle); rotations in global reference assembly before yaw
    y,z=center(lift)
    actions=[]
    if g=='lid':actions.append(('X',(0,Y-52,Z+95),-flap))
    if g in ('head','lid'):actions.append(('X',(0,Y,Z),pitch))
    if g in ('head','lid','fork'):actions.append(('Z',(0,Y,Z),pan))
    if g in ('head','lid','wrist','fork'):actions.append(('T',(0,y-Y,z-Z),0))
    if g.startswith('arm'):actions.append(('X',(0,int(g[3:]),171),A-lift))
    if g=='pinion':actions.append(('X',(0,drive,171),2*(A-lift)))
    if g=='basePinion':
        actions.append(('Z',(79,0,0),-yaw*63/16))
    elif g!='fixed':actions.append(('Z',(0,0,0),yaw))
    return actions


def aim(b,l,target):
    y,z=center(l)
    tx,ty,tz=target
    dx,dy=tx+y*sin(radians(b)),ty-y*cos(radians(b))
    pan=(degrees(atan2(dx,-dy))-b+180)%360-180
    p=degrees(atan2(z-tz,hypot(dx,dy)))
    if abs(pan)>30 or abs(p)>17 or abs(b)>30 or not 43<=l<=73:
        raise ValueError('Outside working angles')
    return pan,p
def loom(a,h,p):
    # Fixed end at service bore. Two R18 elbows, then cubic towards rear socket
    y,z=center(a)
    u,t=radians(h),radians(p)
    w=32*cos(t)+5*sin(t)
    end=(-w*sin(u),y+w*cos(u),z+32*sin(t)-5*cos(t))
    v=(-sin(u)*cos(t),cos(u)*cos(t),sin(t))
    path=[(0,18-18*cos(i*pi/40),114+18*sin(i*pi/40)) for i in range(21)]
    path+=[(0,70+18*sin(i*pi/40),150-18*cos(i*pi/40)) for i in range(21)]
    q0=(0,88,210)
    q1=(0,88,end[2]-65)
    q2=tuple(x+60*m for x,m in zip(end,v))
    for i in range(61):
        k=i/60
        path.append(tuple((1-k)**3*x+3*k*(1-k)**2*r+3*k*k*(1-k)*s+k**3*d for x,r,s,d in zip(q0,q1,q2,end)))
    return path


