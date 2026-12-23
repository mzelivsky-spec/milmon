"""sladění vymodelovaných zad s předlohou předku: stejné odstíny, stejný poměr světel a stínů, stejný obrys"""
import numpy as np
from scipy import ndimage as ndi
from scipy.cluster.vq import kmeans2
from unify import lab,rgb,edge,X4,ink
W=np.array([.55,2.6,2.6])
def qmap(v,src,dst,k):
    q=np.linspace(0,100,33); a=np.maximum.accumulate(np.percentile(src,q)+np.arange(33)*1e-6); b=np.percentile(dst,q); return v*(1-k)+np.interp(v,a,b)*k
def sladit(B,F,K=6,k=.80,seed=3,mapa=None):
    """B záda, F předek (RGBA). Každá barevná skupina zad převezme tonalitu nejbližší skupiny předku."""
    mb=B[...,3]>127; mf=F[...,3]>127; eb=edge(mb); ef=ndi.binary_erosion(mf,X4,border_value=0); LB=lab(B[...,:3]); LF=lab(F[...,:3]); vf=LF[ef]; vb=LB[mb]; ib=~eb[mb]
    # vnitřní tmavé linky předku do skupin nepatří
    vf=vf[vf[:,0]>.30] if (vf[:,0]>.30).sum()>200 else vf
    cb,ab=kmeans2(vb*W,K,iter=40,minit='++',seed=seed); cf,af=kmeans2(vf*W,K+2,iter=40,minit='++',seed=seed); out=LB.copy(); r=vb.copy()
    # skupiny zad podle odstínu; pro každou vybereme odpovídající pixely předku (blízký odstín)
    hb=lambda v:np.stack([v[:,1],v[:,2]],1)
    for g in range(K):
        z=(ab==g)&ib
        if z.sum()<6: continue
        c=vb[z].mean(0); d=np.sqrt((((vf-c)*np.array([.35,2.6,2.6]))**2).sum(1)); n=max(int(.06*len(vf)),60); th=max(np.partition(d,n)[n] if len(d)>n else d.max(),.075); s=vf[d<=th]
        if len(s)<20: continue
        r[z,0]=qmap(vb[z,0],vb[z,0],s[:,0],k)
        # barva podle světlosti: průměr předku v okolí stejné světlosti
        o=np.argsort(s[:,0]); S=s[o]; w=max(12,len(S)//10); cs=np.cumsum(np.vstack([np.zeros(3),S]),0); ix=np.searchsorted(S[:,0],r[z,0]); lo=np.clip(ix-w//2,0,len(S)-w); m_=(cs[lo+w]-cs[lo])/w
        r[z,1:]=r[z,1:]*(1-k)+m_[:,1:]*k
    out[mb]=r; o=B.copy(); o[mb,:3]=rgb(out[mb]); return o
if __name__=='__main__':
    import sys
    from PIL import Image
    A=np.array(Image.open('src/mons_raw.png').convert('RGBA')); ov=np.load('src/over.npz'); cell=lambda k:A[k//10*136:k//10*136+136,k%10*232:k%10*232+232]
    ks=[int(x) for x in sys.argv[2:]]; z=2; S=Image.new('RGB',(232*3*z*2,138*z*((len(ks)+1)//2)),(150,176,144))
    for i,k in enumerate(ks):
        F=cell(k); B=ov[f'{k}_1']; x,y=i%2*232*3*z,i//2*138*z
        for j,im in enumerate((F,B,sladit(B,F))): im=Image.fromarray(im).resize((232*z,136*z),0); S.paste(im,(x+j*232*z,y),im)
    S.save(sys.argv[1]); print(S.size)
