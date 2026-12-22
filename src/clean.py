import cv2, numpy as np
from scipy import ndimage as ndi
from PIL import Image
import mons
M=mons.M
M['s3']['blank']=[(1500,240,1660,335),(1500,200,2100,296),(1990,440,2100,600),(1500,559,2100,600)]
M['s1']['blank']=[(200,490,244,600)]
M['e3']['blank']+= [(1500,944,2100,960)]
M['f1']['blank']=[(200,1260,246,1330)]
M['f2']['blank']+= [(1264,1220,1300,1330)]
M['f3']['blank']+= [(1500,1000,2100,1064),(1500,1329,2100,1345)]
def lum(c): return cv2.cvtColor((c[None,None,:3]/255).astype(np.float32),cv2.COLOR_RGB2LAB)[0,0]
def L_(o): return cv2.cvtColor(o[...,:3].astype(np.float32)/255,cv2.COLOR_RGB2LAB)
def border(a):
    p=np.pad(a,1); return a&~(p[:-2,1:-1]&p[2:,1:-1]&p[1:-1,:-2]&p[1:-1,2:])
def glow(lab):  # flames, smoke, bubbles, water foam: keep soft edge
    L,a,b=lab[...,0],lab[...,1],lab[...,2]
    return ((b>38)&(a>18)&(L>48))
def clean(k,o):
    o=o.copy()
    for _ in range(3):
        a=o[...,3]>0; lab=L_(o); L=np.where(a,lab[...,0],np.nan); bd=border(a); g=glow(lab)
        rm=np.zeros_like(a); H,W=a.shape
        for y,x in zip(*np.where(bd&~g)):
            nb=[L[y+dy,x+dx] for dy,dx in((1,0),(-1,0),(0,1),(0,-1),(1,1),(1,-1),(-1,1),(-1,-1)) if 0<=y+dy<H and 0<=x+dx<W and a[y+dy,x+dx]]
            if nb and np.nanmin(nb)<L[y,x]-24 and np.nanmin(nb)<42 and L[y,x]>46: rm[y,x]=True
        if not rm.any(): break
        o[rm]=0
    # drop specks
    a=o[...,3]>0; lb,n=ndi.label(a,np.ones((3,3))); sz=ndi.sum(a,lb,range(1,n+1)); big=np.argmax(sz)+1
    for i,s in enumerate(sz,1):
        if i!=big and s<3: o[lb==i]=0
    # selective outline
    a=o[...,3]>0; lab=L_(o); bd=border(a); g=glow(lab); hsv=cv2.cvtColor(o[...,:3],cv2.COLOR_RGB2HSV).astype(np.float32)
    soft=g.copy()
    if k[0]=='f': soft|=lab[...,0]>74
    if k=='e2': soft|=(np.abs(lab[...,1])<9)&(np.abs(lab[...,2])<14)&(lab[...,0]>50)
    m=bd&~soft&(lab[...,0]>36)
    hsv[...,2][m]*=.42; hsv[...,1][m]=np.clip(hsv[...,1][m]*1.25+20,0,255)
    m2=bd&soft
    hsv[...,2][m2]*=.93
    # gentle contrast / saturation like the GBA palette
    hsv[...,1]=np.clip(hsv[...,1]*1.08,0,255)
    rgb=cv2.cvtColor(hsv.clip(0,255).astype(np.uint8),cv2.COLOR_HSV2RGB); o[...,:3]=rgb; o[~a]=0
    if k=='s3':
        lab=L_(o); a=o[...,3]>0; q=a&(lab[...,0]>80)&(np.abs(lab[...,1])<14)&(lab[...,2]<30); q[:int(len(q)*.55)]=False; o[q]=0
    ys,xs=np.where(o[...,3]>0); return o[ys.min():ys.max()+1,xs.min():xs.max()+1]
if __name__=='__main__':
    sp={}
    for k,m in M.items():
        o=clean(k,mons.extract(k,m,F={'1':3.4,'2':3.05,'3':2.7}[k[1]],ncol=30)); sp[k]=o; Image.fromarray(o).save(f'out/{k}.png'); print(k,o.shape[1],o.shape[0],len(np.unique(o[o[...,3]>0][:,:3],axis=0)))
    S=3; cw=[max(sp[a+str(i)].shape[1] for a in 'sef')*S+16 for i in (1,2,3)]
    sh=Image.new('RGBA',(sum(cw)+16,3*110*S+40),(150,190,140,255)); y=10
    for a in 'sef':
        x=12
        for i in (1,2,3):
            o=Image.fromarray(sp[a+str(i)]); o=o.resize((o.width*S,o.height*S),0); sh.alpha_composite(o,(x,y+110*S-o.height)); x+=cw[i-1]
        y+=110*S+8
    sh.convert('RGB').save('v3.png'); print(sh.size)
