import numpy as np,mons3
from PIL import Image
from scipy import ndimage as ndi
def icon(o,k):
    a=(o[...,3:]>0).astype(float); p=Image.fromarray((o[...,:3]*a).astype(np.uint8)); W,H=max(1,round(o.shape[1]*k)),max(1,round(o.shape[0]*k)); f=lambda ch:np.array(Image.fromarray(ch.astype(np.float32)).resize((W,H),Image.BOX)); al=f(a[...,0]); rgb=np.stack([f(o[...,i]*a[...,0]) for i in range(3)],2)/np.maximum(al,1e-3)[...,None]; m=al>.45; lb,n=ndi.label(m,np.ones((3,3))); sz=ndi.sum(m,lb,range(1,n+1))
    for i,s in enumerate(sz,1):
        if s<4: m[lb==i]=False
    g=rgb.mean(2,keepdims=True); rgb=np.clip(g+(rgb-g)*1.25,0,255); rgb=np.clip((rgb-128)*1.14+130,0,255); r=np.zeros((H,W,4),np.uint8); r[m,:3]=rgb[m]; r[m,3]=255; b=mons3.border(m); r[b,:3]=(r[b,:3]*.52).astype(np.uint8); ys,xs=np.where(m); return r[ys.min():ys.max()+1,xs.min():xs.max()+1]
