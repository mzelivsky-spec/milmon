"""Záda podle Milanových obrázků z Gemini: klíčování pozadí, zpět na mřížku, zrcadlení k soupeři, velikost pro souboj."""
import numpy as np, sys, json
from PIL import Image
from scipy import ndimage as nd
U='/mnt/user-data/uploads/'
S={'c3243d4f':(2,(16,18,19,21),'m'),'decce1d1':(2,(0,3,6,15),'m'),'c4bdea09':(3,(86,87,88),'g'),'6f9ec7f1':(3,(89,90,91),'g')}
def cut():
    R={}
    for f,(c,ks,bg) in S.items():
        I=np.array(Image.open(U+f+'-image.jpg').convert('RGB')).astype(float); H,W=I.shape[:2]; r=(len(ks)+c-1)//c
        for i,k in enumerate(ks): R[k]=(I[i//c*H//r:(i//c+1)*H//r,i%c*W//c:(i%c+1)*W//c],bg)
    return R
def key(I,bg):
    r,g,b=I[...,0],I[...,1],I[...,2]
    return (np.minimum(r,b)-g) if bg=='m' else (g-np.maximum(r,b))   # síla barvy pozadí
def period(I):
    """velikost buňky a posun mřížky podle hran"""
    out=[]
    for ax in(1,0):
        d=np.abs(np.diff(I,axis=ax)).sum(2).sum(1-ax); d=np.minimum(d,np.percentile(d,99)); d=d-nd.uniform_filter1d(d,41); n=len(d); x=np.arange(n)+1; best=(0,0,0)
        for p in np.arange(3.5,14.5,.01):
            z=(d*np.exp(-2j*np.pi*x/p)).sum(); z2=(d*np.exp(-4j*np.pi*x/p)).sum(); v=abs(z)+.5*abs(z2)
            if v>best[0]: best=(v,p,(np.angle(z)*-1/(2*np.pi)*p)%p)
        out.append((round(best[1],2),round(best[2],2),round(best[0]/np.abs(d).sum(),3)))
    return out
GR={k:(10.24,0,0) for k in(16,18,19,21,0,3,6,15)}
def nat(k,I,bg):
    """jedna buňka mřížky = jeden pixel (medián středu), pozadí průhledné, bez zeleného a růžového nádechu na kraji"""
    H,W=I.shape[:2]
    if k in(88,91): p=4.293; ox=oy=0.
    else:
        p=10.24 if bg=='m' else 10.0625; q=period(I); ox,oy=q[0][1],q[1][1]
    nx,ny=int((W-ox)/p),int((H-oy)/p); o=np.zeros((ny,nx,4),np.uint8); K=key(I,bg)
    for y in range(ny):
        for x in range(nx):
            m_=.22 if p>8 else .12; y0,y1=oy+(y+m_)*p,oy+(y+1-m_)*p; x0,x1=ox+(x+m_)*p,ox+(x+1-m_)*p; c=I[int(round(y0)):max(int(round(y1)),int(round(y0))+1),int(round(x0)):max(int(round(x1)),int(round(x0))+1)].reshape(-1,3)
            v=np.median(c,0); r,g,b=v; q=(min(r,b)-g) if bg=='m' else (g-max(r,b))
            if q>(95 if bg=='m' else 70): continue
            if bg=='m' and q>12 and min(r,b)>g: pass
            if bg=='g' and g>max(r,b): v[1]=max(r,b)
            o[y,x]=(*np.clip(v,0,255),255)
    return o[:,::-1].copy()
def crop(o): ys,xs=np.where(o[...,3]>0); return o[ys.min():ys.max()+1,xs.min():xs.max()+1]
if __name__=='__main__' and sys.argv[1]=='nat':
    R={}
    for k,(I,bg) in cut().items(): R[str(k)]=crop(nat(k,I,bg)); print(k,R[str(k)].shape)
    np.savez_compressed('src/gem_nat.npz',**R)
    L=[]; from zada_pack import pack
    for k in R: a=Image.fromarray(R[k]); z=6 if a.width<100 else 4; a=a.resize((a.width*z,a.height*z),0); b=Image.new('RGB',(a.width+16,a.height+16),(150,176,150)); b.paste(a,(8,8),a); L.append(b)
    pack(L,'t/nat.png')
