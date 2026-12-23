"""Kinematic reservation, no printed safety parts. Units N mm s."""
from math import *
import json,csv,itertools
import cadquery as c
def cyl(r,z,h,ri=0):
 w=c.Workplane().workplane(offset=z).circle(r)
 if ri:w=w.circle(ri)
 return w.extrude(h).val()
# section through independent retainer, not a drive or base drawing
a=c.Assembly(name='SPACE_CLAIMS_ONLY')
parts={'foundation':cyl(108,0,12,60),'independent_wall':cyl(108,12,108,101),
'catch_floor':cyl(101,64,20,60),'compression_zone':cyl(99,84,4,62),
'removable_lip':cyl(101,112,8,73),'floating_flange':cyl(94,94,12),
'neck_space':cyl(60,106,21),'lift_input':cyl(47,60,34)}
for n,s in parts.items():a.add(s,name=n,color=c.Color('orange' if n in ('floating_flange','neck_space','lift_input') else 'lightblue'))
for n,t in itertools.combinations(parts,2):
 assert abs(parts[n].intersect(parts[t]).Volume())<1e-6
a.export('retention-space.step')
solids=c.importers.importStep('retention-space.step').solids().vals()
assert len(solids)==8 and all(s.isValid() for s in solids)
# base offset 3 mm rotates with deck, 78 mm parallel linkage. 
# 2 mm lateral error includes shaft play; 0.5 mm axial stack error.
mass=2.2;g=9.81;W=mass*g
rows=[]
for deg in range(361):
 t=radians(deg);h=3*sin(t);d=78-sqrt(78**2-h*h)
 rho=3+d+2
 rows.append([deg,h,d,101-94-rho,73-60-rho,94-73-rho,94-62-rho,94+h-88-.5,112-106-h-.5,60-47-rho])
with open('rotation.csv','w') as f:
 w=csv.writer(f,lineterminator='\n');w.writerow('deg dz dy wall neck lip_overlap pad_overlap lower upper input'.split());w.writerows(rows)
mins=list(map(min,zip(*rows)))[3:];assert min(mins)>.99
# test slow attitude errors, restrained during descent only
tilt=degrees(asin(mins[4]/94))
# independent phase sweep, aligned quasi-static dead load, no friction or binding
out=dict(minima=mins,tilt_to_first_contact_deg=tilt,torque_Nm=W*.003,ideal_eff_point_ratio=1.2*.0980665/(W*.003),
      overcenter_5deg_N=.1/.003/sin(radians(5)),tip_push_N=3*9.81*(.10-.04)/.36)
out['impact']=[]
for m,v,travel in itertools.product([1.8,2.2],[.00315,.15],[1,2,4]):
 # 9.5mm includes half mm axial stack. Compression zone can also bottom early.
 F=2*m*(g*(9.5+travel)+500*v*v)/travel
 out['impact'].append(dict(kg=m,v_ms=v,mm=travel,N=F,MPa_K2=2*6*F*39/(25*20**2),area_width_needed_mm=2*6*F*39/(12*20**2)))
# series-compliance bounds with stiff and soft material, full gravity preload.
out['spring']=[]
for E in [1400,2750]:
 for L,b,h in [(160,160,6),(200,200,6),(200,200,7)]:
  k=E*b*h**3/(4*L**3)
  # 7 mm residual after seizure incl 1 mm error. independent floor compression adds 4mm in combined fault
  for extra in (7,11,13.5):
   F=W+k*extra
   out['spring'].append(dict(E=E,L=L,b=b,h=h,k=k,sag=W/k,extra=extra,F=F,MPa_K15=1.5*6*F*L/(b*h*h)))
# load variation at same phase changes assembly height 
out['sag_variation_mm']=(2.2-1.8)*g/4
out['force_limit_k_upper']=(50-W)/13.5
out['height_limit_k_lower']=(2.2-1.8)*g/1
out['freefall_without_absorber_N']=2*mass*(g*9.75+500*.15**2)/.25
# 4 mm platform catch alone cannot retain detached optical stack
out['faults']={'motor_loss':'landing only','gear_fracture':'landing only','link_detachment':'tilt unbounded','flange_fracture':'no capture','pitch_release':'no capture','axial_jam':'series spring required','mic_removed':'host fallback unknown'}
out['preset']={'k_N_mm':1.9,'sag_at_2p2':W/1.9,'worst_extra_mm':13.5,'peak_N':W+1.9*13.5,'max_travel_mm':W/1.9+13.5,'energy_J':.5*1.9*(W/1.9+13.5)**2/1000}
print(mins,tilt,out['impact'][-1],out['spring'][-1])
open('analysis.json','w').write(json.dumps(out,indent=2))

