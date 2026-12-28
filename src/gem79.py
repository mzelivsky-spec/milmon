"""Druhá várka čtvrtých podob z Gemini (7.9). Stejný převod jako gem78, navíc zklidnění ploch a měkčí obrys, ať sedí k původním Milmonům.
python3 gem79.py [jméno…]  → src/gem79.npz (jméno_0 předek, jméno_1 záda), před zklidněním src/gem79_syr.npz"""
import numpy as np, cv2, sys
from scipy import ndimage as nd
import gem60 as Z, gem78 as G
from gem78 import MG,GR,lum,podil,bez_lemu,okno,modra
from prevod2 import dokonci,bunka,hladce
# soubor, pozadí, sloupec, výška předku, výška zad, sytost (None = sama)
FA={'Grimoirex':('r1b',GR,0,156,154,1.12),'Personarch':('r1b',GR,1,162,162,None),'Orchestron':('r2',MG,0,156,152,None),'Ursamaul':('r2',MG,1,157,155,None),'Harvesthorn':('r3',GR,0,158,157,None),'Moirachne':('r3',GR,1,157,155,None),
    'Kronoverse':('r4',MG,0,158,158,None),'Titanoid':('r4',MG,1,150,148,None),'Colossherd':('r5',GR,0,157,156,None),'Abyssarch':('r5',GR,1,152,152,None),'Blizzagon':('r6b',MG,0,160,160,None),'Omakaiju':('r6',MG,1,155,155,None)}
def nacti(f,K,prah=.60):
    I=cv2.cvtColor(cv2.imread(f'src/gem_predlohy/{f}.png'),cv2.COLOR_BGR2RGB).astype(np.float32); p=podil(I,K); d=np.sqrt(((I-K)**2).sum(2)); m=(d>118)&(p<prah)
    kr=~nd.binary_erosion(m,iterations=2); q=np.clip(p-.10,0,.75)[...,None]; c=np.where((kr&m)[...,None],np.clip((I-q*K)/(1-q),0,255),I); return bez_lemu(c,m,K),m,p,I
UP={}; SK={}; PRU={}; ALF={}   # PRU průhlednost ve velkém, ALF v buňce hry; SK: skládání po výřezu (vrství něco pod tělo nebo na něj)
def uprava(n): return lambda f: UP.__setitem__(n,f)
def bunky(n):
    f,K,s,ha,hb,g=FA[n]; I,M,p,O=nacti(f,K); L=[]
    for b in(0,1):
        c,m=I.copy(),M.copy()
        if n in UP: UP[n](c,m,b,p,O)
        x0,x1=((0,570),(570,1152))[s]; y0,y1=((0,436),(436,864))[b]; c,m=c[y0:y1,x0:x1],m[y0:y1,x0:x1]; m=nd.binary_opening(m,np.ones((2,2)))
        if n in SK: c,m=SK[n](c,m,b,I,M)
        i=nd.distance_transform_edt(~nd.binary_erosion(m),return_distances=False,return_indices=True); c=np.where(m[...,None],c,c[tuple(i)]*.55)
        H,W=m.shape; J4=hladce(cv2.resize(c.astype(np.float32),(W*4,H*4),interpolation=cv2.INTER_LANCZOS4)); m4=cv2.GaussianBlur(cv2.resize(m.astype(np.float32),(W*4,H*4),interpolation=cv2.INTER_LINEAR),(0,0),2)>.5
        ys=np.where(m.any(1))[0]; xs=np.where(m.any(0))[0]; h=min([ha,hb][b],int(228*np.ptp(ys)/np.ptp(xs))); C,t,_,_=Z.zmensi(J4,m4,np.zeros(m4.shape,np.float32),h)
        lb,nn=nd.label(t,np.ones((3,3))); z=nd.sum(t,lb,range(1,nn+1)); t&=np.isin(lb,[i+1 for i in range(nn) if z[i]>DR.get(n,9)]); Q=Z.ostre(C,t); Q=(Q+Z.G3.lab(np.clip(C,0,255)))/2; L.append((Z.obrys(Q,t),t,None,None))
        if (n,b) in PRU:   # průhledná místa stejnou cestou jako barva
            a4=cv2.resize(PRU[(n,b)].astype(np.float32),(W*4,H*4),interpolation=cv2.INTER_NEAREST); a=Z.zmensi(np.repeat(a4[...,None],3,2),m4,np.zeros(m4.shape,np.float32),h)[0][...,0]; a=np.array([80,150,205,235,255])[np.abs(a[...,None]-np.array([80,150,205,235,255])).argmin(-1)]; q=np.zeros(t.shape+(4,),np.uint8); q[...,0]=a; q[...,3]=t*255; ALF[(n,b)]=bunka(q)[...,0]
    out,g=dokonci(L,72,n,g); return [bunka(o) for o in out]
DR={}
exec(open('gem79_up.py').read())
if __name__=='__main__':
    import klid
    def nac(f):
        try: return dict(np.load(f))
        except FileNotFoundError: return {}
    R,S=nac('src/gem79.npz'),nac('src/gem79_syr.npz')
    for n in sys.argv[1:] or FA:
        a=bunky(n); S[f'{n}_0'],S[f'{n}_1']=a; v,l=klid.hotovo(a,mx=MX.get(n,480))
        for b in(0,1):
            if (n,b) in ALF: q=v[b][...,3]>0; v[b][...,3]=np.where(q,ALF[(n,b)],0)
        R[f'{n}_0'],R[f'{n}_1']=v; print(n,[f"{np.ptp(np.where(q[...,3].any(0))[0])+1}x{np.ptp(np.where(q[...,3].any(1))[0])+1}" for q in v],'síla',l,flush=True)
    np.savez_compressed('src/gem79.npz',**R); np.savez_compressed('src/gem79_syr.npz',**S)
