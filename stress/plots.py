from pathlib import Path
import csv,numpy as np
from PIL import Image,ImageFont,ImageDraw
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib import tri
base=Path('images')
ivory='#f9f6ee';navy='#132e3f';red='#c84e2b';teal='#087d76'
plt.rcParams.update({'text.color':navy,'axes.labelcolor':navy,'axes.spines.top':False,'axes.spines.right':False,'figure.facecolor':ivory,'axes.facecolor':ivory,'font.size':11})
fig=plt.figure(figsize=(15,10))
fig.text(.04,.939,'DOT   /   B5-R1      Drive link   ·   plane stress',size=24,weight='bold')
fig.text(.04,.898,'Keyed end at left    /    10 mm plate    /    130 mm centres    /    Unaveraged element stress, identical scale, clipped at 15 MPa',size=13)
for i,(file,title) in enumerate([('alloy24','A     24 mm    /    reference'),('alloy26','B     26 mm    /    revision')]):
    a=np.load('results/'+file+'.npz')
    x,y=a['nodes'].T
    m=tri.Triangulation(x,y,a['elements'])
    for j,(xx,yy,ww,hh) in enumerate([(.04,.60-i*.25,.64,.19),(.715,.60-i*.25,.156,.19)]):
        ax=fig.add_axes((xx,yy,ww,hh))
        im=ax.tripcolor(m,facecolors=a['vm'],cmap='inferno',vmin=0,vmax=15)
        ax.set_aspect('equal');ax.axis('off')
        ax.set_title('Keyway detail' if j else title,loc='left',weight='bold')
        if j:ax.set(xlim=(-12,12),ylim=(-2,14))
fig.colorbar(im,cax=fig.add_axes((.90,.37,.013,.41)),label='von Mises   /   MPa',extend='max')
rows=list(csv.DictReader(open('results/mesh.csv')))
for j,(key,t) in enumerate([('tip_y_mm','Transverse displacement   /   mm'),('root_p95_MPa','Root area P95   /   MPa'),('peak_MPa','Local maximum   /   MPa')]):
    ax=fig.add_axes((.065+j*.322,.073,.25,.18))
    for name,c in [('alloy24',teal),('alloy26',red)]:
        sub=[r for r in rows if r['case']==name]
        ax.plot([float(r['h_mm']) for r in sub],[float(r[key]) for r in sub],'-o',color=c,label=name[-2:]+' mm')
    ax.set_title(t,loc='left');ax.set_xlabel('Mesh size h  /  mm');ax.invert_xaxis();ax.grid(axis='y',alpha=.22)
    if j==0:ax.legend(fontsize=9,frameon=False)
fig.savefig('images/stress.png',dpi=156,metadata={'Software':'B5-R1'})
fig,axes=plt.subplots(2,2,figsize=(13,10))
fig.subplots_adjust(top=.88,hspace=.46,wspace=.27)
fig.suptitle('DOT   /   R1     Load paths and movement limits',fontsize=22,weight='bold')
for ax,name in zip(axes.ravel(),['assembly','drive','brake','catch']):
    im=Image.open('images/'+name+'.png').convert('RGB')
    im.info.clear();im.save('images/'+name+'.png')
    ax.imshow(im);ax.axis('off')
    ax.set_title({'assembly':'01   Complete assembly','drive':'02   Coupling and jackshaft','brake':'03   Brake envelope, rear view','catch':'04   Low pose, independent buffer'}[name],fontsize=14)
fig.savefig('images/overview.png',dpi=165,metadata={'Software':'B5-R1'})
fig,axs=plt.subplots(1,2,figsize=(14,6));fig.subplots_adjust(left=.07,right=.96,wspace=.24,top=.76,bottom=.15)
fig.text(.06,.89,'Preload raises the radial load. Brake delay consumes travel.',size=19,weight='bold')
x=np.linspace(76,145)
for name,c,C,k in [('B5  /  output support',red,62.861,15/28),('R1  /  left 6900',teal,75.1304,13/24)]:
    s=45/np.pi/C
    axs[0].plot(x,k*np.hypot(2*x*np.sqrt(1-s*s),150*s),label=name,color=c,lw=3)
axs[0].axhline(100,color=navy,ls='--',label='PG27 radial limit')
axs[0].set(xlabel='Installed span tension T0  /  N',ylabel='Reaction  /  N',title='150 N tension difference')
q=2.93319;J=(2.1+.4/3)*.13**2
t=np.linspace(0,.08,161)
travel=.5*t+.5*q/J*t**2
axs[1].plot(t*1000,np.degrees(travel),label='Before engagement',color=teal,lw=3)
axs[1].plot(t*1000,np.degrees(travel+J*(.5+t*q/J)**2/(2*(8-q))),label='With hypothetical 8 Nm braking',color=red,lw=3)
axs[1].axhline(3,color=navy,ls='--',label='B5 low-end allowance')
axs[1].set(xlabel='Delay  /  ms',ylabel='Travel  /  degrees',title='Unrestrained model, 0.5 rad/s initial speed')
for ax in axs:ax.legend(frameon=False);ax.grid(axis='y',alpha=.25)
fig.savefig('images/sensitivity.png',dpi=150,metadata={'Software':'B5-R1'})

