"""B4 geometric prototype, mm. Run in B4 with Python 3.12."""
import cadquery as cq
import math,json,trimesh
from math import cos,sin,radians,pi,sqrt,asin
from pathlib import Path
from motion import *
W,D,R,CAM=115,17.1,43.8,81
for p in ['.scratch','parts','images']:Path(p).mkdir(exist_ok=True)
def block(w,d,h,x,y,z,r=0,axis='Y'):
    b=cq.Workplane().box(w,d,h)
    if r:b=b.edges('|'+axis).fillet(r)
    return b.translate((x,y,z))
def rod(r,l,x,y,z,axis='X'):
    a={'X':(1,0,0),'Y':(0,1,0),'Z':(0,0,1)}[axis]
    return cq.Workplane().newObject([cq.Solid.makeCylinder(r,l,tuple(p-l*v/2 for p,v in zip((x,y,z),a)),a)])
def bore(y,z,r=4.2):return rod(r,240,0,y,z)

colors={'ivory':'eedfca','dark':'414048','glass':'121317','black':'08090c','steel':'a5a09c','amber':'ed6736','pcb':'3a6766','light':'ffe6ae','lens':'485866','blue':'699ba4'}

assy=cq.Assembly(name='B4')
parts={}
objects={}
def add(name,b,c='ivory',group='head',kind='make',explode=None):
    assert name not in parts
    if group in ('head','lid','wrist'):b=b.translate((0,Y-8,Z))
    s=b.val()
    assert s.isValid() and len(b.solids().vals())==1,name
    col=colors[c]
    assy.add(s,name=name,color=cq.Color(*(int(col[i:i+2],16)/255 for i in (0,2,4))))
    f=('parts/' if kind=='make' else '.scratch/')+name+'.stl'
    s.exportStl(f,tolerance=.045,angularTolerance=.12)
    m=trimesh.load(f)
    assert m.is_volume and max(m.extents)<250,name
    parts[name]=dict(color=c,file=f,group=group,kind=kind,cc=round(s.Volume()/1000,2))
    objects[name]=s
def ring(ro,ri,l,x,y,z,a='X'):
    return rod(ro,l,x,y,z,a).cut(rod(ri,l+2,x,y,z,a))
# Hollow tub with rolled back, service opening and pivot holes
def tub(w,d,h,y,r,roll):
    return block(w,d,h,0,y,18,r).edges('>Y').fillet(roll)
shell=tub(156,78.5,182,.75,42,16).cut(tub(150,80,176,-3,39,13))
shell=shell.cut(bore(8,0,19))
shell=shell.cut(rod(11,24,-40,40,-5,'Y'))
# Upper hinge supported by two ears bonded to shell via front border
for i in (-1,1):
    theta=i*(radians(17)+2*asin(2.5/26))
    peg=rod(2.5,11,80.5,8+26*sin(theta),-26*cos(theta))
    shell=shell.cut(peg)
    add('P_stop'+str(i),peg,'amber','head','ref')
add('01_Cowl',shell,explode=(0,60,0))
# Black insert, recessed optically clear circular regions shown with black display behind
panel=block(155,1.5,181,0,-39.25,18,41.5).cut(rod(10,8,0,-39,CAM,'Y'))
add('02_Face',panel,'glass',kind='sheet',explode=(0,-70,0))
add('03_Clear',rod(9.8,1.5,0,-39.25,CAM,'Y'),'lens',kind='sheet',explode=(0,-78,0))
tray=rod(W/2+3,10,0,-33.5,0,'Y').cut(rod(W/2+.5,10,0,-31.5,0,'Y'))
tray=tray.cut(rod(R+2,10,0,-38,0,'Y'))
add('04_DisplayCradle',tray,'dark',explode=(0,-38,0))
add('05_LCD',rod(W/2,D,0,-36.5+D/2,0,'Y'),'pcb',kind='ref',explode=(0,-12,0))
# Display graphic, flush visual proxy for energized display
for i in (-1,1):
    eye=cq.Workplane('XZ').moveTo(-12,-1).threePointArc((0,8),(12,-1)).threePointArc((11,-3),(9,-2)).threePointArc((0,2),(-9,-2)).threePointArc((-11,-3),(-12,-1)).close().extrude(.18)
    add('Smile'+str(i),eye.translate((i*19,-40,0)),'light',kind='graphic',explode=(0,-70,0))
