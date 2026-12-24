"""Věrný převod obrázků z Gemini (6.1): vlastní barvy každé rodiny místo společné palety a sytost dorovnaná na starší várky.
Bere výřezy a masky z gem56, gem57, gem58; výsledek src/gem61.npz. python3 prevod2.py [id…]"""
import numpy as np, cv2, sys
from scipy import ndimage as nd
from scipy.cluster.vq import kmeans2
import gemb3 as G3, zadky
import gem60 as Z
from gem60 import ostre
CIL=.100     # sytost (75. percentil), na které jsou starší Milmoni
def hladce(J4): return cv2.bilateralFilter(np.clip(J4,0,255).astype(np.uint8),9,20,4).astype(np.float32)
def zisk(Ls,k=None):
    """o kolik přidat barvu: podle nejsytější čtvrtiny těla, neutrální šedá, černá a bílá zůstanou"""
    c=np.concatenate([np.hypot(L[m][:,1],L[m][:,2]) for L,m in Ls]); q=np.percentile(c,75); return float(np.clip((q+(CIL-q)*.85)/q,1,1.9)) if q<CIL else 1.
def barvy(L,g):
    c=np.hypot(L[...,1],L[...,2]); n=c*g; n=np.where(n>.15,.15+(n-.15)*.45,n); n=np.maximum(n,c); s=(n/np.maximum(c,1e-5))[...,None]; o=L.copy(); o[...,1:]*=s; return o
def dokonci(R,n,k,g=None):
    """R = [(L, maska, barva záře, průhlednost)] pro předek a záda; společná paleta, bez osamocených teček"""
    g=g or zisk([(L,m) for L,m,_,_ in R]); R=[(barvy(L,g),m,Cg,a) for L,m,Cg,a in R]; SW=np.array([1,2.6,2.6]); v=np.concatenate([L[m] for L,m,_,_ in R])*SW
    K,_=kmeans2(v[np.random.RandomState(2).choice(len(v),min(26000,len(v)),replace=False)],n,iter=40,minit='++',seed=7); out=[]
    for L,m,Cg,a in R:
        d=np.full(m.shape,-1); vv=L[m]*SW; d[m]=((vv[:,None]-K[None])**2).sum(2).argmin(1)
        for _ in range(3):
            Q=np.stack([np.roll(np.roll(d,dy,0),dx,1) for dy,dx in((0,1),(0,-1),(1,0),(-1,0))],-1); ys,xs=np.where(m&~(Q==d[...,None]).any(-1))
            for y,x in zip(ys,xs):
                q=[i for i in Q[y,x] if i>=0]
                if q:
                    j=min(q,key=lambda i:((K[i]-K[d[y,x]])**2).sum())
                    if ((K[j]-K[d[y,x]])**2).sum()<.0060: d[y,x]=j
        o=np.zeros(m.shape+(4,),np.uint8)
        if a is not None:
            al=np.array([0,60,105,150,195])[np.digitize(a,[.10,.24,.42,.62])]; al[m]=0; cg=np.clip(G3.rgb(barvy(G3.lab(Cg.astype(np.float32)),min(g,1.5))),0,255); o[...,:3]=np.clip(np.round(cg/10)*10,0,255); o[...,3]=al; o[al==0]=0
        o[m,:3]=np.clip(G3.rgb(K[d[m]]/SW),0,255); o[m,3]=255; out.append(o)
    return out,g
def bunka(o):
    ys,xs=np.where(o[...,3]==255); y1=ys.max()+1; h=min(163,y1); w=o.shape[1]; q=np.zeros((164,236,4),np.uint8); x0=118-(xs.min()+xs.max()+1)//2; a0,a1=max(0,-x0),min(w,236-x0); q[163-h:163,x0+a0:x0+a1]=o[y1-h:y1,a0:a1]; return q
def zdroje(jen):
    import gem56,gem57,gem58
    for M in(gem56,gem57,gem58):
        for k,b,I,m,h in M.cells(jen): yield k,b,I,m,h
if __name__=='__main__':
    jen=[int(a) for a in sys.argv[1:]] or None
    try: R=dict(np.load('src/gem61.npz')) if jen else {}
    except FileNotFoundError: R={}
    P={}
    for k,b,I,m,h in zdroje(jen): P.setdefault(k,{})[b]=(I,m,h)
    for k,S in sorted(P.items()):
        L=[]
        for b in(0,1):
            I,m,h=S[b]; I=np.pad(I.astype(np.float32),((4,4),(4,4),(0,0)),mode='edge'); m=np.pad(m,4); H,W=m.shape; J4=hladce(cv2.resize(np.clip(I,0,255),(W*4,H*4),interpolation=cv2.INTER_LANCZOS4)); m4=cv2.GaussianBlur(cv2.resize(m.astype(np.float32),(W*4,H*4),interpolation=cv2.INTER_LINEAR),(0,0),2)>.5
            # šedý lem mezi linkou a pozadím pryč
            Lx=G3.lab(J4); bg=np.median(Lx[~nd.binary_dilation(m4,iterations=10)],0) if (~m4).sum()>4000 else np.array([.7,0,0]); D=np.sqrt((((Lx-bg)*np.array([1,1.6,1.6]))**2).sum(2)); lm=nd.maximum_filter(np.where(Lx[...,0]<.50,D,0),13); kr=nd.distance_transform_edt(m4); m4&=~((kr<=4.6)&(D<.46*np.minimum(lm,.55)))
            h=zadky.h(k,b,min(h-2,157)); xs=np.where(m4.any(0))[0]; ys=np.where(m4.any(1))[0]; w=np.ptp(xs)*h/np.ptp(ys); h=int(h*min(1,226/w)); C,t,_,_=Z.zmensi(J4,m4,np.zeros(m4.shape,np.float32),h); lb,n=nd.label(t,np.ones((3,3))); s=nd.sum(t,lb,range(1,n+1)); t&=np.isin(lb,[i+1 for i in range(n) if s[i]>5]); L.append((Z.obrys(ostre(C,t),t),t,None,None))
        out,g=dokonci(L,72,k)
        for b,o in enumerate(out): R[f'{k}_{b}']=bunka(o)
        print(k,round(g,2),end='  ',flush=True)
    np.savez_compressed('src/gem61.npz',**R); print()
