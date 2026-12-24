"""Šnek a čert z 24. 12. odpoledne (čisté klíčové pozadí, 1344×756): nahoře předek, dole záda, ze čtyř podob se berou 1., 2. a 4. Výsledek src/gem57.npz. python3 gem57.py [id…]"""
import numpy as np, sys
from PIL import Image
from scipy import ndimage as nd
import gemb3 as G3
from gemvel import bunka
FA=[('7422338b',227,'m',((60,282),(350,655),(1005,1338)),((0,370),(372,756)),(74,112,160)),
    ('d75476f5',230,'g',((50,275),(345,660),(1000,1336)),((0,374),(374,756)),(82,116,160))]
def cells(jen=None):
    for f,k0,kl,X,Y,H in FA:
        I=np.array(Image.open(f'src/gem_predlohy/{f}-image.jpg').convert('RGB')).astype(np.float32); r,g,b_=I[...,0],I[...,1],I[...,2]
        # jak moc je bod pozadí: fialové = R i B vysoko nad G, zelené = G vysoko nad R i B
        q=np.minimum(r,b_)-g if kl=='m' else g-np.maximum(r,b_)
        a=1-np.clip((q-40)/170,0,1)                       # krytí
        # sundání barvy pozadí z okrajů a kouře
        J=I.copy(); s=np.clip(q-(6 if kl=='m' else 10),0,None)
        if kl=='m': J[...,0]-=s; J[...,2]-=s
        else: J[...,1]-=s
        J=np.where((a<.98)[...,None],np.clip(J/np.maximum(a,.45)[...,None],0,255),J)
        L=J.max(2)
        if kl=='g':   # zelená záře kolem lucerniček
            w=np.zeros(a.shape,bool); w[95:175,1060:1290]=1; w[525:605,1220:1300]=1; a[w&(q>14)&(g>165)&(b_<150)]=0
        for i,(x0,x1) in enumerate(X):
            k=k0+i
            if jen and k not in jen: continue
            c=None
            for b,(y0,y1) in enumerate(Y):
                m=a[y0:y1,x0:x1]>.52; m=nd.binary_opening(m,np.ones((2,2))); lb,n=nd.label(m,np.ones((3,3))); sz=nd.sum(m,lb,range(1,n+1)); m=np.isin(lb,[j+1 for j in range(n) if sz[j]>40])
                if i==2 or (kl=='g' and i==1):   # kouř z komínů bez nádechu pozadí
                    z=J[y0:y1,x0:x1]; t=z.max(2)-z.min(2); w=((t<70)&(z.max(2)>95)); w[(105 if kl=='m' else (60 if b else 70) if i==2 else 62):]=False; z[w]=np.clip(z[w].mean(1,keepdims=True)*1.06*np.array([1,1,1.03]),0,255)
                h=np.ptp(np.where(m)[0])+1; c=c or h/H[i]; yield k,b,J[y0:y1,x0:x1].copy(),m,min(160,round(h/c))
if __name__=='__main__':
    jen=[int(a) for a in sys.argv[1:]] or None
    try: R=dict(np.load('src/gem57.npz')) if jen else {}
    except FileNotFoundError: R={}
    for k,b,I,m,h in cells(jen):
        G3.maska=lambda *a,**q:(I.copy(),m); G3.HH={k:(h-2,h-2)}; G3.GP={}; r=G3.prevod(k,b,I,'t')
        if r.shape[1]>228: print('MOC ŠIROKÉ',k,b,r.shape); G3.HH={k:(int(h*226/r.shape[1]),)*2}; r=G3.prevod(k,b,I,'t')
        R[f'{k}_{b}']=bunka(r); print(k,b,r.shape[:2],end='  ',flush=True)
    np.savez_compressed('src/gem57.npz',**R); print()
