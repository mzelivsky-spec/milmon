import cv2, numpy as np
from scipy import ndimage as ndi
from PIL import Image
import mons, clean
from clean import L_, border, glow
im=cv2.imread('/mnt/user-data/uploads/527673be-image.jpg'); lab=cv2.cvtColor(im.astype(np.float32)/255,cv2.COLOR_BGR2LAB)
def b(*a): return (int(a[0]*1.5),int(a[1]*1.5+240),int(a[2]*1.5),int(a[3]*1.5+240))
M={
's1':dict(b=b(226,92,400,274),t=9),
's2':dict(b=b(648,60,890,274),t=9,bl=[b(798,30,1000,92),b(896,90,1000,126),b(812,232,1000,290)]),
's3':dict(b=b(1138,-10,1478,280),t=9,line=35,bl=[b(1100,277,1640,300),b(1376,38,1620,90),b(1408,232,1620,290),b(1100,40,1127,290)]),
'e1':dict(b=b(228,386,405,562),t=9,bl=[b(200,370,264,404)]),
'e2':dict(b=b(646,332,892,564),t=9,bl=[b(600,310,900,331),b(808,325,1000,382),b(896,380,1000,420),b(828,522,1000,580)]),
'e3':dict(b=b(1134,306,1494,572),t=9,line=325,bl=[b(1100,568,1640,590),b(1364,328,1620,382),b(1440,520,1620,580),b(1100,330,1127,580)]),
'f1':dict(b=b(168,684,424,848),t=6,bl=[b(150,806,182,860),b(60,655,192,694)]),
'f2':dict(b=b(634,648,966,854),t=6,bl=[b(806,618,1000,672),b(896,670,1000,706),b(838,812,1000,870)]),
'f3':dict(b=b(1130,596,1554,860),t=8,line=615,bl=[b(1100,857,1640,880),b(1110,590,1142,650),b(1400,618,1620,672),b(1500,670,1620,706),b(1418,812,1620,870),b(1100,620,1127,870)]),
}
def fit(L,near,h,w):
    yy,xx=np.mgrid[0:h,0:w]; A=np.stack([np.ones(near.sum()),xx[near]/w,yy[near]/h],1); co,_,_,_=np.linalg.lstsq(A,L[near],rcond=None)
    return co[0]+xx[...,None]/w*co[1]+yy[...,None]/h*co[2]
def mask(m,pad=8):
    x0,y0,x1,y1=m['b']; X0,Y0,X1,Y1=x0-pad,y0-pad,x1+pad,y1+pad; L=lab[Y0:Y1,X0:X1]; h,w=L.shape[:2]; bl=np.zeros((h,w),bool)
    for a,q,c,d in m.get('bl',[]): bl[max(0,q-Y0):max(0,d-Y0),max(0,a-X0):max(0,c-X0)]=True
    yy=np.mgrid[0:h,0:w][0]; reg=[np.ones((h,w),bool)]
    if 'line' in m:
        ly=int(m['line']*1.5+240-Y0); prof=L[max(0,ly-14):ly+15,w-60:w-20].mean(1); k=np.argmin(prof[:,0])+max(0,ly-14); reg=[yy<k-5,(yy>=k-5)&(yy<=k+5),yy>k+5]; print('line at',k,ly)
    d=np.zeros((h,w))
    for i,r in enumerate(reg):
        rr=r&~bl
        ring=np.zeros((h,w),bool); ring[:,:7]=ring[:,-7:]=True
        if len(reg)==1 or i==0: ring[:6]=True
        if len(reg)==1 or i==2: ring[-6:]=True
        if len(reg)==3 and i==1:
            # lem panelu: řádek po řádku podle pravého okraje
            for y in range(h):
                if r[y].any(): med=np.median(L[y,w-70:w-10],axis=0); d[y]=np.linalg.norm(L[y]-med,axis=1)-3
            continue
        med=np.median(L[ring&rr],axis=0); near=(np.linalg.norm(L-med,axis=2)<8)&rr; bg=fit(L,near,h,w); d[r]=np.linalg.norm(L-bg,axis=2)[r]
    fg=(d>m['t'])&~bl; fg=ndi.binary_opening(fg,np.ones((2,2)))
    lb,n=ndi.label(~fg); sz=ndi.sum(~fg,lb,range(1,n+1)); dm=ndi.mean(d,lb,range(1,n+1)); sl=ndi.find_objects(lb)
    for i,s in enumerate(sz):
        o=sl[i]; edge=o[0].start==0 or o[1].start==0 or o[0].stop==h or o[1].stop==w
        if s<40 or (not edge and dm[i]>m['t']*.62): fg|=lb==i+1
    lb,n=ndi.label(fg,np.ones((3,3))); sz=ndi.sum(fg,lb,range(1,n+1)); big=np.argmax(sz)+1; keep=lb==big
    for i,s in enumerate(sz,1):
        if i!=big and s>30: keep|=lb==i
    return keep,(X0,Y0,X1,Y1)
