"""Zklidnění detailu Milmonů: malé rozdíly se slijí do ploch, výrazné drobnosti zůstanou. Síla se hledá tak, aby Milmon nepřesáhl strop své podoby."""
import numpy as np, ctypes, sys; sys.path.insert(0,'t')
from detail import mira,lab
from scipy import ndimage as nd
import cv2
import os,subprocess
if not os.path.exists('/tmp/slouc.so'): subprocess.run('gcc -O3 -march=native -shared -fPIC slouc.c -o /tmp/slouc.so -lm',shell=True,check=True)
_L=ctypes.CDLL('/tmp/slouc.so')
def klid(s,lam):
    m=s[...,3]>128; vn=nd.binary_erosion(m); M=np.where(vn,1,np.where(m,2,0)).astype(np.uint8); L=lab(s).copy(); h,w=m.shape; out=np.zeros((h,w),np.int32)
    _L.slouc(np.ascontiguousarray(L,np.float32).ctypes.data_as(ctypes.c_void_p),np.ascontiguousarray(M).ctypes.data_as(ctypes.c_void_p),w,h,ctypes.c_float(lam),out.ctypes.data_as(ctypes.c_void_p))
    r=s.copy(); u,inv=np.unique(out[vn],return_inverse=True); c=s[vn][:,:3].astype(np.float32); n=np.bincount(inv)
    # barva plošky: průměr střední části podle jasu, ať nezešedne
    p=np.stack([np.bincount(inv,c[:,k])/n for k in range(3)],1); r[vn,:3]=np.clip(np.round(p),0,255).astype(np.uint8)[inv]; return r
def paleta(r,s):
    """plošky dostanou nejbližší barvu z původní palety Milmona"""
    m=s[...,3]>128; vn=nd.binary_erosion(m); P=np.unique(s[m][:,:3],axis=0); LP=lab(P[None].astype(np.uint8))[0]; u,inv=np.unique(r[vn][:,:3],axis=0,return_inverse=True); LU=lab(u[None].astype(np.uint8))[0]
    d=((LU[:,None]-LP[None])**2).sum(2); o=r.copy(); o[vn,:3]=P[d.argmin(1)][inv.ravel()]; return o
LAM=[0,25,45,70,100,135,175,220,270,330,400,480]
def strop(v,k=1):
    """povolený šum podle výšky: malí klidnější, velcí smí víc"""
    return float(np.interp(v,[85,155],[10.5,16.5]))*k
def ubarvi(r,n):
    """míň barev: podobné odstíny se slijí, výrazné drobnosti zůstanou"""
    m=r[...,3]>128; u,inv,c=np.unique(r[m][:,:3],axis=0,return_inverse=True,return_counts=True); inv=inv.ravel(); L=lab(u[None].astype(np.uint8))[0].astype(float); C=u.astype(float); w=c.astype(float); g=np.arange(len(u)); ziv=list(range(len(u)))
    while len(ziv)>n:
        Z=np.array(ziv); d=((L[Z][:,None]-L[Z][None])**2).sum(2); a=np.sqrt(w[Z]); q=d*(a[:,None]*a[None]/(a[:,None]+a[None])); q[np.arange(len(Z)),np.arange(len(Z))]=1e18; i,j=divmod(int(q.argmin()),len(Z)); i,j=Z[i],Z[j]
        if w[j]>w[i]: i,j=j,i
        k=.75 if w[i]>w[j]*3 else .5; L[i]=(L[i]*w[i]+L[j]*w[j])/(w[i]+w[j]); C[i]=(C[i]*w[i]+C[j]*w[j])/(w[i]+w[j]); w[i]+=w[j]; g[g==j]=i; ziv.remove(j)
    o=r.copy(); o[m,:3]=np.round(C[g]).astype(np.uint8)[inv]; return o
def srovnej(ss,k=1,mx=330,barev=0):
    """oba pohledy stejnou silou; k = přísnost stropu; barev = kolik nejvíc barev"""
    v=np.mean([mira(s)['v'] for s in ss]); st=strop(v,k)
    for l in LAM:
        if l>mx: break
        R=[paleta(klid(s,l),s) if l else s for s in ss]; L=l
        if np.mean([mira(r)['s'] for r in R])<=st: break
    if barev: R=[ubarvi(r,barev) for r in R]
    return R,L
def mekci(s,cil=82):
    """obrys v tmavším odstínu těla místo černé, kontrast jako u původních Milmonů"""
    m=s[...,3]>128; L=lab(s).astype(np.float32); E=np.ones((3,3)); kr=m&~nd.binary_erosion(m,E); vn=nd.binary_erosion(m,E); o=L.copy()
    a,b=np.percentile(L[...,0][m],[4,97])
    if b-a>cil: q=(b-a-cil)*.62; l=L[...,0]; o[...,0]=np.where(m,(l-a)*(b-a-q*1.35)/(b-a)+a+q,l); o[...,0]=np.where(m&(l<a),l+q,o[...,0])
    w=nd.gaussian_filter((vn&(L[...,0]>14)).astype(np.float32),1.6); T=np.stack([nd.gaussian_filter(np.where(vn&(L[...,0]>14),L[...,k],0),1.6)/np.maximum(w,1e-3) for k in range(3)],-1)
    z=kr&(o[...,0]<17)&(w>.02); t=np.clip(T[...,0]*.40,13,27); o[...,0]=np.where(z,np.maximum(o[...,0],t),o[...,0])
    for k in(1,2): o[...,k]=np.where(z,L[...,k]*.35+T[...,k]*.45,o[...,k])
    x=kr&(o[...,0]<11)&(w<=.02)   # osamělé černé špičky vezmou odstín z okolí
    if x.any():
        q=m&(o[...,0]>13); w2=nd.gaussian_filter(q.astype(np.float32),3); 
        for k in range(3): o[...,k]=np.where(x&(w2>.01),nd.gaussian_filter(np.where(q,o[...,k],0),3)/np.maximum(w2,.01)*(.6 if k==0 else .9),o[...,k])
    r=s.copy(); c=cv2.cvtColor(o,cv2.COLOR_LAB2RGB); r[m,:3]=np.clip(np.round(c[m]*255),0,255).astype(np.uint8); return r
def svetla(r,s):
    """nejjasnější místa (jádra, oči, ostří) zpátky na původní barvu"""
    m=r[...,3]>128; l0,l1=lab(s)[...,0],lab(r)[...,0]; z=m&(l0>np.percentile(l0[m],96))&(l0>80)&(l0-l1>3); o=r.copy(); u=s[z][:,:3]
    if len(u): o[z,:3]=np.round(np.median(u.reshape(-1,3),0)).astype(np.uint8) if len(np.unique(u,axis=0))<2 else s[z][:,:3]
    return o
def hotovo(ss,barev=28,mx=480):
    ss=[mekci(s) for s in ss]; R,l=srovnej(ss,k=.5,mx=mx); R=[ubarvi(svetla(r,s),barev) for r,s in zip(R,ss)]; return R,l
