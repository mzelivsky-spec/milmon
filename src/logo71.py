"""Logo 7.1 (Milanův obrázek z Gemini, spodní verze) -> pixely hry: mřížka 330 herních bodů, vlastní paleta, tmavý obrys. Ukládá se 3× zvětšené (hra kreslí na trojnásobném plátně) a malá verze do záhlaví."""
import cv2, numpy as np, sys
from scipy import ndimage as nd
import gem60 as Z
from prevod2 import hladce
from scipy.cluster.vq import kmeans2
import gemb3 as G3
MG=np.array([255,0,255],np.float32)
I=cv2.cvtColor(cv2.imread('src/gem_predlohy/logo71.jpg'),cv2.COLOR_BGR2RGB).astype(np.float32)[400:730,195:1135]
p=np.clip((np.minimum(I[...,0],I[...,2])-I[...,1])/255,0,1); d=np.sqrt(((I-MG)**2).sum(2)); m=(d>105)&(p<.62)
def prevod(W,k):
    kr=m&~nd.binary_erosion(m,iterations=2); q=np.clip(p-.12,0,.7)[...,None]; c=np.where(kr[...,None],np.clip((I-q*MG)/(1-q),0,255),I)
    # růžový okraj ohně, kořenů a ledu do vlastních barev
    r=(c[...,0]>c[...,1]*1.35)&(c[...,2]>c[...,1]*1.12)&kr; o=c.copy(); X=np.arange(I.shape[1])[None,:]; oh=r&(X>420)&(X<760); o[...,2]=np.where(oh,np.minimum(c[...,2],c[...,0]*.18),o[...,2]); o[...,1]=np.where(oh,np.maximum(c[...,1],c[...,0]*.42),o[...,1]); hn=r&(X<=420)&(c.max(2)<150); o[...,2]=np.where(hn,c[...,1]*.8,o[...,2]); le=r&(X>=760); o[...,0]=np.where(le,c[...,1]*.8,o[...,0]); c=o
    i=nd.distance_transform_edt(~nd.binary_erosion(m),return_distances=False,return_indices=True); c=np.where(m[...,None],c,c[tuple(i)]*.55); H,W0=m.shape; J4=hladce(cv2.resize(c.astype(np.float32),(W0*3,H*3),interpolation=cv2.INTER_LANCZOS4)); m4=cv2.GaussianBlur(cv2.resize(m.astype(np.float32),(W0*3,H*3),interpolation=cv2.INTER_LINEAR),(0,0),1.5)>.5
    ys=np.where(m.any(1))[0]; xs=np.where(m.any(0))[0]; h=round(np.ptp(ys)*W/np.ptp(xs)); C,t,_,_=Z.zmensi(J4,m4,np.zeros(m4.shape,np.float32),h); lb,nn=nd.label(t,np.ones((3,3))); s=nd.sum(t,lb,range(1,nn+1)); t&=np.isin(lb,[j+1 for j in range(nn) if s[j]>3]); C=Z.obrys(Z.ostre(C,t),t)
    v=C[t]*np.array([1,2.6,2.6]); K,_=kmeans2(v[np.random.RandomState(2).choice(len(v),min(24000,len(v)),replace=False)],k,iter=40,minit='++',seed=7); q=((v[:,None]-K[None])**2).sum(2).argmin(1) if len(v)<60000 else None
    o=np.zeros(t.shape+(4,),np.uint8); o[t,:3]=np.clip(G3.rgb(K[q]/np.array([1,2.6,2.6])),0,255); o[t,3]=255; ys=np.where(t.any(1))[0]; xs=np.where(t.any(0))[0]; return o[ys.min():ys.max()+1,xs.min():xs.max()+1]
if __name__=='__main__':
    from PIL import Image
    D=sys.argv[1]+'/assets/'
    a=prevod(330,120); print(a.shape); Image.fromarray(np.repeat(np.repeat(a,3,0),3,1)).save(D+'logo.png')
    a=prevod(196,84); print(a.shape); Image.fromarray(np.repeat(np.repeat(a,3,0),3,1)).save(D+'logo2.png')
