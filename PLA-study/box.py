"""P1 triangular plane-stress FE, mm/N/MPa. Left drive link in arm coordinates."""
from pathlib import Path
import csv, triangle, numpy as np
from scipy.sparse import coo_matrix
from scipy.sparse.linalg import spsolve
from PIL import Image,ImageDraw,ImageFont
from math import *
base=Path('results');base.mkdir(exist_ok=True)
def arc(x,r,start,end,h):
    a=np.linspace(start,end,int(ceil((end-start)*r/h))+1)
    return np.c_[x+r*np.cos(a),r*np.sin(a)]
def mesh(H,h):
    r=H/2
    outer=np.vstack([arc(130,r,-pi/2,pi/2,h),arc(0,r,pi/2,1.5*pi,h)])
    angle=acos(2/6)
    inner=np.vstack([arc(0,6,pi-angle,2*pi+angle,h*.45),[2,8],[-2,8]])
    tip=arc(130,7,0,2*pi,h*.7)[:-1]
    P=[];S=[];tags=[]
    for tag,poly in enumerate([outer,inner,tip],1):
        ids=np.arange(len(poly))+len(P)
        P.extend(poly); S.extend(zip(ids,np.roll(ids,-1)));tags.extend([tag]*len(poly))
    return triangle.triangulate(dict(vertices=P,segments=S,segment_markers=tags,holes=[[0,0],[130,0]]),f'pq29a{.38*h*h:.8f}')
def solve(H,h,E,nu,F,tag,t,w):

    m=mesh(H,h); p=m['vertices'];tri=m['triangles']
    n=len(p);ne=len(tri);xy=p[tri];x,y=xy[:,:,0],xy[:,:,1]
    a=.5*np.sum(x*(np.roll(y,-1,1)-np.roll(y,1,1)),axis=1)
    assert min(a)>0
    b=(np.roll(y,-1,1)-np.roll(y,1,1))/(2*a[:,None])
    c=(np.roll(x,1,1)-np.roll(x,-1,1))/(2*a[:,None])
    B=np.zeros((ne,3,6));B[:,0,::2]=b;B[:,1,1::2]=c;B[:,2,::2]=c;B[:,2,1::2]=b
    D=E/(1-nu**2)*np.array([[1,nu,0],[nu,1,0],[0,0,(1-nu)/2]])
    idx=(tri[:,:,None]*2+np.arange(2)).reshape(-1,6)
    def sp(local,dof):
        row=np.broadcast_to(dof[:,:,None],local.shape)
        return coo_matrix((local.ravel(),(row.ravel(),row.transpose(0,2,1).ravel())),shape=(2*n,2*n)).tocsr()
    xx,yy=xy.mean(1).T
    thickness=np.where((xx>20)&(xx<110)&(np.abs(yy)<H/2-w),2*w,t)
    K=sp((B.transpose(0,2,1)@D@B)*(a*thickness)[:,None,None],idx)
    seg=m['segments'];mark=m['segment_markers'].ravel()
    root=np.unique(seg[mark==2]);end=seg[mark==3]
    # Radial-only shaft support. Loaded vertical key flank restrained tangentially.
    circle=root[np.abs(np.linalg.norm(p[root],axis=1)-6)<1e-5]
    flank=root[(abs(p[root,0]-2)<1e-5)&(p[root,1]>5.66)]
    R=np.tile(np.eye(2),(n,1,1))
    R[circle,:,0]=p[circle]/6;R[circle,:,1]=np.c_[-p[circle,1],p[circle,0]]/6
    T=sp(R,np.arange(n*2).reshape(-1,2))
    free=np.ones(n*2,dtype=bool);free[2*np.union1d(circle,flank)]=False
    # Smooth half-cosine distribution applied along force; normalize total exactly.
    mid=p[end].mean(axis=1)-[130,0]
    wt=np.maximum(mid@F,0)*np.linalg.norm(p[end[:,1]]-p[end[:,0]],axis=1)
    load=np.zeros((n,2))
    for side in end.T:np.add.at(load,side,wt[:,None]*F/(2*wt.sum()))
    f=load.ravel()
    U=np.zeros(2*n);k=T.T@K@T
    U[free]=spsolve(k[free][:,free],(T.T@f)[free])
    u=T@U
    reac=(K@u-f).reshape(n,2);reac[np.setdiff1d(np.arange(n),root)]=0
    moment=lambda v:np.sum(p[:,0]*v[:,1]-p[:,1]*v[:,0])
    force_err=np.linalg.norm(reac.sum(axis=0)+F); moment_err=abs(moment(load+reac))
    assert force_err<1.e-4 and moment_err<.01
    sx,sy,sxy=((D@B@u[idx][...,None])[:,:,0]).T
    vm=np.sqrt(sx*sx+sy*sy-sx*sy+3*sxy*sxy)
    cent=xy.mean(1)
    zone=np.hypot(*cent.T)<18
    j=np.argsort(vm[zone]);aa=a[zone][j].cumsum()
    q95=vm[zone][j][np.searchsorted(aa,.95*aa[-1])]
    tip=(u.reshape(n,2)*load).sum(0)/F
    # Area band at station 24, compare outer fibre longitudinal stress via section moment.
    mask=(abs(cent[:,0]-24)<1.5)
    sectionM=abs(np.sum(sx[mask]*cent[mask,1]*a[mask]*thickness[mask])/3)
    I=t*H**3/12
    hand=F[1]*130**3/(3*E*I)+F[1]*130*2*(1+nu)/(.833*E*t*H)
    ans=[tag,h,n,ne,*F,tip[1],hand,q95,max(vm),*reac.sum(0),moment(reac),moment(load),force_err,moment_err,sectionM,abs(F[1])*106]
    return ans
with open('box.csv','w',newline='') as fp:
    writer=csv.writer(fp,lineterminator='\n')
    writer.writerow(['wall','load']+Path('../stress/results/mesh.csv').read_text().splitlines()[0].split(','))
    for tag,H,t in [('A',26,18),('B',38,20),('C',50,20)]:
        for h in [.8,.5,.34]:
            for name,F in [('stop',[20.,.7*2429.383/130]),('brake',[-33.22726,11200*.7/130])]:
                a=solve(H,h,1925,.35,np.array(F),tag,t,4)
                writer.writerow([4,name]+a)
                print(tag,h,name,a[6],a[8],a[9],flush=True)
