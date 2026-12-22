"""Zbývající řady ze tří předloh (A tmavá encyklopedie, B světlá encyklopedie, C božstva)."""
import cv2, numpy as np, sys
from scipy import ndimage as ndi
from PIL import Image
import mons, mons3
SH={}
for k,f in dict(A='f293c6ba',B='067bf82b',C='27c42b86').items():
    im=cv2.imread(f'/mnt/user-data/uploads/{f}-image.jpg'); SH[k]=(cv2.cvtColor(im.astype(np.float32)/255,cv2.COLOR_BGR2LAB),im[...,::-1])
PA=[(173,398),(416,640),(659,883),(902,1127),(1145,1369)]; PB=[(180,403),(418,640),(655,880),(893,1118),(1132,1358)]; PC=[(215,423),(447,655),(680,887),(912,1120),(1144,1352)]
def a(b,r,t,F,cl,**k): return dict(s='A',b=b,p=PA[r],t=t,F=F,cl=cl,**k)
def b_(b,r,t,F,cl,**k): return dict(s='B',b=b,p=PB[r],t=t,F=F,cl=cl,**k)
def c(b,r,t,F,cl,**k): return dict(s='C',b=b,p=PC[r],t=t,F=F,cl=cl,**k)
A1,A2,A3=(430,520),(1130,1220),(2425,2500); B1,B2,B3=(70,150),(925,985),(1785,1808); C1,C2,C3=(964,972),(1345,1395),(2046,2076)
M={
'cl1':a((536,210,734,392),0,12,2.95,A1,bl=[(570,368,665,392)]),'cl2':a((1238,160,1474,390),0,12,2.35,A2),'cl3':a((2078,156,2416,410),0,12,2.12,A3),
'sl1':a((534,474,738,612),1,12,3.0,A1),'sl2':a((1236,428,1462,630),1,12,2.3,A2),'sl3':a((2072,406,2418,636),1,12,2.12,A3),
'ti1':a((544,680,720,866),2,12,2.8,A1),'ti2':a((1246,668,1464,874),2,12,2.2,A2),'ti3':a((2074,650,2420,886),2,12,2.12,A3),
'po1':a((542,934,706,1102),3,16,2.75,A1,g=1),'po2':a((1250,912,1456,1116),3,15,2.2,A2,g=1),'po3':a((2084,890,2410,1138),3,17,2.12,A3,g=1),
'ni1':a((538,1174,734,1348),4,12,3.0,A1),'ni2':a((1246,1156,1454,1362),4,12,2.2,A2),'ni3':a((2086,1132,2410,1366),4,12,2.1,A3),
'sp1':b_((170,188,356,390),0,10,2.9,B1,sh=(200,362,325,392)),'sp2':b_((998,188,1228,396),0,10,2.2,B2,sh=(1090,366,1200,394)),'sp3':b_((1856,162,2110,416),0,10,2.05,B3),
'va2':b_((996,430,1236,634),1,9,2.2,B2),'va3':b_((1812,424,2150,634),1,9,2.08,B3),
'ma2':b_((998,646,1236,876),2,9,2.3,B2,g=1),'ma3':b_((1822,646,2134,876),2,9,2.05,B3,g=1),
'te1':b_((170,914,340,1102),3,9,2.8,B1),'te2':b_((996,900,1240,1108),3,9,2.2,B2,ink=(1096,1050,1236,1108)),'te3':b_((1812,894,2150,1116),3,9,2.08,B3),
'mk1':b_((184,1152,336,1346),4,9,2.7,B1),'mk3':b_((1826,1140,2146,1362),4,8,2.05,B3),
'co1':c((780,240,966,390),0,17,2.6,C1,g=1),'co2':c((1404,212,1622,438),0,13,2.15,C2,g=1,cyc=1),'co3':c((2080,196,2496,448),0,19,2.1,C3,g=1,bl=[(2070,424,2130,460),(2440,424,2500,460)],nb=[(2080,285,2212,405),(2364,285,2496,405)]),
'ch1':c((796,1168,946,1334),4,20,2.5,C1,g=1,mn=150),'ch2':c((1398,1152,1624,1354),4,13,2.15,C2,g=1),'ch3':c((2100,1124,2486,1374),4,17,2.1,C3,g=1),
}
def mask(k):
    m=M[k]; lab,_=SH[m['s']]; x0,y0,x1,y1=m['b']; L=lab[y0:y1,x0:x1]; h,w=L.shape[:2]; Y,X=np.mgrid[y0:y1,x0:x1]; pt,pb=m['p']; inn=(Y>pt+10)&(Y<pb-10)
    c0,c1=m['cl']; prof=np.median(lab[y0:y1,c0:c1],axis=1); d=np.linalg.norm(L-prof[:,None],axis=2)
    # pozadí panelu: hladká plocha 2. řádu z pixelů u okrajů boxu
    med=np.median(np.concatenate([L[inn&((X<x0+8)|(X>x1-9))]]),axis=0); near=(np.linalg.norm(L-med,axis=2)<(9 if m['s']!='B' else 6))&inn
    x_,y_=(X-x0)/w-.5,(Y-y0)/h-.5; Q=np.stack([np.ones_like(x_),x_,y_,x_*x_,y_*y_,x_*y_],-1); co,_,_,_=np.linalg.lstsq(Q[near],L[near],rcond=None); bg=Q@co
    d2=np.linalg.norm(L-bg,axis=2); d=np.where(inn,d2,np.maximum(d-7,0)); bl=np.zeros((h,w),bool)
    for a_,q,c_,e in m.get('bl',[]): bl|=(X>=a_)&(X<c_)&(Y>=q)&(Y<e)
    ch=np.hypot(L[...,1],L[...,2])
    if 'sh' in m: a_,q,c_,e=m['sh']; bl|=(X>=a_)&(X<c_)&(Y>=q)&(Y<e)&(ch<15)&(L[...,0]>30)
    for a_,q,c_,e in m.get('nb',[]): bl|=(X>=a_)&(X<c_)&(Y>=q)&(Y<e)&(L[...,0]<34)&(L[...,2]<-8)
    if 'ink' in m: a_,q,c_,e=m['ink']; dk=(X>=a_)&(X<c_)&(Y>=q)&(Y<e)&(L[...,0]<34)&(ch<17); bl|=ndi.binary_dilation(ndi.binary_opening(dk,np.ones((8,8))),iterations=11)&(L[...,0]<66)&(ch<17)
    fg=(d>m['t'])&~bl
    for e in m['p']:
        a_,b2=e-12-y0,e+12-y0
        if a_>=2 and b2<h-3: col=fg[a_-2:a_+1].any(0)&fg[b2:b2+3].any(0); fg[a_:b2+1]|=col[None]&~bl[a_:b2+1]&(d[a_:b2+1]>6)
    fg=ndi.binary_opening(fg,np.ones((2,2)))
    lb,n=ndi.label(~fg); sz=ndi.sum(~fg,lb,range(1,n+1)); dm=ndi.mean(d,lb,range(1,n+1)); sl=ndi.find_objects(lb)
    for i,s in enumerate(sz):
        o=sl[i]; edge=o[0].start==0 or o[1].start==0 or o[0].stop==h or o[1].stop==w
        if not edge and (s<22 or dm[i]>m.get('h',m['t']*.62)): fg|=lb==i+1
    lb,n=ndi.label(fg,np.ones((3,3))); sz=ndi.sum(fg,lb,range(1,n+1)); keep=np.zeros_like(fg)
    for i,s in enumerate(sz,1):
        if s>m.get('mn',26): keep|=lb==i
    return keep
