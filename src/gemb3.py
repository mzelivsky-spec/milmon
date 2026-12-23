"""17 Milmonů z Gemini (předek i záda): klíčování, převod do velikosti pro hru, uložení do src/gem2.npz"""
import numpy as np, sys, cv2, json
from PIL import Image
from scipy import ndimage as nd
from scipy.cluster.vq import kmeans2
from unify import lab,rgb
from gemb2 import cells
# výška ve hře (předek, záda) a velikost buňky předlohy, když je potřeba vyhladit zvětšení
HH={94:(80,104),95:(102,122),96:(136,136),149:(134,128),146:(130,130),147:(134,134),116:(92,112),117:(124,128),142:(136,134),33:(74,100),57:(54,92),64:(86,120),79:(89,111),58:(88,117),76:(101,127),72:(79,113),65:(97,103)}
GP={(33,1):6.08,(57,0):10.32,(57,1):6.08,(64,0):6.07,(64,1):6.09,(79,0):7.17,(79,1):7.16,(58,0):7.07,(58,1):7.15,(76,0):6.3,(76,1):6.31,(72,1):6.38,(65,0):6.39,(65,1):6.38}
def maska(I,bg,k,b=0):
    I=I.copy(); r,g,b_=I[...,0].copy(),I[...,1].copy(),I[...,2].copy()
    if bg=='m':
        q=np.minimum(r,b_)-g; m=q<70; kr=nd.distance_transform_edt(m)<4; z=m&(q>30)&(k==72)&kr; I[z,0]=g[z]*.55; I[z,2]=g[z]*.6
    elif k==64: q=g-np.maximum(r,b_); m=q<118; z=q>45; I[z,0]=np.maximum(r,g*.62)[z]; I[z,2]=np.maximum(b_,g*.60)[z]
    else:
        q=g-np.maximum(r,b_); pan=(k==147)&(g<200)&(g>70)&(q<130)&(r>60) if k==147 else np.zeros_like(q,bool)
        if k==147: pan=nd.binary_dilation(nd.binary_opening(pan,np.ones((7,7))),np.ones((3,3)),iterations=2)&pan; pan=nd.binary_closing(pan,np.ones((3,3)),iterations=9)&(q<190); L_,n_=nd.label(~pan); s_=nd.sum(~pan,L_,range(1,n_+1)); pan|=np.isin(L_,[i+1 for i,t in enumerate(s_) if t<900])&(q>20)
        if k==147: pan[int(.5*len(pan)):]=False; pan&=(q>18)&(b==1)
        if k==147: I[pan,0]=np.clip(r[pan],80,120); I[pan,2]=np.clip(b_[pan],50,80); g=np.where(pan,np.minimum(g,172),g)
        m=(q<(46 if k in(79,57) else 34))|pan; I[...,1]=np.where((q>0)&~pan,np.maximum(r,b_),g)
        if k==146: z=(np.maximum(r,b_)<150)&(b_>=r); I[...,1]=np.where(z,np.minimum(I[...,1],(r+b_)*.42),I[...,1])
    m=nd.binary_opening(m,np.ones((2,2)))
    lb,n=nd.label(m,np.ones((3,3))); sz=nd.sum(m,lb,range(1,n+1)); m=np.isin(lb,[i+1 for i,s in enumerate(sz) if s>60]); return I,m
def prevod(k,b,I,bg,n=46):
    I,m=maska(I,bg,k,b); p=GP.get((k,b)); ys,xs=np.where(m)
    y0,y1,x0,x1=ys.min(),ys.max()+1,xs.min(),xs.max()+1; I,m=I[y0:y1,x0:x1],m[y0:y1,x0:x1]; H=HH[k][b]; W=int(round(H*(x1-x0)/(y1-y0))); cell=(y1-y0)/H
    S=np.array([1,2.,2.]); L=lab(np.clip(I,0,255))*S; v=L[m]; rs=np.random.RandomState(4); C,_=kmeans2(v[rs.choice(len(v),min(24000,len(v)),replace=False)],n,iter=30,minit='++',seed=3)
    a=np.full(m.shape,n); d=np.empty(len(v),int)
    for i in range(0,len(v),60000): d[i:i+60000]=((v[i:i+60000,None]-C[None])**2).sum(2).argmin(1)
    a[m]=d; best=np.full((H,W),-1.,np.float32); out=np.full((H,W),n); dk=C[:,0]<.40; up=p and p/cell>1.08
    for i in range(n+1):
        q=(a==i).astype(np.float32)
        if up: q=cv2.GaussianBlur(q,(0,0),.42*p)
        q=cv2.resize(q,(W,H),interpolation=cv2.INTER_AREA)*(1.18 if i<n and dk[i] else .92*(.8 if k==72 else 1) if i==n else 1.); z=q>best; best[z]=q[z]; out[z]=i
    r=np.zeros((H,W,4),np.uint8); q=out<n; r[q,:3]=rgb(C[out[q]]/S); r[q,3]=255; return r
def bunka(r):
    c=np.zeros((136,232,4),np.uint8); h,w=r.shape[:2]; x=(232-w)//2; c[136-h:,x:x+w]=r; return c
if __name__=='__main__':
    ks=[int(a) for a in sys.argv[1:]]; R={}
    try: R=dict(np.load('src/gem2.npz'))
    except FileNotFoundError: pass
    for (k,b),(I,bg) in cells().items():
        if ks and k not in ks: continue
        r=prevod(k,b,I,bg); print(k,b,r.shape[:2]); R[f'{k}_{b}']=bunka(r)
    np.savez_compressed('src/gem2.npz',**R)
