"""B5-R2 stress study. mm. See README for scope."""
import cadquery as cq
import math,json,trimesh
from math import cos,sin,radians,pi,sqrt,asin
from pathlib import Path
from motion import *
W,D,R,CAM=115,17.1,43.8,81
for p in ['.scratch','PLA','LPBF','images','results']:Path(p).mkdir(exist_ok=True)
def block(w,d,h,x,y,z,r=0,axis='Y'):
    b=cq.Workplane().box(w,d,h)
    if r:b=b.edges('|'+axis).fillet(r)
    return b.translate((x,y,z))
def rod(r,l,x,y,z,axis='X'):
    a={'X':(1,0,0),'Y':(0,1,0),'Z':(0,0,1)}[axis]
    return cq.Workplane().newObject([cq.Solid.makeCylinder(r,l,tuple(p-l*v/2 for p,v in zip((x,y,z),a)),a)])
def bore(y,z,r=4.2):return rod(r,240,0,y,z)

colors={'ivory':'eedfca','dark':'414048','glass':'121317','black':'08090c','steel':'a5a09c','amber':'ed6736','pcb':'3a6766','light':'ffe6ae','lens':'485866','blue':'699ba4'}

assy=cq.Assembly(name='B5_R2')
parts={}
objects={}
def add(name,b,c='ivory',group='head',kind='make',explode=None):
    assert name not in parts
    if group in ('head','lid','wrist','fork'):b=b.translate((0,Y-8,Z))
    s=b.val()
    assert s.isValid() and len(b.solids().vals())==1,name
    route='LPBF' if kind=='make' else 'BUY'
    if name.startswith(('01_Cap','10_Shutter','08_Ear','L_hood','Y_trim','ForkCap')):route='PLA'
    if name.startswith(('L_live','Jack_10','P_axle','H_spindle')):route='SHAFT'
    if name.startswith(('L_wheel','Y_pinion','LimitedGrommet','Jack_key')):route='BUY'
    if name.startswith(('Brake_space','Brake_hub')):route='TBD'
    col=colors[c]
    if route=='LPBF':s.exportStep('LPBF/'+name+'.step')
    assy.add(s,name=name,color=cq.Color(*(int(col[i:i+2],16)/255 for i in (0,2,4))))
    f=('PLA/' if route=='PLA' else '.scratch/')+name+'.stl'
    s.exportStl(f,tolerance=.045,angularTolerance=.12)
    m=trimesh.load(f)
    assert m.is_volume and max(m.extents)<250,name
    parts[name]=dict(route=route,color=c,file=f,group=group,kind=kind,cc=round(s.Volume()/1000,2))
    objects[name]=s
def ring(ro,ri,l,x,y,z,a='X'):
    return rod(ro,l,x,y,z,a).cut(rod(ri,l+2,x,y,z,a))
# Hollow tub with rolled back, service opening and pivot holes
def tub(w,d,h,y,r,roll):
    return block(w,d,h,0,y,18,r).edges('>Y').fillet(roll)
shell=tub(156,78.5,182,.75,42,16).cut(tub(150,80,176,-3,39,13))
shell=shell.cut(bore(8,0,19))
shell=shell.cut(rod(11,24,0,40,-5,'Y'))
# Upper hinge supported by two ears bonded to shell via front border
for i in (-1,1):
    theta=i*(radians(20)+2*asin(2.5/26))
    peg=rod(2.5,11,80.5,8+26*sin(theta),-26*cos(theta))
    shell=shell.cut(peg)
    add('P_stop'+str(i),peg,'amber','head','ref')
# The metal centre band contains both bearing bores and pitch stops.
add('01_Cowl',shell.intersect(block(200,120,68,0,0,0)),'ivory')
for i in [-1,1]:
    add('01_Cap'+str(i),shell.intersect(block(200,120,120,0,0,i*94.2)))
# Black insert, recessed optically clear circular regions shown with black display behind
panel=block(155,1.5,181,0,-39.25,18,41.5).cut(rod(10,8,0,-39,CAM,'Y'))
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
add('Y_plinth',base,'ivory','fixed')
add('Mic_isolator',block(14,17,18,30,-120,36,2),'amber','fixed','ref')

