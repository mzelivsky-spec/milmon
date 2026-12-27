"""7.7: zem pod stromy, které ustoupily Zrcadlovému sálu na Cestě 2. Pustit jednou: python3 zem77.py složka_hry"""
import sys,numpy as np
from PIL import Image
D=sys.argv[1].rstrip('/'); T=28; r=np.random.RandomState(3)
for s in range(4):
    p=f'{D}/assets/g1_{s}.png'; im=Image.open(p); a=np.array(im); q=a[8*T:10*T,24*T:31*T].copy(); q=np.concatenate([q,q[:,::-1]],1)[:,:10*T]; b=np.concatenate([q,q[::-1],q])[:6*T]
    o=a[2*T:8*T,22*T:32*T]; H,W=o.shape[:2]; yy,xx=np.mgrid[:H,:W]; k=np.minimum(np.minimum(xx,W-1-xx),np.minimum(yy,H-1-yy)); m=r.rand(H,W)*6<k+1; o[m]=b[m]
    i=Image.fromarray(a,'P'); i.putpalette(im.getpalette()); i.save(p,optimize=True)
