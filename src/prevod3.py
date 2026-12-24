"""Totéž pro rodiny z 5.0, 5.1 a kamennou řadu (výřezy z gemb4 a gem54). Tvar bere z dosavadního obrázku, barvy znovu z předlohy. Výsledek src/gem61b.npz. python3 prevod3.py [id…]"""
import numpy as np, cv2, sys
from scipy import ndimage as nd
import zadky, gemb3 as G3, gemb4 as G4, gemvel as V, gem54, gem60 as Z, prevod2 as P2
from gem60 import ostre
from PIL import Image
_A=[np.array(Image.open(f'game_v60/assets/mons{c}.png').convert('RGBA')) for c in('','b')]
def vyska(k,b): a=_A[b][k//10*164:k//10*164+164,k%10*236:k%10*236+236,3]>127; return int(np.ptp(np.where(a.any(1))[0])+1)
def zdroje(jen):
    for k,b,I,bg in G4.cells():
        if k in jen: J,m=G4.maska(I.copy(),bg,k,b); yield k,b,J,m,vyska(k,b)-1,(k,b) in G4.OBR
    for k,b,I,m in gem54.cells():
        if k in jen: yield k,b,I,m,vyska(k,b)-1,False
if __name__=='__main__':
    jen=[int(a) for a in sys.argv[1:]] or [*range(170,203)]; R={}; P={}
    for k,b,I,m,h,o in zdroje(jen): P.setdefault(k,{})[b]=(I,m,h,o)
    for k,S in sorted(P.items()):
        L=[]
        for b in(0,1):
            I,m,h,ob=S[b]; I=np.pad(I.astype(np.float32),((4,4),(4,4),(0,0)),mode='edge'); m=np.pad(m,4); H,W=m.shape; f=4 if max(H,W)<420 else 2; J4=P2.hladce(cv2.resize(np.clip(I,0,255),(W*f,H*f),interpolation=cv2.INTER_LANCZOS4)); m4=cv2.GaussianBlur(cv2.resize(m.astype(np.float32),(W*f,H*f),interpolation=cv2.INTER_LINEAR),(0,0),f/2)>.5
            h=zadky.h(k,b,min(h,158)); xs=np.where(m4.any(0))[0]; ys=np.where(m4.any(1))[0]; w=np.ptp(xs)*h/np.ptp(ys); h=int(h*min(1,226/w)); C,t,_,_=Z.zmensi(J4,m4,np.zeros(m4.shape,np.float32),h); lb,n=nd.label(t,np.ones((3,3))); s=nd.sum(t,lb,range(1,n+1)); t&=np.isin(lb,[i+1 for i in range(n) if s[i]>5]); q=Z.obrys(ostre(C,t),t); 
            if ob: q,t=q[:,::-1],t[:,::-1]
            L.append((q,t,None,None))
        out,g=P2.dokonci(L,72,k)
        for b,o in enumerate(out): o=G4.uklid(o,k,b) if k!=202 and k not in(195,196,197) else o; R[f'{k}_{b}']=P2.bunka(o)
        print(k,round(g,2),end='  ',flush=True)
    np.savez_compressed('src/gem61b.npz',**R); print()
