"""Skutečná záda pro převedené Milmony: z otočené předlohy zmizí obličej a přibude, co je zezadu vidět."""
import numpy as np, sys, math
from PIL import Image,ImageDraw,ImageFont
from scipy import ndimage as nd
NC,CW,CH=10,232,136
_A=None
def raw(k,b=1):
    global _A
    if _A is None: _A=np.array(Image.open('src/mons_raw.png').convert('RGBA'))
    n=_A.shape[0]//CH//2; return _A[(k//NC+b*n)*CH:(k//NC+b*n+1)*CH,k%NC*CW:k%NC*CW+CW].copy()
def grid(c,z=5,step=10):
    m=c[...,3]>0; ys,xs=np.where(m); x0,x1,y0,y1=max(0,xs.min()-3),min(c.shape[1],xs.max()+4),max(0,ys.min()-3),min(c.shape[0],ys.max()+4); I=Image.fromarray(c[y0:y1,x0:x1]); bg=Image.new('RGB',((x1-x0)*z,(y1-y0)*z),(150,170,150)); I=I.resize(bg.size,0); bg.paste(I,(0,0),I); d=ImageDraw.Draw(bg); f=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf',11)
    for x in range((x0//step+1)*step,x1,step): d.line(((x-x0)*z,0,(x-x0)*z,bg.height),fill=(255,0,0) if x%50==0 else (90,90,110)); d.text(((x-x0)*z+1,0),str(x),font=f,fill=(255,255,0),stroke_width=1,stroke_fill=(0,0,0))
    for y in range((y0//step+1)*step,y1,step): d.line((0,(y-y0)*z,bg.width,(y-y0)*z),fill=(255,0,0) if y%50==0 else (90,90,110)); d.text((1,(y-y0)*z+1),str(y),font=f,fill=(255,255,0),stroke_width=1,stroke_fill=(0,0,0))
    return bg
def pack(L,out,W=1900):
    x=y=h=0; P=[]
    for i in L:
        if x+i.width>W: x=0; y+=h+6; h=0
        P.append((x,y)); x+=i.width+6; h=max(h,i.height)
    S=Image.new('RGB',(W,y+h),(20,20,30))
    for i,p in zip(L,P): S.paste(i,p)
    S.save(out); print(S.size)
import cv2
hx=lambda s:np.array([int(s[i:i+2],16) for i in(1,3,5)],float)
yy,xx=np.mgrid[:CH,:CW].astype(float)
def E(cx,cy,rx,ry,a=0): t=math.radians(a); u=(xx-cx)*math.cos(t)+(yy-cy)*math.sin(t); v=-(xx-cx)*math.sin(t)+(yy-cy)*math.cos(t); return (u/rx)**2+(v/ry)**2<1
def P(*p): I=Image.new('L',(CW*4,CH*4)); ImageDraw.Draw(I).polygon([((x+.5)*4,(y+.5)*4) for x,y in p],fill=255); return np.array(I.resize((CW,CH),Image.BOX))>127
def B(x0,y0,x1,y1): return (xx>=x0)&(xx<=x1)&(yy>=y0)&(yy<=y1)
FLIP=(87,88,90,91)
class Z:
    def __init__(s,k): s.k=k; s.a=raw(k) if k not in FLIP else raw(k,0)[:,::-1].copy(); s.m=s.a[...,3]>127; s.core=nd.binary_erosion(s.m)
    def inp(s,*ms,r=4,grow=1):
        """zalije oblast barvami z okolí (jen uvnitř postavy)"""
        m=np.zeros_like(s.m)
        for q in ms: m|=q
        if grow: m=nd.binary_dilation(m,iterations=grow)
        m&=s.m; o=s.a[...,:3].astype(float); deep=nd.distance_transform_edt(np.pad(s.m,2))[2:-2,2:-2]; ys,xs=np.where(m)
        if not len(ys): return s
        lum=o.sum(2); loc=nd.median_filter(lum,9); good=s.m&~m&(deep>2.6)&(lum>loc*.72)
        idx=nd.distance_transform_edt(~good,return_distances=False,return_indices=True); f=o[idx[0],idx[1]]
        box=(slice(max(0,ys.min()-9),ys.max()+10),slice(max(0,xs.min()-9),xs.max()+10)); F=nd.gaussian_filter(f,(2,2,0))[box]; M=m[box]; src=f[box]; F=np.where(M[...,None],F,src)
        for _ in range(900):
            n=(np.roll(F,1,0)+np.roll(F,-1,0)+np.roll(F,1,1)+np.roll(F,-1,1))/4; F=np.where(M[...,None],n,src)
        F=np.round(F/9)*9; rim=(deep[box]<=1.01)&M; F=np.where(rim[...,None],s.a[...,:3][box],F)
        s.a[...,:3][box]=np.where(M[...,None],np.clip(F,0,255),s.a[...,:3][box]); return s
    def ball(s,cx,cy,rx,ry,cols,lx=-.45,ly=-.6,clip=None,a=0,n=7,amb=.45):
        """stínovaný vypouklý tvar"""
        m=(E(cx,cy,rx,ry,a) if clip is None else clip)&s.m; u,v=(xx-cx)/rx,(yy-cy)/ry; w=np.sqrt(np.clip(1-u*u-v*v,0,1)); t=np.clip(amb+(u*lx+v*ly)*.5+w*.22,0,1); C=np.array([hx(c) for c in cols]); q=t*(len(C)-1); i=np.clip(q.astype(int),0,len(C)-2); f=np.round((q-i)*2)/2; o=C[i]*(1-f[...,None])+C[i+1]*f[...,None]; s.a[...,:3][m]=o[m]; return s
    def ln(s,pts,c,w=1.,al=1.):
        I=Image.new('L',(CW*4,CH*4)); ImageDraw.Draw(I).line([((x+.5)*4,(y+.5)*4) for x,y in pts],fill=255,width=max(1,int(w*4)),joint='curve'); q=(np.array(I.resize((CW,CH),Image.BOX))>96)&s.m; s.a[...,:3][q]=(s.a[...,:3][q]*(1-al)+(hx(c) if isinstance(c,str) else np.array(c))*al); return s
    def mul(s,m,f): m=m&s.m; s.a[...,:3][m]=np.clip(s.a[...,:3][m]*np.array(f,float),0,255); return s
    def put(s,m,c,al=1.): m=m&s.m; s.a[...,:3][m]=s.a[...,:3][m]*(1-al)+hx(c)*al; return s
    def rec(s,m,ramp,lo=None,hi=None,cond=None,a=1.):
        """přebarví oblast do jiné škály, kresba a stíny zůstanou"""
        m=m&s.core; m=m if cond is None else m&cond(s.a[...,:3].astype(float)); L=s.a[...,:3].astype(float)@np.array([.3,.59,.11])
        if not m.any(): return s
        lo,hi=(np.percentile(L[m],4) if lo is None else lo),(np.percentile(L[m],97) if hi is None else hi); C=np.array([hx(c) for c in ramp]); q=np.clip((L-lo)/max(hi-lo,1),0,1)*(len(C)-1); i=np.clip(q.astype(int),0,len(C)-2); f=(q-i)[...,None]; o=C[i]*(1-f)+C[i+1]*f; s.a[...,:3][m]=(s.a[...,:3]*(1-a)+o*a)[m]; return s
    def fur(s,pts,dark,light,d=(0,4),w=1.2,al=.6):
        for x,y in pts: s.ln([(x-1.6,y),(x+d[0],y+d[1])],dark,w,al); s.ln([(x,y-.6),(x+d[0]+1.4,y+d[1]-.8)],light,.8,al*.75)
        return s
    def patch(s,m,dx,dy=0,fl=None):
        """zkopíruje kresbu odjinud (posun, nebo zrcadlo kolem osy fl) do oblasti m"""
        m=m&s.m; Y,X=np.where(m); SX=(int(fl*2)-X+dx) if fl is not None else X+dx; SY=np.clip(Y+dy,0,CH-1); SX=np.clip(SX,0,CW-1); src=s.a.copy(); ok=src[SY,SX,3]>127; s.a[Y[ok],X[ok],:3]=src[SY[ok],SX[ok],:3]; return s
    def copy(s,src,dst,fl=0):
        """obdélník předlohy natažený na jiné místo"""
        x0,y0,x1,y1=src; q=Image.fromarray(s.a[y0:y1+1,x0:x1+1]); q=q.transpose(Image.FLIP_LEFT_RIGHT) if fl else q; X0,Y0,X1,Y1=dst; q=np.array(q.resize((X1-X0+1,Y1-Y0+1),0)); m=(q[...,3]>127)&s.m[Y0:Y1+1,X0:X1+1]; s.a[Y0:Y1+1,X0:X1+1][m]=q[m]; return s
def spir(cx,cy,r,n=2.2,sq=1.,ph=0): return [(cx+r*t*math.cos(ph+t*n*6.283),cy+r*sq*t*math.sin(ph+t*n*6.283)) for t in np.linspace(.08,1,40)]
Q={}
def d(k):
    def w(f): Q[k]=f; return f
    return w
@d(45)
def _(z): z.inp(E(122,105,14,9)); z.ln(spir(121,105,9.5,2.1,.9),'#6c3414',1.6); z.ln([(x+1,y+1) for x,y in spir(121,105,9.5,2.1,.9)],'#e0a468',.8,.5)
@d(46)
def _(z):
    for y0,y1,src,xa,xb in((62,97,99,95,138),(103,131,101,92,141)):
        pr=z.a[src,:,:3].astype(float); pr=nd.gaussian_filter1d(pr,1.2,axis=0)
        for y in range(y0,y1+1):
            for x in range(xa,xb+1):
                if z.m[y,x] and not(82<=y<=95 and (x<103 or x>130)): z.a[y,x,:3]=np.clip(pr[x]*(1.0-.10*abs((y-(y0+y1)/2)/(y1-y0)*2)**2)*(1.05 if ((x*7+y*3)%11)<2 else 1),0,255)
    for y in(63,68,92,97,104,108,127): z.ln([(96,y-1.2),(116,y+1.2),(137,y-1.2)],'#642410',1.3,.8); z.ln([(97,y+.2),(116,y+2.4),(136,y+.2)],'#eca878',.7,.6)
    z.ln(spir(116.5,80,8.6,2.2),'#541c0c',1.7); z.ln(spir(116.5,117.5,7.4,2.2),'#541c0c',1.7)
    for x in(101,109,124,132): z.ln([(x,110),(x,125)],'#6c2c14',1.1,.7)
@d(47)
def _(z): z.copy((96,68,116,93),(118,68,146,94)); z.copy((101,51,117,65),(118,49,139,66)); z.copy((103,35,117,49),(118,34,136,48)); z.ln([(117,35),(117,48),(117,66),(117,94)],'#5c3420',1.2,.7); z.ln([(147,69),(148,92)],'#5c3420',1.2,.7)
@d(48)
def _(z): z.inp(E(109,103,6,8),E(131,103,6,8),P((105,106),(135,106),(131,120),(120,124),(109,120)),r=7); z.ball(120,106,22,15,['#9450c0','#a860cc','#b870dc','#c484e4','#d8a0f0'],amb=.34,clip=E(120,107,20,13)); z.put(E(114,97,4,2,-20),'#e8b8fc',.8); z.put(E(128,113,3,1.6),'#cc94ec',.7)
@d(49)
def _(z): z.inp(E(106.5,62,10,10.5),E(130.5,62,7.5,8.5),B(107,72,132,89),r=8); z.inp(E(66.5,45,9.5,9),r=5,grow=2); z.put(E(62,40,3,2.4),'#d4f49c',.8); z.put(E(112,72,5,8),'#7cc05c',.5); z.put(E(121,58,6,3,-25),'#a4e07c',.6)
@d(54)
def _(z):
    z.inp(E(103,86.5,6.6,8.6),E(125,87,6.6,8.6),B(107,88,121,98),E(99.5,96,6,5),E(127,96,6,5))
    for x,b in((95,-5),(104,-2),(114,1),(124,4),(131,6)): z.ln([(114+(x-114)*.35,72),(x,86),(x+b*.4,100)],'#3c84bc',1.2,.45); z.ln([(115.2+(x-114)*.35,72),(x+1.2,86),(x+1.2+b*.4,99)],'#b4ecfc',.8,.35)
@d(57)
def _(z):
    z.inp(B(107,84,120,92),B(126,84,138,92),B(118,91,129,97)); z.inp(E(121,110,23,14),B(98,98,144,122)); C=['#98b0dc','#bcd0f0','#d8e8fa','#eef7ff','#ffffff']
    for x,y,rx,ry in((121,104,13,8),(108,107,9,8),(135,107,9,8),(121,113,11,9),(103,116,8,7),(140,116,8,7),(113,121,10,8),(130,121,10,8)):
        z.ball(x,y,rx+.6,ry+.6,C,clip=E(x,y,rx,ry),amb=.58); z.ln([(x-rx*.8,y+ry*.62),(x,y+ry*.98),(x+rx*.8,y+ry*.62)],'#a4badf',1.1,.55)
@d(58)
def _(z):
    T=['#6474b0','#8c9ccc','#b4c4e8','#d8e4f8','#f4faff']; S=['#4c5a94','#6c80b4','#8ca4d0','#a8c0e0','#c8dcf0']
    H=E(118,52,22,19); z.inp(P((121,27),(131,40),(121,52),(111,40)),E(121,33,6,7)); z.ball(118,48,26,24,T,clip=H&(yy>36),amb=.47)
    for y0,q in((41,1),(48,1),(55,1),(62,.86)): z.ln([(118-20*q,y0-4),(118-11*q,y0+1),(118,y0+3),(118+11*q,y0+1),(118+20*q,y0-4)],'#7080b8',1.3,.85); z.ln([(118-19*q,y0-5.6),(118-10*q,y0-.8),(118,y0+1.2),(118+10*q,y0-.8),(118+19*q,y0-5.6)],'#ffffff',.8,.5)
    z.ball(118,73,11,8,S,clip=E(118,73,14,7)&~H,amb=.42); z.ln([(103,65),(110,69),(118,70.6),(127,69),(134,65)],'#44528c',1.4,.85)
    z.ball(121,91,26,17,S,clip=E(121,92,25.5,13),amb=.46)
    z.ln([(121,80),(120,92),(121,103)],'#5468a0',1.5,.85); z.ln([(106,83),(112,92),(109,101)],'#6478b0',1.2,.7); z.ln([(136,83),(130,92),(133,101)],'#5468a0',1.2,.7)
    z.ln([(108,82),(114,90)],'#d4e4f8',.8,.6); z.ln([(127,82),(125,90)],'#d4e4f8',.8,.5); z.ln([(100,101),(110,104),(121,105),(133,104),(142,100)],'#44528c',1.4,.7)
@d(59)
def _(z):
    C=['#4c5c98','#7488bc','#9cb0dc','#c4d4f0','#ecf4ff']; G=['#6c4818','#a47430','#d8a850','#f8dc8c']; S=['#5464a0','#7488bc','#94a8d4','#b4c8e8','#d8e8f8']
    z.inp(B(110,38,125,62)); z.ball(117,49,9,14,C,clip=E(117,50,8,12.4),amb=.52); z.ln([(117,34),(117,46),(117,61)],'#5c6ca8',1.3,.8); z.ln([(112,42),(111,52),(114,60)],'#7c90c4',1,.6); z.ln([(122,42),(123,52),(120,60)],'#6478b0',1,.6)
    z.ball(117,82,15,20,S,clip=P((105,66),(130,66),(131,78),(127,93),(108,93),(104,78)),amb=.48); z.ball(117,65,14,5,G,clip=E(117,65,13,3.6),amb=.5)
    z.ln([(117,70),(116.5,81),(117,93)],'#5c70a8',1.5,.9); z.ln([(108,73),(113,80),(110,88)],'#6c80b8',1.2,.7); z.ln([(126,73),(121,80),(124,88)],'#6478b0',1.2,.7)
    z.ball(119,103,13,10,S,clip=E(119,105,8,7),amb=.5); z.ball(119,97.5,15,6,G,clip=B(107,94,131,101)&(yy<101.5-abs(xx-119)*.12),amb=.5); z.ln([(105,68),(104,79),(108,93)],'#3c4880',1.4,.85); z.ln([(130,68),(131,79),(127,93)],'#3c4880',1.4,.85); z.ln([(107,93.6),(131,93.6)],'#5c3c14',1.1,.8); z.ln([(108,101.4),(119,102.4),(130,101.4)],'#5c3c14',1.1,.8)
@d(60)
def _(z): z.inp(E(120.5,107,10.6,11),B(116,114,127,122),r=8); z.ball(117,109,21,17,['#2c7c4c','#4c9c4c','#78bc58','#a0d468','#c8ec88'],clip=E(117,110,19,15),amb=.42); z.ln([(117,96),(114,107),(116,121)],'#4c9450',1.4,.75); z.ln([(105,100),(101,110),(104,119)],'#5ca454',1.2,.6); z.ln([(129,100),(131,110),(128,119)],'#3c8848',1.2,.6)
@d(61)
def _(z):
    z.inp(E(105.5,69,7.6,7.6),E(123.5,69,7,7.6),B(108,73,126,84)); z.mul(E(112,74,17,17),(.80,.86,.74))
    for x,dx,c,a in((99,-2,'#24502c',.8),(103,-2,'#6ca44c',.6),(107,-1,'#24502c',.7),(112,.4,'#78b454',.6),(115,.6,'#204828',.75),(120,1.4,'#64984c',.6),(124,2,'#204828',.75)): z.ln([(x,61+abs(x-111)*.35),(x+dx,74),(x+dx*1.7,90)],c,1.4,a)
@d(62)
def _(z): z.inp(E(95,53,8,5.4),E(128,53,8,5.4),r=4); z.ball(113,76,16,28,['#2c1810','#4c2c18','#6c4424','#946038','#bc8450'],clip=P((101,50),(126,50),(130,74),(128,96),(98,96),(96,74)),amb=.44); [z.ln([(x,42),(x+dx,66),(x+dx*1.6,94)],c,1.5,.75) for x,dx,c in((104,-3,'#3c2014'),(109,-1,'#a87448'),(114,1,'#3c2014'),(119,2,'#8c5c34'),(123,4,'#2c1810'))]; z.ln(spir(113,72,5,1.8,1.2),'#3c2014',1.4); z.ball(113,101,31,11,['#1c3418','#2c5424','#447c34','#6ca44c','#98c868'],clip=E(113,102,30,9.4),amb=.44); [z.put(E(x,98+(x%3),3,1.6),'#98c868',.6) for x in(92,103,117,130)]
@d(64)
def _(z):
    z.inp(E(128,62,25,32),P((104,52),(128,34),(152,52),(150,78),(128,96),(106,78))); z.mul(E(136,68,20,28),(.90,.90,.94))
    z.ln([(118,30),(126,48),(125,68),(119,90),(121,104)],'#443a62',1.6,.8); z.ln([(119.6,31),(127.6,48),(126.6,66)],'#9884c0',.9,.5); z.ln([(108,46),(112,62),(107,80)],'#4c4468',1.3,.6); z.ln([(143,48),(140,64),(144,82)],'#3c3658',1.4,.65); z.ln([(135,40),(136,54),(133,68)],'#54486f',1.2,.5)
    z.ln([(103,86),(114,92),(127,95),(140,91),(151,83)],'#2c2844',1.7,.85); z.ln([(104,84.4),(114,90.2),(127,93.2),(139,89.4)],'#8474ac',.8,.5)
@d(69)
def _(z):
    z.inp(E(107,89,10,10.6),E(131,88,10,11)); z.ball(130,88,16,12,['#4c94c4','#74bcdc','#9cdcf0','#b8f0fc'],clip=E(131,88.6,9.4,8.6),amb=.42); z.ln([(98,80),(108,84),(121,85),(134,83),(143,79)],'#5cacd4',1.3,.7); z.ln([(98,78.6),(108,82.4),(121,83.4),(134,81.4),(142,77.6)],'#d4f8ff',.8,.5)
    for x in(103,112,122,132): z.ln([(x,87),(x-.6,97)],'#74c4e0',1.1,.5)
@d(75)
def _(z): z.inp(E(111,104,6.4,8.6),E(130,102.5,6.4,8.6),r=6); z.put(E(106,97,1.2,1.2),'#c0d8ff'); z.put(E(125,104,1.4,1.4),'#ffffff'); z.put(E(118,110,1,1),'#c8b0ff')
@d(33)
def _(z):
    z.inp(E(116,87,7.6,7.6),E(137.5,86,6.4,7.4),E(128.5,93,8,7)); z.mul(E(121,87,20,18),(1,.93,.80)); z.mul(E(121,115,15,11),(1,.90,.72))
    for x,y in((112,78),(121,76),(130,79),(116,87),(126,87),(135,88),(111,95),(121,97),(130,96),(116,110),(126,110),(121,118)): z.ln([(x-3,y-2),(x,y+1.6),(x+3,y-2)],'#e8842c',1.2,.7); z.ln([(x-2,y-3),(x,y-1),(x+2,y-3)],'#fff0a0',.8,.45)
@d(50)
def _(z):
    z.inp(E(120.5,83,17,14)); z.mul(E(120,82,15,16),(.82,.94,.94))
    for dy in(-14,-6,2,10): z.ln([(110,80+dy),(119,84+dy),(130,80+dy)],'#2c7078',1.3,.55)
    for x,y,a,q in((112,74,-20,1),(127,78,15,1.1),(118,91,0,1.2),(124,66,30,.9),(130,93,10,.8),(109,86,-10,.8)): z.ball(x,y,4*q,5*q,['#6c3c94','#a45cc8','#d48cf0','#f4c8ff'],clip=E(x,y,3.6*q,4.8*q,a),amb=.5)
def cover(z,cx,cy,r,star=0):
    C=['#5c3410','#8c5820','#b87c34','#dca854','#f4cc7c','#ffecb0']; z.ball(cx,cy,r,r,C,clip=E(cx,cy,r,r),amb=.44)
    for q,c,a in((.97,'#5c3410',.8),(.78,'#6c4018',.75),(.74,'#ffe4a0',.45)): z.ln([(cx+r*q*math.cos(t),cy+r*q*math.sin(t)) for t in np.linspace(0,6.3,60)],c,1.2,a)
    if star:
        p=[(cx+r*(.60 if i%2==0 else .22)*math.sin(i*math.pi/8),cy-r*(.60 if i%2==0 else .22)*math.cos(i*math.pi/8)) for i in range(17)]; z.ln(p,'#6c4018',1.3,.85); z.put(E(cx,cy,3.4,3.4),'#ffe8a8',.9); z.put(E(cx,cy,1.6,1.6),'#5c3410')
    else: z.ln(spir(cx,cy,r*.5,1.9),'#6c4018',1.4,.85); z.put(E(cx,cy,2,2),'#4c2808')
    for i in range(4 if not star else 8): t=i*math.pi/(2 if not star else 4)+.78; z.put(E(cx+r*.87*math.cos(t),cy+r*.87*math.sin(t),1.4,1.4),'#4c2808',.9)
@d(51)
def _(z): cover(z,115,92,20.6)
@d(53)
def _(z): cover(z,120,77,27.5,1)
if __name__=='__main__' and sys.argv[1]=='g': pack([grid(raw(int(k)),int(sys.argv[3])) for k in sys.argv[4:]],sys.argv[2])

@d(38)
def _(z):
    z.inp(B(111,38,130,54)); z.ln([(108,34),(120,37),(131,34)],'#5c4c40',1.3,.8); z.ln([(120,38),(119,48),(120,58)],'#5c4c40',1.4,.8); z.ln([(121.4,38),(120.4,48),(121.4,58)],'#c4b090',.8,.5); z.ln([(112,44),(116,50)],'#6c5c4c',1.1,.7); z.ln([(128,43),(124,50)],'#6c5c4c',1.1,.7)
@d(39)
def _(z):
    C=['#3c342c','#5c5040','#7c6c54','#9c8c6c','#bcac88']; z.ball(122,44,13,13,C,clip=E(122,43,11.4,10.5)&(yy>33),amb=.44); z.ln([(112,42),(122,45.4),(132,42)],'#3c342c',1.5,.85); z.ln([(122,33),(122,53)],'#3c342c',1.4,.8); z.ln([(123.4,34),(123.4,44)],'#d0c098',.8,.5); z.ln([(113,48.6),(122,51.4),(131,48.6)],'#4c4030',1.3,.8)
@d(65)
def _(z):
    F=P((110,38),(125,50),(140,38),(143,62),(136,82),(124,89),(113,82),(106,62)); z.patch(F,2,4,fl=108); z.patch(F&(xx>132),-26,6)
    L=(z.a[...,:3].sum(2)>330)&F&(E(124,64,17,24)); z.mul(L,(.55,.5,.62))
    for x,dx,c in((115,-3,'#7458a0'),(121,-1,'#18182e'),(126,1,'#6c5094'),(131,3,'#18182e'),(136,4,'#7458a0')): z.ln([(x,46+abs(x-124)*.4),(x+dx,58),(x,70),(x+dx,84-abs(x-124)*.4)],c,1.6,.65)
@d(68)
def _(z):
    C=['#3c3c50','#5c5c6c','#848490','#a8a8ac','#ccc8c8']; z.ball(120.5,77.5,17,17,C,clip=E(120.5,77.5,17,17),amb=.46)
    c=lambda r:[(120.5+r*math.cos(t),77.5+r*math.sin(t)) for t in np.linspace(0,6.3,50)]
    z.ln(c(16),'#a8604c',2,.9); z.ln(c(17.2),'#3c2c34',1.1,.9); z.ln(c(14.4),'#3c3444',1.1,.8); z.ln(c(6),'#4c4c60',1.2,.85)
    for i in range(6): t=i*math.pi/3+.3; z.ln([(120.5+7*math.cos(t),77.5+7*math.sin(t)),(120.5+13*math.cos(t),77.5+13*math.sin(t))],'#4c4c60',1.2,.8); z.put(E(120.5+15.6*math.cos(t+.5),77.5+15.6*math.sin(t+.5),1.3,1.3),'#f0c0a8')
    z.put(E(120.5,77.5,3,3),'#68d0f8'); z.put(E(120,77,1.5,1.5),'#ecfcff')
@d(70)
def _(z):
    C=['#24406c','#34608c','#4c88b0','#68a8c8','#94ccdc']; z.ball(125,84,22,14,C,clip=E(125,83,20,10.5)&(yy>74),amb=.42)
    z.ln([(105,75),(112,73),(124,75),(136,73),(144,69)],'#4c3434',1.7,.9); z.ln([(106,73.4),(112,71.4),(124,73.4),(136,71.4)],'#f4d8a8',.9,.6)
    for x in(110,117,125,133,140): z.ln([(x,79),(125+(x-125)*.82,95)],'#2c5080',1.3,.65)
    for x in(113.6,121,129): z.ln([(x,80),(125+(x-125)*.82,93)],'#a4dce8',.8,.45)
@d(71)
def _(z):
    z.inp(E(140,75,9.6,9.6),E(125,80,6,6)); z.ln([(112,74),(124,68),(138,66),(152,70)],'#2c3050',1.6,.85)
    for x in(120,130,140,148): z.ln([(x,74),(x-2,90)],'#343c64',1.2,.6)
@d(72)
def _(z):
    Pp=['#30143c','#54246c','#743c8c','#8c54a4']; z.ball(125.5,73,17,17,['#2c5c20','#4c8c2c','#74b03c','#9ccc4c','#c0e468'],clip=E(125.5,73,15,14.4)|B(114,59,136,68),amb=.46)
    z.ball(110,72,8.6,11,Pp,clip=E(110,72,6.6,9.6,-8),amb=.46); z.ball(140,71,6.6,11,Pp,clip=E(140,71,4.6,9.4,6),amb=.40)
    z.ln([(126,60),(125.5,72),(126,86)],'#3c7c24',1.5,.8); z.ln([(119.4,63),(121,74),(120.6,84)],'#5c9c34',1.2,.6); z.ln([(131.6,63),(130,74),(131,84)],'#4c8c2c',1.2,.6); z.ln([(118,86),(126,88.5),(134,85)],'#34642c',1.4,.85)
@d(76)
def _(z):
    z.inp(E(113.5,42,5,4.4),E(124,42,4.4,4.4),E(119,48,5,3)); [z.put(E(x,y,r,r),c) for x,y,r,c in((112,38,1,'#c8d8ff'),(121,45,1.2,'#ffffff'),(117,34,.9,'#b0a8ff'),(125,37,.9,'#dce8ff'))]; z.ln([(117,64),(117,74),(118,84)],'#1c1c4c',1.4,.7)
@d(77)
def _(z):
    z.ball(116,42,8,10,['#3c2c5c','#6454a0','#9484c8','#c8c0ec'],clip=E(116,42,6.4,8.4),amb=.46); z.ln([(116,35),(116,50)],'#3c2c5c',1.2,.8)
@d(79)
def _(z):
    C=['#6c68a4','#8c88c0','#aca8d8','#c8c4ec','#e4e2fc']; z.inp(E(121,52.5,13.5,16)); z.ball(120,52,16,20,C,clip=E(121,53,13,15.4),amb=.48)
    z.ln([(112,30),(121,44),(121,60),(118,74)],'#7470ac',1.5,.85); z.ln([(113.4,30),(122.4,44),(122.4,59)],'#f0eeff',.8,.55); z.ln([(111,46),(114,58),(110,70)],'#7c78b4',1.2,.7); z.ln([(131,44),(129,58),(133,69)],'#7470ac',1.2,.7)
@d(80)
def _(z):
    C=['#5c3c1c','#94683c','#c49c64','#e4cc94','#fcf0cc']; z.ball(114.7,32,13,18,C,clip=E(114.7,31.5,11.4,15.4),amb=.46)
    z.ln([(114.7,18),(114.7,46)],'#6c4824',1.3,.8); z.ln(spir(114.7,31,7,1.7,1.2),'#6c4824',1.3,.85); z.put(E(114.7,31,1.8,1.8),'#9cc8fc')
def make(k): z=Z(k); Q[k](z); return z.a
# ---------------------------------------------------------------- 4.7: kresba předlohy zůstává, předělané jen to, co zezadu nesedělo
def pak(k):
    def w(f):
        g=Q[k]
        def h(z): g(z); f(z)
        Q[k]=h; return h
    return w
@pak(46)
def _(z):
    # hřbety rukou místo dlaní: klouby, šlachy a nehty
    C=['#6c3420','#8f4c30','#b06c48','#c98a5c','#e0a878']
    for s_ in(1,-1):
        X=lambda x:x if s_>0 else 231-x
        Pm=lambda *p:P(*[(X(x),y) for x,y in p]); L=lambda pts,c,w=1.,al=.9:z.ln([(X(x),y) for x,y in pts],c,w,al)
        hand=Pm((60,113),(66,105.5),(73,105.5),(79,110),(80,117),(76,123),(70,125),(66,122),(62,119)); z.ball(X(70),114.5,13,12,C,clip=hand,amb=.50,lx=-.45)
        thumb=Pm((57,107),(61,105.5),(71,105.5),(74,109),(67,110.6),(58,110)); z.ball(X(65),107.6,10,4.6,C,clip=thumb,amb=.52); L([(60,111),(67,111.6),(73,109.8)],'#7c4028',1.1,.8)
        for x,y in((61.5,117.6),(65.4,121),(69.4,123.2),(73.4,123.6)): L([(x-1.4,y+.4),(x,y-1),(x+1.6,y+.2)],'#7c4028',1.1,.85); L([(x-.6,y-1.9),(x+.8,y-2)],'#ecc090',1,.8)
        for a,b in(((72,112),(65.6,119)),((74,113),(69.6,121)),((76,114),(73.4,121.6))): L([a,b],'#a06040',.9,.5)
        for x,y in((52,121.6),(57.4,128.6),(63.4,132),(71.6,132.6)): L([(x-.6,y),(x+.7,y)],'#f4d4a8',1.3,.9)
@pak(61)
def _(z):
    # klobouk zezadu zakrývá lupeny i temeno: okraj sahá až dolů
    XB=[(63,64),(67,71),(72,75),(80,77),(94,79),(107,79.4),(120,77.4),(130,74),(140,71.6),(150,67.6),(156,63)]
    bx,by=[a for a,_ in XB],[b for _,b in XB]; yb=np.interp(xx[0],bx,by); top=np.interp(xx[0],[63,72,82,96,112,130,150,156],[58,56,53,51,50,50,51,53]); m=(xx>=66)&(xx<=153)&(yy>=top[None])&(yy<=yb[None])&z.m
    t=(yy-top[None])/np.maximum(yb-top,1)[None]; u=(xx-108)/46; C=np.array([hx(c) for c in('#a45cb8','#8c4cac','#74409c','#5c3486','#46286c')]); q=np.clip(t*.92+.16*u*np.sign(u)+.10*np.sin(xx*.7+yy*.4)*.5-.05,0,1)*4; i_=np.clip(np.round(q),0,4).astype(int); z.a[...,:3][m]=C[i_][m]
    z.ln([(a,b+.4) for a,b in XB],'#2c1848',1.7,.95); z.ln([(a,b-1.4) for a,b in XB[1:-1]],'#7c54a8',.9,.7)
    for cx,cy,rx,ry in((80,64,6.4,4.4),(134,60,7,4.6)):
        e=E(cx,cy,rx,ry,-14 if cx<100 else 12); z.put(e&m,'#c87cc8',.9); z.ln([(cx+rx*.62*math.cos(a),cy+ry*.62*math.sin(a)) for a in np.linspace(0,6.3,24)],'#f0b4ec',1.1,.9); z.put(E(cx,cy,1.6,1.2)&m,'#f0b4ec')
    for cx,cy,r in((96,60,2.6),(118,57.6,2.2),(107,68,3.2)): z.put(E(cx,cy,r,r*.8)&m,'#eab0e8',.95)
    z.mul(B(94,79,128,84),(.62,.70,.66))
@pak(65)
def _(z):
    # hruď se svítícím drahokamem ani zbytky masky zezadu nejsou vidět
    z.inp(E(107,87.5,9.4,10.5)); z.inp(B(106,55,109,65),B(133,50,138,60),B(134,79,138,84),grow=0)
    for x,y0,dx,c in((99,78,-2,'#5c5490'),(104,80,1,'#20243c'),(109,79,-1,'#544c86'),(113,82,2,'#20243c')): z.ln([(x,y0),(x+dx,y0+8),(x-dx*.5,y0+17)],c,1.5,.6)
    # hřbety pěstí
    C=['#4c3484','#6c50ac','#8c6ccc','#a88ce4','#c8b4f8']
    for cx,cy,s_ in((67,92,1),(168,94,-1)):
        z.ball(cx,cy,10,10.5,C,clip=E(cx,cy,9.4,9.8),amb=.44)
        for q in range(4): x,y=cx+s_*(-6.4+q*.9),cy-6.4+q*4; z.ln([(x,y+1.8),(x+s_*4.6,y+1.4)],'#4c3484',1,.8); z.ln([(x-.4,y),(x+s_*1.4,y-.2)],'#dccaff',1.2,.85)
        z.ln([(cx+s_*3,cy-6),(cx+s_*1.6,cy),(cx+s_*3,cy+6)],'#7458b4',1,.7)
def pridat(z,m,c='#808080'):
    """rozšíří postavu o oblast m"""
    n=m&~z.m; z.a[...,:3][n]=hx(c); z.a[n,3]=255; z.m=z.a[...,3]>127
def ubrat(z,m): z.a[m]=0; z.m=z.a[...,3]>127
def obrys(z,m,c,vne=True):
    """tmavá linka po okraji oblasti m"""
    e=(nd.binary_dilation(m)&~m) if vne else (m&~nd.binary_erosion(m)); e&=z.m; z.a[...,:3][e]=hx(c)
@pak(33)
def _(z):
    # klidný ohnivý týl: měkký přechod a pár plamínků místo háčků
    z.inp(B(107,72,140,101),B(110,104,133,122)); z.mul(E(121,99,17,6),(.99,.88,.70)); z.mul(E(121,121,14,6),(.98,.88,.72))
    for pts in(((118,64),(114,72),(117,80),(113,88)),((126,66),(129,74),(125,83),(128,90)),((121,60),(122,70),(119,78))): z.ln(pts,'#f89c34',1.7,.62); z.ln([(x+1,y-1) for x,y in pts[:-1]],'#fff0a8',.9,.7)
    for x,y in((114,112),(122,110),(129,113),(118,118),(126,118)): z.ln([(x-2,y),(x,y+2.4),(x+2,y)],'#ec8c2c',1.1,.55)
@pak(58)
def _(z):
    # turban bez dírek, záda s rameny a lopatkami, paže založené vpředu (vidět jen nadloktí a lokty)
    hole=~z.m&(B(126,48,140,62)&(xx<139-(yy-50)*.1)|B(114,78,128,81)); pridat(z,hole,'#8c9ccc'); z.inp(hole,grow=1)
    S=['#46548e','#6374ae','#8496c8','#a3b6dc','#c3d8f0','#e2f0fa']; old=E(121,92,27,14)&(yy>79)&(yy<105.5)
    L=P((104,82),(98,85),(94,92),(92,99),(97,104),(105,103),(109,95),(110,86)); R=P((138,82),(144,85),(148,92),(151,99),(146,104),(137,103),(133,95),(132,86)); T=P((106,80),(136,80),(139,86),(136,95),(131,105),(111,105),(106,95),(103,86)); al=L|R|T
    keep=B(60,60,96,100)&(z.a[...,0].astype(int)>z.a[...,2].astype(int)+6); al&=~keep; pridat(z,al)
    ubrat(z,old&~al&~nd.binary_dilation(al)&(yy>82)&(yy<101)&~keep)
    z.ball(121,91,20,18,S,clip=T&al,amb=.45); z.ball(101,93,11,14,S,clip=L&al,amb=.50); z.ball(141,93,11,14,S,clip=R&al,amb=.40)
    obrys(z,L&al,'#3c4a84'); obrys(z,R&al,'#3c4a84')
    z.ln([(121,84),(120.4,93),(121,104)],'#4c5c98',1.6,.9); z.ln([(122.4,86),(122,95)],'#c8dcf4',.8,.6)
    z.ln([(112,85),(116.4,91),(114.4,98),(110.6,99)],'#5464a0',1.3,.85); z.ln([(131,85),(126.4,91),(128,98),(131.6,99)],'#4c5c98',1.3,.85); z.ln([(110.6,86),(114.6,92),(113,97)],'#d4e6f8',1,.7)
    z.ln([(108,80.6),(114,82.6),(121,83),(128,82.6),(134,80.6)],'#46548e',1.3,.8); z.ln([(110,104.6),(121,106),(132,104.6)],'#3c4a84',1.4,.85)
@pak(59)
def _(z):
    # vlasy s prameny, skutečná záda do V, obloukový límec a pás
    S=['#46548f','#6072b0','#8094c8','#a2b8e0','#c6daf2','#e8f4fc']; G=['#5c3a12','#94641c','#cc9434','#f0c458','#fdeaa0']
    T=P((102,67),(110,63),(125,63),(133,67),(134,73),(131,80),(127,87),(126,95),(109,95),(108,87),(104,80),(101,73)); box=B(103,62,133,95); gold=z.a[...,0].astype(int)>z.a[...,2].astype(int)+10
    ubrat(z,box&~T&(yy>76)&~gold&(xx>102)&(xx<133)&z.m&((xx<109)|(xx>126))); pridat(z,T); z.ball(118,80,17,19,S,clip=T,amb=.46)
    e=T&~nd.binary_erosion(T)&((xx<110)|(xx>125)); z.a[...,:3][e]=hx('#34427c')
    z.ln([(118,70),(117.4,80),(118,94)],'#4a5a98',1.7,.95); z.ln([(119.4,72),(119,84)],'#d4e6f8',.8,.55)
    z.ln([(106,71),(111.6,75),(113.6,81),(110.6,85),(107.4,83)],'#5464a4',1.4,.9); z.ln([(130,71),(124.4,75),(122.4,81),(125.4,85),(128.6,83)],'#4a5a98',1.4,.9); z.ln([(105.6,69.6),(110.6,73.4),(112,79)],'#dcecfa',1,.75); z.ln([(127.6,70),(124,73.4)],'#b8cdec',1,.7)
    z.ln([(110,89),(113.4,93)],'#6072b0',1.1,.7); z.ln([(125.6,89),(122.4,93)],'#5464a4',1.1,.7)
    c=P((102,61),(108,64),(118,65.6),(128,64),(134,61),(134,66),(128,69.6),(118,71.4),(108,69.6),(102,66)); pridat(z,c); z.ball(118,66,18,7,G,clip=c,amb=.52); obrys(z,c,'#4c2f10'); [z.put(E(x,y,1.3,1.3),'#8cd8f8') for x,y in((110,67.4),(118,68.6),(126,67.4))]
    b=P((106,93),(118,95.4),(131,93),(131,98.6),(118,101.6),(106,98.6)); pridat(z,b); z.inp(B(105,99,132,103)&~b,grow=0); z.ball(118,97,15,6.4,G,clip=b,amb=.52); obrys(z,b,'#4c2f10'); z.put(E(118,98.4,2.2,2),'#8cd8f8'); z.put(E(117.4,97.6,.9,.9),'#ffffff')
    H=P((110,46),(113,38),(118,33),(123,38),(126,46),(127,54),(126,60),(123.6,57),(121.4,62.4),(118.6,58.4),(116,63),(113.6,58),(111,61.4),(109,54)); pridat(z,H); z.ball(118,48,10,16,S,clip=H,amb=.54); obrys(z,H,'#34427c')
    for pts,c_ in((((118,34),(116,45),(116.4,58)),'#5464a4'),(((114,40),(112,50),(113.4,57)),'#6072b0'),(((121,37),(122.6,48),(121.4,60)),'#5464a4'),(((124,44),(125,52),(124,57)),'#4a5a98')): z.ln(pts,c_,1.3,.85)
    for pts in(((116.6,38),(114.4,48),(114.8,56)),((119.6,37),(119.6,49),(119,56))): z.ln(pts,'#e8f4fc',1,.7)
@pak(64)
def _(z):
    # levý rukáv zezadu zakrývá ruku, z lemu koukají jen drápy
    K=['#26263f','#36374f','#474a66','#5c5f7c','#75779a']; M=P((82,86),(92,84),(104,90),(117,95),(120,104),(119,110),(114.6,107),(111,113),(106.6,108),(102,113),(97.6,108.4),(93,113.4),(88.6,108.6),(84,112.6),(81,104),(83,95)); pridat(z,M&(yy<111)); z.ball(98,95,26,26,K,clip=M&z.m,amb=.52)
    for a,b in(((92,86),(89,107)),((100,90),(97.6,107)),((108,93),(106.6,107)),((115,96),(114.4,106))): z.ln([a,((a[0]+b[0])/2+1.4,(a[1]+b[1])/2),b],'#26263f',1.5,.9); z.ln([(a[0]+2,a[1]+1),((a[0]+b[0])/2+3.4,(a[1]+b[1])/2),(b[0]+2.4,b[1]-1)],'#77799c',1,.7)
    e=M&~nd.binary_erosion(M)&(yy>104); z.a[...,:3][e&z.m]=hx('#1c1c30'); z.ln([(84,87),(94,85.6),(106,91),(118,96)],'#26263f',1.5,.8)
@pak(79)
def _(z):
    # plášť je na zádech zavřený, žádný výstřih s drahokamem
    C=['#5c5894','#7a76b4','#9c98d0','#bcb8e6','#dad8f8']; zl=(z.a[...,0].astype(int)>z.a[...,2].astype(int)+12)&(z.a[...,3]>127); ring=nd.binary_dilation(zl&((yy>86+(xx-100)*.55)|(yy>104)),iterations=1)
    V=P((103,72),(136,72),(134,84),(136,96),(140,110),(112,110),(101,100),(104,86)); V&=~ring&(yy<103+(xx-104)*.30); pridat(z,V); z.ball(120,88,24,26,C,clip=V,amb=.50)
    for pts,c_,w in((((112,76),(109,88),(107,99)),'#66629e',1.5),(((120,80),(120,92),(121,104)),'#5c5894',1.7),(((128,77),(131,90),(134,106)),'#66629e',1.5)): z.ln([p for p in pts],c_,w,.85)
    for pts in(((114.4,77),(111.6,88),(110,97)),((122,81),(122.4,92),(123.6,103)),((130,79),(133,91))): z.ln(pts,'#e4e2fc',1,.6)
    z.ln([(102,71),(110,77),(120,80),(130,77.6),(137,71.6)],'#54508c',1.5,.8)
    # ring zpět navrch
    g=raw(79); z.a[...,:3][ring]=g[...,:3][ring]
    z.rec(B(134,82,150,110)&~ring,['#6c68a8','#8884c0','#a8a4d8'],cond=lambda c:(c[...,2]>c[...,0]*1.35)&(c.sum(2)<330)); z.rec(B(78,72,90,86)&~ring,['#6c68a8','#8884c0','#a8a4d8'],cond=lambda c:(c[...,2]>c[...,0]*1.35)&(c.sum(2)<330))
# ---------------------------------------------------------------- 4.7: hlavy zezadu malované do původní kresby (startéři, Taya a Kimi)
_V=None
class ZV(Z):
    """základ = větší podoba z předlohy (psi) nebo zrcadlená předloha"""
    def __init__(s,k,src=None):
        global _V
        if _V is None: _V=dict(np.load('src/psi_zezadu.npz'))
        s.k=k; s.a=_V[str(k)].copy() if str(k) in _V else src if src is not None else raw(k,0)[:,::-1].copy() if k in FLIP else raw(k); s.m=s.a[...,3]>127; s.core=nd.binary_erosion(s.m)
def skala(z,*ms,n=5,lo=6,hi=96):
    """škála barev srsti z jiného místa téže postavy"""
    m=np.zeros_like(z.m)
    for q in ms: m|=q
    m&=z.core; c=z.a[...,:3][m].astype(float); L=c@np.array([.3,.59,.11]); o=np.argsort(L); c=c[o]; k=len(c); return [c[max(0,int(k*p)-k//24-1):int(k*p)+k//24+2].mean(0) for p in np.linspace(lo/100,hi/100,n)]
def H_(c): return '#%02x%02x%02x'%tuple(int(min(255,max(0,round(v)))) for v in c)
def rampa(z,*ms,q=.5,stin=(.70,.88,.92),svet=(1.10,1.09,1.02),n=6,sil=1.):
    """šestistupňová škála kolem střední barvy srsti: tmavší sytější, světlejší teplejší"""
    m=np.zeros_like(z.m)
    for p in ms: m|=p
    m&=z.core; c=z.a[...,:3][m].astype(float); L=c@np.array([.3,.59,.11]); o=np.argsort(L); k=int(len(c)*q); b=c[o][max(0,k-8):k+9].mean(0); f=np.array([-3,-2,-1,0,1,2][:n],float)*sil; out=[]
    for e in f:
        g=np.array(stin)*np.array([.80,.74,.78])**0 if e<0 else np.array(svet)
        tm=np.array([.86,.74,.68]) if b[0]>b[1]*1.12 and b[0]>b[2] else np.array([.72,.83,.80]) if b[1]>b[2] else np.array([.70,.80,.89])
        out.append(np.clip((b*tm**(-e) if e<0 else b+(np.array([255,250,232.])-b)*np.array([.20,.20,.13])*e) if b[0]>b[1]*1.02 and b[0]>b[2] else np.array(svet)**e*b+(0 if e<=0 else 5*e),0,255))
    return [H_(c) for c in out]
def pramen(z,L,cx,cy,T,l=4.6,al=.40):
    """krátké prameny srsti směrem od temene (cx,cy)"""
    for x,y in L[::2]:
        d=np.array([x-cx,(y-cy)],float); d/=np.hypot(*d)+1e-6; d=d*np.array([.75,1])+np.array([0,.35]); d/=np.hypot(*d); n=np.array([-d[1],d[0]]); a=np.array([x,y],float); e=a+d*l
        z.ln([tuple(a-n*1.5),tuple(e)],T[1],1.25,al); z.ln([tuple(a+n*1.6),tuple(e)],T[1],1.25,al); z.ln([tuple(a-n*.5-d*.6),tuple(e-d*1.9)],T[4],1.1,al*.85)
def brada(z,pts,T,st=3.,c=None):
    """linka pod hlavou a stín na krku"""
    X=[p[0] for p in pts]; Y=[p[1] for p in pts]; yl=np.interp(xx[0],X,Y,left=-1,right=-1); m=(yl[None]>0)&(yy>yl[None])&(yy<yl[None]+st+1.2*np.sin(xx*.8))&z.core; z.mul(m,(.80,.76,.80)); z.ln(pts,c or T[0],1.5,.95)
_R=np.random.RandomState(7); _NS=_R.rand(64,64)
def sum2(u,v):
    i,j=np.floor(u).astype(int),np.floor(v).astype(int); f,g=u-i,v-j; f=f*f*(3-2*f); g=g*g*(3-2*g); N=lambda a,b:_NS[a%64,b%64]; return (N(i,j)*(1-f)+N(i+1,j)*f)*(1-g)+(N(i,j+1)*(1-f)+N(i+1,j+1)*f)*g
def tyl(z,m,cx,cy,rx,ry,C,amb=.52,vir=(0,-.55),k=.22,lx=-.40,ly=-.62,husto=9.,sila=1.):
    """zátylek: vypouklá srst rozbíhající se z temene, škála C od tmavé po světlou"""
    m=m&z.m; C=np.array([np.array(hx(c) if isinstance(c,str) else c,float) for c in C]); u,v=(xx-cx)/rx,(yy-cy)/ry; w=np.sqrt(np.clip(1-u*u-v*v,0,1)); px,py=cx+vir[0]*rx,cy+vir[1]*ry; th=np.arctan2(yy-py,xx-px); r=np.hypot(xx-px,yy-py); n=sum2(th*husto+r*.05+31,r*.16+7)-.5; n2=sum2(th*husto*2.1+11,r*.3+3)-.5
    t=np.clip(amb+(u*lx+v*ly)*.46+(w-.6)*.30+sila*(n*k+n2*k*.5),0,1); q=np.clip(np.round(t*(len(C)-1)),0,len(C)-1).astype(int); z.a[...,:3][m]=C[q][m]; return z
def chomac(z,L,tm,sv,al=.8):
    """krátké chomáčky srsti: (x,y,směr dx,délka)"""
    for x,y,d,l in L: z.ln([(x-2.2,y-1),(x+d*.4,y+l),(x+2.4,y-.6)],tm,1.1,al); z.ln([(x-1.4,y-1.6),(x+d*.4-.2,y+l-1.8)],sv,.9,al*.8)
def usi(z,*L,C=None,tip=None):
    """vnitřek ucha zmizí, zůstane hřbet ucha"""
    for p in L:
        m=P(*p)&z.core; ys,xs=np.where(m); y0,y1=ys.min(),ys.max(); t=(yy-y0)/max(1,y1-y0); u=(xx-xs.min())/max(1,xs.max()-xs.min()); D=np.array([np.array(hx(c) if isinstance(c,str) else c,float) for c in C]); q=np.clip(np.round((.30+.45*t-.35*np.abs(u-.4)+(sum2(xx*.4+5,yy*.22)-.5)*.35)*(len(D)-1)+.6),0,len(D)-1).astype(int); z.a[...,:3][m]=D[q][m]
        if tip is not None: e=m&(t<.42+.22*(sum2(xx*.45,yy*.1)-.5)); z.a[...,:3][e]=hx(tip)
N={}
def dd(k):
    def f(g): N[k]=g; return g
    return f
@dd(0)
def _(z):
    T=rampa(z,B(112,84,120,110),B(100,114,140,126),q=.55); hl=P((108,92),(120,79),(140,76),(156,79),(162.5,90),(161,102),(153,111),(140,115.4),(124,114),(113,107),(108,100)); tyl(z,hl&z.core,134,92,31,24,T,amb=.50,k=.08)
    lem=np.interp(xx[0],[103,108,118,132,146,156,162],[92,95.5,98.4,99.6,98.4,95.6,91]); br=np.interp(xx[0],[103,110,122,134,146,156,163],[93,85,79.6,77.4,77.6,79.4,86]); m=(yy>=br[None]-2.5)&(yy<=lem[None])&(xx>=106)&(xx<=162.5)&z.m
    X=rampa(z,B(118,62,158,74),q=.55); tyl(z,m,134,78,36,30,X,amb=.50,k=.05); w=(yy>=br[None]-2.5)&(yy<=lem[None]-2)
    q=Z.__new__(Z); q.a=z.a.copy(); q.m=m&w
    for i in range(-3,13):
        x=100+i*7.6; q.ln([(x,76),(x+3,84),(x+8,92),(x+15,100)],X[0],1.2,.72); q.ln([(x+6,76),(x+2,84),(x-3,92),(x-10,100)],X[0],1.2,.72); q.ln([(x+1.6,77),(x+4.4,84)],X[5],.9,.35)
    z.a[m&w]=q.a[m&w]
    L=[(x,float(np.interp(x,xx[0],lem))) for x in range(107,163,3)]; z.ln([(a,b-1.4) for a,b in L],X[4],2.3,.95); z.ln([(a,b-2.6) for a,b in L],X[1],1.,.8); z.ln([(a,b+.6) for a,b in L],'#2c1c10',1.4,1); z.mul((yy>lem[None]+1)&(yy<lem[None]+4.6)&hl&z.core,(.78,.82,.78))
    for x,y in((122,107),(134,109),(146,107)): z.ln([(x-3,y),(x,y+2.6),(x+3,y)],T[1],1.3,.7)
    z.ln([(113,107),(124,114),(140,115.4),(153,111)],T[0],1.3,.8)
@dd(3)
def _(z):
    T=rampa(z,B(100,102,122,118),B(114,64,146,74),q=.5); usi(z,((97,50),(107,57),(116,63),(119,70),(116,78),(108,79),(100,71),(96,60)),((149,58),(156,51),(163,48),(163,66),(158,77),(151,75),(146,66)),C=T[1:5],tip='#74301c')
    f=P((103,86),(108,76),(118,66),(131,60),(146,62),(156,74),(163,86),(161,95),(150,102),(138,104.6),(122,103),(110,98))&z.core; tyl(z,f,132,80,31,26,T,amb=.54,k=.10)
    z.rec(P((114,103),(148,102),(149,112),(144,127),(130,128),(121,119)),T[1:4]); z.put(E(115.5,130,2.6,2.6)&(z.a[...,2]>120),'#7c2c1c'); brada(z,[(110,98),(122,103.4),(138,105),(150,102)],T,4.5,'#7c2c14')
    pramen(z,[(118,78),(131,70),(145,78),(124,87),(138,87),(112,89),(152,89),(131,95),(119,97),(144,97)],132,62,T,5)
    z.ln([(119,72),(116,79),(109,80)],T[0],1.3,.8); z.ln([(147,69),(151,76),(157,78)],T[0],1.3,.8)
def ryba(z,cx,cy):
    T=rampa(z,B(cx-24,cy-14,cx-12,cy-2),q=.5); f=E(cx,cy,28.4,23.4)&z.core&(yy>cy-21.5); f|=(z.a[...,0]>z.a[...,2])&B(cx-32,cy-2,cx+34,cy+18)&z.core; tyl(z,f,cx,cy-2,30,26,T,amb=.55,k=.03)
    r=P((cx-2,cy-23),(cx+8,cy-20),(cx+7.6,cy-6),(cx+4,cy+7),(cx+.5,cy+14),(cx-1.4,cy+4),(cx-3.4,cy-8)); z.ball(cx+2,cy-6,9,22,[T[0],T[2],T[4],T[5]],clip=r&z.m,amb=.55); z.ln([(cx+8,cy-19),(cx+7.6,cy-6),(cx+4,cy+7),(cx+.5,cy+14)],T[0],1.6,.95); z.ln([(cx-2.4,cy-20),(cx-3.4,cy-8),(cx-1.4,cy+4),(cx+.5,cy+14)],T[0],1.3,.8)
    for a in(-15,-9,-3,3): z.ln([(cx+0,cy+a),(cx+5.6-max(0,a)*.4,cy+a+3)],T[1],1.1,.85)
    for x,y,q in((-16,-7,2.8),(-11,2,1.8),(-18,4,1.5),(15,-5,2.4),(19,3,1.7),(13,6,1.4),(-9,-13,1.6)): z.put(E(cx+x,cy+y,q,q*.75),T[5],.9)
    return T
@dd(6)
def _(z): T=ryba(z,132,95); z.rec(E(127,125,14,9),T[1:4]); brada(z,[(112,111),(122,117),(134,119),(146,116),(154,110)],T,3.6)
@dd(21)
def _(z): T=ryba(z,124,98); z.rec(E(121,125,14,9),T[1:4]); brada(z,[(104,114),(114,119),(126,121),(138,117),(146,111)],T,3.6)
@dd(15)
def _(z):
    T=rampa(z,B(108,84,118,108),B(118,76,146,84),q=.6); f=P((108,92),(115,82),(127,78),(137,80),(148,80),(155,89),(158,99),(152,109),(141,115),(126,115),(113,108),(107,100))&z.core; tyl(z,f,132,92,28,25,T,amb=.55,k=.12)
    pramen(z,[(120,86),(132,81),(144,86),(114,95),(126,93),(139,93),(151,97),(120,103),(133,102),(146,105)],133,74,T,5.4); z.ln([(113,108.6),(126,115.6),(141,115.6),(152,109.6)],'#1c4424',1.3,.75)
@dd(18)
def _(z):
    T=rampa(z,B(94,106,118,124),B(106,84,118,92),q=.45); usi(z,((101,76),(108,71.6),(115,77),(115,88),(107,91),(101,84)),((148,75),(155,71.6),(159.4,80),(157,90),(150,90),(146,82)),C=T[1:5])
    f=P((105,98),(111,86),(122,81),(140,79),(152,87),(159,97),(158,106),(148,114),(134,117),(120,114),(109,107))&z.core; tyl(z,f,132,94,28,24,T,amb=.55,k=.08); z.rec(P((112,113),(148,112),(144,125),(134,131),(121,130)),T[1:4]); z.rec(E(105,125,7,5),T[0:3]); brada(z,[(109,107),(120,114),(134,117.4),(148,114.4),(158,106)],T,4.2,'#6c1814')
    F=['#d8481c','#f47c20','#fcb030','#ffe468'] # hříva pokračuje po zátylku
    for q,(w_,b_,y_) in enumerate(((11.5,111,72),(8.4,105,73),(5.4,99,72),(3,92,70))):
        L=[(132-w_,y_)]+[(132-w_*(1-t)**.8-(1.5 if i%2 else -.6)*(1-t),y_+(b_-y_)*t) for i,t in enumerate(np.linspace(.14,.86,6))]+[(133,b_)]+[(134+w_*t**.8+(1.5 if i%2 else -.6)*t,b_-(b_-y_)*t) for i,t in enumerate(np.linspace(.14,.86,6))]+[(134+w_*.8,y_)]
        z.put(P(*L)&z.m&(yy>74+q*.5),F[q],1)
    pramen(z,[(116,92),(151,92),(113,102),(122,106),(146,106),(154,101)],133,76,T,4.8); z.ln([(115,77),(116,86),(108,91.6)],T[0],1.3,.8); z.ln([(146.6,77),(147,87),(152,91)],T[0],1.3,.8)
@dd(16)
def _(z):
    T=rampa(z,B(88,76,116,96),B(136,62,150,68),q=.55); usi(z,((110,40),(118,43),(127,52),(132,59),(128,66),(119,66),(112,54)),((170,40),(175,42),(176,58),(170,66),(163,58)),C=T[1:5])
    f=P((127,72),(134,62),(140,50),(152,47.4),(165,50),(171,63),(176,76),(174.6,88),(166,97),(154,100),(140,98),(129,91),(124,82))&z.core&(yy>49+np.abs(xx-152)*.12); tyl(z,f,150,72,27,29,T,amb=.55,k=.10)
    z.ln([(139,52),(145,50),(152,49),(160,50),(166,52.6)],'#1c4420',1.4,.9); pramen(z,[(140,62),(152,57),(164,63),(134,74),(146,71),(158,71),(169,77),(139,85),(152,83),(164,88)],152,46,T,5.4)
    z.ln([(129,91),(140,98.6),(154,100.4),(166,97)],'#1c4420',1.3,.85); z.ln([(132,58),(127,66),(119,67)],T[0],1.2,.8); z.ln([(163,57),(168,66)],T[0],1.2,.7)
def siba(z,f,c,r,T,us,amb=.55,tip=None,k=.09):
    """zátylek šiby: ryšavá srst, hřbety uší"""
    if us: usi(z,*us,C=T[1:5],tip=tip)
    tyl(z,f&z.core,*c,*r,T,amb=amb,k=k)
@dd(86)
def _(z):
    T=rampa(z,B(112,48,140,56),B(98,96,112,122),q=.5); f=P((103,75),(107,60),(113,49),(122,44),(138,44),(149,50),(156,60),(160,72),(159,80),(150,88),(138,92),(122,90),(109,84))
    siba(z,f,(131,66),(31,28),T,(((107,41),(113,42),(119,48),(117,55),(110,58),(106,52)),((143,50),(149,42),(154,41),(154,55),(149,57))))
    z.rec(P((112,93),(152,88),(152,104),(147,114),(140,122),(128,122),(124,112),(116,103)),T[1:5]); z.rec(P((114,95),(152,91),(150,110),(138,122),(126,120),(116,107)),T[1:5],lo=90,hi=250)
    K=['#a85c68','#dc8c98','#f8c0c4','#fff0ec']; z.ln([(109,86),(118,91.6),(128,94.6),(140,94.6),(151,88.6)],K[0],6.4,1); z.ln([(109,86),(118,91.4),(128,94.2),(140,94.2),(151,88.2)],K[1],4.6,1); z.ln([(110,85),(118,90),(128,93),(140,93),(150,87.4)],K[2],1.8,1)
    for s_ in(1,-1):
        q=P((130,97),(131,97),(130+s_*8,111),(130+s_*2.6,112)); z.ball(130+s_*4,103,6,10,K,clip=q,amb=.5); obrys(z,q&z.m,'#843c48',0); q=P((130,94),(130+s_*4,89),(130+s_*13,87),(130+s_*15,95),(130+s_*12.6,102),(130+s_*4,99)); z.ball(130+s_*8,94,9,8,K,clip=q,amb=.60); obrys(z,q&z.m,'#843c48',0); z.ln([(130+s_*3,94.6),(130+s_*8.6,93.6)],K[1],1.2,.9)
    q=E(130,95,4,4.2); z.ball(130,95,4,4,K,clip=q,amb=.65); obrys(z,q,'#843c48',0); pramen(z,[(118,59),(131,53),(144,59),(112,70),(124,68),(138,68),(151,71),(118,80),(131,79),(145,80)],131,40,T,5)
@dd(89)
def _(z):
    T=rampa(z,B(112,54,124,66),B(130,48,150,54),B(84,84,112,104),q=.5); f=P((109,73),(113,58),(119,49),(130,45),(147,45),(157,53),(162,64),(166,73),(163,82),(154,88),(142,92),(126,90),(113,83))
    siba(z,f,(137,67),(31,27),T,(((113,42),(120,42),(127,50),(123,58),(115,58)),((148,51),(155,43),(161,41),(161,56),(156,56)))); z.rec(P((116,97),(152,96),(151,109),(138,116),(125,115),(118,107)),T[1:5],lo=90,hi=250)
    pramen(z,[(124,59),(137,53),(150,59),(118,70),(130,68),(144,68),(157,71),(124,80),(137,79),(151,80)],138,40,T,5); z.ln([(113,83.4),(126,90.4),(142,92.4),(154,88.4)],'#4c1c10',1.2,.9)
@dd(87)
def _(z):
    T=rampa(z,B(134,30,150,36),B(78,70,120,92),q=.5); f=P((120,45),(123,34),(133,28),(152,27),(161,34),(166,42),(168,50),(167,59),(161,66),(150,69),(134,66),(123,60))
    kv=nd.binary_dilation((B(114,27,131,45)|B(158,22,172,39))&(z.a[...,2]>118)&(z.a[...,0].astype(int)>z.a[...,1]+28)&(z.a[...,2].astype(int)>z.a[...,1]-14),iterations=1); f&=~nd.binary_closing(kv,iterations=2)
    siba(z,f,(144,44),(25,24),T,None); z.rec(P((130,66),(161,64),(160,86),(155,97),(144,103),(133,100),(131,85)),T[1:5],lo=110,hi=250); brada(z,[(123,60),(134,66.4),(150,69.4),(161,66)],T,4)
    pramen(z,[(132,38),(144,33),(156,39),(126,49),(138,46),(151,47),(161,51),(132,56),(145,56),(155,58),(140,76),(151,74),(146,86),(154,86),(138,90)],145,18,T,5)
@dd(90)
def _(z):
    T=rampa(z,B(76,62,96,96),B(126,32,140,38),B(124,42,132,50),q=.5); f=P((123,46),(129,34),(140,28),(160,27),(171,34),(176,44),(178,51),(173,60),(162,66),(148,68),(134,63),(125,57))
    siba(z,f,(150,44),(28,24),T,(((129,11),(134,12),(141,20),(142,28),(134,31),(128,24)),((165,17),(172,13),(175,20),(174,31),(167,29))),tip='#4a241c'); z.rec(P((131,76),(166,75),(165,89),(156,97),(144,100),(133,93)),T[1:5],lo=80,hi=240)
    for x,y,a,b in((138,41,3.2,1.7),(150,36,2.6,1.5),(162,42,3.2,1.7),(145,51,3,1.6),(157,53,3,1.6),(131,50,2.4,1.4),(151,60,2.6,1.4)): z.put(E(x,y,a,b,-18 if x<150 else 18),'#50302c',.85)
    pramen(z,[(132,42),(144,43),(156,46),(168,48),(138,57),(163,58),(140,84),(152,82),(160,86)],150,16,T,5)
@dd(88)
def _(z):
    T=rampa(z,B(150,28,164,35),B(100,72,130,80),q=.5); f=P((135,46),(140,37),(148,28),(158,26.4),(167,28),(172,35),(174,43),(174,48),(170,52),(162,55),(151,54),(142,51))
    siba(z,f,(156,39),(20,17),T,(((141,21),(145,21),(149.6,28),(148,34),(141,34)),((165,26),(170,21),(172,30),(168,31))),k=.07); z.rec(P((141,52),(171,51),(171,63),(160,67),(150,65)),T[1:5],lo=120,hi=250); z.ln([(142,51),(151,54.4),(162,55.4),(170,52.6)],'#9c6c4c',1.3,.85)
    pramen(z,[(147,38),(156,33),(165,38),(142,46),(152,46),(160,46),(169,47)],156,18,T,4); z.ln(spir(156,41,5,1.5,.9,.4),T[5],1.3,.8)
@dd(74)
def _(z):
    # hrudní pláty zmizí: záda s lopatkami a hřebenem, hlava zůstává z profilu k soupeři
    L=z.a[...,:3].astype(float)@np.array([.3,.59,.11]); T=['#1c2c4c','#2c4066','#40587e','#587294','#7890ac','#a0b4c8']; m=(P((121,56),(130,59),(148,61),(146,72),(143,85),(134,89),(125,86),(121,74))|P((119,88),(128,86),(143,88),(140,99),(135,109),(123,115.5),(114,115),(121,104)))&z.core&~((z.a[...,2]>215)&(xx<122))
    tyl(z,m&(yy<87),134,70,17,20,T,amb=.50,k=.05); tyl(z,m&(yy>=87),130,99,15,18,T,amb=.44,k=.05); z.ln([(123,86),(130,88.6),(142,86.4)],T[0],1.3,.8)
    for a in(((128,62),(125,70),(127,79)),((141,64),(144.6,71),(141,80))): z.ln(a,T[0],1.5,.8)
    z.ln([(126.6,63),(123.6,70)],T[5],1.1,.7); z.ln([(139.6,65),(143,71)],T[4],1,.6)
    for x,y,r in((134.6,60,3.2),(134.6,66,3.6),(134.2,72.4,3.6),(133.6,79,3.4),(132.6,85.4,3.2),(131.6,92,3.4),(130,98.6,3.2),(128,105,3),(125,110.6,2.6)): q=P((x-r*.75,y-1.2),(x,y-r*.7),(x+r*.75,y-1.2),(x+r*.3,y+r*.75),(x,y+r*1.05),(x-r*.3,y+r*.75)); z.ball(x,y,r,r,['#3c78a0','#6cb0cc','#a8e4f0','#e4fcff'],clip=q&z.core,amb=.6); obrys(z,q,'#1c2c4c')
@dd(91)
def _(z): pass
@dd(19)
def _(z): pass
def makeN(k,src=None): z=ZV(k,src); N[k](z); return z.a
if __name__=='__main__' and sys.argv[1]=='v':
    ks=[int(k) for k in sys.argv[4:]] or sorted(Q); z=int(sys.argv[3]); L=[]
    for k in ks:
        a=raw(k) if k not in FLIP else raw(k,0)[:,::-1]; b=make(k) if k in Q else a
        for c in(a,b): ys,xs=np.where(c[...,3]>0); I=Image.fromarray(c[ys.min():ys.max()+1,xs.min():xs.max()+1]); I=I.resize((I.width*z,I.height*z),0); G=Image.new('RGB',(I.width+8,I.height+8),(150,170,150)); G.paste(I,(4,4),I); L.append(G)
    pack(L,sys.argv[2])
for _k in(72,)+((77,) if sys.argv[1]=='save' else ()): Q.pop(_k,None)   # mají skutečný 3D model v sculpt/zada4.py
if __name__=='__main__' and sys.argv[1]=='save':
    o=dict(np.load('src/over.npz'))
    for k in Q: o[f'{k}_1']=make(k)
    for k in N: o[f'{k}_1']=makeN(k)
    np.savez_compressed('src/over.npz',**o); print('uloženo',len(Q)+len(N))
