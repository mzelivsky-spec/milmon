"""Šest rodin z 24. 12. odpoledne (šedozelené pozadí, 1024×576): nahoře předek, dole záda. Výsledek src/gem56.npz. python3 gem56.py [id…]"""
import numpy as np, cv2, sys
from PIL import Image
from scipy import ndimage as nd
from unify import lab
import gemb3 as G3
from gemvel import bunka
FA=[('fba1c6b0',203,((60,197),(280,492),(515,761),(763,1022)),((62,303),(316,562)),(78,112,132,158)),
    ('c881838e',207,((55,187),(245,442),(476,697),(712,1002)),((66,311),(316,562)),(76,112,132,156)),
    ('609f9d28',211,((60,178),(203,455),(474,714),(726,1012)),((3,286),(294,562)),(72,98,128,158)),
    ('081cad7d',215,((45,217),(300,466),(526,752),(772,1016)),((14,276),(303,556)),(78,100,130,158)),
    ('92c1429c',219,((75,187),(315,446),(524,752),(778,1008)),((14,292),(298,566)),(72,100,130,160)),
    ('ff2d3861',223,((60,207),(285,477),(530,744),(772,1012)),((74,318),(326,572)),(74,110,132,156))]
PR={207:.05,208:.05,(208,1):.045,209:.06,211:.075,212:.075,(211,1):.13,218:.05,(226,0):.15}
TM={203:150,218:125,222:140,223:140,224:130}   # jak tmavý obrys musí mít samostatný kousek
ZAV={207:2,208:2,211:1,212:1,213:1}   # zacelení děr v obrysu, aby se pozadí nedostalo do skla a křídel
# práh pozadí pro druh nebo (druh, záda)
def prach(front,zad):
    """světlý kouzelný prach pod tělem pryč (y0,x0,x1 ve výřezu), ve hře ho kreslí živé efekty"""
    def f(I,m,d,b):
        w=np.zeros_like(m)
        for y0,x0,x1 in (front,zad)[b]: w[y0:,x0:x1]=True
        z=w&m&(I[...,2]>I[...,0]-8)&(I.max(2)>150); z=nd.binary_dilation(z,np.ones((3,3)))&w&(I[...,2]>I[...,0]-14)&(I.max(2)>128); m=nd.binary_opening(m&~z,np.ones((2,2)))
        lb,n=nd.label(m,np.ones((3,3))); sz=nd.sum(m,lb,range(1,n+1)); return I,m&np.isin(lb,[i+1 for i in range(n) if sz[i]>60])
    return f
def mezery(front,zad):
    """pozadí mezi chapadly zpátky průhledné (y0,y1,x0,x1 jako podíl výřezu)"""
    def f(I,m,d,b):
        H,W=m.shape; y0,y1,x0,x1=(front,zad)[b]; w=np.zeros_like(m); w[int(y0*H):int(y1*H),int(x0*W):int(x1*W)]=True; return I,m&~nd.binary_dilation(nd.binary_opening(w&(d<.045),np.ones((2,2))),np.ones((2,2)))
    return f
UPR={211:prach([(191,0,200),(168,0,27)],[]),212:prach([(203,100,192),(176,100,170)],[(203,84,300),(172,100,300)]),207:mezery((.53,1,0,1),(.40,1,.45,1)),208:mezery((.33,.80,0,.52),(.33,.75,.60,1))}  # úpravy masky a barev: (I,m,d,b) -> I,m
def nacti(f):
    I=np.array(Image.open(f'src/gem_predlohy/{f}-image.jpg').convert('RGB')).astype(np.float32); bg=np.median(I[:,:12].reshape(-1,3),0)
    n=(np.abs(I-bg).max(2)<16).astype(np.float32); B=cv2.GaussianBlur(I*n[...,None],(0,0),40)/np.maximum(cv2.GaussianBlur(n,(0,0),40),1e-3)[...,None]
    return I,np.sqrt((((lab(I)-lab(B))*np.array([1,2.2,2.2]))**2).sum(2))
def maska(k,b,d,I,tm=100,mi=30):
    p=PR.get((k,b),PR.get(k,.075)); z=d<p; q=ZAV.get(k,0)
    if q: z=~nd.binary_closing(np.pad(~z,6),np.ones((3,3)),iterations=q)[6:-6,6:-6]
    lb,n=nd.label(z); ok=np.unique(lb[(d<.03)&z]); sz=nd.sum(z,lb,range(1,n+1)) if n else []
    ok=[i for i in ok if i>0 and sz[i-1]>14]; m=~np.isin(lb,ok); m=nd.binary_opening(m,np.ones((2,2)))
    lb,n=nd.label(m,np.ones((3,3))); sz=nd.sum(m,lb,range(1,n+1)); mn=nd.minimum(I.max(2),lb,range(1,n+1)); return m&np.isin(lb,[i+1 for i in range(n) if sz[i]>mi and (mn[i]<TM.get(k,tm) or sz[i]>1500)])
def cells(jen=None):
    for f,k0,X,Y,H in FA:
        if jen and not any(k0<=q<k0+4 for q in jen): continue
        I,d=nacti(f)
        for i,(x0,x1) in enumerate(X):
            k=k0+i
            if jen and k not in jen: continue
            c=None
            for b,(y0,y1) in enumerate(Y):
                J=I[y0:y1,x0:x1].astype(float).copy(); m=maska(k,b,d[y0:y1,x0:x1],J)
                if k in UPR: J,m=UPR[k](J,m,d[y0:y1,x0:x1],b)
                h=np.ptp(np.where(m)[0])+1; c=c or h/H[i]; yield k,b,J,m,min(160,round(h/c))
if __name__=='__main__':
    jen=[int(a) for a in sys.argv[1:]] or None
    try: R=dict(np.load('src/gem56.npz')) if jen else {}
    except FileNotFoundError: R={}
    for k,b,I,m,h in cells(jen):
        G3.maska=lambda *a,**q:(I.copy(),m); G3.HH={k:(h-2,h-2)}; G3.GP={}; r=G3.prevod(k,b,I,'t')
        if r.shape[1]>228: print('MOC ŠIROKÉ',k,b,r.shape); G3.HH={k:(int(h*226/r.shape[1]),)*2}; r=G3.prevod(k,b,I,'t')
        R[f'{k}_{b}']=bunka(r); print(k,b,r.shape[:2],end='  ',flush=True)
    np.savez_compressed('src/gem56.npz',**R); print()
