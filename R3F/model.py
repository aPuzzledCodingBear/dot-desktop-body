"""B5-R3F PLA envelope. mm. See README for scope."""
import cadquery as cq
import math,json,trimesh
from math import cos,sin,radians,pi,sqrt,asin
from pathlib import Path
from motion import *
W,D,R,CAM=115,17.1,43.8,81
for p in ['.scratch','bench','images','results']:Path(p).mkdir(exist_ok=True)
def block(w,d,h,x,y,z,r=0,axis='Y'):
    b=cq.Workplane().box(w,d,h)
    if r:b=b.edges('|'+axis).fillet(r)
    return b.translate((x,y,z))
def rod(r,l,x,y,z,axis='X'):
    a={'X':(1,0,0),'Y':(0,1,0),'Z':(0,0,1)}[axis]
    return cq.Workplane().newObject([cq.Solid.makeCylinder(r,l,tuple(p-l*v/2 for p,v in zip((x,y,z),a)),a)])
def bore(y,z,r=4.2):return rod(r,240,0,y,z)

colors={'ivory':'eedfca','dark':'414048','glass':'121317','black':'08090c','steel':'a5a09c','amber':'ed6736','pcb':'3a6766','light':'ffe6ae','lens':'485866','blue':'699ba4'}

assy=cq.Assembly(name='B5_R3F')
parts={}
objects={}
def add(name,b,c='ivory',group='head',kind='make',explode=None):
    assert name not in parts
    if group in ('head','lid','wrist','fork'):b=b.translate((0,Y-8,Z))
    s=b.val()
    assert s.isValid() and len(b.solids().vals())==1,name
    route='PLA' if kind=='make' else 'BUY'
    if name.startswith(('Eye','ClampZone','P_axle','H_spindle','Brake_','P_saddle','H_saddle','ArmFlange','Hub','CatchPath','StopTab')):route='TBD'
    if name.startswith(('LimitedGrommet','Board','L_live','Jack_10')):route='BUY'
    if kind=='graphic':route='VISUAL'
    col=colors[c]
    assy.add(s,name=name,color=cq.Color(*(int(col[i:i+2],16)/255 for i in (0,2,4))))
    f='.scratch/'+name+'.stl'
    s.exportStl(f,tolerance=.045,angularTolerance=.12)
    m=trimesh.load(f)
    assert m.is_volume and max(m.extents)<520,name
    parts[name]=dict(route=route,color=c,file=f,group=group,kind=kind,cc=round(s.Volume()/1000,2))
    objects[name]=s
def ring(ro,ri,l,x,y,z,a='X'):
    return rod(ro,l,x,y,z,a).cut(rod(ri,l+2,x,y,z,a))
# Hollow tub with rolled back, service opening and pivot holes
# Circular front flange. Rear cylinder relieved at fork cheeks only.
def drum(r,depth,y,width):
    return rod(r,depth,0,y,18,'Y').intersect(block(width,depth+2,200,0,y,18))
shell=drum(92,75.5,-.75,156).union(rod(92,4.5,0,-36.25,18,'Y'))
shell=shell.cut(drum(89,82,0,150))
back=drum(92,3,38.5,156).cut(rod(11,24,0,40,-5,'Y'))
# Four internal screw lands for removable rear cover
for x in [-51,51]:
    for z in [-50,86]:
        shell=shell.union(rod(5.5,12,x,31,z,'Y')).cut(rod(1.25,12,x,32,z,'Y'))
        back=back.cut(rod(1.7,6,x,38,z,'Y'))
add('01_Back',back)
shell=shell.cut(bore(8,0,19))
# Upper hinge supported by two ears bonded to shell via front border
for i in (-1,1):
    theta=i*(radians(20)+2*asin(2.5/26))
    peg=rod(2.5,11,80.5,8+26*sin(theta),-26*cos(theta))
    shell=shell.cut(peg)
    add('P_stop'+str(i),peg,'amber','head','ref')
