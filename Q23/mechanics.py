"""Independent interval and corner tests using the actual Q23 witness boxes.
Each row tests ONE ear, with zero credit for J01/J04/J05, ram or opposite side.
"""
from math import *
import numpy as np,json,csv
from itertools import product
def rot(i,t):
 a=radians(t);c,s=cos(a),sin(a)
 m=np.eye(3);j=(i+1)%3;k=(i+2)%3
 m[j,j]=m[k,k]=c;m[j,k]=-s;m[k,j]=s
 return m
Y=38-78*cos(radians(55));Z=205+78*sin(radians(55))
corners=np.array(list(product([89,143],[-14.5,14.5],[210-Z,230-Z])))
# A witness point on the bottom face proves contact with the fixed shelf.
metric=[]
for side,t,b,p,dx,dy,rx,ry in product([-1,1],[51,55,59],[-12,0,12],[-6,0,6],*([[-3,3]]*4)):
 pos=np.array([0,38-78*cos(radians(t)),205+78*sin(radians(t))])
 def place(x):
  q=x@rot(2,p).T+pos
  q=q@rot(2,b).T
  center=pos@rot(2,b).T
  return (q-center)@rot(0,rx).T@rot(1,ry).T+center+[dx,dy,0]
 pts=place(corners*[side,1,1])
 x,y,z=place(np.array([133*side,0,210-Z]))
 metric.append([side,t,b,p,dx,dy,rx,ry,min(abs(x)-116,157-abs(x),73-abs(y+7)),z-195,min(pts[:,2])-195,157-max(abs(pts[:,0]))])
with open('witness.csv','w') as fp:
 w=csv.writer(fp,lineterminator='\n');w.writerow('side lift yaw pan dx dy roll tilt edge_mm drop_mm bottom_mm post_mm'.split());w.writerows(metric)
M=np.array(metric)
out={'witness':dict(count=len(M),minima=M[:,8:].min(axis=0).tolist(),max_drop=M[:,9].max(),miss=int(sum(M[:,8]<=0)),precontact_or_post_risk=int(sum(M[:,10:].min(axis=1)<=0)))}
# Actual ram moment per unit force and offset to solid bar centre in co-rotating frame.
angles=[]
for t in np.linspace(51,59,321):
 a=radians(t);y,z=46-45*cos(a),29+45*sin(a);d=hypot(y,z)
 j=(y*45*sin(a)+z*45*cos(a))/d
 v=rot(0,t-55)@np.array([0,y/d,z/d])
 off=[0,14-45*cos(radians(55))-7,105+45*sin(radians(55))-135]
 torque=abs(np.cross(off,v)[0])
 # rectangular torsion coefficient reduced to 0.20. Full torque charged to one half.
 bend=9.5*6*(abs(v[2])/(15*16**2)+abs(v[1])/(16*15**2))
 shear=torque/(.20*16*15**2)
 vm=hypot(bend,sqrt(3)*shear)
 center=[0,14-45*cos(radians(55))-9.5,105+45*sin(radians(55))-135.5]
 central=35*6*(abs(v[2])+abs(v[1]))/8000
 tv=abs(np.cross(center,v)[0])/(.2*8000)
 angles.append([t,d,j,torque,max(bend,central),max(vm,hypot(central,sqrt(3)*tv)),vm,hypot(central,sqrt(3)*tv)])
a=np.array(angles)
m=1.8;v=.15;g=9.81
drop=ceil(max(M[:,9]))/1000
# Amplitude model for an initially uncompressed linear stop. No damping credit.
impact=[]
for mm in [1,2,4,6]:
 peak=2*(m*g*(drop+mm/1000)+.5*m*v*v)/(mm/1000)
 impact.append([mm,peak,6*peak*46/(29*20**2),6*peak*41/(29*32**2),peak*0.133])
out['drop_m']=drop;out['impact_mm_N_earMPa_shelfMPa_rollNm']=impact
# Do not silently carry the old light payload through a heavier geometry.
loads=[]
for mass in [1.31339,1.8,2.2]:
 demand=(mass*9.81*.078*cos(radians(51))+.00833*radians(100))*1e3/min(a[:,2])
 loads.append([mass,demand,2*demand])
out['loads_kg_N_2xN']=loads
out['bar']=dict(minima=a.min(axis=0).tolist(),maxima=a.max(axis=0).tolist(),nominal_limit=12/max(a[:,5]),K15_limit=8/max(a[:,5]),cases=[[F,33.39*F/128,max(a[:,4])*F,max(a[:,5])*F,1.5*max(a[:,5])*F] for F in [20.37,40.75,75,128,180,256]])
out['rise_52_58_mm']=78*(sin(radians(58))-sin(radians(52)))
out['tilt']=dict(free_standing_push_N=[9.81*kg*(.09-.04)/.47 for kg in [3,4]],single_ear_gravity_roll_Nm=m*g*.133)
with open('mechanics.json','w') as fp:json.dump(out,fp,indent=2)
print(out)

