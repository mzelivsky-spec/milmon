"""Taya a Kimi podle Milanovy předlohy + čtvrté podoby (86–93) do atlasu"""
import sys,json,numpy as np
from PIL import Image
from scipy import ndimage as ndi
sys.path.insert(0,'sculpt')
import mons5,mons6,mons3,backs,shiba5
CW,CH,NC,NR,N0=232,136,10,10,86
A=np.array(Image.open('game/assets/mons.png').convert('RGBA')); I=np.array(Image.open('game/assets/icons.png').convert('RGBA')); assert A.shape[0]==CH*NR*2,A.shape; out=[]
def put(o,w,h,top=False):
    c=np.zeros((h,w,4),np.uint8); assert o.shape[1]<=w,o.shape
    if o.shape[0]>h: print('výška',o.shape); o=o[:h] if top else o[-h:]
    x=(w-o.shape[1])//2; c[h-o.shape[0]:,x:x+o.shape[1]]=o; return c,o.shape[1],o.shape[0]
def icon(o,k):
    a=(o[...,3:]>0).astype(float); p=Image.fromarray((o[...,:3]*a).astype(np.uint8)); W,H=max(1,round(o.shape[1]*k)),max(1,round(o.shape[0]*k)); f=lambda ch:np.array(Image.fromarray(ch.astype(np.float32)).resize((W,H),Image.BOX)); al=f(a[...,0]); rgb=np.stack([f(o[...,i]*a[...,0]) for i in range(3)],2)/np.maximum(al,1e-3)[...,None]; m=al>.45; lb,n=ndi.label(m,np.ones((3,3))); sz=ndi.sum(m,lb,range(1,n+1))
    for i,s in enumerate(sz,1):
        if s<4: m[lb==i]=False
    g=rgb.mean(2,keepdims=True); rgb=np.clip(g+(rgb-g)*1.25,0,255); rgb=np.clip((rgb-128)*1.14+130,0,255); r=np.zeros((H,W,4),np.uint8); r[m,:3]=rgb[m]; r[m,3]=255; b=mons3.border(m); r[b,:3]=(r[b,:3]*.52).astype(np.uint8); ys,xs=np.where(m); return r[ys.min():ys.max()+1,xs.min():xs.max()+1]
L=[('ta1','tp1',.62),('ta2','tp2',.45),('ta3','tp3',.345),('ki1','kp1',.60),('ki2','kp2',.45),('ki3','kp3',.325),('tay4',None,.352),('kim4',None,.352)]
for j,(k,b,isc) in enumerate(L):
    if b: f,bk=mons5.go(k),backs.back(b)
    else: f,bk=(mons6.tayanova(),shiba5.tay_back()) if k=='tay4' else (mons6.kimigeddon(),shiba5.kimi_back())
    i=N0+j; x,y=i%NC,i//NC; Image.fromarray(f).save(f'out/{k}.png'); a,w,h=put(f,CW,CH); bb,bw,bh=put(bk,CW,CH,True); ic=icon(f,isc)
    if k=='tay4': ic[14,[21,24]]=(58,26,16,255); ic[16,21]=(58,26,16,255)
    if k=='kim4': ic[15,[21,24]]=(255,96,24,255); ic[15,25]=(255,208,64,255); ic[17,22:25]=(255,246,224,255); ic[18,22:24]=(168,32,20,255)
    c,sw,sh=put(ic,56,48)
    A[y*CH:y*CH+CH,x*CW:x*CW+CW]=a; A[(y+NR)*CH:(y+NR)*CH+CH,x*CW:x*CW+CW]=bb; I[y*48:y*48+48,x*56:x*56+56]=c; out.append([w,h,bw,bh,sw,sh]); print(i,k,out[-1],flush=True)
Image.fromarray(A).save('game/assets/mons.png'); Image.fromarray(I).save('game/assets/icons.png'); json.dump(out,open('game/tayakimi.json','w'))
P=Image.new('RGB',(1880,560),(168,208,140)); im=Image.fromarray(A)
for j in range(8):
    i=N0+j; x,y=i%NC,i//NC
    for q,dy in enumerate((0,NR)): c=im.crop((x*CW,(y+dy)*CH,x*CW+CW,(y+dy)*CH+CH)); P.paste(c,(j*235,q*145+4),c)
    q=Image.fromarray(I).crop((x*56,y*48,x*56+56,y*48+48)); P.paste(q,(j*235+4,300),q); q=q.resize((168,144),0); P.paste(q,(j*235+64,300),q)
q=Image.fromarray(I).crop((0,48*8,560,480)); P.paste(q,(0,455),q); P.save('t/tk.png')
