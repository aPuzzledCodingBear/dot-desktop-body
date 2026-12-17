from study import *
import matplotlib.pyplot as plt
from matplotlib.patches import Rectangle
fig,axes=plt.subplots(2,3,figsize=(13,7.5),height_ratios=[1.45,1])
fig.patch.set_facecolor('#f6f5ef')
fig.subplots_adjust(left=.07,right=.97,top=.82,bottom=.12,hspace=.35,wspace=.29)
fig.text(.065,.918,'DOT    /    PLA link study',fontsize=22,weight='bold',color='#173951')
fig.text(.065,.863,'Sections at 43 degrees    |    4 mm walls    |    same load for all three layouts    |    dimensions in mm',fontsize=12)
for ax,(key,(pitch,d,e)) in zip(axes[0],designs.items()):
    for (b,h,x),y,col in [(d,0,'#157e85'),(e,pitch*sin(radians(43)),'#e28a42')]:
        ax.add_patch(Rectangle((x-b/2,y-h/2),b,h,color=col))
        ax.add_patch(Rectangle((x-b/2+4,y-h/2+4),b-8,h-8,color='#f6f5ef'))
        ax.text(x+b/2+3,y,str(b)+' x '+str(h),va='center')
    ax.set(xlim=(88,183),ylim=(-32,95),aspect='equal')
    ax.set_title(key+'   /   '+str(pitch)+' mm pitch',weight='bold')
    ax.axis('off')
for i,(title,values) in enumerate([('Four printed arms  /  g',[s[7] for s in sections if s[1]==4 and s[3]==1]),('Ideal beam  /  mm',[s[11] for s in sections if s[1]==4 and s[3]==.7]),('Keyed plane stress FE  /  mm',[float(r['tip_y_mm']) for r in csv.DictReader(open('box.csv')) if r['load']=='brake' and float(r['h_mm'])==.34])]):
    ax=axes[1,i]
    bars=ax.bar(list('ABC'),values,color=['#a9bac3','#157e85','#a9bac3'],width=.57)
    ax.bar_label(bars,fmt='%.0f' if not i else '%.3f',padding=4)
    ax.set_ylim(0,max(values)*1.27)
    ax.set_title(title)
    ax.spines[['top','right','left']].set_visible(False)
    ax.set_yticks([])
    ax.set_facecolor('#f6f5ef')
fig.text(.065,.035,'Front arm in teal.  Deflection comparison at 11.2 Nm, 70% load share, E = 1.925 GPa.  No creep or gear contact simulation.',fontsize=10)
fig.savefig('comparison.png',dpi=160,metadata={'Software':'PLA study'})