cam=block(44,30,44,0,-23.5,CAM,4).cut(block(39,30,39,0,-21,CAM,2)).cut(rod(11,10,0,-38,CAM,'Y'))
add('06_CameraCup',cam.cut(block(46,34,6,0,-22,60)),'dark',explode=(0,-32,20))
add('07_UVC',block(38,2,38,0,-12,CAM,2).union(rod(8,24,0,-25,CAM,'Y')),'black',kind='ref',explode=(0,0,25))
# Flip outward about horizontal pin
hz=CAM+14
for i in (-1,1):
    ear=block(6,9,9,i*18,-44.5,hz,3,'X').cut(bore(-44,hz,1.15))
    add('08_Ear'+str(i),ear,explode=(i*22,-75,0))
add('09_Pin',rod(1,43,0,-44,hz),'steel',kind='ref',explode=(60,-75,0))
lid=block(28,3,29,0,-43,hz-13,5).union(rod(3,28,0,-44,hz)).cut(bore(-44,hz,1.15))
add('10_Shutter',lid,'ivory','lid',explode=(0,-100,0))

# D section shaft, 15 mm long flat. Mounting face at zero.
def Dbar(start,end):
    return rod(4,end-start,(start+end)/2,0,0).cut(block(20,12,4,15,0,5))
def module(prefix,x,y,z,g,go,up=False,foot=False):
    def place(p):
        if up:p=p.rotate((0,0,0),(0,1,0),-90)
        return p.translate((x,y,z))
    def out(n,p,c,k='ref',group=g):
        add(prefix+n,place(p),c,group,k)
    motor=block(40,42.3,42.3,-55,0,0,3,'X').union(rod(18,35,-17.5,0,0)).union(rod(11,2,1,0,0))
    motor=motor.cut(rod(4.05,3,1.5,0,0))
    mount=block(5,46,46,2.5,0,0,5,'X').cut(rod(11.1,8,3,0,0))
    if up:mount=rod(56,5,2.5,0,0).cut(rod(11.1,8,3,0,0))
    if foot:
        mount=mount.union(block(5,46,29,2.5,0,-25.5)).union(block(24,46,5,-7,0,-37.5))
        for a in (-16,16):mount=mount.cut(rod(2.2,12,-11,a,-38,'Z'))
    for a in range(45,360,90):
        v,w=14*cos(radians(a)),14*sin(radians(a))
        motor=motor.cut(rod(1.25,6,-2,v,w))
        mount=mount.cut(rod(1.65,8,3,v,w)).cut(rod(3,3,4,v,w))
    if prefix=='P':
        for zc in (-19,19):mount=mount.cut(rod(1.65,8,2.5,0,zc))
    out('_PG27',motor,'pcb')
    out('_mount',mount,'steel','make')
    out('_D8',Dbar(0,20),'amber','ref',go)
# pitch: the motor moves WITH the head. Output and inner races stay on the wrist.
module('P',60,8,0,'head','wrist')
for i in (-1,1):
    n=str(i)
    # flanged housing on inside shell, glued/keyed to shell aperture
    cup=ring(19,16,13,i*71.5,8,0).union(ring(22,16,8,i*69,8,0))
    if i==1:
        for zc in (-19,19):cup=cup.cut(rod(1.25,10,69,8,zc))
    add('P_carrier'+n,cup,'dark')
    add('P_6804_'+n,ring(16,10,7,i*74.5,8,0),'steel','head','ref')
    stub=rod(10,32,i*81,8,0)
    if i==1:stub=stub.cut(Dbar(5,21).translate((60,8,0)))
    pin=rod(2,28,i*92,8,0,'Y')
    add('P_fixed'+n,stub.cut(pin),'amber','wrist')
    cheek=block(10,68,78,92*i,8,-23,13,'X').cut(bore(8,0,10)).cut(pin)
    for a in (-22,22):cheek=cheek.cut(bore(8+a,-48,4))
    if i==1:
        peg=rod(2.5,14,87,8,-26)
        cheek=cheek.cut(peg)
        add('P_bumper',peg,'steel','wrist','ref')
    add('Wrist'+n,cheek,'ivory','wrist')
    add('P_lock'+n,pin,'steel','wrist','ref')
