import sys,json,numpy as np
from PIL import Image
sys.path.insert(0,'sculpt')
import mons3
from fenix import noctisol
from golem import genesilith
from drak import tiamaris
from kit import render
CW,CH,NC=232,136,10; OW=184
OA=np.array(Image.open('game_v11/assets/mons.png')); OI=np.array(Image.open('game_v11/assets/icons.png'))
src=open('game_v11/meta.js').read(); i=src.index('"mons":'); t=src[i+7:]; lead=len(t)-len(t.lstrip()); meta,e=json.JSONDecoder().raw_decode(t.lstrip()); n0=len(meta); MR0=3
def put(o,w,h,top=False):
    c=np.zeros((h,w,4),np.uint8)
    if o.shape[0]>h: print('výška',o.shape); o=o[:h] if top else o[-h:]
    if o.shape[1]>w: print('šířka',o.shape); k=(o.shape[1]-w)//2; o=o[:,k:k+w]
    x=(w-o.shape[1])//2; c[h-o.shape[0]:,x:x+o.shape[1]]=o; return c,o.shape[1],o.shape[0]
P=(CW-OW)//2; pad=lambda c:np.pad(c,((0,0),(P,P),(0,0)))
fr=[pad(OA[i//11*CH:i//11*CH+CH,i%11*OW:i%11*OW+OW]) for i in range(n0)]; bk=[pad(OA[(i//11+MR0)*CH:(i//11+MR0)*CH+CH,i%11*OW:i%11*OW+OW]) for i in range(n0)]; ic=[OI[i//11*48:i//11*48+48,i%11*56:i%11*56+56] for i in range(n0)]
def addm(f,b,s):
    a,w,h=put(f,CW,CH); b,bw,bh=put(b,CW,CH,True); c,sw,sh=put(s,56,48); fr.append(a); bk.append(b); ic.append(c); meta.append([w,h,bw,bh,sw,sh]); print(len(fr)-1,w,h,bw,bh,sw,sh)
G=dict(p=(noctisol,.84,.92,.25,36),g=(genesilith,.80,.94,.26,60),d=(tiamaris,.80,.90,.245,36)); SS=int(sys.argv[1]) if len(sys.argv)>1 else 5
for k in 'pgd':
    for i in '123':
        q=k+i; F=mons3.M[q]['F']; f=mons3.go(q); w=f.shape[1]; Fb=max(F*{'1':.62,'2':.72,'3':.78}[i],F*w/228); b=mons3.go(q,Fb,36)[:,::-1]; b=b[:int(b.shape[0]*.95)]
        addm(f,b,mons3.go(q,max(F*{'1':1.75,'2':2.35,'3':3.05}[i],F*w/54,F*f.shape[0]/46),18))
    fn,s,bs,isc,yw=G[k]; m=fn('f'); f=render(m,W=360,H=250,scale=s,SS=SS,yaw=yw); ti=render(m,W=110,H=80,scale=isc,tiny=True,SS=9,lines=1.6,yaw=yw); b=render(fn('b'),'b',W=360,H=260,scale=bs,SS=SS,yaw=yw); addm(f,b,ti)
n=len(fr); NR=-(-n//NC); A=np.zeros((CH*NR*2,CW*NC,4),np.uint8); I=np.zeros((48*NR,56*NC,4),np.uint8)
for i in range(n):
    x,y=i%NC,i//NC; A[y*CH:y*CH+CH,x*CW:x*CW+CW]=fr[i]; A[(y+NR)*CH:(y+NR)*CH+CH,x*CW:x*CW+CW]=bk[i]; I[y*48:y*48+48,x*56:x*56+56]=ic[i]
Image.fromarray(A).save('game/assets/mons.png'); Image.fromarray(I).save('game/assets/icons.png'); print(A.shape,I.shape,NR)
s=src[:i+7+lead] if False else None
i=src.index('"mons":'); s=src[:i+7+lead]+json.dumps(meta)+t[lead+e:]; s=s.replace('const MC=11,MR=3','const MC=%d,MR=%d'%(NC,NR)); assert 'MC=%d,MR=%d'%(NC,NR) in s
open('game/meta.js','w').write(s)
bg=Image.new('RGBA',(CW*4,CH*6),(168,208,140,255))
for r in range(3):
    for c in range(4): bg.alpha_composite(Image.fromarray(fr[n0+r*4+c]),(c*CW,r*CH)); bg.alpha_composite(Image.fromarray(bk[n0+r*4+c]),(c*CW,(r+3)*CH))
bg.resize((CW*8,CH*12),0).convert('RGB').save('t/atlas4.png'); q=Image.new('RGBA',(56*12,48),(168,208,140,255))
for c in range(12): q.alpha_composite(Image.fromarray(ic[n0+c]),(c*56,0))
q.resize((56*36,144),0).convert('RGB').save('t/icons4.png')