shell=shell.cut(block(15,14,6,18,-23,-66))
add('01_Cowl',shell)
panel=rod(91.5,1.5,0,-39.25,18,'Y').cut(rod(10,8,0,-39,CAM,'Y'))
add('02_Face',panel,'glass',kind='sheet',explode=(0,-70,0))
add('03_Clear',rod(9.8,1.5,0,-39.25,CAM,'Y'),'lens',kind='sheet',explode=(0,-78,0))
tray=rod(W/2+3,10,0,-33.5,0,'Y').cut(rod(W/2+.5,10,0,-31.5,0,'Y'))
tray=tray.cut(rod(R+2,10,0,-38,0,'Y'))
originalTray=tray
tray=tray.cut(block(41,6,38,-17,-27,50)).cut(block(19,6,34,18,-27,-51))
# Integral side tabs to the inner cheeks. Camera shoes bear on the cup floor.
for side in [-1,1]:
    tray=tray.union(block(16,8,24,side*67,-33,0))
    tray=tray.union(block(7,6,9,side*14,-35,58.5).cut(rod(58,20,0,-33.5,0,'Y')))
    tray=tray.cut(rod(1.25,7,side*67,-31,0,'Y'))
    # Removable back straps on 75 mm square M4 pattern; lower power port only.
    strap=block(12,4,87,side*38.5,-17.4,0,3)
    strap=strap.union(block(34,4,12,side*55,-17.4,0))
    strap=strap.union(block(10,10,12,side*67,-24,0))
    for z in [-37.5,37.5]:
        strap=strap.cut(rod(2.25,10,side*37.5,-17.4,z,'Y'))
    strap=strap.cut(rod(1.7,20,side*67,-23,0,'Y'))
    add('LCDstrap'+str(side),strap,'dark')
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
    if up:mount=block(5,46,46,2.5,0,0,5,'X').cut(rod(11.1,8,3,0,0))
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
# Moving bridge in head coordinates. J is the two top pin axes height.
J=-135
def light(tag,x,z,g,out,up):
    def put(n,b,c,group,k):
        if up:b=b.rotate((0,0,0),(0,1,0),-90)
        add(tag+n,b.translate((x,8,z)),c,group,k)
    put('_XC330',block(26,20,34,-13,0,-7,2,'X'),'pcb',g,'ref')
    cup=block(32,26,40,-10,0,-7,4,'X').cut(block(34,20.5,34.5,-11,0,-7,2,'X')).cut(rod(10.4,12,2,0,0))
    # bonded saddle to replaceable plate. Split installation from rear.
    put('_saddle',cup,'dark',g,'make')
    put('_horn',rod(9.5,6,3,0,0),'amber',out,'ref')
light('P',59,0,'head','fork',False)
light('H',0,J+8,'wrist','fork',True)
def faceholes(b,x,z,up=False):
    for phi in range(0,360,90):
        c,s=6*cos(radians(phi)),6*sin(radians(phi))
        b=b.cut(rod(1.1,48,x+(c if up else 0),8+s,z+(0 if up else c),'Z' if up else 'X'))
    return b
for i in (-1,1):
    n=str(i)
    cup=ring(19,16,13,i*71.5,8,0).union(ring(22,16,8,i*69,8,0))
    add('P_seat'+n,cup,'dark')
    add('P_6804_'+n,ring(16,10,7,i*74.5,8,0),'steel','head','ref')
    stub=rod(10,32,i*81,8,0)
    if i==1:stub=faceholes(stub,81,0)
    pin=rod(2,28,i*92,8,0,'Y')
    add('P_axle'+n,stub.cut(pin),'amber','fork')
    cheek=block(10,46,112,92*i,8,-40,0).edges('|X and >Z').fillet(15).cut(bore(8,0,10)).cut(pin)
    cheek=cheek.cut(block(16,26,48,92*i,8,-56,11,'X'))
    if i==1:
        peg=rod(2.5,14,87,8,-26)
        cheek=cheek.cut(peg)
        add('P_bumper',peg,'steel','fork','ref')
    for v in (-4,20):cheek=cheek.cut(rod(1.6,18,i*92,v,-96,'Z'))
    # Shallow recess outside pivot for a non-structural dust cap
    add('ForkCap'+n,rod(14,2,i*98,8,0).edges().fillet(.65),'ivory','fork')
    add('Fork'+n,cheek,'ivory','fork')
    add('P_lock'+n,pin,'steel','fork','ref')