# Offset spur drive. Gears are pitch surfaces, m1, 32:126
module('Y',79,0,83,'fixed','basePinion',True)
for i in (-1,1):
    add('Y_post'+str(i),block(26,8,81,79,27*i,47.5,2,'Z'),'dark','fixed')
add('Y_pinion',vz(16,13,79,0,96.5).cut(Dbar(5,21).rotate((0,0,0),(0,1,0),-90).translate((79,0,83))),'amber','basePinion')
add('Y_outerSeat',ann(56,50,10,83),'dark','fixed')
add('Y_6816',ann(50,40,10,83),'steel','fixed','ref')
boss=ann(40,22,11.5,84.25).union(ann(63,22,14,97))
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
# Alternate insert supplied independently, removed for wired build.
alt=cq.Assembly(name='Alternative')
alt.add(flange.val(),name='Seat')
alt.add(ann(15,8.2,18,45).union(ann(20,8.2,6,51)).cut(key).val(),name='LowerClamp')
alt.add(key.val(),name='Key')
alt.add(vz(8,37,0,0,66.5).val(),name='LPM_reference')
alt.add(ann(21,8.2,7,87).union(block(5,4,5,22,0,87)).val(),name='FloatingDriveBlank')
alt.export('Cartridge.step')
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
    stand=block(10,82,79,84*i,43,153.5).edges('|X and >Z').fillet(14)
    stand=stand.cut(bore(24,171,14)).cut(bore(68,171,4))
    for v in (16,76):
        drill=vz(2.1,23,84*i,v,115)
        stand=stand.cut(drill)
        deck=deck.cut(drill)
    if i==1:
        for angle in (38-math.degrees(2*asin(3/25)),76+math.degrees(2*asin(3/25))):
            stopPin=rod(3,14,88,24+25*cos(radians(angle)),171-25*sin(radians(angle)))
            stand=stand.cut(stopPin)
            add('L_stop'+str(round(angle)),stopPin,'steel','deck','ref')
    add('L_pillar'+n,stand,'ivory','deck')
    add('L_6001_'+n,ring(14,6,8,i*84,24,171),'steel','deck','ref')
    for y in [24,68]:
        tag=n+'_'+str(y)
        def turn(b):return b.rotate((0,y,171),(1,y,171),-A)
        width=26 if y==24 else 24
        arm=block(10,L+width,width,i*107,y-L/2,171,width/2-.02,'X')
        arm=arm.cut(bore(y-L,171,7)).cut(bore(y,171,6 if y==24 else 7))
        if y==24:arm=arm.cut(block(14,4,4,107*i,y,177))
        if i==1 and y==24:
            dog=block(6,35,14,99,36.5,171,6,'X').cut(bore(24,171,6))
            dog=dog.cut(block(8,4,4,99,24,177))
            arm=arm.union(dog)
            lug=rod(3,8,95,49,171)
            arm=arm.cut(lug)
            add('L_lug',turn(lug),'amber','arm24','ref')
        add('Link'+tag,turn(arm),'dark','arm'+str(y))
        add('TopPin'+tag,rod(4,26,100*i,y-38,J),'steel','wrist','ref')
        add('TopBush'+tag,ring(7,4,10,107*i,y-38,J),'blue','wrist','ref')
        if y==68:
            add('RearStud'+n,rod(4,34,96*i,y,171),'steel','deck','ref')
            add('RearBush'+n,ring(7,4,10,107*i,y,171),'blue','deck','ref')
        else:
            add('Key'+n,turn(block(16 if i==1 else 10,4,4,104 if i==1 else 107*i,y,177)),'amber','arm24','ref')
shaft=rod(6,226,0,24,171)
for i in (-1,1):shaft=shaft.cut(block(18 if i==1 else 12,4,4,104 if i==1 else 107*i,24,177).rotate((0,24,171),(1,24,171),-A))
# central keys in upper pulley and brake rotor
for x,d in [(57,14),(-55,10)]:
    key=block(d,4,4,x,24,177)
    shaft=shaft.cut(key)
    add('Spline'+str(x),key,'amber','arm24','ref')
