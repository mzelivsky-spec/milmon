"""Taya a Kimi (86–91) do atlasu; atlas má nově 10 řad"""
import sys,json,numpy as np
from PIL import Image
sys.path.insert(0,'sculpt')
from kit import *
import shiba2 as S
CW,CH,NC,NR,N0=232,136,10,10,86
A0=np.array(Image.open('game/assets/mons.png').convert('RGBA')); I0=np.array(Image.open('game/assets/icons.png').convert('RGBA')); n0=A0.shape[0]//CH//2
A=np.zeros((CH*NR*2,CW*NC,4),np.uint8); A[:CH*n0]=A0[:CH*n0]; A[CH*NR:CH*(NR+n0)]=A0[CH*n0:]; I=np.zeros((48*NR,56*NC,4),np.uint8); k=min(I0.shape[0],I.shape[0]); I[:k]=I0[:k]; out=[]
def put(o,w,h,top=False):
    c=np.zeros((h,w,4),np.uint8); assert o.shape[1]<=w,o.shape
    if o.shape[0]>h: print('výška',o.shape); o=o[:h] if top else o[-h:]
    x=(w-o.shape[1])//2; c[h-o.shape[0]:,x:x+o.shape[1]]=o; return c,o.shape[1],o.shape[0]
for j,(n,isc) in enumerate((('taya',.56),('tayari',.40),('tayastra',.35),('kimi',.60),('kimira',.38),('kimeragon',.35))):
    fn=getattr(S,n); s=S.SC[n]; f=render(fn('f'),scale=s,W=260,H=210); b=render(fn('b'),'b',scale=s*(1.36 if j%3==0 else 1.14),W=300,H=250); t=render(fn('f'),W=110,H=90,scale=isc,tiny=True,SS=9); i=N0+j; x,y=i%NC,i//NC
    a,w,h=put(f,CW,CH); b,bw,bh=put(b,CW,CH,True); c,sw,sh=put(t,56,48); A[y*CH:y*CH+CH,x*CW:x*CW+CW]=a; A[(y+NR)*CH:(y+NR)*CH+CH,x*CW:x*CW+CW]=b; I[y*48:y*48+48,x*56:x*56+56]=c; out.append([w,h,bw,bh,sw,sh]); print(i,n,out[-1],flush=True)
Image.fromarray(A).save('game/assets/mons.png'); Image.fromarray(I).save('game/assets/icons.png'); json.dump(out,open('game/tayakimi.json','w'))
P=Image.new('RGB',(1420,720),(168,208,140)); im=Image.fromarray(A)
for j in range(6):
    i=N0+j; x,y=i%NC,i//NC
    for q,(dy) in enumerate((0,NR)): c=im.crop((x*CW,(y+dy)*CH,x*CW+CW,(y+dy)*CH+CH)); P.paste(c,(j*235,q*150+4),c)
    q=Image.fromarray(I).crop((x*56,y*48,x*56+56,y*48+48)).resize((224,192),0); P.paste(q,(j*235,320),q)
q=Image.fromarray(I).crop((0,48*8,560,480)); P.paste(q,(0,560),q); P.save('t/tk.png')