cross=block(194,54,8,0,8,J+35,7,'Z')
bridge=block(194,68,10,0,8,J+19,8,'Z').cut(rod(18.5,14,0,8,J+19,'Z'))
for i in (-1,1):
    lug=block(10,68,28,i*92,8,J).edges('|X and <Z').fillet(10)
    for v in (-14,30):lug=lug.cut(bore(v,J,4))
    bridge=bridge.union(lug)
    bridge=bridge.cut(block(36,46,14,57*i,8,J+19,12,'Z'))
    cross=cross.cut(block(36,37,12,57*i,8,J+35,12,'Z'))
    for v in (-4,20):cross=cross.cut(rod(1.8,12,92*i,v,J+35,'Z'))
# radial fork stops on plate, 3 mm dead band
for i in (-1,1):
    theta=radians(33)+2*asin(2.5/28)
    peg=rod(2.5,12,28*cos(theta),8+i*28*sin(theta),J+24,'Z')
    bridge=bridge.cut(peg)
    add('H_stop'+str(i),peg,'steel','wrist','ref')
moving=rod(2.5,12,28,8,J+31,'Z')
cross=cross.cut(moving)
add('H_lug',moving,'amber','fork','ref')
add('H_6805',ring(18.5,12.5,7,0,8,J+19,'Z'),'steel','wrist','ref')
boss=rod(12.5,17,0,8,J+22.5,'Z')
add('H_spindle',faceholes(boss,0,J+22,True),'amber','fork')
add('H_beam',faceholes(cross,0,J+35,True),'ivory','fork')
add('H_bridge',bridge,'ivory','wrist')
# stationary yaw pedestal
def vz(r,l,x,y,z):return rod(r,l,x,y,z,'Z')
def ann(ro,ri,l,z):return ring(ro,ri,l,0,0,z,'Z')
base=vz(122,7,0,0,3.5).union(ann(122,118,93,53.5)).union(ann(56,50,71,42.5)).cut(vz(30,12,0,0,4)).cut(vz(40,5,0,0,1.5))
base=base.cut(block(30,20,17,0,120,23,4)).cut(block(16,20,20,30,-116,36,3))
for j in range(-2,3):
    for k in range(-3+abs(j),4-abs(j)):
        base=base.cut(rod(1.4,16,k*4,-120,38+j*4,'Y'))
# Fixed 28 mm speaker, baffle adapter seated against curved wall.
add('Audio_fixed',rod(14,14,0,-109,38,'Y'),'dark','fixed','ref')
add('Audio_seal',ring(16,12,4,0,-118,38,'Y').intersect(vz(118,70,0,0,40)),'dark','fixed','ref')
for phi in range(45,360,90):
    base=base.cut(vz(1.65,9,35*cos(radians(phi)),35*sin(radians(phi)),4))
trim=ann(122,120.5,5,12)
base=base.cut(trim)
# Split decorative band at the side seams
for i in [-1,1]:add('Y_trim'+str(i),trim.intersect(block(248,130,10,0,65.2*i,12)),'dark','fixed')
board=block(480,380,18,0,0,-9,6).cut(block(40,216,24,0,87,-9,8))
for side in [-1,1]:
    add('ClampZone'+str(side),block(40,50,32,side*215,-165,16,6),'amber','fixed','ref')
for x in (-64,64):
    for y in (-64,64):
        drill=vz(2.75,40,x,y,-4)
        base=base.cut(drill)
        board=board.cut(drill).cut(vz(5.25,5.5,x,y,-15.25))
        add('BoardHead'+str(x)+'_'+str(y),vz(4.25,5,x,y,-15),'steel','fixed','ref')
        add('BoardNut'+str(x)+'_'+str(y),ring(4.75,2.5,5,x,y,9.5,'Z'),'steel','fixed','ref')
        add('BoardBolt'+str(x)+'_'+str(y),vz(2.5,25,x,y,0),'steel','fixed','ref')
add('Board',board,'dark','fixed','ref')
add('Y_plinth',base,'ivory','fixed')
add('Mic_isolator',block(14,17,18,30,-120,36,2),'amber','fixed','ref')

# Yaw drive. m1, 32:126
from gears import profile
def yawgear(z,x,h):
    return profile(z,.13,1,h).rotate((0,0,0),(1,1,1),-120).translate((x,0,38))

module('Y',79,0,83,'fixed','basePinion',True)
for i in (-1,1):
    add('Y_post'+str(i),block(26,8,81,79,27*i,47.5,2,'Z'),'dark','fixed')
