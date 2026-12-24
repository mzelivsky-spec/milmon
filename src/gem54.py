"""Kamenná rodina z obrázku 97e413f3 (24. 12., šedozelené pozadí): čtyři podoby, nahoře předek, dole záda. Výsledek src/gem54.npz"""
import numpy as np, cv2
from PIL import Image
from scipy import ndimage as nd
from unify import lab
import gemb3 as G3
from gemvel import bunka
KS=(195,202,196,197); X=((50,200),(290,480),(530,752),(785,1012)); Y=((0,250),(316,560))
HH={195:(78,94),202:(108,118),196:(130,138),197:(158,158)}
PR={195:.085,202:.085,196:.12,197:.135}   # co je od pozadí blíž než tohle a souvisí s ním, je kouř, prach nebo záře
def hlavni():
    I=np.array(Image.open('src/gem_predlohy/97e413f3-image.jpg').convert('RGB')).astype(np.float32); q=I[...,1]-np.maximum(I[...,0],I[...,2])
    n=((np.abs(q-30)<14)&(np.abs(I[...,1]-181)<12)).astype(np.float32); B=cv2.GaussianBlur(I*n[...,None],(0,0),40)/cv2.GaussianBlur(n,(0,0),40)[...,None]
    return I,np.sqrt((((lab(I)-lab(B))*np.array([1,2.2,2.2]))**2).sum(2))
def maska(k,b,d,I):
    z=d<PR[k]; lb,n=nd.label(z); ok=np.unique(lb[(d<.03)&z]); m=~np.isin(lb,ok[ok>0])
    if k in(196,197):   # zelené krystaly mají k pozadí blízko, poznají se podle modré; kouř je šedý
        t=nd.binary_opening((I[...,2]-I[...,0]>16)&(I[...,1]-I[...,0]>12),np.ones((2,2))); t=nd.binary_closing(np.pad(t,4),np.ones((3,3)),iterations=2)[4:-4,4:-4]; m|=t|(nd.binary_dilation(t,np.ones((3,3)),iterations=2)&(I.max(2)<110)); m=nd.binary_closing(m,np.ones((2,2)))|m
        if k==197:   # kouř u tlamy a oblouky prachu dole
            w=np.zeros_like(m)
            if b: w[int(.6*len(w)):]=True
            else: w[98:132,14:48]=True; w[108:132,85:112]=True; w[165:]=True
            m&=~(w&(np.ptp(I,axis=2)<20)&(I.min(2)>146))
        h,n=nd.label(~m); hs=nd.sum(~m,h,range(1,n+1)); hd=nd.mean(d,h,range(1,n+1)); m|=np.isin(h,[i+1 for i in range(n) if hs[i]<40 and hd[i]>.03])
    m=nd.binary_opening(m,np.ones((2,2))) if k!=195 else m
    lb,n=nd.label(m,np.ones((3,3))); sz=nd.sum(m,lb,range(1,n+1)); mn=nd.minimum(I.max(2),lb,range(1,n+1)); return m&np.isin(lb,[i+1 for i in range(n) if sz[i]>(26 if k==195 else 40) and (mn[i]<96 or sz[i]>2000)])   # útržky bez tmavého obrysu pryč
def cells():
    I,d=hlavni()
    for k,(x0,x1) in zip(KS,X):
        for b,(y0,y1) in enumerate(Y if k!=197 else ((0,255),(316,560))): J=I[y0:y1,x0:x1]; yield k,b,J.astype(float),maska(k,b,d[y0:y1,x0:x1],J)
if __name__=='__main__':
    R={}
    for k,b,I,m in cells():
        G3.maska=lambda *a,**q:(I.copy(),m); G3.HH={k:tuple(h-2 for h in HH[k])}; G3.GP={}; r=G3.prevod(k,b,I,'t'); R[f'{k}_{b}']=bunka(r); print(k,b,r.shape[:2],round((np.ptp(np.where(m)[0])+1)/r.shape[0],2))
    np.savez_compressed('src/gem54.npz',**R)