# stationary yaw pedestal
def vz(r,l,x,y,z):return rod(r,l,x,y,z,'Z')
def ann(ro,ri,l,z):return ring(ro,ri,l,0,0,z,'Z')
base=vz(122,7,0,0,3.5).union(ann(122,118,93,53.5)).union(ann(56,50,81,47.5))
base=base.cut(block(30,20,17,0,120,23,4)).cut(block(16,20,20,30,-116,36,3))
for j in range(-2,3):
    for k in range(-3+abs(j),4-abs(j)):
        base=base.cut(rod(1.4,16,k*4,-120,38+j*4,'Y'))
# Fixed 28 mm speaker, baffle adapter seated against curved wall.
add('Audio_fixed',rod(14,14,0,-109,38,'Y'),'dark','fixed','ref')
add('Audio_seal',ring(16,12,4,0,-118,38,'Y').intersect(vz(118,70,0,0,40)),'dark','fixed','ref')
add('Y_plinth',base,'ivory','fixed')
add('Mic_isolator',block(14,17,18,30,-120,36,2),'amber','fixed','ref')
module('Y',0,0,88,'fixed','deck',True)
add('Y_outerSeat',ann(56,50,10,98),'dark','fixed')
add('Y_6816',ann(50,40,10,98),'steel','fixed','ref')
boss=vz(40,10.7,0,0,98.65).cut(Dbar(5,21).rotate((0,0,0),(0,1,0),-90).translate((0,0,88)))
deck=vz(117,10,0,0,109).cut(vz(5,7,0,0,107))
for a in range(0,360,90):
    drill=vz(2.2,22,28*cos(radians(a)),28*sin(radians(a)),106)
    deck=deck.cut(drill)
    boss=boss.cut(drill)
add('Y_hub',boss,'amber','deck')
deck=deck.cut(vz(11,14,-40,72,109))
stop=35+math.degrees(2*asin(4/100))
add('Y_anchor',block(20,27,12,0,105.5,83,4,'Z').cut(vz(4,16,0,100,83)).intersect(vz(118,14,0,0,83)),'dark','fixed')
add('Y_pin',vz(4,22,0,100,89),'steel','fixed','ref')
for i in (-1,1):
    a=radians(stop*i)
    peg=vz(4,20,100*sin(a),100*cos(a),100)
    deck=deck.cut(peg)
    add('Y_stop'+str(i),peg,'amber','deck','ref')
# main shaft and arm bearings
for i in (-1,1):
    n=str(i)
    stand=block(10,76,56,84*i,46,142).edges('|X and >Z').fillet(14)
    stand=stand.cut(bore(24,154,14)).cut(bore(68,154,4))
    for v in (16,76):
        drill=vz(2.1,23,84*i,v,115)
        stand=stand.cut(drill)
        deck=deck.cut(drill)
    if i==1:
        for angle in (40-math.degrees(2*asin(3/25)),76+math.degrees(2*asin(3/25))):
            stopPin=rod(3,14,88,24+25*cos(radians(angle)),154-25*sin(radians(angle)))
            stand=stand.cut(stopPin)
            add('L_stop'+str(round(angle)),stopPin,'steel','deck','ref')
    add('L_pillar'+n,stand,'ivory','deck')
    add('L_6001_'+n,ring(14,6,8,i*84,24,154),'steel','deck','ref')
    for y in [24,68]:
        tag=n+'_'+str(y)
        def turn(b):return b.rotate((0,y,154),(1,y,154),-A)
        arm=block(10,L+24,24,i*107,y-L/2,154,11.98,'X')
        arm=arm.cut(bore(y-L,154,7)).cut(bore(y,154,6 if y==24 else 7))
        if y==24:arm=arm.cut(block(14,4,4,107*i,y,160))
        if i==1 and y==24:
            dog=block(6,35,14,99,36.5,154,6,'X').cut(bore(24,154,6))
            dog=dog.cut(block(8,4,4,99,24,160))
            arm=arm.union(dog)
            lug=rod(3,8,95,49,154)
            arm=arm.cut(lug)
            add('L_lug',turn(lug),'amber','arm24','ref')
        add('Link'+tag,turn(arm),'dark','arm'+str(y))
        add('TopPin'+tag,rod(4,26,100*i,y-38,-48),'steel','wrist','ref')
        add('TopBush'+tag,ring(7,4,10,107*i,y-38,-48),'blue','wrist','ref')
        if y==68:
            add('RearStud'+n,rod(4,34,96*i,y,154),'steel','deck','ref')
            add('RearBush'+n,ring(7,4,10,107*i,y,154),'blue','deck','ref')
        else:
            add('Key'+n,turn(block(16 if i==1 else 10,4,4,104 if i==1 else 107*i,y,160)),'amber','arm24','ref')
