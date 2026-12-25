"""7.2: maják – okna bez zbytku růžového pozadí a rozsvícený maják s ochozem jako zhasnutý. Použití: python3 majak72.py <složka hry s původním teren.png>"""
import sys,json,numpy as np
from PIL import Image
D=sys.argv[1]; T=json.JSONDecoder().raw_decode(open(f'{D}/terenkusy.js').read().split('const TRK=',1)[1])[0]
n=np.array(Image.open(f'{D}/assets/teren.png').convert('RGBA')); W=lambda k:n[T[k][1]:T[k][1]+T[k][3],T[k][0]:T[k][0]+T[k][2]]
for k in ('maj0','maj1'):
    q=W(k); s=q.astype(int); R,G,B,a=[s[...,i] for i in range(4)]; m=(a>0)&(R-G>28)&(B-G>28); L=(R+B)//2
    q[m]=np.stack([(L*.62).clip(0,255),(L*.82).clip(0,255),(L*.98).clip(0,255),a],-1)[m].astype('uint8')
z=W('maj0'); s=z.astype(int).copy(); L=s[...,:3].sum(-1)/765; y=np.arange(s.shape[0])[:,None]*np.ones(s.shape[1]); x=np.ones(s.shape[0])[:,None]*np.arange(s.shape[1])
r=z.copy(); sklo=(y>=21)&(y<34)&(x>9)&(x<34)&(s[...,3]>0)&(L>.24)
g=np.clip(1-np.hypot((x-21.5)/13,(y-28)/8),0,1); r[sklo]=np.stack([np.full(L.shape,255),205+50*g,96+130*g,s[...,3]],-1)[sklo].astype('uint8')
o=(s[...,3]>0)&~sklo&(y<52); f=np.clip(1-np.hypot((x-21.5)/26,(y-28)/22),0,1)*.42
for i,v in enumerate((255,200,96)): r[...,i]=np.where(o,(s[...,i]*(1-f)+v*f),r[...,i]).astype('uint8')
W('maj1')[:]=r; Image.fromarray(n).save(f'{D}/assets/teren.png')
v=Image.new('RGBA',(400,480),'#406080')
for i,k in enumerate(('maj0','maj1')): q=Image.fromarray(W(k)).resize((176,472),0); v.paste(q,(10+i*195,4),q)
v.save('/tmp/maj.png')