add('Y_pinion',yawgear(32,79,13).cut(Dbar(5,21).rotate((0,0,0),(0,1,0),-90).translate((79,0,83))),'amber','basePinion')
add('Y_outerSeat',ann(56,50,10,83),'dark','fixed')
add('Y_6816',ann(50,40,10,83),'steel','fixed','ref')
boss=ann(40,22,11.5,84.25).union(yawgear(126,0,14).cut(vz(22,20,0,0,97)))
deck=ann(117,22,10,109)
for a in range(0,360,90):
    drill=vz(2.2,29,31*cos(radians(a)),31*sin(radians(a)),105)
    deck=deck.cut(drill);boss=boss.cut(drill)
# downward opening pocket for cartridge's compliant torque tab
boss=boss.cut(block(7,6,14,22,0,84))
add('Y_annulus',boss,'amber','deck')
# exchangeable cartridge. No load through signal path.
flange=ann(40,15,4,2).union(ann(23,15,44,26))
key=block(5,6,10,21,0,48)
flange=flange.cut(key)
for a in range(45,360,90):
    flange=flange.cut(vz(1.8,9,35*cos(radians(a)),35*sin(radians(a)),3))
add('CoreSeat',flange,'blue','fixed')
add('AntiRotation',key,'steel','fixed','ref')
sleeve=ann(15,11,43,48.5).union(ann(20,11,6,51)).cut(key)
add('LimitedGrommet',sleeve,'dark','fixed')
add('LoomCore',vz(7,111,0,0,58.5),'dark','fixed','ref')
stop=35+math.degrees(2*asin(4/100))
add('Y_anchor',block(20,27,12,0,105.5,83,4,'Z').cut(vz(4,16,0,100,83)).intersect(vz(118,14,0,0,83)),'dark','fixed')
add('Y_pin',vz(4,22,0,100,89),'steel','fixed','ref')
for i in (-1,1):
    a=radians(stop*i)
    peg=vz(4,20,100*sin(a),100*cos(a),100)
    deck=deck.cut(peg)
    add('Y_stop'+str(i),peg,'amber','deck','ref')
# R3 two open trays per arm. Print each outside face on the bed.
def export_test(name,s):
    bb=s.BoundingBox()
    s=s.translate((-bb.xmin,-bb.ymin,-bb.zmin))
    path='bench/'+name+'.stl'
    s.exportStl(path,tolerance=.025,angularTolerance=.09)
    mesh=trimesh.load(path)
    assert mesh.is_volume and max(mesh.extents)<245,name
    coupons.append((name,round(mesh.volume/1000,3),*[round(t,2) for t in mesh.extents]))
coupons=[]
def bolts(b,x,y,z,r,hole,length):
    for a in [45,135,225,315]:
        b=b.cut(rod(hole,length,x,y+r*cos(radians(a)),z+r*sin(radians(a))))
    return b
# Conservative round envelope enclosing the full rotating clamp and pinch screw.
def hub(d,face,y,direction):
    boss=1 if d==5 else 2
    c=face-4*direction
    outer=ring(20.1,d,8,c,y,171).union(ring(7,d,boss,face+direction*boss/2,y,171))
    return bolts(outer,c,y,171,8*sqrt(2),2,10)
def nut(x,y,z,length,af):
    return cq.Workplane('YZ',origin=(x-length/2,y,z)).polygon(6,af*2/sqrt(3)).extrude(length)
