from design import *
out={}
def route(tag,n,others,direction,dist,step):
 hits=[]
 for i in range(dist,-1,-step):
  s=B[n].translate(tuple(i*x for x in direction))
  for t in others:
   v=inter(s,B[t])
   if v>.015:hits.append([i,t,v])
 out[tag]=[dist,step,hits]
 print(tag,len(hits),hits[:1],flush=True)
route('front_down',F,[D],(0,0,1),80,2)
route('neck_down',N,['J05_Wrist_mono'],(0,0,1),80,2)
for k in [-1,1]:
 n='frame'+str(k)
 route(n,n,set(B)-{n},(k,0,0),120,5)
route('drawer','K15_Red_MIC_HARD_OFF_Drawer',['J01_Base'],(0,-1,0),18,1)
out['shutter']=[]
for f in range(0,166,5):
 s=move('10_Shutter',B['10_Shutter'],55,0,0,0,f)
 out['shutter'].append([f,bb(s)[2]-Z-43.8,{n:inter(s,B[n]) for n in ['01_Cowl','06_CameraGate','09_ShutterPin_DRY','07_UVC']}])
Path('fit.json').write_text(json.dumps(out,indent=1))
print(min(x[1] for x in out['shutter']),[x for x in out['shutter'] if max(x[2].values())>.015][:1])
