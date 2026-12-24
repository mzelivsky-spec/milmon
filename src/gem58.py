"""Sváteční evoluce z 24. 12. večer (šedé pozadí, 1344×756): Frostvale, Blizzagon, Jack-O-Ghoul, Harvesthorn, Leporivort, Ostarares. Výsledek src/gem58.npz. python3 gem58.py [id…]"""
import numpy as np, sys, cv2
from PIL import Image
from scipy import ndimage as nd
import gemb3 as G3
from gemvel import bunka
F='b5e41687'
# druh: (předek x0,x1,y0,y1), (záda …), výška, práh pozadí
FA={233:((36,212,270,450),(236,412,270,450),128,.055),234:((10,226,518,734),(226,438,518,734),160,.05),
    235:((484,664,270,452),(680,856,270,452),134,.06),236:((456,672,516,734),(676,890,516,734),160,.06),
    237:((912,1100,270,450),(1126,1330,270,450),130,.06),238:((914,1112,516,734),(1122,1334,516,734),160,.06)}
# záře kolem lucerniček: tady je pozadí nažloutlé, práh výš
ZAR=((486,532,366,428,.17),(812,858,366,428,.17),(588,606,640,676,.10),(752,776,640,676,.10))
def cells(jen=None):
    I=np.array(Image.open(f'src/gem_predlohy/{F}-image.jpg').convert('RGB')).astype(np.float32); L=G3.lab(I); B=G3.lab(np.array([[[138,142,151]]],np.float32))[0,0]
    D=np.sqrt((((L-B)*np.array([1,1.6,1.6]))**2).sum(2))
    for k,(p,z,H,pr) in FA.items():
        if jen and k not in jen: continue
        c=None
        for b,(x0,x1,y0,y1) in enumerate((p,z)):
            J=I[y0:y1,x0:x1]; d=cv2.GaussianBlur(D[y0:y1,x0:x1],(0,0),.6); P=np.full(d.shape,pr,np.float32)
            for u0,u1,v0,v1,q in ZAR: P[max(0,v0-y0):max(0,v1-y0),max(0,u0-x0):max(0,u1-x0)]=q
            bg=d<P
            lb,n=nd.label(bg); sz=nd.sum(bg,lb,range(1,n+1)); okr=set(np.unique(np.concatenate([lb[0],lb[-1],lb[:,0],lb[:,-1]])))-{0}
            # pozadí = co souvisí s okrajem, a větší čisté mezery (mezi rukou a kosou)
            pz=np.isin(lb,[j+1 for j in range(n) if (j+1) in okr or sz[j]>(70 if k in(233,234) else 16)]); m=~pz
            m=nd.binary_opening(m,np.ones((2,2))); l2,n2=nd.label(m,np.ones((3,3))); s2=nd.sum(m,l2,range(1,n2+1)); m=np.isin(l2,[j+1 for j in range(n2) if s2[j]>46]); m=nd.binary_fill_holes(m)&(m|(d>P*.95))
            h=np.ptp(np.where(m)[0])+1; c=c or h/H; yield k,b,J.copy(),m,min(160,round(h/c))
if __name__=='__main__':
    jen=[int(a) for a in sys.argv[1:]] or None
    try: R=dict(np.load('src/gem58.npz')) if jen else {}
    except FileNotFoundError: R={}
    for k,b,I,m,h in cells(jen):
        G3.maska=lambda *a,**q:(I.copy(),m); G3.HH={k:(h-2,h-2)}; G3.GP={}; r=G3.prevod(k,b,I,'t')
        if r.shape[1]>228: print('MOC ŠIROKÉ',k,b,r.shape); G3.HH={k:(int(h*226/r.shape[1]),)*2}; r=G3.prevod(k,b,I,'t')
        R[f'{k}_{b}']=bunka(r); print(k,b,r.shape[:2],end='  ',flush=True)
    np.savez_compressed('src/gem58.npz',**R); print()
