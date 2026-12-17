"""Pure Python screening model. mm/N/MPa unless marked. Run in PLA-study."""
import csv
from math import *
from itertools import product
from pathlib import Path
def write(name,header,rows):
    with Path(name+'.csv').open('w',newline='') as f:
        w=csv.writer(f,lineterminator='\n')
        w.writerow(header.split())
        w.writerows([[round(v,6) if isinstance(v,float) else v for v in row] for row in rows])
# pitch, (axial width, depth, X centre) front, rear. Opposite side mirrored.
designs={'A':(44,(18,26,115),(18,24,115)),
         'B':(44,(20,38,116),(16,32,140)),
         'C':(84,(20,50,116),(20,50,116))}
L=130
g=9.81
rho=1.24e-6
def section(d,front,t,fill):
    b,h,x=d
    a,bh=b-2*t,h-2*t
    I=(b*h**3-a*bh**3)/12
    # Pockets stop 20 mm before each pin. Solid semicircular ends; OD14 upper and rear bushes.
    holes=pi*(7**2+(6 if front else 7)**2)
    volume=b*(h*L+pi*h*h/4-holes)-a*bh*90*(1-fill)
    mass=volume*rho
    return I,mass,2*t*bh
def tip(F,d,t,E):
    b,h,x=d
    I,_,shear=section(d,True,t,0)
    # Timoshenko bound for the prismatic portion only; ignore solid end stiffness increase.
    return F*(L**3/(3*E*I)+L/(.83*shear*E/(2*(1+.35))))
sections=[];sweep=[];drive=[];joints=[];stability=[];drop=[]
pa=radians(20)
eps=(sqrt(27**2-(25*cos(pa))**2)+sqrt(52**2-(50*cos(pa))**2)-75*sin(pa))/(2*pi*cos(pa))
assert 1<eps<2
print('contact ratio',eps,'min pitch for 50+5',55/sin(radians(43)))
for label,(p,d,e) in designs.items():
    b,h,x=d;v,k,u=e
    for i in range(301):
        angle=43+i/10
        a=radians(angle);s=sin(a);c=cos(a)
        # Finite parallel capsule projections overlap along their length.
        assert p*c<L
        planar=p*s-(h+k)/2
        axial=abs(x-u)-(b+v)/2
        gap=hypot(max(0,planar),max(0,axial))
        # Rear upper and lower pins span X from support to rear arm. Closest is rear upper.
        pin=p*s-h/2-4
        # Check the front through shaft crossing rear plane if it extends there.
        shaft=p*s-k/2-6 if x+b/2>=u-v/2 else None
        wristY=24+p/2-L*c
        # Keep front axis Y=24. Original catch centred Y=-52 spans +/-9.25.
        overlap=min(wristY+p/2+12,-52+9.25)-max(wristY-p/2-12,-52-9.25)
        # expanded rear fixed support with 8 mm radius on 117 turntable
        sweep.append([label,angle,planar,axial,gap,pin,shaft,x-b/2-97,wristY,overlap,117-hypot(84,24+p)-8])
        assert gap>=5 and pin>0 and (shaft is None or shaft>0)
    for t,fill in [(3,.2),(4,.4)]:
        I,m,As=section(d,True,t,fill);Ir,mr,_=section(e,False,t,fill)
        # Four joint ends per side; constant 100 g moving hardware allowance for all cases
        arms=2*(m+mr)+.100
        for eta in [1,.7,.5]:
            sections.append([label,t,fill,eta,I,Ir,As,2000*(m+mr),arms,*[tip(F,d,t,eta*2750) for F in (11.26409,31.60769,60.30769)]])
        for M in (2.108,1.6,2.52):
            H=(M+arms/2)*g*.13
            J=(M+arms/3)*.13**2
            E=H*(sin(radians(73))-sin(radians(38.937)))+.5*J*.5**2
            drop.append([label,t,M,H,2*H,degrees(.5*.020+H*.02**2/(2*J)),E,2*E/.0048])
            for mode,alpha,w,fac,angle in [('low',0,0,1,43),('high',0,0,1,73),('stop',6,.5,1,43),('proof',0,0,2,43)]:
                a=radians(angle);c=cos(a);s=sin(a)
                torque=fac*H*c+alpha*J
                # motor output = torque before the 2:1 final gear at assumed efficiency 90%
                motor=torque/1.8
                Ft=motor*1000/25
                Fr=Ft*tan(pa);R=hypot(Ft,Fr)
                # jackshaft supports at 46 and 70, mesh plane 57; pinion Lewis approximation
                tooth=Ft/(14*2*pi*(.154-.912/25))
                drive.append([label,t,M,mode,torque,motor,3/motor,Ft,Fr,R,R*13/24,R*11/24,tooth,2*tooth])
                Fy=M*.13*(s*alpha+c*w*w)
                Fz=M*(fac*g+.13*(c*alpha-s*w*w))
                for offset in (-30,0,30):
                    rearZ=((p/2+offset)*Fz-105*Fy)/p
                    rearY=-c/s*rearZ
                    frontY,frontZ=Fy-rearY,Fz-rearZ
                    assert abs(p*rearZ-((p/2+offset)*Fz-105*Fy))<1e-8
                    # 70% high side plus allocation of arm weight and inertia at pin (screen)
                    q=arms/2*(fac*g+.13*(abs(alpha)+w*w))
                    P=.7*hypot(frontY,frontZ)+q
                    Q=.7*hypot(rearY,rearZ)+q
                    # steel pins in single shear, cantilever from lug outer face 97 or rear post 89
                    stress=max(P*(x-97),Q*(u-89))*32/(pi*8**3)
                    # two main bearings X +/-84. Two front loads + gear allowed to act in same direction
                    # use triangle inequality for reaction envelopes; +/-4 N hardware not double counted
                    reactions=[]
                    for side in (-1,1):
                        loads=[(-x,.3*hypot(frontY,frontZ)+q),(x,P),(57,R)]
                        reactions.append(sum(abs(84+side*loc)*force/168 for loc,force in loads))
                    joints.append([label,t,M,mode,offset,P,Q,stress,max(P,Q)/(pi*16),max(P/(14*b),Q/(14*v)),max(reactions),tip(.7*torque*1000/L,d,t,1925),.7*torque*1000/12/2/(4*b)])
            # independent mass model, no credit for reducing lift when replacing the base
            for fixed,turn,ballast in [(3.059,4.0,0),(1.2,2.0,0),(1.2,2.0,2)]:
                for angle in (43,73):
                    a=radians(angle);Y=abs(24+p/2-L*cos(a))+30;Z=171+L*sin(a)+105
                    weights=[(fixed,10),(turn,40),(ballast,0),(arms,75),(M,Y)]
                    rad=sum(mass*r for mass,r in weights)/sum(mass for mass,r in weights)
                    reserve=sum(mass*g*(110-r) for mass,r in weights)-.13*6.25*(M*hypot(Z,110+Y)+arms*hypot(235,185))
                    stability.append([label,t,M,fixed,turn,ballast,angle,rad,reserve/590,max(0,(590*10-reserve)/(110*g))])
