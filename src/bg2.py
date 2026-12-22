"""Pozadí soubojů: jeskyně, moře, chrám, vrchol"""
import numpy as np, cv2
from PIL import Image
B=np.array(Image.open('game_v13/assets/battle.png').convert('RGB')); H,W=160,240; r=np.random.RandomState(8)
def vn(c,s,h=H,w=W): a=np.random.RandomState(s).rand(h//c+3,w//c+3).astype(np.float32); return cv2.resize(a,None,fx=c,fy=c,interpolation=cv2.INTER_CUBIC)[:h,:w]*2-1
C=lambda *c:np.array(c,float)
def grad(y0,y1,a,b,n): 
    o=np.zeros((H,W,3)); 
    for y in range(y0,y1): t=int((y-y0)/(y1-y0)*n)/max(1,n-1); o[y]=a*(1-t)+b*t
    return o[y0:y1]
def pads(o,rim,a,b,sh):
    yy,xx=np.mgrid[:H,:W]
    for cx,cy,rx,ry in((182,67,49,13),(58,115,59,14)):
        E=lambda k,dy=0:((xx-cx)/(rx*k))**2+((yy-cy-dy)/(ry*k))**2<=1
        o[E(1,3)]=sh; o[E(1)]=rim; o[E(.95)]=a; o[E(.68)]=b
def shift(o): return o.clip(0,255).astype(np.uint8)
out=[]
# jeskyně
o=np.zeros((H,W,3)); o[:46]=C(58,54,84); n=vn(9,1); o[:46][n[:46]>.25]=C(72,68,102); o[:46][n[:46]<-.35]=C(44,40,66)
for x in range(0,W,2):
    h=int(10+7*np.sin(x*.13)+5*np.sin(x*.41+1)); o[:h,x:x+2]=C(30,27,48); o[h:h+2,x:x+2]=C(94,88,128)
for x in range(0,W,2): h=int(6+4*np.sin(x*.09+2)+3*np.sin(x*.3)); o[46-h:46,x:x+2]=C(38,35,58)
o[46:]=grad(46,H,C(96,94,128),C(74,72,104),6); m=vn(26,3); o[46:][m[46:]>.4]*=1.07; o[46:48]=C(120,116,154)
for x,y,c in((22,40,(110,226,255)),(100,42,(200,130,255)),(224,38,(110,226,255)),(136,43,(200,130,255))):
    for dx,h in((-5,7),(0,13),(5,9)):
        for k in range(h): w=max(1,int(3*(1-abs(k/h-.35)*1.3))); o[y-k,x+dx-w:x+dx+w]=C(*c)*(.65 if k%h<h*.4 else 1); 
        o[y-h+2:y-1,x+dx-1]=C(240,250,255)
pads(o,C(150,146,190),C(112,110,150),C(84,82,120),C(56,54,82)); out.append(shift(o))
# moře
o=np.zeros((H,W,3)); o[:46]=grad(0,46,C(150,214,240),C(214,240,246),5); 
for cx,cy,w in((40,16,22),(58,14,14),(150,22,26),(172,19,14),(214,12,18)): cv2.ellipse(o,(cx,cy),(w,5),0,0,360,(246,252,255),-1)
o[34:46]=C(70,140,200); o[34]=C(150,210,236); cv2.ellipse(o,(96,35),(18,5),0,180,360,(120,170,150),-1)
o[46:]=grad(46,H,C(84,164,220),C(52,120,190),6)
for _ in range(120): x,y=r.randint(0,W-14),r.randint(38,H-1); w=3+(y-36)//12; o[y,x:x+w]=C(160,222,248)
yy,xx=np.mgrid[:H,:W]
pads(o,C(250,236,190),C(240,214,150),C(226,196,130),C(40,96,160)); out.append(shift(o))
# chrám
o=np.zeros((H,W,3)); o[:46]=C(44,30,58); 
for x in range(-4,W,44): o[4:46,x+8:x+20]=C(86,64,104); o[4:46,x+8:x+11]=C(116,90,136); o[2:6,x+5:x+23]=C(200,150,80); o[43:46,x+5:x+23]=C(120,94,140)
cv2.circle(o,(120,22),15,(226,180,90),-1); cv2.circle(o,(120,22),13,(22,12,30),-1); cv2.circle(o,(120,22),7,(90,20,60),-1)
o[46:]=grad(46,H,C(92,72,112),C(60,44,78),6)
for x in range(-300,540,34):
    for y in range(47,H): X=int(120+(x-120)*(.5+(y-46)/114*1.3)); 
    cv2.line(o,(int(120+(x-120)*.5),46),(int(120+(x-120)*1.9),H),(70,54,90),1)
for y in(56,70,90,118,150): o[y]=C(70,54,90)
o[46:48]=C(200,150,80); pads(o,C(226,180,90),C(120,40,76),C(84,24,56),C(40,26,52)); out.append(shift(o))
# vrchol pod hvězdami
o=np.zeros((H,W,3)); o[:46]=grad(0,46,C(18,18,58),C(74,60,130),7)
for _ in range(90): x,y=r.randint(0,W-1),r.randint(0,36); o[y,x]=C(255,250,220) if r.rand()<.4 else C(150,150,220)
cv2.circle(o,(36,16),9,(255,244,200),-1); cv2.circle(o,(40,14),8,(28,26,72),-1)
for x in range(W): h=int(9+6*np.sin(x*.05+1)+4*np.sin(x*.16)+2*(x*7%5)/5); o[46-h:46,x]=C(50,48,104); o[46-h:46-h+2,x]=C(210,220,250)
o[46:]=grad(46,H,C(196,206,240),C(140,152,210),6); m=vn(30,7); o[46:][m[46:]>.4]*=1.05; o[46:48]=C(230,236,255)
pads(o,C(255,220,130),C(112,112,190),C(80,78,158),C(100,108,170)); out.append(shift(o))
P=np.concatenate([B]+out,1); Image.fromarray(P).save('game/assets/battle.png'); Image.fromarray(P[:,1200:]).resize((1920,320),0).save('t/bt.png'); print(P.shape)