add('L_live',shaft,'steel','arm24')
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
# Example near-net stock, build plate tabs and supports excluded
stock=block(plate_t+.8,blank_width,103.5,bridge_x,24,165.25).edges('|X and >Z').fillet(11).cut(bore(24,171,12.6))
stock.val().exportStep('Bridge-stock.step')
add('Brake_blank',bridge,'blue','deck')
br=ring(brake_D/2,13,brake_L,face+brake_L/2,24,171)
add('Brake_space',br,'amber','deck','ref')
add('Brake_hub',ring(11.9,6,10,-55,24,171).cut(block(12,4,4,-55,24,177)),'amber','arm24','ref')
# Split the load path: MJC-25-RD envelope, then a two bearing jackshaft
coupling=rod(12.5,34,25,drive,171).cut(rod(4.1,14,14.5,drive,171)).cut(rod(5.1,14,35.5,drive,171))
add('Jack_coupler',coupling,'blue','pinion','ref')
key=block(14,3,3,57,drive,176)
js=rod(5,45,52.5,drive,171).cut(key)
add('Jack_10',js,'steel','pinion')
add('Jack_key',key,'amber','pinion')
for x in [46,70]:
    add('Jack_6900_'+str(x),ring(11,5,6,x,drive,171),'steel','deck','ref')
    seat=block(7,38,73,x,drive,150.5).edges('|X and >Z').fillet(13).cut(bore(drive,171,11))
    for yy in (-13,13):
        hole=vz(2.15,26,x,drive+yy,115)
        seat=seat.cut(hole);deck=deck.cut(hole)
    add('Jack_stand'+str(x),seat,'blue','deck')
# Two independent compression stops under the moving end lugs.
# Separate from belt, keyed shaft and electromagnetic brake; not a certified catch.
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
for j,(y,rad) in enumerate([(drive,r),(24,Rp)]):
    b=rod(rad,14,57,y,171)
    if j:b=b.cut(bore(24,171,6)).cut(block(16,4,4,57,y,177))
    else:b=b.cut(bore(drive,171,5)).cut(key)
    add('L_wheel'+str(j),b,'amber','arm24' if j else 'pinion')
def loop(d):
    t=asin((Rp-r)/C)
    a,b=r+d,Rp+d
    x1,x2=drive-a*sin(t),24-b*sin(t)
    h1,h2=a*cos(t),b*cos(t)
    return cq.Workplane('YZ',origin=(52.5,0,171)).moveTo(x1,h1).lineTo(x2,h2).threePointArc((24+b,0),(x2,-h2)).lineTo(x1,-h1).threePointArc((drive-a,0),(x1,h1)).close().extrude(9)
add('L_belt',loop(2).cut(loop(0)),'dark','deck','ref')

hood=block(158,156,109,0,-3,168.5,5,'Z').edges('>Z').fillet(4)
hood=hood.cut(block(153,151,109,0,-3,166,3,'Z')).cut(bore(24,171,10)).cut(rod(13,24,0,75,133,'Y'))
# Rear ventilation bank
for x in range(-48,49,8):
    hood=hood.cut(block(3,10,34,x,74,186,1.45,'Y'))
add('L_hood',hood,'ivory','deck')
assy.export('B5-R2.step')
json.dump(parts,open('.scratch/scene.json','w'))
print('solids',len(parts),flush=True)


import csv
with open('routes.csv','w',newline='') as f:
    writer=csv.writer(f,lineterminator='\n')
    writer.writerow(['part','route','group','solid_cc','X','Y','Z'])
    for n,v in parts.items():
        q=objects[n].BoundingBox()
        writer.writerow([n,v['route'],v['group'],v['cc'],round(q.xlen,3),round(q.ylen,3),round(q.zlen,3)])
        if v['route']=='LPBF':
            a=cq.importers.importStep('LPBF/'+n+'.step').val()
            assert a.isValid() and abs(a.Volume()-objects[n].Volume())<10,n
