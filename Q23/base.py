# Rebuild J01 with distinct radii on intersecting skirts.
import cadquery as cq
from math import sin,cos,radians
def rod(r,l,x,y,z,a):
 v={'Y':(0,1,0),'Z':(0,0,1)}[a]
 return cq.Workplane().newObject([cq.Solid.makeCylinder(r,l,tuple(p-q*l/2 for p,q in zip((x,y,z),v)),v)])
def ring(r,i,l,x,y,z,a):return rod(r,l,x,y,z,a).cut(rod(i,l+2,x,y,z,a))
def block(w,d,h,x,y,z,r=0,a='Y'):
 b=cq.Workplane().box(w,d,h)
 if r:b=b.edges('|'+a).fillet(r)
 return b.translate((x,y,z))
def xy(r,l,z,x=0,y=0): return rod(r,l,x,y,z,'Z')
def ay(r,l,x,y,z): return rod(r,l,x,y,z,'Y')
def vz(r,l,x,y,z):return xy(r,l,z,x,y)
def ann(ro,ri,l,z,x=0,y=0):return ring(ro,ri,l,x,y,z,'Z')
def sectorz(r0,r1,a0,a1,z,h):
    P=lambda r,a:(r*cos(radians(a)),r*sin(radians(a)))
    return cq.Workplane('XY',origin=(0,0,z-h/2)).moveTo(*P(r0,a0)).lineTo(*P(r1,a0)).threePointArc(P(r1,(a0+a1)/2),P(r1,a1)).lineTo(*P(r0,a1)).threePointArc(P(r0,(a0+a1)/2),P(r0,a0)).close().extrude(h)
base=(cq.Workplane('XZ').polyline([(19.25,0),(105,0),(105,8),(96,8),(96,18),(86,18),(86,8),
    (26,8),(26,16),(12.35,16),(12.35,6),(19.25,6)]).close().revolve(360,(0,0),(0,1)))
yawXY=(0,-48)
base=base.union(ann(105,100,86,-42.5)).cut(xy(16,28,5,*yawXY))
# Base inlet path is open from the low back wall. Front mic opening is on the lower cabinet.
base=base.cut(block(25,18,19,0,104,-40))
YAW_PG_Z=-12
# Body anti-rotation cage retains by motor square; bottom plate is the axial closure.
yaw_cage=block(52,52,24,-0,-48,-63).cut(block(42.95,42.95,36,0,-48,-63))
for i in (-1,1):
    yaw_cage=yaw_cage.union(block(12,31,22,i*24,-76,-63))
yaw_cage=yaw_cage.union(block(45,24,22,0,-94,-63).intersect(xy(104.6,54,-63)))
base=base.union(yaw_cage).cut(block(43.25,43.25,52,0,-48,-66))

# Positive seat around motor flange (above the 35mm gear case).
base=base.union(ann(23,11.4,8,YAW_PG_Z+4,0,-48))
base=base.union(block(35,28,12,0,-69,-4)).cut(xy(16.2,12,1,0,-48))
base=base.cut(xy(11.4,10,YAW_PG_Z+4,0,-48))

# Annular hard stops, independent of servo calibration, with nominal CAD clearance.
for qa in [(64,70.5),(109.5,116)]:base=base.union(sectorz(71,85,*qa,11.5,9.0))
# Front speaker and manually detachable USB microphone.
# Exact envelope references: Adafruit 1890 speaker + 3367 USB mic; no sourcing guarantee.
speaker_x=-42
speaker_y=-94
audio_z=-44
base=base.cut(ay(15.2,22,speaker_x,-97,audio_z))
base=base.union(block(37,15,36,speaker_x,-91.0,audio_z,3,'Y').intersect(xy(104.5,80,-44)).cut(ay(14.5,27,speaker_x,-92,audio_z)))
mx,my,mz=42,-89,-39
base=base.cut(block(28,28,15,mx,-97,mz,2,'Y'))
mguide=block(28,32,18,mx,-94,mz,2,'Y').intersect(xy(104.85,82,-43))
mguide=mguide.cut(block(21.9,40,10.7,mx,-94,mz))
base=base.union(mguide)
# Two physical detents: one connected, one fully disconnected, 17 mm between.
# Printed spring lies in the XY fatigue-friendly direction after supported base slicing.
mic_tip=(30.48,-101.0,mz)
MIC_NIB=cq.Solid.makeSphere(1.31,mic_tip)
base=base.cut(block(3.8,18.3,6.1,30.0,-93.9,mz))
beam=block(1.30,20.0,3.9,30.22,-93.15,mz).union(cq.Workplane().newObject([MIC_NIB]))
base=base.union(beam)
usb_f=block(16.5,21.4,9.25,mx,-68.4,mz,1.6,'Y').cut(block(13.2,14.0,5.2,mx,-77.1,mz))
# Open-topped carriage, supported by rails; pull outward to sever all contacts.
# Detent and locks are bench samples, not guaranteed tactile pull loads.
# Rear driver compartments are exact rectangular case envelopes; terminal cable plugs
# require the reserved back-access zone, not an assumed manufacturer connector model.
for i in (-1,1):
    dx=46*i
    tray=block(59,91,5,dx,21,-69.5,2,'Z')
    for j in (-1,1):tray=tray.union(block(4.3,84.0,12,dx+j*29.0,21,-64.1,1,'Z'))
    tray=tray.union(block(59,7,19,dx,-25,-60.8,2,'Z'))
    tray=tray.union(block(32,20,6,i*85,32,-69.4))
    base=base.union(tray.intersect(xy(104.85,90,-46)))
base=base.cut(ay(14.32,24,speaker_x,-91,audio_z))
for si in (-1,1):base=base.cut(block(55.6,86.8,54,46*si,21,-72,1.2,'Z'))
base=base.cut(xy(18.42,36.2,-29.5,0,-48))
base=base.cut(block(43.5,43.5,56,0,-48,-66))

# Four twist-lock floors: push up with lugs at +19 degrees, turn -19 to seat.
for q in (0,90,180,270):
    base=base.union(sectorz(98.0,104.85,31+q,53+q,-86.8,4.0))
    base=base.cut(sectorz(97.8,103.8,28+q,57+q,-85.55,3.0))
    base=base.cut(sectorz(97.6,104.2,54+q,69+q,-87.8,8.0))
