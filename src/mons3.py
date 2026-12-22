"""Legendární předloha (27c42b86): modré panely se zlatým rámem, měkká záře. Pozadí po řádcích z čistého sloupce."""
import cv2, numpy as np
from scipy import ndimage as ndi
from PIL import Image
import mons
from clean import L_, border
im=cv2.imread('/mnt/user-data/uploads/27c42b86-image.jpg'); lab=cv2.cvtColor(im.astype(np.float32)/255,cv2.COLOR_BGR2LAB); RGB=im[...,::-1]
# b=box, p=(horní,dolní) hrana rámu, cl=čistý svislý pruh pro profil rámu, t=práh, bl=vymazat
M={
'p1':dict(b=(800,452,958,642),p=(447,655),cl=(960,966),t=33,F=2.45),
'p2':dict(b=(1372,428,1648,648),p=(447,655),cl=(1300,1360),t=17,F=2.4,bl=[(1490,400,1530,436)]),
'p3':dict(b=(2076,424,2496,664),p=(447,655),cl=(2030,2066),t=17,F=2.42,pur=1,bl=[(2160,596,2215,645)]),
'g1':dict(b=(796,702,958,860),p=(680,887),cl=(960,966),t=17,F=2.35),
'g2':dict(b=(1398,666,1626,888),p=(680,887),cl=(1340,1390),t=11,h=6,F=2.25),
'g3':dict(b=(2098,664,2496,902),p=(680,887),cl=(2050,2090),t=11,h=6,F=2.3),
'd1':dict(b=(800,942,956,1096),p=(912,1120),cl=(960,966),t=22,F=2.3),
'd2':dict(b=(1388,902,1646,1116),p=(912,1120),cl=(1340,1380),t=10,h=5.5,F=2.2),
'd3':dict(b=(2070,898,2508,1122),p=(912,1120),cl=(2046,2066),t=9,h=5.5,F=2.42,bl=[(2492,890,2540,960),(2480,914,2540,936),(2060,1108,2540,1130)]),
}
def mask(m,k):
    x0,y0,x1,y1=m['b']; L=lab[y0:y1,x0:x1]; h,w=L.shape[:2]; Y,X=np.mgrid[y0:y1,x0:x1]; pt,pb=m['p']; inn=(Y>pt+9)&(Y<pb-9)
    c0,c1=m['cl']; prof=np.median(lab[y0:y1,c0:c1],axis=1)                      # barva rámu a mezery po řádcích
    d=np.linalg.norm(L-prof[:,None],axis=2)
    med=np.median(lab[pt+14:pb-14,c0:c1].reshape(-1,3),axis=0); near=(np.linalg.norm(L-med,axis=2)<9)&inn
    A=np.stack([np.ones(near.sum()),X[near],Y[near]],1).astype(float); co,_,_,_=np.linalg.lstsq(A,L[near],rcond=None); bg=co[0]+X[...,None]*co[1]+Y[...,None]*co[2]
    d2=np.linalg.norm(L-bg,axis=2); d=np.where(inn,d2,np.maximum(d-6,0))
    bl=np.zeros((h,w),bool)
    for a,q,c,e in m.get('bl',[]): bl|=(X>=a)&(X<c)&(Y>=q)&(Y<e)
    if m.get('pur'): bl|=(Y<pt+4)&(L[...,1]>4)&(L[...,2]<6)
    fg=(d>m['t'])&~bl
    if k[0]=='p': # záře: oranžový nádech modré není tělo; tělo je buď syté/světlé, nebo tmavé
        sat=np.hypot(L[...,1],L[...,2]); warm=(L[...,2]>26)&(L[...,0]>38); dark=(L[...,0]<33)&(L[...,2]>-13)&(L[...,2]<22); fg&=warm|dark|(L[...,0]>60)
        if k!='p1':
            cl=ndi.binary_closing(np.pad(fg,8),ndi.iterate_structure(ndi.generate_binary_structure(2,1),4))[8:-8,8:-8]; fg|=cl&(L[...,2]>-19)&inn&(d>11)&~((X>2345)&(Y>560)&(Y<612)&(L[...,2]<8)&(k=='p3'))
            fg|=ndi.binary_closing(np.pad(fg,4),np.ones((3,3)))[4:-4,4:-4]&inn&(L[...,2]>-21)
        if not inn.all(): fg&=~((~inn)&dark&(Y<pt+9))
    if k=='g1': fg&=~((L[...,1]<-7)&(L[...,0]<56))
    # pás rámu: kde je tvor nad i pod, je i přes rám
    for e in m['p']:
        a_,b_=e-11-y0,e+11-y0
        if a_>=0 and b_<h:
            col=ndi.binary_dilation(fg[a_-2:a_+1].any(0),iterations=1)&ndi.binary_dilation(fg[b_:b_+3].any(0),iterations=1); fg[a_:b_+1]|=col[None]&~bl[a_:b_+1]&(d[a_:b_+1]>10)
    if k=='g1':
        lb,n=ndi.label(fg); big=(lb==np.argmax(ndi.sum(fg,lb,range(1,n+1)))+1).astype(np.uint8); ct,_=cv2.findContours(big,0,2); hu=np.zeros_like(big); cv2.fillPoly(hu,[cv2.convexHull(max(ct,key=len))],1); fg|=hu>0
    fg=ndi.binary_opening(fg,np.ones((2,2)))
    lb,n=ndi.label(~fg); sz=ndi.sum(~fg,lb,range(1,n+1)); dm=ndi.mean(d,lb,range(1,n+1)); sl=ndi.find_objects(lb)
    for i,s in enumerate(sz):
        o=sl[i]; edge=o[0].start==0 or o[1].start==0 or o[0].stop==h or o[1].stop==w
        if not edge and (s<26 or (dm[i]>m.get('h',m['t']*.7) and (k[0]!='p' or s<130))): fg|=lb==i+1
    lb,n=ndi.label(fg,np.ones((3,3))); sz=ndi.sum(fg,lb,range(1,n+1)); keep=np.zeros_like(fg); mn=m.get('mn',34)
    for i,s in enumerate(sz,1):
        if s>mn: keep|=lb==i
    return keep
