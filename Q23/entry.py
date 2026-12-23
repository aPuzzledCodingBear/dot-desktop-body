from design import *
out={}
for n,t,values in [(N,'J05_Wrist_mono',[12,-12,25,-25,45,-45,90]),('K15_Red_MIC_HARD_OFF_Drawer','J01_Base',[.5,.7,.9,-.5])]:
 for a in values:
  if n==N:
   states=[rot(B[n],(0,Y,Z),a,2).translate((0,0,i)) for i in range(32,-1,-1)]+[rot(B[n],(0,Y,Z),i,2) for i in range(a,0,-1 if a>0 else 1)]
  else:
   states=[B[n].translate((a*min(i/2,1),-i,0)) for i in range(19)]
  v=[]
  for s in states:
   v.append(inter(s,B[t]))
   if v[-1]>.015:break
  out[n+str(a)]=[len(v),max(v)]
  print(n,a,len(v),max(v),flush=True)
  if max(v)<=.015:break
Path('entry.json').write_text(json.dumps(out,indent=1))