def extract(k,F,ncol=30):
    m=M[k]; fg,(X0,Y0,X1,Y1)=mask(m); L=lab[Y0:Y1,X0:X1]; rgb=im[Y0:Y1,X0:X1][...,::-1]; core=ndi.binary_erosion(fg)
    pal=mons.kmeans(L[core],ncol); idx=np.argmin(((L[:,:,None]-pal[None,None])**2).sum(-1),2); rp=np.array([np.median(rgb[core&(idx==i)],axis=0) if (core&(idx==i)).any() else (0,0,0) for i in range(ncol)]); dark=pal[:,0]<34
    ys,xs=np.where(fg); ax,ay=xs.min(),ys.min(); gw=int(np.ceil((xs.max()-ax)/F)); gh=int(np.ceil((ys.max()-ay)/F)); out=np.zeros((gh,gw,4),np.uint8)
    for j in range(gh):
        for i in range(gw):
            a,q=int(round(ax+i*F)),int(round(ay+j*F)); c,e=int(round(ax+(i+1)*F)),int(round(ay+(j+1)*F)); f=fg[q:e,a:c]
            if f.size==0 or f.mean()<.5: continue
            h_=np.bincount(idx[q:e,a:c][f],minlength=ncol).astype(float); h_[dark]*=1.25; out[j,i,:3]=rp[np.argmax(h_)]; out[j,i,3]=255
    return out
def go(k,F,ncol=30): 
    kk={'s3':'s2','e2':'e1'}.get(k,k)   # speciální pravidla první předlohy tu neplatí
    o=clean.clean(kk,extract(k,F,ncol)); a=o[...,3]>0; lb,n=ndi.label(a,np.ones((3,3))); sz=ndi.sum(a,lb,range(1,n+1)); big=np.argmax(sz)+1
    for i,s in enumerate(sz,1):
        if i!=big and (s<(6 if k[0]=='f' else 4)): o[lb==i]=0
    ys,xs=np.where(o[...,3]>0); return o[ys.min():ys.max()+1,xs.min():xs.max()+1]
FR={'1':4.1,'2':3.6,'3':3.35}
def FQ(k): return 3.75 if k=='f3' else 3.75 if k=='f2' else FR[k[1]]
if __name__=='__main__':
    sp={k:go(k,FQ(k)) for k in M}
    S=3; sh=Image.new('RGBA',(1560,1230),(150,190,140,255))
    for r,a in enumerate('sef'):
        x=12
        for i in '123':
            o=Image.fromarray(sp[a+i]); print(a+i,o.size); o=o.resize((o.width*S,o.height*S),0); sh.alpha_composite(o,(x,max(0,r*410+400-o.height))); x+=[270,460,0][int(i)-1]+0
    sh.convert('RGB').save('t/m2.png')
