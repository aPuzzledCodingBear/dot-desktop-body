"""One ear only. mm N kg s. Elastic stop including gravity during contact."""
from math import sqrt
import csv
with open('shock.csv','w') as f:
 w=csv.writer(f,lineterminator='\n')
 w.writerow('kg E_MPa travel_mm peak_N stress_MPa K15_MPa dt_s integrated_peak_N'.split())
 for m in (1.8,2.2):
  g=m*9.81;v=sqrt(150**2+2*9810*27)
  for E in (1400,2750,0):
   for compression in ([None] if E else [1,2,4,6]):
    k=3*E*(29*20**3/12)/54**3 if E else 2*(g*(27+compression)+.5*m*150**2/1000)/compression**2
    peak=g+sqrt(g*g+k*m*v*v/1000)
    stress=6*peak*54/(29*20**2)
    for dt in (.00002,.00001):
     u=v;x=0;mx=0
     for i in range(20000):
      u+=.5*dt*(g-k*x)*1000/m
      x+=dt*u
      u+=.5*dt*(g-k*x)*1000/m
      mx=max(mx,k*x)
      if u<=0:break
     assert abs(mx/peak-1)<.001
     w.writerow([m,E,peak/k,peak,stress,stress*1.5,dt,mx])
