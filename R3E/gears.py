"""External spur pair, nominal metric module 2, YZ profile extruded along X."""
import cadquery as cq
from math import *
def profile(z,relief=.16,module=2,length=12):
    R=z*module/2; root=R-1.25*module; tip=R+module
    alpha=radians(20); rb=R*cos(alpha)
    pitch=2*pi/z
    def half(r):
        u=acos(min(1,rb/r))
        return pitch/4+tan(alpha)-alpha-(tan(u)-u)-relief/(2*R)
    def p(r,a):return r*cos(a),r*sin(a)
    phase=0 if z in (23,32) else pitch/2
    lo=max(root,rb)
    w=cq.Workplane('YZ',origin=(52,0,0)).moveTo(*p(root,phase-half(lo)))
    for j in range(z):
        a=phase+j*pitch
        if root<lo:w=w.lineTo(*p(lo,a-half(lo)))
        for side in (-1,1):
            pts=[]
            for i in range(1,13):
                u=i/12 if side<0 else 1-i/12
                r=lo+(tip-lo)*u**1.6
                pts.append(p(r,a+side*half(r)))
            w=w.spline(pts,includeCurrent=True)
            if side<0:w=w.threePointArc(p(tip,a),p(tip,a+half(tip)))
        if root<lo:w=w.lineTo(*p(root,a+half(lo)))
        w=w.threePointArc(p(root,a+pitch/2),p(root,a+pitch-half(lo)))
    return w.close().extrude(length)