for i in (-1,1):
    n=str(i)
    stand=block(10,82,79,84*i,43,153.5).edges('|X and >Z').fillet(14)
    stand=stand.cut(bore(24,171,14))
    for v in (16,76):
        drill=vz(2.1,23,84*i,v,115)
        stand=stand.cut(drill)
        deck=deck.cut(drill)
    if i==1:
        for angle in (38-math.degrees(2*asin(3/25)),76+math.degrees(2*asin(3/25))):
            stopPin=rod(3,14,88,24+25*cos(radians(angle)),171-25*sin(radians(angle)))
            stand=stand.cut(stopPin)
            add('L_stop'+str(round(angle)),stopPin,'steel','deck','ref')
    # Rear double shear pedestal spans X89..155 with transverse foot
    stand=stand.union(block(66,24,16,122*i,68,122,3,'X'))
    for x,w in [(129,4),(152,6)]:
        cheek=block(w,24,55,x*i,68,155.5).edges('|X and >Z').fillet(10)
        stand=stand.union(cheek.cut(rod(4.1,12,x*i,68,171)))
    add('L_pillar'+n,stand,'ivory','deck')
    add('L_6001_'+n,ring(14,6,8,i*84,24,171),'steel','deck','ref')
    # Top fork saddle on the outside face of original wrist lug
    bracket=block(58,68,6,i*126,8,J+23,3,'Z')
    bracket=bracket.union(block(8,68,34,i*101,8,J+3))
    for x,w,y0 in [(101,8,-14),(129,4,-14),(129,4,30),(152,6,30)]:
        cheek=block(w,24,32,x*i,y0,J+4).edges('|X and <Z').fillet(10)
        bracket=bracket.union(cheek)
    for y0 in [-14,30]:
        bracket=bracket.cut(rod(4.1,72,i*124,y0,J))
    add("WristBolt"+n,rod(4,18,96*i,30,J),"steel","wrist","ref")
    bracket=bracket.cut(rod(3.25,20,i*141,8,J+23,'Z'))
    add('WristFork'+n,bracket,'ivory','wrist')
    for y,x,b,h in [(24,116,20,38),(68,140,16,32)]:
        tag=n+'_'+str(y)
        def turn(w):return w.rotate((0,y,171),(1,y,171),-A)
        for side in [-1,1]:
            xx=x*i+side*b/4
            piece=block(b/2,L+h,h,xx,y-L/2,171,h/2-.02,'X')
            for mid in [-39.5,-90.5]:
                void=block(b/2-3,39,h-8,x*i+side*(b/2-5)/2,y+mid,171,3,'X')
                piece=piece.cut(void)
            piece=piece.cut(rod(7.1,30,x*i,y-L,171)).cut(rod(7.15 if y==24 else 7.1,30,x*i,y,171))
            if y==24:piece=bolts(piece,x*i,y,171,8*sqrt(2),2.2,28)
            sites=[(116,0),(65,-7),(65,7)]+([(14,0)] if y==68 else [])
            for j,(offset,dz) in enumerate(sites):
                yc,zc=y-offset,171+dz
                piece=piece.cut(rod(1.7,b+2,x*i,yc,zc))
                # Head always on vehicle outside. 3.5 deep round and hex seats.
                if side==i:
                    piece=piece.cut(rod(3.3,4,(x+b/2-1.5)*i,yc,zc))
                    root=(x+b/2-3.5)*i
                    screw=rod(1.5,b-4,root-i*(b-4)/2,yc,zc).union(rod(2.75,3,root+i*1.5,yc,zc))
                    add('Tie'+tag+'_'+str(j),turn(screw),'steel','arm'+str(y),'ref')
                    nn=nut((x-b/2+2.3)*i,yc,zc,2.4,5.5).cut(rod(1.5,b+2,x*i,yc,zc))
                    add('Nut'+tag+'_'+str(j),turn(nn),'steel','arm'+str(y),'ref')
                else:
                    piece=piece.cut(nut((x-b/2+1.5)*i,yc,zc,4,5.85))
            if i==1 and y==24 and side==-1:
                dog=block(3,16,10,96.5,46,171,3,'X').union(block(8,8,10,102,49,171)).union(block(6,15,10,109,45.5,171))
                piece=piece.union(dog).cut(rod(3,18,99,49,171))
            if i==1 or (i==-1 and y==24 and side==1):export_test(('FrontLeftInner' if i==-1 else 'Front' if y==24 else 'Rear')+('' if i==-1 else 'Outer' if side==1 else 'Inner'),piece.val().rotate((0,0,0),(0,1,0),90*side))
            add('Link'+tag+'s'+str(side),turn(piece),'dark','arm'+str(y))
        cx=109 if y==24 else 141
        span=48 if y==24 else 32
        add('TopPin'+tag,rod(4,span,cx*i,y-38,J),'steel','wrist','ref')
        add('TopBush'+tag,ring(7,4,b,i*x,y-38,J),'blue','wrist','ref')
        if y==68:
            add('RearStud'+n,rod(4,32,141*i,y,171),'steel','deck','ref')
            add('RearBush'+n,ring(7,4,16,i*x,y,171),'blue','deck','ref')
        else:
            flange=hub(6,106*i,24,i)
            add('ArmFlange'+n,turn(flange),'amber','arm24','ref')
            pad=bolts(ring(16.5,6.5,3,127.5*i,24,171),127.5*i,24,171,8*sqrt(2),2.2,8)
            add('Spreader'+n,turn(pad),'blue','arm24')
            for angle in [45,135,225,315]:
                cy=24+8*sqrt(2)*cos(radians(angle))
                cz=171+8*sqrt(2)*sin(radians(angle))
                screw=rod(2,30,114*i,cy,cz).union(rod(3.8,2.2,130.1*i,cy,cz))
                add('ArmM4_'+n+'_'+str(angle),turn(screw),'steel','arm24','ref')
            if i==1:
                add('StopDowel',turn(rod(3,14,98,49,171)),'steel','arm24','ref')
    # Independent eye prototype for a future external fall arrester
    stud=rod(3,16,i*141,8,J+22,'Z').union(rod(7,4,i*141,8,J+28,'Z'))
    loop=cq.Workplane().newObject([cq.Solid.makeTorus(9,2.5,(i*141,8,J+39),(0,1,0))])
    add('Eye'+n,stud.union(loop),'amber','wrist','ref')
    add('EyeBack'+n,ring(9,3,1.5,141*i,8,J+19.25,'Z'),'steel','wrist','ref')
    add('EyeNut'+n,ring(5.8,3,4.5,141*i,8,J+16.25,'Z'),'steel','wrist','ref')
