import cv2, numpy as np
from scipy import ndimage as ndi
from PIL import Image
SRC='/mnt/user-data/uploads/2edb9084-image.jpg'
im=cv2.imread(SRC); lab=cv2.cvtColor(im.astype(np.float32)/255,cv2.COLOR_BGR2LAB)
# key: box, scale(source px per sprite px), extra-boxes to blank, min detached component size
M={
's1':dict(b=(236,290,492,552),t=9),
's2':dict(b=(928,292,1256,556),t=9),
's3':dict(b=(1642,280,2024,562),t=9,blank=[(1500,240,1646,335),(1990,440,2100,560)]),
'e1':dict(b=(240,680,494,940),t=9),
'e2':dict(b=(925,672,1264,942),t=9,blank=[(860,660,912,720)]),
'e3':dict(b=(1642,650,2022,946),t=9,blank=[(1500,600,1862,668),(1500,660,1650,725),(2018,840,2100,950)]),
'f1':dict(b=(218,1076,518,1300),t=6),
'f2':dict(b=(906,1058,1272,1326),t=6,blank=[(860,1040,908,1104)]),
'f3':dict(b=(1636,1052,2024,1332),t=6,blank=[(1500,1000,1642,1104),(2000,1232,2100,1330)]),
}
F=3.1
def kmeans(px,k,seed=3):
    cv2.setRNGSeed(seed)
    if len(px)>60000: px=px[np.random.RandomState(1).choice(len(px),60000,False)]
    _,_,c=cv2.kmeans(px.astype(np.float32),k,None,(3,40,.2),3,cv2.KMEANS_PP_CENTERS); return c
def extract(k,m,F=F,ncol=26):
    x0,y0,x1,y1=m['b']; pad=8; X0,Y0,X1,Y1=x0-pad,y0-pad,x1+pad,y1+pad
    L=lab[Y0:Y1,X0:X1].copy(); h,w=L.shape[:2]
    bl=np.zeros((h,w),bool)
    for a,b,c,d in m.get('blank',[]):
        bl[max(0,b-Y0):max(0,d-Y0),max(0,a-X0):max(0,c-X0)]=True
    # background: smooth fit from pixels near the median border colour
    ring=np.zeros((h,w),bool); ring[:6]=ring[-6:]=True; ring[:,:6]=ring[:,-6:]=True
    med=np.median(L[ring&~bl],axis=0)
    near=(np.linalg.norm(L-med,axis=2)<8)&~bl
    yy,xx=np.mgrid[0:h,0:w]; A=np.stack([np.ones(near.sum()),xx[near]/w,yy[near]/h],1)
    co,_,_,_=np.linalg.lstsq(A,L[near],rcond=None)
    bg=co[0]+xx[...,None]/w*co[1]+yy[...,None]/h*co[2]
    d=np.linalg.norm(L-bg,axis=2)
    fg=(d>m['t'])&~bl
    fg=ndi.binary_opening(fg,np.ones((2,2)))
    # fill only holes that are not background-coloured
    lb,n=ndi.label(~fg); sizes=ndi.sum(~fg,lb,range(1,n+1))
    for i,s in enumerate(sizes,1):
        r=lb==i
        if s<40 or (not (r[0].any() or r[-1].any() or r[:,0].any() or r[:,-1].any()) and d[r].mean()>m['t']*.62): fg|=r
    lb,n=ndi.label(fg,np.ones((3,3))); sz=ndi.sum(fg,lb,range(1,n+1)); big=np.argmax(sz)+1
    keep=lb==big
    for i,s in enumerate(sz,1):
        if i!=big and s>14: keep|=lb==i
    fg=keep
    # palette + majority vote per cell
    rgb=im[Y0:Y1,X0:X1][...,::-1]
    core=ndi.binary_erosion(fg)
    pal=kmeans(L[core],ncol); 
    idx=np.argmin(((L[:,:,None]-pal[None,None])**2).sum(-1),2)
    rp=np.zeros((ncol,3))
    for i in range(ncol):
        q=core&(idx==i); rp[i]=np.median(rgb[q],axis=0) if q.any() else 0
    dark=pal[:,0]<34
    ys,xs=np.where(fg); ax,ay=xs.min(),ys.min(); gw=int(np.ceil((xs.max()-ax)/F)); gh=int(np.ceil((ys.max()-ay)/F))
    out=np.zeros((gh,gw,4),np.uint8)
    for j in range(gh):
        for i in range(gw):
            a,b=int(round(ax+i*F)),int(round(ay+j*F)); c,e=int(round(ax+(i+1)*F)),int(round(ay+(j+1)*F))
            f=fg[b:e,a:c]
            if f.size==0 or f.mean()<.5: continue
            h_=np.bincount(idx[b:e,a:c][f],minlength=ncol).astype(float); h_[dark]*=1.25
            out[j,i,:3]=rp[np.argmax(h_)]; out[j,i,3]=255
    return out
if __name__=='__main__':
    sp={}
    for k,m in M.items():
        o=extract(k,m); sp[k]=o; Image.fromarray(o).save(f'out/{k}.png'); print(k,o.shape[1],o.shape[0])
    S=3; W=sum(max(sp[a+str(i)].shape[1] for a in 'sef') for i in (1,2,3))*S+80; H=sum(max(sp[a+str(i)].shape[0] for i in (1,2,3)) for a in 'sef')*S+80
    sh=Image.new('RGBA',(W,H),(120,150,190,255)); y=20
    for a in 'sef':
        x=20; hh=max(sp[a+str(i)].shape[0] for i in (1,2,3))*S
        for i in (1,2,3):
            o=Image.fromarray(sp[a+str(i)]); o=o.resize((o.width*S,o.height*S),0); sh.alpha_composite(o,(x,y+hh-o.height)); x+=max(sp[b+str(i)].shape[1] for b in 'sef')*S+20
        y+=hh+20
    sh.convert('RGB').save('v2.png'); print(sh.size)