def go(k,F=None,ncol=34):
    m=M[k]; lab,RGB=SH[m['s']]; mons3.lab=lab; mons3.RGB=RGB; mons3.M[k]=m; mons3.mask=lambda mm,kk:mask(kk); o=mons3.extract(k,F or m['F'],ncol)
    return fin(k,o)
def fin(k,o):
    m=M[k]; a=o[...,3]>0; H,W=a.shape; lb,n=ndi.label(a,np.ones((3,3))); sz=ndi.sum(a,lb,range(1,n+1))
    for i,s in enumerate(sz,1):
        if s<3: o[lb==i]=0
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
    a=o[...,3]>0; l=mons3.L_(o); bd=mons3.border(a); hsv=cv2.cvtColor(o[...,:3],cv2.COLOR_RGB2HSV).astype(np.float32); ch=np.hypot(l[...,1],l[...,2])
    soft=(l[...,0]>62) if m.get('g') else np.zeros_like(a); q=bd&~soft&(l[...,0]>30); hsv[...,2][q]*=.42; hsv[...,1][q]=np.clip(hsv[...,1][q]*1.2+18,0,255)
    q=bd&soft; hsv[...,2][q]*=.80; hsv[...,1][q]=np.clip(hsv[...,1][q]*1.2+26,0,255)
    hsv[...,1]=np.clip(hsv[...,1]*1.08,0,255); hsv[...,2]=np.clip((hsv[...,2]-128)*1.05+130,0,255); o[...,:3]=cv2.cvtColor(hsv.clip(0,255).astype(np.uint8),cv2.COLOR_HSV2RGB); o[~a]=0
    ys,xs=np.where(a); return o[ys.min():ys.max()+1,xs.min():xs.max()+1]
def sheet(ks,path,S=3,cols=3,cw=182,ch=128,bg=(150,190,140)):
    im=Image.new('RGBA',(cols*cw*S,-(-len(ks)//cols)*ch*S),(*bg,255))
    for i,k in enumerate(ks):
        o=Image.fromarray(go(k)); print(k,o.size,end=' '); o=o.resize((o.width*S,o.height*S),0); im.alpha_composite(o,(max(0,i%cols*cw*S+(cw*S-o.width)//2),max(0,(i//cols+1)*ch*S-o.height-6)))
    im.convert('RGB').save(path); print()
if __name__=='__main__':
    K=list(M); sheet(K[:15],'t/q1.png',2,cw=176,ch=124); sheet(K[15:],'t/q2.png',2,cw=200,ch=126)
