import json
from math import sqrt
p=json.load(open('analysis.json'))['preset']
m=2.2;g=9.81;k=p['k_N_mm'];q=p['worst_extra_mm']
e=.5*k*q*q/1000
cases=[]
for frac in (0,.25,.5,1):
 for x in (1,2,4):
  v=sqrt(.15**2+2*frac*e/m)
  f=2*m*(g*(9.5+x)+500*v*v)/x
  cases.append(dict(extra_energy_fraction=frac,stroke_mm=x,equivalent_speed_ms=v,N=f,MPa=2*6*f*39/(25*20**2)))
print(cases[-1])
json.dump(dict(net_J=e,one_of_two_loss_sag_mm=m*g/k,pan_drop=cases),open('fault.json','w'),indent=2)
