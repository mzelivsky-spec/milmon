"""Čtvrté podoby Aethechrona, Astronovy a Symphoniel z obrázků od Milana (28. 12. 2026 14:11), sladěné se třetími podobami.
python3 gem81.py [jméno…] → src/gem81.npz (jméno_0 předek, jméno_1 záda)"""
import numpy as np, cv2, sys
from scipy import ndimage as nd
import gem60 as Z, klid
from gemb3 import lab as LAB, rgb as RGBf
from prevod2 import dokonci,bunka,hladce
EL=lambda r:cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(2*r+1,2*r+1))
def nac(k): return cv2.cvtColor(cv2.imread(f'src/gem_predlohy/{k}.png'),cv2.COLOR_BGR2RGB).astype(np.float32)
def P(sh,*Q,dx=0,dy=0,zr=None):
    """maska z mnohoúhelníků; zr = osa zrcadlení"""
    a=np.zeros(sh[:2],np.uint8)
    for q in Q:
        q=np.array(q,np.float32)
        if zr is not None: q=np.array([[2*zr-x,y] for x,y in q],np.float32)
        cv2.fillPoly(a,[np.round((q+(dx,dy))*16).astype(np.int32)],1,cv2.LINE_8,4)
    return a>0
def velka(m,k):
    lb,n=nd.label(m,np.ones((3,3))); z=nd.sum(m,lb,range(1,n+1)); return np.isin(lb,[i+1 for i in range(n) if z[i]>=k])
def diry(m,k):
    d=nd.binary_fill_holes(m)&~m; ld,n=nd.label(d); a=nd.sum(d,ld,range(1,n+1)); return m|np.isin(ld,[i+1 for i in range(n) if a[i]<k])
def ven(I,inc,prah,plno):
    """co je v povoleném obrysu a není spojené s pozadím; plno = kde díry vždy zalít"""
    bg=np.median(I[~inc][::7],0); b=np.sqrt(((I-bg)**2).sum(2))<prah; b=b|~inc; lb,n=nd.label(b); s=np.unique(lb[~inc]); m=inc&~np.isin(lb,s[s>0]); m=nd.binary_opening(m,np.ones((3,3))); d=nd.binary_fill_holes(m)&~m; ld,n=nd.label(d)
    for i in range(1,n+1):
        z=ld==i
        if z.sum()<60 or (z&plno).sum()>.5*z.sum(): m|=z
    return m
def lum(c): return c@np.array([.3,.59,.11],np.float32)
def mala(c,m,h,sirka=None):
    """barva a maska ve velikosti hry"""
    i=nd.distance_transform_edt(~nd.binary_erosion(m),return_distances=False,return_indices=True); c=np.where(m[...,None],c,c[tuple(i)]); H,W=m.shape
    J4=hladce(cv2.resize(c.astype(np.float32),(W*4,H*4),interpolation=cv2.INTER_LANCZOS4)); m4=cv2.GaussianBlur(cv2.resize(m.astype(np.float32),(W*4,H*4)),(0,0),2)>.5; C,t,_,_=Z.zmensi(J4,m4,np.zeros(m4.shape,np.float32),h); return C,t
def vrstva(a,t,h):
    """pomocná maska (např. co má být průsvitné) zmenšená přesně jako tělo t"""
    ys=np.where(t.any(1))[0]; xs=np.where(t.any(0))[0]; q=a[ys[0]:ys[-1]+1,xs[0]:xs[-1]+1].astype(np.float32); return q
def orez(m): ys=np.where(m.any(1))[0]; xs=np.where(m.any(0))[0]; return slice(ys[0],ys[-1]+1),slice(xs[0],xs[-1]+1)
def do_bunky(C,t,x0=None):
    """vloží zmenšený obrázek do buňky 236 × 164, vodorovně na střed"""
    q=np.zeros((164,236,4),np.uint8); y,x=orez(t); c=np.dstack([np.clip(C,0,255),t*255.]).astype(np.uint8)[y,x]; h,w=c.shape[:2]; a=118-w//2 if x0 is None else x0; q[163-h:163,a:a+w]=c; return q
TELO={}
exec(open('gem81_up.py').read())
if __name__=='__main__':
    try: R=dict(np.load('src/gem81.npz'))
    except FileNotFoundError: R={}
    for n in sys.argv[1:] or TELO:
        R[f'{n}_0'],R[f'{n}_1']=TELO[n](); print(n,[f"{np.ptp(np.where(q[...,3].any(0))[0])+1}x{np.ptp(np.where(q[...,3].any(1))[0])+1}" for q in (R[f'{n}_0'],R[f'{n}_1'])],flush=True)
    np.savez_compressed('src/gem81.npz',**R)