def extract(k,F=None,ncol=32,boost=1.55):
    m=M[k]; F=F or m['F']; fg=mask(m,k); x0,y0,x1,y1=m['b']; L=lab[y0:y1,x0:x1].astype(np.float32); core=ndi.binary_erosion(fg)
    L=cv2.bilateralFilter(L,5,9,2.0); pal=mons.kmeans(L[core],ncol); idx=np.argmin(((L[:,:,None]-pal[None,None])**2).sum(-1),2); rgb=RGB[y0:y1,x0:x1]
    rp=np.array([np.median(rgb[core&(idx==i)],axis=0) if (core&(idx==i)).any() else (0,0,0) for i in range(ncol)]); lum=pal[:,0]; wt=np.where(lum<np.percentile(lum,22),boost,1.)*np.where(lum>np.percentile(lum,90),1.2,1)
    ys,xs=np.where(fg); ax,ay=xs.min(),ys.min(); gw=int(np.ceil((xs.max()+1-ax)/F)); gh=int(np.ceil((ys.max()+1-ay)/F)); out=np.zeros((gh,gw,4),np.uint8); S=8
    for j in range(gh):
        q,e=ay+j*F,ay+(j+1)*F; q0,e0=int(q),int(np.ceil(e)); wy=np.array([min(e,r+1)-max(q,r) for r in range(q0,e0)])
        for i in range(gw):
            a,c=ax+i*F,ax+(i+1)*F; a0,c0=int(a),int(np.ceil(c)); wx=np.array([min(c,r+1)-max(a,r) for r in range(a0,c0)]); f=fg[q0:e0,a0:c0]; W=(wy[:f.shape[0],None]*wx[None,:f.shape[1]])
            if (W*f).sum()<.5*F*F: continue
            h=np.bincount(idx[q0:e0,a0:c0][f],weights=W[f],minlength=ncol)*wt; out[j,i,:3]=rp[np.argmax(h)]; out[j,i,3]=255
    return out
def fin(k,o):
    o=o.copy(); a=o[...,3]>0; lb,n=ndi.label(a,np.ones((3,3))); sz=ndi.sum(a,lb,range(1,n+1))
    for i,s in enumerate(sz,1):
        if s<4: o[lb==i]=0
    # osamělé pixely sjednotit
    H,W=a.shape
    for _ in range(2):
        a=o[...,3]>0; c=o[...,0].astype(int)<<16|o[...,1].astype(int)<<8|o[...,2]; p=o.copy()
        for y in range(1,H-1):
            for x in np.where(a[y])[0]:
                if 0<x<W-1:
                    nb=[c[y+j,x+i] for j,i in((1,0),(-1,0),(0,1),(0,-1)) if a[y+j,x+i]]
                    if len(nb)==4 and c[y,x] not in nb:
                        u,ct=np.unique(nb,return_counts=True)
                        if ct.max()>=3: v=u[ct.argmax()]; p[y,x,:3]=(v>>16,(v>>8)&255,v&255)
        o=p
    a=o[...,3]>0; l=L_(o); bd=border(a); hsv=cv2.cvtColor(o[...,:3],cv2.COLOR_RGB2HSV).astype(np.float32); soft=np.zeros_like(a)
    if k[0]=='p': soft=(l[...,2]>30)&(l[...,0]>50)
    if k[0]=='g': soft=(l[...,1]<-14)|((l[...,2]>22)&(l[...,1]<4)&(l[...,0]>48))|((l[...,2]<-8)&(l[...,0]>50))
    if k=='d3': soft=(l[...,0]>70)
    if k=='d2': soft=(l[...,0]>76)
    m=bd&~soft&(l[...,0]>30); hsv[...,2][m]*=.42; hsv[...,1][m]=np.clip(hsv[...,1][m]*1.2+20,0,255)
    if k[0]=='p': m=bd&soft; hsv[...,2][m]*=.90; hsv[...,1][m]=np.clip(hsv[...,1][m]*1.15+18,0,255); hsv[...,0][m]*=.75
    hsv[...,1]=np.clip(hsv[...,1]*1.10,0,255); hsv[...,2]=np.clip((hsv[...,2]-128)*1.06+130,0,255)
    o[...,:3]=cv2.cvtColor(hsv.clip(0,255).astype(np.uint8),cv2.COLOR_HSV2RGB); o[~a]=0; ys,xs=np.where(a); return o[ys.min():ys.max()+1,xs.min():xs.max()+1]
def go(k,F=None,ncol=32): return fin(k,extract(k,F,ncol))
if __name__=='__main__':
    S=3; sh=Image.new('RGBA',(1500,960),(150,190,140,255))
    for r,a in enumerate('pgd'):
        x=8
        for i in '123':
            o=Image.fromarray(go(a+i)); print(a+i,o.size); o=o.resize((o.width*S,o.height*S),0); sh.alpha_composite(o,(x,r*320+316-o.height)); x+=o.width+40
    sh.convert('RGB').save('t/m3.png')