add('L_live',rod(6,250,0,24,171),'steel','arm24','ref')

module('L',0,drive,171,'deck','pinion',foot=True)
spacer=block(24,46,17,-7,drive,122.5,3,'Z')
for v in (-16,16):
    hole=vz(2.2,35,-11,drive+v,118)
    deck=deck.cut(hole);spacer=spacer.cut(hole)
add('L_riser',spacer,'steel','deck')
# Interchangeable bridge. No vendor pattern in the blank.
bridge_x=-70
pitch=68
plate_t=8
blank_width=86
brake_D=92
brake_L=45
face=bridge_x+plate_t/2
bridge=block(plate_t,blank_width,103,bridge_x,24,165.5).edges('|X and >Z').fillet(11).cut(bore(24,171,13))
for sign in [-1,1]:
    yy=24+sign*pitch/2
    # Nominal M4 thread envelope, 12 deep, 10 engaged. Counterbore from deck underside.
    bridge=bridge.cut(vz(2,12,bridge_x,yy,120))
    deck=deck.cut(vz(2.25,10,bridge_x,yy,109)).cut(vz(4,4,bridge_x,yy,106))
    screw=vz(2,16,bridge_x,yy,116).union(vz(3.5,4,bridge_x,yy,106))
    screw=screw.cut(cq.Workplane('XY',origin=(bridge_x,yy,104)).polygon(6,3.4641).extrude(2))
    add('Foot_M4_'+str(sign),screw,'steel','deck','ref')
add('Brake_blank',bridge,'blue','deck')
br=ring(brake_D/2,13,brake_L,face+brake_L/2,24,171)
add('Brake_space',br,'amber','deck','ref')
add('Brake_hub',ring(11.9,6,10,-55,24,171),'amber','arm24','ref')
# Split the load path: MJC-25-RD envelope, then a two bearing jackshaft
coupling=rod(12.5,34,25,drive,171).cut(rod(4.1,14,14.5,drive,171)).cut(rod(5.1,14,35.5,drive,171))
add('Jack_coupler',coupling,'blue','pinion','ref')
add('Jack_10',rod(5,54,56.5,drive,171),'steel','pinion','ref')
for x in [46,80]:
    add('Jack_6900_'+str(x),ring(11,5,6,x,drive,171),'steel','deck','ref')
    seat=block(7,38,73,x,drive,150.5).edges('|X and >Z').fillet(13).cut(bore(drive,171,11))
    for yy in (-13,13):
        hole=vz(2.15,26,x,drive+yy,115)
        seat=seat.cut(hole);deck=deck.cut(hole)
    add('Jack_stand'+str(x),seat,'blue','deck')
