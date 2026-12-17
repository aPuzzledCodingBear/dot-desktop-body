"""Load cases. Positions mm, forces N, moments N mm except columns marked Nm."""
import math,csv
from math import *
from itertools import product
import numpy as np
from pathlib import Path
from motion import C
out=Path('results');out.mkdir(exist_ok=True)
def write(name,keys,rows):
    with (out/(name+'.csv')).open('w') as f:
        w=csv.writer(f);w.writerow(keys.split());w.writerows(rows)
def case(a,alpha,w,factor,ey,share):
    c,s=cos(radians(a)),sin(radians(a))
    # y+ rear, z+ up. Force demanded by translating mass incl. gravity
    acc=.13*np.array([s*alpha+c*w*w,c*alpha-s*w*w])
    gravity=np.array([0,9.81*factor])
    F=2.1*(gravity+acc)
    rearZ=((22+ey)*F[1]-105*F[0])/44
    rear=np.array([-rearZ*c/s,rearZ])
    front=F-rear
    # Four 100g links, rear rods treated as two-force for payload only.
    # Equivalent transverse tip force for all four link masses, two per side
    tangent=np.array([s,c]);axial=np.array([-c,s])
    links=.40*(gravity/2+acc/3)
    drive=(F+links)@tangent*.13
    T=(share*F+.5*links)@tangent
    N=-share*front@axial-.1*gravity@axial
    # reactions of payload alone at each front pivot
    assert abs((front+rear-F)).max()<1e-9
    assert abs(rear@tangent)<1e-9
    return [*F,*rear,*front,drive,N,T,T*.13]
