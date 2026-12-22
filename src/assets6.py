"""Šiby (81–85) do atlasu + čtyři sezónní kameny"""
import sys,json,numpy as np
from PIL import Image
sys.path.insert(0,'sculpt')
from kit import *
import shiba as S
CW,CH,NC,NR,N0=232,136,10,9,81
A=np.array(Image.open('game_v13/assets/mons.png').convert('RGBA')); I=np.array(Image.open('game_v13/assets/icons.png').convert('RGBA')); print(A.shape,I.shape); out=[]
def put(o,w,h,top=False):
    c=np.zeros((h,w,4),np.uint8); assert o.shape[1]<=w,o.shape
    if o.shape[0]>h: print('výška',o.shape); o=o[:h] if top else o[-h:]
    x=(w-o.shape[1])//2; c[h-o.shape[0]:,x:x+o.shape[1]]=o; return c,o.shape[1],o.shape[0]
for j,(n,s,bs,isc) in enumerate((('shibble',1.08,1.5,.58),('shibloom',1.12,1.3,.42),('shiblaze',1.12,1.3,.42),('shiboulder',1.12,1.3,.42),('shiblizzard',1.12,1.3,.40))):
    fn=getattr(S,n); f=render(fn('f'),scale=s,W=230,H=190); b=render(fn('b'),'b',scale=bs,W=260,H=230); t=render(fn('f'),W=110,H=90,scale=isc,tiny=True,SS=9); i=N0+j; x,y=i%NC,i//NC
    a,w,h=put(f,CW,CH); b,bw,bh=put(b,CW,CH,True); c,sw,sh=put(t,56,48); A[y*CH:y*CH+CH,x*CW:x*CW+CW]=a; A[(y+NR)*CH:(y+NR)*CH+CH,x*CW:x*CW+CW]=b; I[y*48:y*48+48,x*56:x*56+56]=c; out.append([w,h,bw,bh,sw,sh]); print(i,n,out[-1],flush=True)
Image.fromarray(A).save('game/assets/mons.png'); Image.fromarray(I).save('game/assets/icons.png'); json.dump(out,open('game/shiba.json','w'))
# šutry
def st(k):
    m=Mon(); S.base(m); m.mat('rk',['#2c2a34','#4c4a56','#70707c','#9a9aa4','#c4c4c8','#ecece6'],t=(.16,.30,.46,.64,.82)); m.mat('r2',['#24222c','#403e4a','#62626e','#8a8a94','#b2b2b8','#dcdcd8'],t=(.16,.30,.46,.64,.82))
    m.mat('pe',['#b04878','#dc7ca4','#f6a8c6','#ffd0e0','#ffeaf2','#ffffff'],t=(.10,.20,.32,.48,.66),w=1.3); m.mat('ye',['#a06410','#d89818','#f8c828','#ffe460','#fff6a8','#ffffff'],w=1.6); m.mat('le',['#1c5430','#2c7c3c','#48a848','#78cc5c','#b0e880','#e0fcb8'],w=1.2); m.mat('br',['#34201c','#54342c','#785040','#9c7058','#c09878','#e0c4a4'],w=1.2)
    m.mat('fl',['#b42808','#ec5408','#fc8c14','#ffbc2c','#ffe460','#fffbd0'],t=(.12,.24,.38,.54,.72),glow=1,w=1.2); m.mat('la',['#c83808','#f06810','#fc9c24','#ffcc48','#fff090','#ffffff'],t=(.02,.08,.2,.36,.6),w=1.8); m.mat('mo',['#28401c','#406424','#60882c','#88ac3c','#b4cc58','#dce88c'],w=1.2); m.mat('ma',['#8c1c14','#c83c18','#ec6c20','#fc9c30','#ffc858','#ffecaa'],t=(.10,.22,.36,.54,.74),w=1.4); m.mat('ic',['#1c5c94','#3c90c8','#68c0e8','#a0e4f8','#d8f8ff','#ffffff'],t=(.14,.28,.44,.62,.82),gloss=.955,w=1.2); m.mat('sn',['#8c9cc0','#b8c8e0','#dce8f4','#f4faff','#ffffff','#ffffff'])
    m.rock('rk','a',(0,8,0),(12,9.4,11),[5,11,37,31][k],16); m.rock('r2','b',(8,4.4,5),(6.4,5,6),40+k,13); F=(.55,.3,.8)
    if k==0:
        m.chain('br','t',[(-1,15,2),(-2,21,3),(2,26,4)],[1.4,1.1,.8],0); S.flower(m,'f0',(2,27.4,5),F,6.4); S.flower(m,'f1',(-6,18.6,8),F,4.4,a0=1); S.flower(m,'f2',(9.6,9.6,9),F,3.8); S.leaf(m,'l0',(-2,20,3),(-1,.6,.2),(0,.3,1),8,2.8); S.leaf(m,'l1',(1,24,4),(1,.2,.1),(0,.3,1),6.6,2.4)
    if k==1:
        for a,b,r_ in(((-10,14,6),(2,7,14),1.5),((2,7,14),(12,12,9),1.4),((2,7,14),(-3,0,13),1.3)): m.cap('la','a',a,b,r_*1.5,r_*1.5,0,mode=1)
        m.cap('la','b',(6,7,12),(12,1,9),1.6,1.6,0,mode=1)
        for i,(x,z,L,w) in enumerate(((0,0,15,4.6),(-5,2,11,3.6),(5,2,11,3.6),(1,4,9,2.8))): S.flame(m,f'f{i}',(x,14,z),(x*.02,1,0),L,w)
        S.flame(m,'g',(0,14,5),(0,1,0),8,2.4,'ye')
    if k==2: m.ell('mo','a',(-1,17,1),(12,4.6,11),None,0,mode=1); m.ell('mo','b',(8,9,6),(6,2.4,6),None,0,mode=1); S.maple(m,'m0',(1,19,8),F,8.6,a0=-.3); S.maple(m,'m1',(-8,11,10),F,5.6,a0=.7); m.crystal('ye','c',(8,12,0),(12,21,0),2.6,6,.4,.3,.8)
    if k==3:
        m.ell('sn','a',(-1,17,1),(12,4,11),None,0,mode=1)
        for i,(a,b,r_) in enumerate((((0,12,0),(1,31,1),4.2),((-5,12,2),(-11,25,3),3.2),((5,12,2),(12,23,3),3.2),((2,11,7),(4,20,10),2.6))): m.crystal('ic',f'c{i}',a,b,r_,6,.38,.3*i,.8)
    m.home(); return render(m,W=70,H=70,scale=1.0,SS=6)
o=[st(k) for k in range(4)]; print([q.shape for q in o]); T=np.zeros((36,144,4),np.uint8)
for k,q in enumerate(o): c,_,_=put(q[-36:],36,36); T[:,k*36:k*36+36]=c
Image.fromarray(T).save('game/assets/stones.png')
P=Image.new('RGB',(1400,760),(168,208,140)); im=Image.fromarray(A)
for j in range(5): i=N0+j; c=im.crop((i%NC*CW,(i//NC+NR)*CH,i%NC*CW+CW,(i//NC+NR)*CH+CH)); P.paste(c,(j*235,0),c); q=Image.fromarray(I).crop((i%NC*56,i//NC*48,i%NC*56+56,i//NC*48+48)).resize((224,192),0); P.paste(q,(j*235,150),q)
q=Image.fromarray(T).resize((1152,288),0); P.paste(q,(0,400),q); P.save('t/sh.png')
