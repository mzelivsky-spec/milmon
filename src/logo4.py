"""Logo MILMON 4.0: sezónní přechod v písmenech, O je Milball, stuha SEASONS OF LEGENDS"""
import numpy as np,cv2,math
from PIL import Image,ImageDraw,ImageFont
S=2; W,H=1500*S,480*S
F=ImageFont.truetype('fonts/titan-one.ttf',300*S); F2=ImageFont.truetype('fonts/titan-one.ttf',46*S)
def mask(): return Image.new('L',(W,H),0)
def dil(m,r): return cv2.dilate(m,cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(2*r+1,2*r+1)))
L=[('M',-7,34),('I',-3,8),('L',2,-6),('M',-2,-10),('O',0,-2),('N',7,30)]; xs=[]; x=0
wd=[F.getlength(c) for c,_,_ in L]; wd[4]=232*S; gap=-2*S; tot=sum(wd)+gap*5; x=(W-tot)/2; body=mask(); parts=[]
for (c,rot,dy),w in zip(L,wd):
    cx=x+w/2; cy=182*S+dy*S
    if c=='O': parts.append(('O',cx,cy)); m=mask(); ImageDraw.Draw(m).ellipse((cx-112*S,cy-112*S,cx+112*S,cy+112*S),fill=255)
    else:
        m=mask(); d=ImageDraw.Draw(m); d.text((cx,cy),c,font=F,fill=255,anchor='mm'); m=m.rotate(-rot,center=(cx,cy),resample=Image.BICUBIC); parts.append((c,cx,cy))
    body=Image.fromarray(np.maximum(np.array(body),np.array(m))); parts[-1]+=(np.array(m),); x+=w+gap
B=np.array(body); rim=dil(B,9*S); dark=dil(B,20*S); ext=dark.copy()
for k in range(1,17): ext=np.maximum(ext,np.roll(dark,k*S*1,0))
out=np.zeros((H,W,4),np.float32)
def over(col,a):
    a=(a.astype(np.float32)/255)[...,None] if a.ndim==2 else a; col=np.asarray(col,np.float32); 
    out[...,:3]=np.where(a>0,(out[...,:3]*out[...,3:]*(1-a)+col*a)/np.maximum(out[...,3:]*(1-a)+a,1e-5),out[...,:3]); out[...,3:]=out[...,3:]*(1-a)+a
yy,xx=np.mgrid[0:H,0:W].astype(np.float32)
over((12,8,40),(cv2.GaussianBlur(np.roll(ext,14*S,0),(0,0),9*S)*.5).astype(np.uint8))
over((22,16,66),ext); over((62,44,140),np.where(np.roll(dark,3*S,0)>0,0,0).astype(np.uint8)); over((44,34,112),dark); over((255,250,238),rim)
# sezónní přechod: jaro, léto, podzim, zima
st=[(0,(255,120,176)),(.2,(255,146,150)),(.34,(255,206,64)),(.52,(255,170,40)),(.68,(246,104,44)),(.84,(120,170,250)),(1,(96,214,250))]; t=np.clip((xx-(W-tot)/2)/tot,0,1); G=np.stack([np.interp(t,[a for a,_ in st],[c[i] for _,c in st]) for i in range(3)],-1).astype(np.float32)
v=np.clip((yy-70*S)/(230*S),0,1)[...,None]; G2=G*(1.16-.42*v); G2+= (1-v)**2*34
over(np.clip(G2,0,255),B)
# vnitřní stín a horní lesk
inn=255-dil(255-B,9*S); over(np.clip(G*1.22+26,0,255),(inn*.55).astype(np.uint8)); low=np.minimum(B,255-np.roll(B,-10*S,0)); over(np.clip(G*.5,0,255),(low*.75).astype(np.uint8)); hi=np.minimum(inn,255-np.roll(inn,9*S,0)); over((255,255,255),(hi*.85).astype(np.uint8))
wave=((yy<(150+16*np.sin(xx/(96*S)))*S)&(inn>0)).astype(np.uint8)*62; over((255,255,255),cv2.GaussianBlur(wave,(0,0),S))
# Milball místo O
for q in parts:
    if q[0]!='O': continue
    _,cx,cy,m=q; r=112*S; X,Y=(xx-cx)/r,(yy-cy)/r; d2=X*X+Y*Y; z=np.sqrt(np.clip(1-d2,0,1)); li=np.clip(.32+.78*(X*-.45+Y*-.62+z*.64),0,1.15)[...,None]
    # čtyři čtvrtiny = čtyři sezóny, uprostřed hvězdná spona
    U=X+.16*Y*Y-.03; V=Y+.16*X*X-.03; C4=np.where((V<0)[...,None],np.where((U<0)[...,None],np.array((255,120,176),np.float32),np.array((104,206,96),np.float32)),np.where((U<0)[...,None],np.array((92,204,250),np.float32),np.array((250,150,48),np.float32)))
    c=C4*li+np.array((40,16,70))*(1.05-li)*.5; m1=np.clip((1-np.sqrt(d2))*r,0,1)*255; over(np.clip(c,0,255),m1.astype(np.uint8)); bn=np.minimum(np.abs(U),np.abs(V)); over((44,30,104),((bn<.085)&(d2<1)).astype(np.uint8)*255); over((255,220,110),((bn<.04)&(d2<1)).astype(np.uint8)*255)
    def st5(R0,co):
        I=mask(); ImageDraw.Draw(I).polygon([(cx+R0*r*(1 if i%2==0 else .5)*math.cos(math.radians(-90+i*36)),cy+R0*r*(1 if i%2==0 else .5)*math.sin(math.radians(-90+i*36))) for i in range(10)],fill=255); return np.array(I)
    s0=st5(.42,0); over((44,30,104),dil(s0,9*S)); over((255,206,70),s0); over((255,244,176),np.minimum(s0,255-np.roll(s0,7*S,0))); over((226,140,30),np.minimum(s0,255-np.roll(s0,-7*S,0)))
    over((255,255,255),(np.clip((1-(((X+.42)/.26)**2+((Y+.55)/.15)**2))*4,0,1)*200).astype(np.uint8))