# Two independent compression stops under the moving end lugs.
# Separate from belt, shaft and electromagnetic brake; not a certified catch.
for side in [-1,1]:
    x=side*92
    post=block(12,28,118.5,x,-52,173.25,2,'Z')
    for yy in (-61,-43):
        drill=vz(2.15,26,x,yy,115)
        post=post.cut(drill);deck=deck.cut(drill)
    post=post.union(vz(9.25,5,x,-52,230)).union(ring(9.25,8,6.2,x,-52,235.6,'Z')).cut(vz(1.25,9,x,-52,229))
    add('Brake_post'+str(side),post,'steel','deck')
    add('Brake_buffer'+str(side),vz(6,11,x,-52,238),'amber','deck','ref')
add('Y_turntable',deck,'ivory','deck')
from gears import profile
for z,y,g,d in [(23,drive,'pinion',5),(46,24,'arm24',6)]:
    gear=profile(z).translate((8,y,171)).cut(rod(7.15,20,66,y,171))
    gear=bolts(gear,66,y,171,8*sqrt(2),2.2,18)
    add('Gear'+str(z),gear,'amber',g)
    add('Hub'+str(z),hub(d,60,y,1),'blue',g,'ref')
    for angle in [45,135,225,315]:
        cy=y+8*sqrt(2)*cos(radians(angle));cz=171+8*sqrt(2)*sin(radians(angle))
        screw=rod(2,20,63,cy,cz).union(rod(3.8,2.2,74.1,cy,cz))
        add('GearM4_'+str(z)+'_'+str(angle),screw,'steel',g,'ref')
        add('Washer'+str(z)+'_'+str(angle),ring(4.5,2.15,1,72.5,cy,cz),'steel',g,'ref')
    export_test('Gear'+str(z),gear.val().rotate((0,0,0),(0,1,0),90))
# no-load bench only, loose running fit on printed posts
jig=block(116,38,6,34.5,0,3,6,'Z')
for x in [0,69]:
    jig=jig.union(vz(6.98,11,x,0,11.5))
export_test('HandJig',jig.val())
# Bench test clevis. Print upright; through holes horizontal.
for b in [16,20]:
    fork=block(58,44,7,0,0,3.5,4,'Z')
    for side in [-1,1]:
        fork=fork.union(block(6,34,47,side*(b/2+4),0,30.5,5,'X'))
    fork=fork.cut(bore(0,37,4.15))
    export_test('Clevis'+str(b),fork.val())
    export_test('Sleeve'+str(b),ring(6.9,4.15,b,0,0,b/2,'Z').val())
hood=block(158,162,112,0,0,170,5,'Z').edges('>Z').fillet(4)
hood=hood.cut(block(153,157,112,0,0,167.5,3,'Z')).cut(bore(24,171,10)).cut(rod(13,28,0,79,133,'Y'))
for x in range(-48,37,8):hood=hood.cut(block(3,10,34,x,80,186,1.45,'Y'))
# Clearance blister for displaced outboard jackshaft bearing
hood=hood.union(block(10.5,48,82,80.25,drive,155,3,'Z')).cut(block(12.5,43,81,77.75,drive,153,2,'Z'))
add('L_hood',hood,'ivory','deck')

# Bench exports use mesh-local bed coordinates
for name in ['LCDstrap1','LCDstrap-1','01_Back','01_Cowl','04_DisplayCradle','06_CameraCup','08_Ear1','10_Shutter','P_seat1','Fork1','Fork-1','Spreader1']:
    body=objects[name]
    angle=-90 if name in ['01_Back','LCDstrap1','LCDstrap-1'] else 90
    if name.startswith(('P_seat','Fork','Spreader')):body=body.rotate((0,0,0),(0,1,0),90)
    else:body=body.rotate((0,0,0),(1,0,0),angle)
    export_test(name,body)
assy.export('B5-R3F.step')
json.dump(parts,open('.scratch/scene.json','w'))
print('solids',len(parts),flush=True)


import csv
with open('routes.csv','w',newline='') as f:
    writer=csv.writer(f,lineterminator='\n')
    writer.writerow(['part','route','group','solid_cc','X','Y','Z'])
    for n,v in parts.items():
        q=objects[n].BoundingBox()
        writer.writerow([n,v['route'],v['group'],v['cc'],round(q.xlen,3),round(q.ylen,3),round(q.zlen,3)])

with open('bench/print.csv','w',newline='') as f:
    w=csv.writer(f,lineterminator='\n');w.writerow(['part','cc','X','Y','Z']);w.writerows(coupons)
