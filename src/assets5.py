import sys,json,numpy as np
from PIL import Image
sys.path.insert(0,'sculpt')
import mons4
from trio import fumeling,orbitron,scytheon,OY
from kit import render
CW,CH,NC,MR0=232,136,10,5
OA=np.array(Image.open('game_v12/assets/mons.png')); OI=np.array(Image.open('game_v12/assets/icons.png'))
src=open('game_v12/meta.js').read(); i0=src.index('"mons":'); tx=src[i0+7:]; lead=len(tx)-len(tx.lstrip()); meta,e0=json.JSONDecoder().raw_decode(tx.lstrip()); n0=len(meta); print(n0)
def put(o,w,h,top=False):
    c=np.zeros((h,w,4),np.uint8)
    if o.shape[0]>h: print('výška',o.shape); o=o[:h] if top else o[-h:]
    if o.shape[1]>w: print('šířka',o.shape); k=(o.shape[1]-w)//2; o=o[:,k:k+w]
    x=(w-o.shape[1])//2; c[h-o.shape[0]:,x:x+o.shape[1]]=o; return c,o.shape[1],o.shape[0]
fr=[OA[i//NC*CH:i//NC*CH+CH,i%NC*CW:i%NC*CW+CW] for i in range(n0)]; bk=[OA[(i//NC+MR0)*CH:(i//NC+MR0)*CH+CH,i%NC*CW:i%NC*CW+CW] for i in range(n0)]; ic=[OI[i//NC*48:i//NC*48+48,i%NC*56:i%NC*56+56] for i in range(n0)]
def addm(f,b,s,nm):
    a,w,h=put(f,CW,CH); b,bw,bh=put(b,CW,CH,True); c,sw,sh=put(s,56,48); fr.append(a); bk.append(b); ic.append(c); meta.append([w,h,bw,bh,sw,sh]); print(len(fr)-1,nm,w,h,bw,bh,sw,sh,flush=True)
def ext(k):
    F=mons4.M[k]['F']; st=k[-1]; f=mons4.go(k); h,w=f.shape[:2]; Fb=max(F*{'1':.64,'2':.72,'3':.80}[st],F*w/228); b=mons4.go(k,Fb,36)[:,::-1]; b=b[:int(b.shape[0]*.95)]
    addm(f,b,mons4.go(k,max(F*{'1':1.75,'2':2.35,'3':3.05}[st],F*w/54,F*h/46),18),k)
def sc(fn,s,bs,isc,y=36):
    f=render(fn('f'),W=220,H=190,scale=s,yaw=y); t=render(fn('f'),W=90,H=80,scale=isc,tiny=True,SS=9,yaw=y); b=render(fn('b'),'b',W=260,H=230,scale=bs,yaw=y); addm(f,b,t,fn.__name__)
S=dict(fu=lambda:sc(fumeling,.95,1.35,.50),orb=lambda:sc(orbitron,.92,1.4,.52,OY),scy=lambda:sc(scytheon,.88,1.2,.40))
for k in 'cl1 cl2 cl3 sl1 sl2 sl3 ti1 ti2 ti3 po1 po2 po3 ni1 ni2 ni3 sp1 sp2 sp3 fu va2 va3 orb ma2 ma3 te1 te2 te3 mk1 scy mk3 co1 co2 co3 ch1 ch2 ch3'.split(): S[k]() if k in S else ext(k)
n=len(fr); NR=-(-n//NC); A=np.zeros((CH*NR*2,CW*NC,4),np.uint8); I=np.zeros((48*NR,56*NC,4),np.uint8)
for i in range(n):
    x,y=i%NC,i//NC; A[y*CH:y*CH+CH,x*CW:x*CW+CW]=fr[i]; A[(y+NR)*CH:(y+NR)*CH+CH,x*CW:x*CW+CW]=bk[i]; I[y*48:y*48+48,x*56:x*56+56]=ic[i]
Image.fromarray(A).save('game/assets/mons.png'); Image.fromarray(I).save('game/assets/icons.png')
s=src[:i0+7+lead]+json.dumps(meta)+tx[lead+e0:]; s=s.replace('const MC=10,MR=5','const MC=10,MR=%d'%NR); assert 'MR=%d'%NR in s; open('game/meta.js','w').write(s)
bg=Image.new('RGBA',(CW*9,CH*4),(168,208,140,255))
for c in range(36): bg.alpha_composite(Image.fromarray(bk[n0+c]),(c%9*CW,c//9*CH))
bg.convert('RGB').save('t/back5.png'); q=Image.new('RGBA',(56*18,96),(168,208,140,255))
for c in range(36): q.alpha_composite(Image.fromarray(ic[n0+c]),(c%18*56,c//18*48))
q.resize((56*36,192),0).convert('RGB').save('t/icons5.png'); print('HOTOVO',A.shape,NR)
