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
if __name__=='__main__' and sys.argv[1]=='v':
    ks=[int(k) for k in sys.argv[4:]] or sorted(Q); z=int(sys.argv[3]); L=[]
    for k in ks:
        a=raw(k) if k not in FLIP else raw(k,0)[:,::-1]; b=make(k) if k in Q else a
        for c in(a,b): ys,xs=np.where(c[...,3]>0); I=Image.fromarray(c[ys.min():ys.max()+1,xs.min():xs.max()+1]); I=I.resize((I.width*z,I.height*z),0); G=Image.new('RGB',(I.width+8,I.height+8),(150,170,150)); G.paste(I,(4,4),I); L.append(G)
    pack(L,sys.argv[2])
for _k in(33,38,39,46,57,58,59,61,62,64,65,72,76,77,79) if sys.argv[1]=='save' else(33,38,39,46,57,58,59,61,62,64,65,72,76,79): Q.pop(_k,None)   # mají skutečný 3D model v sculpt/zada4.py
if __name__=='__main__' and sys.argv[1]=='save':
    o=dict(np.load('src/over.npz'))
    for k in Q: o[f'{k}_1']=make(k)
    np.savez_compressed('src/over.npz',**o); print('uloženo',len(Q))