def runloads():
    rows=[]
    for name,a,acc,w,f in [('low',43,0,0,1),('mid',58,0,0,1),('high',73,0,0,1),('stop_down',43,6,.5,1),('stop_up',73,-6,.5,1),('proof',40,0,0,2)]:
        for ey in [-30,0,30]:
            rows.append([name,a,acc,w,f,ey,.70,*case(a,acc,w,f,ey,.70)])
    write('cases','case lift_deg alpha_rad_s2 omega_rad_s g_factor CGy_mm heavy_share Fy Fz rearY rearZ frontY frontZ drive_Nm axial_N transverse_N heavy_Nm',rows)
    # Belt: center distance from exact pitch-line geometry; both directions of load
    belt=[];shafts=[]
    for rev,center,x,left,right in [('B5',62.861,56,43,71),('R1',C,57,46,70)]:
        ang=asin(45/pi/center)
        for t0,delta,sign in product([60,80,100,130],[150,170],[-1,1]):
            if t0<=delta/2:
                belt.append([rev,t0,delta,sign,t0+delta/2,t0-delta/2,'SLACK']);continue
            vec=np.array([-2*t0*cos(ang),sign*delta*sin(ang)])
            norm=np.linalg.norm
            force=norm(vec)
            r1=vec*(right-x)/(right-left);r2=vec-r1
            assert norm(r1+r2-vec)<1e-9 and norm(r2*(right-left)-vec*(x-left))<1e-8
            belt.append([rev,t0,delta,sign,t0+delta/2,t0-delta/2,*vec,force,norm(r1),norm(r2),norm(r1) if rev=='B5' else 0])
            # Simply supported between contact planes. Torque at 30T pitch radius.
            a=x-left;b=right-x;L=a+b
            M=force*a*b/L;d=8 if rev=='B5' else 10
            I=pi*d**4/64
            tor=delta*45/pi
            vm=lambda M,T,d:hypot(32*M/(pi*d**3),sqrt(3)*16*T/(pi*d**3))
            disp=force*a*a*b*b/(3*205000*I*L)
            # Main load shaft. Pulley radial resultant + reactions at outboard links.
            # Sweep payload eccentricity and allow 4 N extra per end vertically for links/hubs
            for off in [-30,30]:
                for bias in [.3,.7]:
                    P=-np.array(case(40,0,0,2,off,bias)[4:6])
                    applied=[(-107,P*bias+[0,-4]),(x,vec),(107,P*(1-bias)+[0,-4])]
                    RB=-sum((k+84)*v for k,v in applied)/168
                    RA=-sum(v for k,v in applied)-RB
                    allF=applied+[(-84,RA),(84,RB)]
                    assert norm(sum(v for k,v in allF))<1e-8 and norm(sum(k*v for k,v in allF))<1e-7
                    main=max(norm(sum((j-k)*v for k,v in allF if k<=j)) for j,v in allF)
                    shafts.append([rev,t0,delta,sign,off,bias,M,vm(M,tor,d),disp,*RA,*RB,norm(RA),norm(RB),main,vm(main,5870,12)])
    write('belt','build T0_N delta_N sign tight slack Fy Fz resultant motorPlane_or_left right motorBeltIdeal',belt)
    write('shafts','build T0 delta sign offset bias jack_M jack_VM_MPa jack_disp_mm leftY leftZ rightY rightZ left_N right_N main_M main_VM_MPa',shafts)
    # Local strength screens, independent upper bounds (not simultaneous design ratings)
    D=[]
    def line(n,v):D.append([n,v]);return v
    for rev in ['B5','R1']:
        S=[q for q in shafts if q[0]==rev]
        B=[q for q in belt if q[0]==rev and len(q)>7]
        for k,j in [('left_reaction_N',9),('right_reaction_N',10),('motor_ideal_N',11)]:line(rev+'_'+k,max(q[j] for q in B))
        for k,j in [('small_VM_MPa',7),('small_disp_mm',8),('main_VM_MPa',16),('A_N',13),('B_N',14)]:line(rev+'_'+k,max(q[j] for q in S))
        mainR=max(max(q[13:15]) for q in S)
        line(rev+'_seat_two_webs_MPa',mainR/(2*10*(2 if rev=='B5' else 6)))
        line(rev+'_seat_edge_nom_MPa',mainR/(10*(2 if rev=='B5' else 6)))
        line(rev+'_main_static_ratio',2370/mainR)
        line(rev+'_main_yield_ratio_Kt2.5',355/(2.5*max(q[16] for q in S)))
    for k,d,b,h,l,torque in [('hub',12,4,2,10,5870),('pinion',10,3,1.5,14,170*45/pi),('arm',12,4,2,10,5870*.7)]:
        F=2*torque/d
        line(k+'_key_shear_MPa',F/(b*l));line(k+'_bearing_MPa',F/(h*l))
    for tag,torque in [('hold',5870),('rated',8000)]:
        pad=torque/(2*.25*24)
        line(tag+'_old_pad_N',pad);line(tag+'_old_bridge_MPa',pad*9*6/(24*8**2))
        line(tag+'_R1_brake_face_M4_shear_MPa',torque/(4*hypot(26,26)*8.78))
        line(tag+'_R1_brake_feet_tension_N',torque/68)
        line(tag+'_R1_plate_two_ligament_MPa',torque/68/(8*5))
    # Worst radial reactions acting at height above deck, bolt groups resist eccentric moment
    for label,P,z,pitch,e in [('main',max(max(q[13:15]) for q in shafts),57,60,22),('jack',max(max(q[9:11]) for q in belt if q[0]=='R1' and len(q)>7),57,26,0)]:
        line(label+'_M4_tension_MPa',(P/2+P*hypot(z,e)/pitch)/8.78)
        line(label+'_M4_shear_MPa',P/(2*8.78))
    # Fork each, conservative cantilever at window with two 10x10 ligaments.
    load=1.0*2*9.81*.7
    I=(46*10**3-26*10**3)/12
    line('fork_weak_MPa',load*96*5/I)
    for mat,E in [('PETG',1800),('Al',69000)]:line('fork_'+mat+'_mm',load*96**3/(3*E*I))
    line('fork_M3_pull_MPa',load*96/(24*5.03))
    # Worst possible off-axis mass bound for low/high with stop deceleration
    for a in [43,73]:
        y=abs(46-130*cos(radians(a)))+30
        z=171+130*sin(radians(a))+105
        # rotating base incl brake budget, lower plinth + ballast
        masses=[(2.1,y,z),(.4,70,235),(5.2,40,160),(2.4,10,55)]
        reserve=sum(m*9.81*(110-r) for m,r,z0 in masses)
        reserve-=2.1*.13*(6+.5**2)*hypot(z,110+y)+.4*.13*(6+.5**2)*hypot(235,180)
        line(f'stop_{a}_tip_N_at_590',reserve/590)
        line(f'stop_{a}_COM_mm',sum(m*r for m,r,k in masses)/sum(m for m,r,k in masses))
    # Dynamic brake sensitivity; energy before impact at lower hard stop
    gT=(2.1+.4/2)*9.81*.13
    J=(2.1+.4/3)*.13**2
    line('horizontal_2x_Nm',2*gT)
    for delay in [.02,.05,.08]:
        # bound using horizontal gravity over entire path, brake torque assumed fully developed after delay
        omega=.5+gT/J*delay;run=.5*delay+.5*gT/J*delay**2
        line(f'delay_{delay}_free_deg',degrees(run))
        line(f'delay_{delay}_total_deg_assume8',degrees(run+J*omega**2/(2*(8-gT))))
    # Structure supported on posts at bottom travel only. Energy model ignores damping.
    theta=asin((238.7+14-171)/130)
    drop=gT*(sin(radians(73))-sin(theta))+.5*J*.5**2
    line('catch_J',drop)
    fpeak=line('linear_spring_single_N',2*drop/.0048)
    line('post_nom_MPa',fpeak/(12*28-2*pi*2.15**2))
    line('post_Euler_N_K2',pi*pi*69000*(28*12**3/12)/(2*118.5)**2)
    line('lug_nom_MPa',fpeak*44/4*6/(10*28**2))
    line('pin_8_single_MPa',fpeak/2/(pi*4**2))
    line('new_yaw_required_Nm',2*((5.2+2.1+.4)*.21**2+.3)*16/(63*.9))
    for load in [2.1,2.52,3.0]:
        h=(load+.4/2)*.13*9.81
        line(f'mass_{load}_brake_Nm',2*h)
        line(f'mass_{load}_reducer_Nm',h*cos(radians(43))/.9)
    write('limits','metric value',D)
    # Reachable proof at 40 degrees is distinct from horizontal torque screen.
    # Conservative independent maxima of axial compression magnitude and 70% of 5.87 Nm.
    F=np.array([-max(abs(q[-3]) for q in rows),.70*5870/130])
    return F
if __name__=='__main__':print(runloads())