write('sections','design wall fill E_ratio Ifront Irear web_area PLA_grams moving_links_kg gravity_mm load5p87_mm load11p2_mm',sections)
write('sweep','design deg planar axial gap rearPinGap frontShaftGap wristSideGap wristY stopOverlapY rearSeatRadialMargin',sweep)
write('gear','design wall payload mode lift_Nm motor_Nm continuous_ratio Ft_N Fr_N Fn_N left_N right_N Lewis_MPa Lewis_K2_MPa',drive)
write('pins','design wall payload mode bias front_N rear_N bend8_MPa shear8_MPa bush_MPa bearing_bound_N tip70_mm flange2of4_MPa',joints)
write('fall','design wall payload horizontal_Nm double_Nm free20_deg energy_J single_N',drop)
write('base','design wall payload fixed turn ballast deg CG_radius_mm tip_N extra_to_10N_kg',stability)
for data in [sections,sweep,drive,joints,drop,stability]:print(len(data))
# 23/46 trial, 12 wide at X58 is a subset of the checked 14 wide X57 envelope.
alts=[]
for row in drive:
    label,t,M,mode,torque,motor=row[:6]
    Ft=motor*1000/23
    Fn=Ft/cos(pa)
    Lewis=Ft/(12*2*pi*(.154-.912/23))
    contact=(sqrt(25**2-(23*cos(pa))**2)+sqrt(48**2-(46*cos(pa))**2)-69*sin(pa))/(2*pi*cos(pa))
    # roll gear mass upper proxy, solid cylinders with through bores only
    mass=pi*12*(25**2-5**2+48**2-6**2)*rho
    alts.append([label,t,M,mode,torque,motor,Ft,Ft*tan(pa),Fn,Fn/2,Lewis,2*Lewis,contact,mass])
write('gear23','design wall payload mode lift_Nm motor_Nm Ft Fr Fn each_support_N Lewis_MPa K2_MPa eps disk_kg',alts)
# 12 mm shaft flange at bolt radius 12 with two effective bolts. Ø8/10 rear pin sensitivity.
for row in joints:
    if row[:5]==['B',4,2.108,'proof',30]:
        for diameter in (8,10):
            q=row[6];length=51
            print('rear stud',diameter,q*length*32/(pi*diameter**3),q*length**3/(3*205000*pi*diameter**4/64))
updated=[]
for row in joints:
    label,t,M,mode,bias,P,Q=row[:7]
    if label!='B' or t!=4:continue
    Fn=next(item[8] for item in alts if item[:4]==row[:4])
    fac=2 if mode=='proof' else 1
    q=(next(z[8] for z in sections if z[:2]==["B",4]))/2*(fac*g+(.13*6.25 if mode=='stop' else 0))
    # Both possible heavy sides and both bearings. Pull a conservative load to each bearing separately.
    react=max(sum(abs(84+side*x)*f/168 for x,f in
              [(hand*116,P),(-hand*116,.3*(P-q)/.7+q),(58,Fn)])
              for side,hand in product([-1,1],repeat=2))
    updated.append(row[:7]+[react,Q*51*32/(pi*10**3),Q*51**3/(3*205000*pi*10**4/64)])
write('joint23','design wall payload mode bias front_N rear_N main_bearing_bound_N bend10_MPa flex10_mm',updated)
