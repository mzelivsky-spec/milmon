import sys,json,numpy as np
from PIL import Image
from concurrent.futures import ThreadPoolExecutor
sys.path.insert(0,'sculpt')
import mons2, storm, geo, owl
from kit import render
CW,CH,NC=184,136,11
old=np.array(Image.open('game_v10/assets/mons.png')); oi=np.array(Image.open('game_v10/assets/icons.png'))
meta=json.load(open('game/meta.json'))['mons'][:15]
fr=[old[:CH,i*CW:i*CW+CW] for i in range(15)]; bk=[old[CH:,i*CW:i*CW+CW] for i in range(15)]; ic=[oi[:,i*56:i*56+56] for i in range(15)]
def put(o,w,h,top=False):
    c=np.zeros((h,w,4),np.uint8); 
    if o.shape[0]>h: o=o[:h] if top else o[-h:]
    if o.shape[1]>w: k=(o.shape[1]-w)//2; print('ořez',o.shape); o=o[:,k:k+w]
    c[h-o.shape[0]:,(w-o.shape[1])//2:(w-o.shape[1])//2+o.shape[1]]=o; return c,o.shape[1],o.shape[0]
def addm(f,b,s):
    a,w,h=put(f,CW,CH); b,bw,bh=put(b,CW,CH,True); c,sw,sh=put(s,56,48); fr.append(a); bk.append(b); ic.append(c); meta.append([w,h,bw,bh,sw,sh]); print(len(fr)-1,w,h,bw,bh,sw,sh)
for a in 'sef':
    for i in '123':
        k=a+i; F=mons2.FQ(k); f=mons2.go(k,F); w=f.shape[1]; b=mons2.go(k,max(F*{'1':.69,'2':.75,'3':.8}[i],F*w/181),32)[:,::-1]; b=b[:int(b.shape[0]*.93)]
        addm(f,b,mons2.go(k,F*{'1':2.2,'2':2.45,'3':3.05}[i],16))
def sc(fn,s,bs,isc):
    storm.BACK[0]=False; m=fn(); f=render(m,W=250,H=200,scale=s); t=render(m,W=90,H=80,scale=isc,tiny=True,SS=9); storm.BACK[0]=True
    m=fn('b') if fn is owl.selenarch else fn(); b=render(m,'b',W=280,H=260,scale=bs); storm.BACK[0]=False; addm(f,b,t)
for fn,s,bs,isc in ((storm.puffolt,1,1.4,.5),(storm.galevolt,1,1.25,.40),(storm.tempestrion,.94,1.16,.31),(geo.pebblit,1,1.5,.56),(geo.geodillo,1,1.35,.42),(geo.amethyrax,1,1.06,.32),(owl.lunik,1,1.5,.56),(owl.nightalon,1,1.3,.42),(owl.selenarch,.86,1.0,.32)): sc(fn,s,bs,isc)
n=len(fr); NR=-(-n//NC); A=np.zeros((CH*NR*2,CW*NC,4),np.uint8); I=np.zeros((48*NR,56*NC,4),np.uint8)
for i in range(n):
    x,y=i%NC,i//NC; A[y*CH:y*CH+CH,x*CW:x*CW+CW]=fr[i]; A[(y+NR)*CH:(y+NR)*CH+CH,x*CW:x*CW+CW]=bk[i]; I[y*48:y*48+48,x*56:x*56+56]=ic[i]
Image.fromarray(A).save('game/assets/mons.png'); Image.fromarray(I).save('game/assets/icons.png'); print(A.shape,I.shape)
s=open('game_v10/meta.js').read(); i=s.index('"mons":'); d=json.JSONDecoder(); t=s[i+7:]; lead=len(t)-len(t.lstrip()); o,e=d.raw_decode(t.lstrip()); s=s[:i+7+lead]+json.dumps(meta)+t[lead+e:]
s=s.replace('const META=','const MC=%d,MR=%d,META='%(NC,NR),1) if 'const META=' in s else 'const MC=%d,MR=%d;\n'%(NC,NR)+s
open('game/meta.js','w').write(s)
bg=Image.new('RGBA',(CW*NC,CH*NR*2),(168,208,140,255)); bg.alpha_composite(Image.fromarray(A)); bg.convert('RGB').save('t/atlas.png'); q=Image.new('RGBA',(56*NC,48*NR),(168,208,140,255)); q.alpha_composite(Image.fromarray(I)); q.resize((56*NC*2,48*NR*2),0).convert('RGB').save('t/icons.png')
