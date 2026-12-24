"""Starší várky (0 až 169) stejným převodem jako 6.1: vlastní paleta rodiny, čistá linka. Tvar, velikost i natočení zůstávají. Výsledek src/gem62.npz. python3 prevod4.py [id…]"""
import numpy as np, cv2, sys
from scipy import ndimage as nd
import gemb2, gemb3 as G3, gemb4 as G4, gem60 as Z, prevod2 as P2
from gem60 import ostre
from PIL import Image
gemb2.U='src/gem_predlohy/'; M3=G3.maska
_A=[np.array(Image.open(f'game_v61/assets/mons{c}.png').convert('RGBA')) for c in('','b')]
def stary(k,b): return _A[b][k//10*164:k//10*164+164,k%10*236:k%10*236+236]
def vyska(k,b): return int(np.ptp(np.where((stary(k,b)[...,3]>127).any(1))[0])+1)
def zdroje(jen):
    for k,b,I,bg in G4.cells():
        if k in jen: J,m=G4.maska(I.copy(),bg,k,b); yield k,b,J,m,vyska(k,b),(k,b) in G4.OBR
    for (k,b),(I,bg) in gemb2.cells().items():
        if k in jen: J,m=M3(I.copy(),bg,k,b); yield k,b,J,m,vyska(k,b),False
ZISK={168:1.45}
VSE=[k for k in range(170) if k not in(0,3,6,15,16,18,19,21,*range(86,94))]
def udelej(jen,n=64):
    R={}; P={}
    for k,b,I,m,h,o in zdroje(jen): P.setdefault(k,{})[b]=(I,m,h,o)
    for k,S in sorted(P.items()):
        L=[]
        for b in(0,1):
            I,m,h,ob=S[b]; I=np.pad(I.astype(np.float32),((4,4),(4,4),(0,0)),mode='edge'); m=np.pad(m,4); H,W=m.shape; f=4 if max(H,W)<420 else 2; J4=P2.hladce(cv2.resize(np.clip(I,0,255),(W*f,H*f),interpolation=cv2.INTER_LANCZOS4)); m4=cv2.GaussianBlur(cv2.resize(m.astype(np.float32),(W*f,H*f),interpolation=cv2.INTER_LINEAR),(0,0),f/2)>.5
            h=min(h,160); xs=np.where(m4.any(0))[0]; ys=np.where(m4.any(1))[0]; w=np.ptp(xs)*h/np.ptp(ys); h=int(round(h*min(1,230/w))); C,t,_,_=Z.zmensi(J4,m4,np.zeros(m4.shape,np.float32),h); lb,nn=nd.label(t,np.ones((3,3))); s=nd.sum(t,lb,range(1,nn+1)); t&=np.isin(lb,[i+1 for i in range(nn) if s[i]>5]); q=Z.obrys(ostre(C,t),t)
            if ob: q,t=q[:,::-1],t[:,::-1]
            L.append((q,t,None,None))
        # šedí, bílí a kamenní zůstanou, jací byli: přidává se jen tolik barvy, kolik měli dosud
        c=[np.hypot(q[t][:,1],q[t][:,2]) for q,t,_,_ in L]; s0=[]
        for b in(0,1): a=stary(k,b); v=G3.lab(a[...,:3].astype(np.float32))[a[...,3]>127]; s0.append(np.hypot(v[:,1],v[:,2]))
        g=ZISK.get(k) or float(np.clip(np.percentile(np.concatenate(s0),75)*1.06/np.percentile(np.concatenate(c),75),1,P2.zisk([(q,t) for q,t,_,_ in L]))); out,g=P2.dokonci(L,n,k,g)
        for b,o in enumerate(out): R[f'{k}_{b}']=P2.bunka(G4.uklid(o,k,b) if k!=126 else o)
        print(k,round(g,2),end='  ',flush=True)
    return R
if __name__=='__main__':
    jen=[int(a) for a in sys.argv[1:]] or VSE
    try: R=dict(np.load('src/gem62.npz')) if len(sys.argv)>1 else {}
    except FileNotFoundError: R={}
    R.update(udelej(jen)); np.savez_compressed('src/gem62.npz',**R); print()
