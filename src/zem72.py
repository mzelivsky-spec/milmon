"""7.2: zem pod odstraněnými stromy a pod užší věží: stíny se překryjí čistým kusem stejné louky (zrcadleně, ať není vidět spoj). python3 zem72.py <složka hry s původními podklady> """
import sys,numpy as np
from PIL import Image
D=sys.argv[1].rstrip('/'); T=28; r=np.random.RandomState(3)
# soubor: [(cíl x,y,š,v), (zdroj x,y,š,v)] v políčkách
Z={'ground':[((36,44,10,6),(48,15,10,3))],'g2_':[((2,10,6,6),(8,12,5,2)),((26,10,1,3),(12,8,1,3))],'g3_':[((9,27,8,1),(12,8,8,1)),((4,11,4,1),(20,8,4,1))]}
for n,L in Z.items():
    for s in range(4):
        p=f'{D}/assets/{n}{s}.png'; im=Image.open(p); a=np.array(im)
        for (x,y,w,h),(u,v,cw,ch) in L:
            q=a[v*T:(v+ch)*T,u*T:(u+cw)*T].copy(); q=np.concatenate([q,q[:,::-1]],1)[:,:w*T] if cw<w else q; b=[]
            while sum(len(k) for k in b)<h*T: b.append(q if len(b)%2==0 else q[::-1])
            b=np.concatenate(b)[:h*T]; o=a[y*T:(y+h)*T,x*T:(x+w)*T]; m=np.ones(o.shape[:2],bool)
            # okraj se prolne náhodnými body, ne rovnou čarou
            H,W=m.shape; yy,xx=np.mgrid[:H,:W]; k=np.minimum(np.minimum(xx,W-1-xx),np.minimum(yy,H-1-yy)); m=r.rand(H,W)*6<k+1; o[m]=b[m]
        if im.mode=='P': i=Image.fromarray(a,'P'); i.putpalette(im.getpalette()); i.save(p,optimize=True)
        else: Image.fromarray(a).save(p,optimize=True)