# stuha
R=Image.new('RGBA',(W,H),(0,0,0,0)); d=ImageDraw.Draw(R); y0=352*S; h=66*S; a=300*S; b=W-300*S; n=60
def curve(yo): return [(a+(b-a)*i/n,yo+math.sin(i/n*math.pi)*14*S) for i in range(n+1)]
for s in(1,-1):
    ex=a if s>0 else b; P=[(ex+s*46*S,y0+16*S),(ex-s*84*S,y0+20*S),(ex-s*54*S,y0+20*S+h/2),(ex-s*84*S,y0+20*S+h),(ex+s*46*S,y0+16*S+h)]; d.polygon([(px,py) for px,py in P],fill=(36,24,92)); d.line(P+[P[0]],fill=(18,12,54),width=6*S); d.polygon([(ex,y0+h),(ex+s*46*S,y0+h+8*S),(ex+s*46*S,y0+h+19*S)],fill=(18,12,54))
P=curve(y0)+curve(y0+h)[::-1]; d.polygon(P,fill=(80,58,186)); d.line(P+[P[0]],fill=(18,12,54),width=7*S,joint='curve'); d.line(curve(y0+9*S),fill=(255,214,96),width=3*S); d.line(curve(y0+h-9*S),fill=(255,214,96),width=3*S)
tx='SEASONS OF LEGENDS'; tw=sum(F2.getlength(c)+3*S for c in tx); x=(W-tw)/2
for c in tx:
    w=F2.getlength(c); k=(x+w/2-a)/(b-a); y=y0+h/2+math.sin(k*math.pi)*14*S; d.text((x+w/2,y+3*S),c,font=F2,fill=(18,12,54),anchor='mm'); d.text((x+w/2,y),c,font=F2,fill=(255,246,220),anchor='mm'); x+=w+3*S
q=np.array(R).astype(np.float32); over(q[...,:3],q[...,3].astype(np.uint8))
# sezónní znaky na stuze
def star(cx,cy,r,c,k=5,inn=.45,rot=-90):
    I=mask(); ImageDraw.Draw(I).polygon([(cx+r*(1 if i%2==0 else inn)*math.cos(math.radians(rot+i*180/k)),cy+r*(1 if i%2==0 else inn)*math.sin(math.radians(rot+i*180/k))) for i in range(2*k)],fill=255); m=np.array(I); over((22,16,66),dil(m,6*S)); over(c,m)
star(196*S,372*S,36*S,(255,170,206),5,.62); star(196*S,372*S,12*S,(255,240,160),8,.8); star(W-196*S,372*S,38*S,(190,236,255),6,.36); star(118*S,96*S,30*S,(255,224,96),8,.55); star(W-120*S,92*S,32*S,(250,150,60),4,.45,-60)
im=np.dstack([out[...,:3],out[...,3]*255]).clip(0,255).astype(np.uint8); im=Image.fromarray(im).resize((W//S,H//S),Image.LANCZOS); bb=im.getbbox(); im=im.crop(bb); im=im.resize((960,round(960*im.height/im.width)),Image.LANCZOS); im.quantize(255,method=Image.FASTOCTREE,dither=0).save('game/assets/logo.png'); print(im.size); q=Image.new('RGB',im.size,(90,150,190)); q.paste(im,(0,0),im); q.save('t/logo.png')
