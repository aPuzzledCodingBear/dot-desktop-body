from design import *
results={}
for d in [-2,-4,-6,-8,-10,2,4,6,8,10]:
 steps=[(d,i) for i in range(36,-1,-1)]+[(d*i/20,0) for i in range(19,-1,-1)]
 for shift,z in steps:
  v=inter(B[N].translate((0,shift,z)),B['J05_Wrist_mono'])
  if v>.015:break
 results[d]=[shift,z,v]
 if v<=.015:break
print(results)
Path('offset.json').write_text(json.dumps(results,indent=1))
