"""zkouška malých ikon: průměr proti nejčastější barvě"""
import numpy as np, sys, json
sys.path.insert(0,'.'); sys.argv=['x',sys.argv[1] if len(sys.argv)>1 else 'game']; sys.path.insert(0,'t')
import miry as M; from PIL import Image; from scipy.cluster.vq import kmeans2; from scipy import ndimage as nd; from unify import lab; from gemb3 import rgb
def ikona(k,T,mod,n=14):
    a=M.bun(k,0); m=a[...,3]>200; lb,c=nd.label(m,np.ones((3,3))); s=nd.sum(m,lb,range(1,c+1)); m=np.isin(lb,[i+1 for i in range(c) if s[i]>=.10*s.max()]); ys,xs=np.where(m); a=a[ys.min():ys.max()+1,xs.min():xs.max()+1]; m=m[ys.min():ys.max()+1,xs.min():xs.max()+1]; h,w=m.shape; sc=min(T/h,40/w); H,W=max(1,round(h*sc)),max(1,round(w*sc))
    L=lab(a[...,:3].astype(np.float32)); SW=np.array([1,2.4,2.4]); C,d=kmeans2(L[m]*SW,n,iter=25,minit='++',seed=3); idx=np.full(m.shape,-1); idx[m]=d; o=np.zeros((H,W,4),np.uint8)
    for y in range(H):
        for x in range(W):
            y0,y1,x0,x1=int(y/sc),max(int(y/sc)+1,int((y+1)/sc)),int(x/sc),max(int(x/sc)+1,int((x+1)/sc)); q=idx[y0:y1,x0:x1].ravel(); v=q[q>=0]
            if len(v)<.45*len(q) or not len(v): continue
            if mod: wgt=np.bincount(v,minlength=n).astype(float); wgt*=np.where(C[:,0]<.36,1.25,1); c_=C[wgt.argmax()]
            else: c_=C[((L[y0:y1,x0:x1][m[y0:y1,x0:x1]].mean(0)*SW-C)**2).sum(1).argmin()]
            o[y,x,:3]=np.clip(rgb(c_/SW),0,255); o[y,x,3]=255
    o=np.pad(o,((1,1),(1,1),(0,0))); t=o[...,3]>0; e=nd.binary_dilation(t)&~t; ix=nd.distance_transform_edt(~t,return_distances=False,return_indices=True); o[e,:3]=(o[ix[0],ix[1]][e][:,:3]*.24+np.array([10,8,16])).astype(np.uint8); o[e,3]=255; return o
if __name__=='__main__':
    ks=[86,89,81,239,105,0,24,150,247,244,210,241,2,5,8,40,93,92,163,206,232,238,214,222]; o=Image.new('RGB',(12*180,4*160),(120,184,208))
    for i,k in enumerate(ks):
        for md in(0,1): a=Image.fromarray(ikona(k,24+min(8,(M.bun(k,0)[...,3]>127).any(1).sum()*.05),md)); a=a.resize((a.width*4,a.height*4),0); o.paste(a,(i%12*180+(180-a.width)//2,(i//12*2+md)*160+158-a.height),a)
    o.save('t/miniz.png')
