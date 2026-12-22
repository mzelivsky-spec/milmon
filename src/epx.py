import numpy as np
def epx(a):  # Scale2x on RGBA
    h,w=a.shape[:2]; k=(a[...,0].astype(np.int64)<<24)|(a[...,1].astype(np.int64)<<16)|(a[...,2].astype(np.int64)<<8)|a[...,3]
    k=np.where(a[...,3]==0,0,k); p=np.pad(k,1,mode='edge'); P=np.pad(a,((1,1),(1,1),(0,0)),mode='edge')
    B,D,F_,H_=p[:-2,1:-1],p[1:-1,:-2],p[1:-1,2:],p[2:,1:-1]
    cB,cD,cF,cH=P[:-2,1:-1],P[1:-1,:-2],P[1:-1,2:],P[2:,1:-1]
    o=np.repeat(np.repeat(a,2,0),2,1)
    c=(B!=H_)&(D!=F_)
    for (y,x,cond,src) in((0,0,c&(D==B),cD),(0,1,c&(B==F_),cF),(1,0,c&(D==H_),cD),(1,1,c&(H_==F_),cF)):
        t=o[y::2,x::2]; t[cond]=src[cond]
    return o