shaft=rod(6,226,0,24,154)
for i in (-1,1):shaft=shaft.cut(block(18 if i==1 else 12,4,4,104 if i==1 else 107*i,24,160).rotate((0,24,154),(1,24,154),-A))
# central keys in upper pulley and brake rotor
for x,d in [(56,14),(-55,10)]:
    key=block(d,4,4,x,24,160)
    shaft=shaft.cut(key)
    add('Spline'+str(x),key,'amber','arm24','ref')
add('L_live',shaft,'steel','arm24')
module('L',43,drive,154,'deck','pinion',foot=True)
for v in (-16,16):deck=deck.cut(vz(2.2,15,32,drive+v,109))
add('Y_turntable',deck,'ivory','deck')

# Pitch-line pulleys and 2 mm backing, schematic teeth omitted
for j,(y,rad) in enumerate([(drive,r),(24,Rp)]):
    b=rod(rad,14,56,y,154)
    if j:b=b.cut(bore(24,154,6)).cut(block(16,4,4,56,y,160))
    else:b=b.union(rod(5,12,69,y,154)).cut(Dbar(5,20).translate((43,y,154)))
    add('L_wheel'+str(j),b,'amber','arm24' if j else 'pinion')
def loop(d):
    t=asin((Rp-r)/C)
    a,b=r+d,Rp+d
    x1,x2=drive-a*sin(t),24-b*sin(t)
    h1,h2=a*cos(t),b*cos(t)
    return cq.Workplane('YZ',origin=(51.5,0,154)).moveTo(x1,h1).lineTo(x2,h2).threePointArc((24+b,0),(x2,-h2)).lineTo(x1,-h1).threePointArc((drive-a,0),(x1,h1)).close().extrude(9)
add('L_belt',loop(2).cut(loop(0)),'dark','deck','ref')
# brake on load side, rotor & spring pack reservation
disc=ring(31,6,10,-55,24,154).cut(block(12,4,4,-55,24,160))
add('L_rotor',disc,'steel','arm24')
for i in (-1,1):
    add('L_pad'+str(i),rod(6,5,-55+i*8,24,130),'amber','deck','ref')
cal=block(38,24,25,-55,24,126.5).cut(block(22,30,24,-55,24,133))
add('L_brake_bridge',cal,'blue','deck')
add('L_6900',ring(11,5,6,71,drive,154),'steel','deck','ref')
strut=block(7,32,56,71,drive,142).edges('|X and >Z').fillet(12).cut(bore(drive,154,11))
add('L_nose',strut,'ivory','deck')
# removable guard over the drive; relief for brake, belt and shaft
hood=block(156,130,77,0,-5,152.5,9,'Z').edges('>Z').fillet(6)
hood=hood.cut(block(151,125,79,0,-5,149,7,'Z')).cut(bore(24,154,10))
add('L_hood',hood,'ivory','deck')
# Form a swept service sleeve at neutral for the STEP assembly.
pts=[cq.Vector(*v) for v in loom(A,0)]
wire=cq.Wire.assembleEdges([cq.Edge.makeLine(pts[0],pts[1]),cq.Edge.makeThreePointArc(pts[1],pts[16],pts[-2]),cq.Edge.makeLine(pts[-2],pts[-1])])
add('ServiceSleeve',cq.Workplane('XY',origin=pts[0]).circle(7).sweep(wire),'dark','flex','ref')
assy.export('B4.step')
json.dump(parts,open('.scratch/scene.json','w'))
print('solids',len(parts),flush=True)

