"""Třetí várka čtvrtých podob z Gemini (8.0). Stejná cesta jako gem79 (převod, zklidnění, měkčí obrys), jen jiné rozvržení obrázků: panely s popisky.
python3 gem80.py [jméno…]  → src/gem80.npz (jméno_0 předek, jméno_1 záda), před zklidněním src/gem80_syr.npz"""
import numpy as np, cv2, sys
from scipy import ndimage as nd
import gem60 as Z
from gem78 import MG,GR,BL,lum,podil,bez_lemu,okno
from prevod2 import dokonci,bunka,hladce
# soubor, pozadí, sloupec, výška předku, výška zad, sytost (None = sama)
FA={'Volcanomil':('s4',GR,0,158,157,None),'Tsunamil':('s4',GR,1,158,157,None),'Thornamil':('s5',BL,0,157,157,None),'Illusior':('s5',BL,1,158,158,None),'Shishultan':('s6',GR,0,158,157,None),'Mothessa':('s6',GR,1,156,156,None)}
SL=((14,616),(633,1235)); RD=((56,428),(447,819))
def nacti(f,K,prah=.60,vz=118):
    I=cv2.cvtColor(cv2.imread(f'src/gem_predlohy/{f}.jpg'),cv2.COLOR_BGR2RGB).astype(np.float32); p=podil(I,K); d=np.sqrt(((I-K)**2).sum(2)); m=(d>vz)&(p<prah); r=np.zeros(m.shape,bool)
    for x0,x1 in SL:
        for y0,y1 in RD: r[y0:y1,x0:x1]=1; r[y0:y0+36,x0:x0+162]=0; r[y0:y0+28,x1-58:x1]=0
    m&=r; kr=~nd.binary_erosion(m,iterations=2); q=np.clip(p-.10,0,.75)[...,None]; c=np.where((kr&m)[...,None],np.clip((I-q*K)/(1-q),0,255),I); return bez_lemu(c,m,K),m,p,I
UP={}; SK={}; DR={}; MX={}; PR={}
def uprava(n): return lambda f: UP.__setitem__(n,f)
def velke(n):
    f,K,s,ha,hb,g=FA[n]; I,M,p,O=nacti(f,K,*PR.get(n,())); L=[]
    for b in(0,1):
        c,m=I.copy(),M.copy()
        if n in UP: UP[n](c,m,b,p,O)
        (x0,x1),(y0,y1)=SL[s],RD[b]; c,m=c[y0:y1,x0:x1],nd.binary_opening(m[y0:y1,x0:x1],np.ones((2,2))); L.append((c,m,[ha,hb][b]))
    return L
def bunky(n):
    g=FA[n][5]; L=[]
    for c,m,h0 in velke(n):
        i=nd.distance_transform_edt(~nd.binary_erosion(m),return_distances=False,return_indices=True); c=np.where(m[...,None],c,c[tuple(i)]*.55)
        H,W=m.shape; J4=hladce(cv2.resize(c.astype(np.float32),(W*4,H*4),interpolation=cv2.INTER_LANCZOS4)); m4=cv2.GaussianBlur(cv2.resize(m.astype(np.float32),(W*4,H*4),interpolation=cv2.INTER_LINEAR),(0,0),2)>.5
        ys=np.where(m.any(1))[0]; xs=np.where(m.any(0))[0]; h=min(h0,int(228*np.ptp(ys)/np.ptp(xs))); C,t,_,_=Z.zmensi(J4,m4,np.zeros(m4.shape,np.float32),h)
        lb,nn=nd.label(t,np.ones((3,3))); z=nd.sum(t,lb,range(1,nn+1)); t&=np.isin(lb,[i+1 for i in range(nn) if z[i]>DR.get(n,9)]); Q=Z.ostre(C,t); Q=(Q+Z.G3.lab(np.clip(C,0,255)))/2; L.append((Z.obrys(Q,t),t,None,None))
    out,g=dokonci(L,72,n,g); return [bunka(o) for o in out]
exec(open('gem80_up.py').read())
if __name__=='__main__':
    import klid
    def nac(f):
        try: return dict(np.load(f))
        except FileNotFoundError: return {}
    R,S=nac('src/gem80.npz'),nac('src/gem80_syr.npz')
    for n in sys.argv[1:] or FA:
        a=ZVL[n]() if n in ZVL else bunky(n); S[f'{n}_0'],S[f'{n}_1']=a; v,l=klid.hotovo(a,mx=MX.get(n,480))
        for b,(c,m,h) in enumerate(velke(n) if any(k[0]==n for k in OKO) else ()):
            ys=np.where(m.any(1))[0]; xs=np.where(m.any(0))[0]; s=FA[n][2]; oci(n,b,v[b],(SL[s][0]+xs.min(),SL[s][0]+xs.max(),RD[b][0]+ys.min(),RD[b][0]+ys.max()))
        for b in(0,1):
            if n=='Thornamil':
                zalep(v[b])
                if not b:
                    for x in(100,112): v[b][53,x-1:x+2,:3]=(196,255,120); v[b][52,x-1:x+2,:3]=(70,42,24)
            for x,y,s in DLA.get((n,b),()): dlan(v[b],x,y,s)
        R[f'{n}_0'],R[f'{n}_1']=v
        print(n,[f"{np.ptp(np.where(q[...,3].any(0))[0])+1}x{np.ptp(np.where(q[...,3].any(1))[0])+1}" for q in v],'síla',l,flush=True)
    np.savez_compressed('src/gem80.npz',**R); np.savez_compressed('src/gem80_syr.npz',**S)
