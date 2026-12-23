"""Verze 4.4: pozadí soubojů 0–14 překreslená ve dvojnásobné hustotě (480×320), 15 a 16 převzatá. Atlas 4×5."""
import numpy as np, math, sys
from PIL import Image,ImageDraw
from scipy import ndimage as ndi
W,H=480,320; yy,xx=np.mgrid[:H,:W].astype(float); hx=lambda s:np.array([int(s[i:i+2],16) for i in(1,3,5)],float)
B4=np.array([[0,8,2,10],[12,4,14,6],[3,11,1,9],[15,7,13,5]])/16.-.47; DI=np.tile(B4,(80,120))
def grad(t,cols,n=None,di=.8):
    C=np.array([hx(c) for c in cols]); m=len(C)-1; v=np.clip(t,0,1)*m
    if n: v=np.round(v*n/m+DI[:v.shape[0],:v.shape[1]]*di)*m/n
    v=np.clip(v,0,m); i=np.minimum(v.astype(int),m-1); f=(v-i)[...,None]; return C[i]*(1-f)+C[i+1]*f
def noise(seed,sy,sx,h=H,w=W): n=ndi.gaussian_filter(np.random.RandomState(seed).rand(h,w),(sy,sx),mode='wrap'); return (n-n.min())/(n.max()-n.min())
def fbm(seed,sy,sx): return (noise(seed,sy,sx)*.55+noise(seed+1,sy/2,sx/2)*.28+noise(seed+2,max(.5,sy/4),max(.5,sx/4))*.17)
def ell(cx,cy,rx,ry): return ((xx-cx)/rx)**2+((yy-cy)/ry)**2
def line1(seed,s): n=ndi.gaussian_filter1d(np.random.RandomState(seed).rand(W),s,mode='wrap'); return (n-n.min())/(n.max()-n.min())
def put(o,k,c,a=1.): c=hx(c) if isinstance(c,str) else c; o[k]=o[k]*(1-a)+(c[k] if getattr(c,'ndim',1)==3 else c)*a
def mountains(o,y0,amp,seed,s,cols,snow=None,base=None,sharp=1.):
    """hřeben: osvětlené a stinné stěny podle lomeného hřebene"""
    rn=np.random.RandomState(seed); px=[-40]; 
    while px[-1]<W+60: px.append(px[-1]+rn.uniform(s*.5,s*1.4))
    pk=[y0-amp*rn.uniform(.35,1) if i%2 else y0-amp*rn.uniform(0,.28) for i in range(len(px))]; ln=np.interp(np.arange(W),px,pk)+(line1(seed+1,2.2)-.5)*amp*.16*sharp+(line1(seed+2,.8)-.5)*3
    R=ln[None,:]; k=yy>R; top=np.array([pk[i] for i in range(len(px))]); xi=np.arange(W); sd=np.zeros(W)
    ix=np.searchsorted(px,xi); left=np.array([1. if (i%2==1) else -1. for i in ix]) # stoupá = osvětlená strana (světlo zleva)
    n=fbm(seed+5,7,4); d=(yy-R)/max(amp,1); L=.56+.24*left[None,:]*np.clip(1.15-d,0,1)+(n-.5)*.75-d*.25+.10*np.sign(np.sin((xx*.8+yy*1.1)*.11+n*7)); c=grad(np.clip(L,0,1),cols,7,.7); o[k]=c[k]
    if snow: sn=k&((yy-R)<(amp*.30)*(.35+1.1*n)+4)&(R<y0-amp*.32); cc=grad(np.clip(L+.15,0,1),snow,6,.6); o[sn]=cc[sn]
    if base: m=k; t=np.clip((yy-(y0-amp*.25))/(amp*.7),0,1)[...,None]*.75; o[m]=(o*(1-t)+hx(base)*t)[m]
    return ln
def conifer(o,x,yb,h,cols,snow=None,lean=0):
    n=max(3,int(h/7)); 
    for i in range(n):
        t=i/n; w=(h*.27)*(1-t*.86); y1=yb-h*.08-h*.9*t; y0=y1-h*.9/n*1.75
        for y in range(int(y0),int(y1)+1):
            if not 0<=y<H: continue
            q=max(0.,(y-y0)/max(1,(y1-y0))); hw=w*q**.85*(1+.18*math.sin(y*2.1+x)); a,b=int(x-hw+lean*t),int(x+hw+lean*t)
            for X in range(max(0,a),min(W,b+1)):
                u=(X-(x+lean*t))/(hw+.5); s=.60-u*.42-q*.34+((X*7+y*13)%5-2)*.05; j=int(np.clip(s*len(cols),0,len(cols)-1)); c=cols[j]
                if snow and q<.42 and u<.45 and (X*3+y*5)%7<5: c=snow[0 if u<0 else 1]
                o[y,X]=hx(c)
    for y in range(int(yb-h*.1),int(yb)+1):
        if 0<=y<H: o[y,max(0,int(x-h*.03)):max(0,int(x+h*.03)+1)]=hx('#3c2818')
def crown(o,cx,cy,rx,ry,cols,seed,n=70,sc=1.,dark=.25):
    """koruna z listových trsů, každý má světlou horní stranu"""
    rn=np.random.RandomState(seed); L=[]
    for i in range(n): a=rn.uniform(0,math.tau); q=math.sqrt(rn.uniform(0,1)); L.append((cx+math.cos(a)*rx*q*.86,cy+math.sin(a)*ry*q*.86))
    L.sort(key=lambda p:p[1]-(p[0]-cx)*.25)
    L=sorted(L,key=lambda p:-p[1])
    for x,y in L:
        r=rn.uniform(5.5,9.5)*sc; g=.62-(x-cx)/rx*.26-(y-cy)/ry*.34; x0,x1,y0,y1=int(max(0,x-r-1)),int(min(W,x+r+2)),int(max(0,y-r-1)),int(min(H,y+r+2))
        if x1<=x0 or y1<=y0: continue
        sx,sy=xx[y0:y1,x0:x1],yy[y0:y1,x0:x1]; d=np.hypot(sx-x,(sy-y)*1.15)+((sx*5+sy*3)%4-1.5)*.55; k=d<r; s=g+(-(sx-x)*.35-(sy-y)*.75)/r*.34-dark*(d>r*.86); c=grad(np.clip(s,0,1),cols,len(cols)*1,.35 if 0 else 0.0); o[y0:y1,x0:x1][k]=c[k]
def trunk(o,x,y0,y1,w,cols=('#3c2414','#5c3c20','#84582c','#ac7c44')):
    for y in range(int(max(0,y0)),int(min(H,y1))): q=(y-y0)/(y1-y0); hw=w*(.62+.5*q**3); a,b=int(x-hw),int(x+hw); [o.__setitem__((y,X),hx(cols[int(np.clip((1-(X-a)/max(1,b-a))*3.4+((X+y//3)%3-1)*.5,0,3))])) for X in range(max(0,a),min(W,b+1))]
def cumulus(o,cx,cy,s,seed,cols,n=26,k0=None):
    rn=np.random.RandomState(seed); P=[]
    for i in range(n): u=rn.uniform(-1,1); P.append((cx+u*s*2.2,cy-rn.uniform(0,1)*s*.95*(1-u*u)**.8,s*rn.uniform(.26,.52)*(1-abs(u)*.55)))
    M=np.zeros((H,W),bool); S=np.zeros((H,W))-9
    for x,y,r in P: d=np.hypot(xx-x,yy-y); k=d<r; v=(-(xx-x)*.45-(yy-y)*.85)/r*.36+.62-(y-cy+s*.5)/s*.10; S=np.where(k&(v>S),v,S); M|=k
    M&=yy<cy+s*.10; S-=np.clip((yy-(cy-s*.24))/(s*.4),0,1)*.42; k=M if k0 is None else M&k0; c=grad(np.clip(S,0,1),cols,6,.6); o[k]=c[k]
def ground(o,y0,cols,seed,sc=1.,warp=1.):
    dp=np.clip((yy-y0)/(H-y0),0,1); u=(xx-240)/(.16+dp)*.12; v=np.log(.05+dp)*26; n=ndi.map_coordinates(noise(seed,2.6,3.6),[np.mod(v*6*sc,H-1),np.mod(u*3*sc+900,W-1)],order=1,mode='wrap'); n2=ndi.map_coordinates(noise(seed+1,9,12),[np.mod(v*5,H-1),np.mod(u*3+600,W-1)],order=1,mode='wrap'); k=yy>=y0; c=grad(np.clip(.30+dp*.42+(n-.5)*.42*warp+(n2-.5)*.5,0,1),cols,9,.7); o[k]=c[k]; return dp
def tufts(o,y0,n,seed,cols,h=1.,skip=None):
    rn=np.random.RandomState(seed); L=sorted((y0+(H-y0)*rn.uniform(0,1)**1.5,rn.uniform(-8,W+8)) for _ in range(n))
    for y,x in L:
        d=(y-y0)/(H-y0); m=int(3+d*4); hh=(2+d*15)*h
        if skip is not None and skip(x,y): continue
        for i in range(m):
            a=(i-(m-1)/2)*.30+rn.uniform(-.12,.12); L_=hh*rn.uniform(.6,1); c=cols[int(rn.randint(len(cols)))] if i else cols[-1]
            for q in range(int(L_)+1): X=int(x+math.sin(a)*q*.9+i-m/2); Y=int(y-q); 
            for q in range(int(L_)+1):
                X=int(x+math.sin(a)*q*.9+(i-m/2)*(1-q/max(L_,1)*.2)); Y=int(y-q)
                if 0<=X<W and 0<=Y<H: o[Y,X]=hx(c)
def flowers(o,y0,n,seed,cols,mid='#fff0a0',stem='#3c8c3c',skip=None,big=1.):
    rn=np.random.RandomState(seed); L=sorted((y0+(H-y0)*rn.uniform(.02,1)**1.3,rn.uniform(0,W)) for _ in range(n))
    for y,x in L:
        if skip is not None and skip(x,y): continue
        d=(y-y0)/(H-y0); r=(.9+d*3.0)*big; h=2+d*11; c=hx(cols[rn.randint(len(cols))]); X,Y=int(x),int(y)
        for q in range(int(h)): 
            if 0<=Y-q<H and 0<=X<W: o[Y-q,X]=hx(stem)
        cy=Y-h; k=np.zeros((H,W),bool); y0_,y1_,x0_,x1_=int(max(0,cy-r*2)),int(min(H,cy+r*2+1)),int(max(0,X-r*2)),int(min(W,X+r*2+1))
        if y1_<=y0_ or x1_<=x0_: continue
        sx,sy=xx[y0_:y1_,x0_:x1_]-X,yy[y0_:y1_,x0_:x1_]-cy; a=np.arctan2(sy,sx); q=np.hypot(sx,sy*1.25); k=q<r*(1.0+.45*np.cos(a*5)); s=o[y0_:y1_,x0_:x1_]; s[k]=c; s[k&(sy<-r*.1)&(sx<0)]=np.minimum(255,c*1.0+34); s[q<r*.36]=hx(mid)
def plat(o,cx,cy,rx,ry,top,rim,side,seed=3,tex=.5,h=9,edge=None):
    """vyvýšený kruh, na kterém Milmoni stojí"""
    e=ell(cx,cy,rx,ry); sh=ell(cx+3,cy+h+5,rx*1.05,ry*1.18); o[sh<1]*=.66
    for i in range(h,0,-1): k=ell(cx,cy+i,rx,ry)<1; t=i/h; c=grad(np.clip(.75-t*.6+noise(seed+9,1,2)*.5-.25+(cx-xx)/rx*.16,0,1),side,6,.6); o[k]=c[k]
    k=e<1; n=noise(seed,1.6,3.4); c=grad(np.clip(.60-(yy-cy)/ry*.16+(n-.5)*tex*1.6+(cx-xx)/rx*.10,0,1),top,8,.7); o[k]=c[k]; q=np.sqrt(e); r_=(q<1)&(q>.955-.012*n); put(o,r_,rim); 
    if edge: r_=(np.abs(q-.80)<.012); put(o,r_,edge,.75)
def pl2(o,**k): plat(o,364,138,112,22,**k); k2=dict(k); k2['seed']=k.get('seed',3)+20; k2['h']=12; plat(o,116,238,128,26,**k2)
onp=lambda x,y,m=1.05:((x-364)/112/m)**2+((y-138)/25/m)**2<1 or ((x-116)/128/m)**2+((y-242)/31/m)**2<1
def rays(o,x,y,c,n,a,sp=.5,seed=1,y1=260):
    an=np.arctan2(yy-y,xx-x); d=np.hypot(xx-x,yy-y); rn=np.random.RandomState(seed); m=np.zeros((H,W))
    for i in range(n): t=rn.uniform(.12,3.02); w=rn.uniform(.02,.06)*sp*2; m=np.maximum(m,np.clip(1-np.abs(an-t)/w,0,1))
    m=m*np.clip(1-d/360,0,1)*(yy<y1)*a; m=np.round(m*7+DI*.9)/7; m=np.clip(m,0,1)[...,None]; o[:]=o*(1-m)+hx(c)*m
def glowd(o,x,y,r,c,a,st=6): d=np.hypot(xx-x,yy-y)/r; m=np.clip(1-d,0,1)**1.3*a; m=np.clip(np.round(m*st*1.6+DI*.9)/(st*1.6),0,1)[...,None]; o[:]=o*(1-m)+hx(c)*m
def haze(o,y,h,c,a): m=np.exp(-((yy-y)/h)**2)*a; m=np.clip(np.round(m*9+DI*.9)/9,0,1)[...,None]; o[:]=o*(1-m)+hx(c)*m
def vig(o,a=.24): m=np.clip((np.hypot((xx-240)/330,(yy-130)/250)-.55)*1.5,0,1)*a; o*= (1-m)[...,None]
def grass_plat(o,seed,cols,flow=None):
    rn=np.random.RandomState(seed)
    for cx,cy,rx,ry in((364,138,112,22),(116,238,128,26)):
        for i in range(90): a=rn.uniform(0,math.tau); q=rn.uniform(.80,1.0); x,y=cx+rx*q*math.cos(a),cy+ry*q*math.sin(a); L=rn.randint(3,7) if cy<200 else rn.randint(4,10); [o.__setitem__((int(np.clip(y-j,0,H-1)),int(np.clip(x+(j*.35 if i%2 else -j*.3),0,W-1))),hx(cols[(i+j)%len(cols)])) for j in range(L)]
# ------------------------------------------------------------------ čtyři sezóny
def meadow(s):
    P=[dict(sk=['#5cb4e8','#90d4f4','#c8ecf8','#fff0f4'],cl=['#b8a8d0','#d8c8e4','#f4e4f0','#fff8fa','#ffffff'],m1=['#6c84b0','#88a4c8','#b0c8dc','#d8e4ec'],h1=['#3c8c5c','#54a864','#7cc474','#a8dc88'],h2=['#2c7c48','#44984c','#68b850','#98d860'],g=['#a4e468','#7ccc50','#58ac44','#3c8c3c','#2c7038'],tf=['#2c7c34','#4ca43c','#84d050','#b8f070'],tr=['#8c3060','#c4588c','#f088b4','#ffb4d0','#ffdcea','#fff4f8'],fl=['#ffffff','#ffb0d0','#f078b0','#ffe470'],pt=['#4c9c3c','#68b84c','#8cd460','#b4ec7c'],rim='#e4ffa8',sd=['#3c2818','#6c4828','#9c7040','#c89c60'],sun=(120,34,'#fff8d8')),
       dict(sk=['#2c84d8','#5cb0ec','#a0daf8','#f0fcff'],cl=['#8cb0d8','#b8d4ec','#e0f0fc','#ffffff','#ffffff'],m1=['#3c6ca4','#5c90c4','#8cb8dc','#c0dcf0'],h1=['#1c6c48','#2c8c4c','#4cac50','#84cc60'],h2=['#145c34','#207c38','#40a03c','#78c84c'],g=['#a8e048','#74c438','#4ca434','#2c8430','#1c682c'],tf=['#1c6c28','#38942c','#70c038','#b0e850'],tr=['#0c4424','#1c6c2c','#349438','#5cb844','#90dc58','#ccf888'],fl=['#ffd838','#ffb020','#ffffff','#ff6848'],pt=['#388c30','#50a838','#74c848','#a4e868'],rim='#dcff90',sd=['#4c2c14','#7c5024','#ac7c3c','#d8ac60'],sun=(360,30,'#fffce0')),
       dict(sk=['#c87058','#e8a070','#f8cc94','#fff0cc'],cl=['#a86c70','#cc9080','#ecbc98','#fce4c0','#fff8e4'],m1=['#8c5c70','#a87c80','#c8a094','#e4c8ac'],h1=['#8c3c20','#b45c24','#d48430','#f0b04c'],h2=['#742c1c','#a44c1c','#cc7828','#f0a840'],g=['#f0c468','#dca048','#c07c34','#9c5c2c','#7c4424'],tf=['#8c4c20','#b87028','#e0a040','#f8d068'],tr=['#5c1c14','#94301c','#cc5020','#f08030','#fcb450','#ffe490'],fl=['#e85828','#f8b038','#c83828','#ffe078'],pt=['#b46c2c','#cc8838','#e4a84c','#f8cc70'],rim='#fff0b0',sd=['#3c2014','#64381c','#8c5c30','#b88c50'],sun=(96,50,'#fff4d0')),
       dict(sk=['#6c98cc','#9cc0e4','#ccdff2','#fff0ec'],cl=['#94a4cc','#b8c8e4','#dce6f4','#f6faff','#ffffff'],m1=['#7c94c0','#9cb4d8','#c4d8ec','#ecf4fc'],h1=['#6c8cb4','#98b8d4','#c8dcec','#f0f8ff'],h2=['#7c9cc4','#a8c4e0','#d4e6f4','#f8fcff'],g=['#ffffff','#eef6fe','#d4e4f6','#b4cce8','#94b0d8'],tf=['#7c94b8','#a0b8d4','#d0e0f0','#ffffff'],tr=['#2c4c5c','#44707c','#7ca4b4','#b8d4e4','#e4f2fc','#ffffff'],fl=['#c83040','#e85060'],pt=['#c4d8ee','#dceafa','#f0f8ff','#ffffff'],rim='#ffffff',sd=['#4c5c84','#7088b0','#98b4d4','#c4d8ec'],sun=(330,40,'#fffaf0'))][s]
    o=grad(yy/112,P['sk'],14); SX,SY,SC=P['sun']; glowd(o,SX,SY,110,SC,.7); k=np.hypot(xx-SX,yy-SY)<13; put(o,k,SC)
    for i,(cx,cy,z) in enumerate(((60,64,24),(210,52,30),(330,70,22),(440,48,28),(-10,40,20))): cumulus(o,cx+s*37%60,cy,z,40+i+s*9,P['cl'])
    mountains(o,112,52,11+s*3,66,P['m1'],['#c8d8ec','#e8f2fa','#ffffff'] if s in(1,3,0) else None,base=P['sk'][2])
    haze(o,108,12,P['sk'][3],.45)
    # dvě vrstvy lesnatých kopců
    for y0,amp,sd,cs in((116,18,21+s,P['h1']),(126,14,31+s,P['h2'])):
        r=y0-amp*line1(sd,26)-3*line1(sd+1,3.4)-2*line1(sd+4,1.2); k=(yy>r[None,:])&(yy<y0+30); n=fbm(sd+2,2.2,3); c=grad(np.clip(.62-(yy-r[None,:])/26+(n-.5)*1.1,0,1),cs,6,.6); o[k]=c[k]
    ground(o,122,P['g'],51+s)
    # potok s odleskem
    if s!=3 or 1:
        cen=lambda y:250+70*np.sin((y-122)*.020+1.2)-(y-122)*.55; dp=(yy-122)/198; wd=2+dp*30; q=(xx-cen(yy))/wd; k=(np.abs(q)<1)&(yy>124); n=noise(61+s,.8,7); w=grad(np.clip(.5+q*.14+(n-.5)*1.1,0,1),(['#3c84c0','#5cace0','#94d8f4','#e0f8ff'] if s!=3 else ['#a4cce4','#c4e2f2','#e0f2fa','#ffffff']) if s!=2 else ['#5c6c94','#8c94a8','#d4b09c','#ffe8c8'],6,.7); o[k]=w[k]; b=(np.abs(np.abs(q)-1.06)<.10)&(yy>126); put(o,b,P['g'][3 if s!=3 else 4],.7)
    # stromy po stranách: kmen, koruna
    if s==3: [conifer(o,x,y,h,['#16323c','#24505a','#3c747c','#6ca0a8'],['#ffffff','#d4e4f4']) for x,y,h in((20,150,96),(62,140,70),(-6,170,120),(92,134,44),(470,150,104),(432,136,64),(498,176,130),(408,130,40),(118,131,30),(384,129,28))]
    else:
        for i,(x,y,w,rx,ry) in enumerate(((18,150,7,52,40),(-14,176,9,58,52),(92,134,3.4,26,20),(466,146,7,50,40),(500,180,9,56,54),(404,130,3,22,18))): trunk(o,x,y-ry*1.1,y,w); crown(o,x,y-ry*1.55,rx,ry,P['tr'],70+i+s*10,int(26+rx*1.7),.75+rx/90)
    tufts(o,128,170,81+s,P['tf'],.8 if s!=3 else .55,lambda x,y:onp(x,y)); 
    if s!=3: flowers(o,132,64,91+s,P['fl'],skip=lambda x,y:onp(x,y,1.1))
    pl2(o,top=P['pt'],rim=P['rim'],side=P['sd'],seed=5+s,tex=.55); grass_plat(o,101+s,P['tf'][1:])
    if s==3:
        rn=np.random.RandomState(4)
        for i in range(60): x,y=rn.randint(0,W),rn.randint(130,H); o[y,x]=255; (i%5==0) and [o.__setitem__((min(H-1,max(0,y+b)),min(W-1,max(0,x+a))),hx('#ffffff')) for a,b in((1,0),(-1,0),(0,1),(0,-1))]
    if s==0:
        rn=np.random.RandomState(8)
        for i in range(70): x,y=rn.randint(0,W-3),rn.randint(20,H-3); put(o,(np.abs(xx-x)+np.abs(yy-y)*1.6)<2.0,['#ffc4dc','#ffffff','#ff98c0'][i%3])
    if s==2:
        rn=np.random.RandomState(8)
        for i in range(90): x,y=rn.randint(0,W-3),rn.randint(126,H-3); put(o,(np.abs(xx-x)*.7+np.abs(yy-y))<1.6+y/200,P['fl'][i%4])
    rays(o,SX,SY,SC,7,.30,.7,3+s,230); vig(o,.20); return o
# ------------------------------------------------------------------ aréna
def arena():
    o=grad(yy/124,['#0c1030','#1c2458','#34408c','#5464b4'],14); n=fbm(5,5,7)
    for i in range(7):
        x=i*76-4; k=(np.abs(xx-x-14)<17)&(yy<124); c=grad(np.clip(.95-np.abs(xx-x-8)/22+(np.sin((xx-x)*1.25)*.12),0,1),['#141c48','#2c3c80','#5468b8','#a0b4e8'],7,.5); o[k]=c[k]; k=(np.abs(xx-x-14)<22)&((yy<9)|((yy>114)&(yy<124))); put(o,k,'#e8b848'); k=(np.abs(xx-x-14)<22)&((yy<3)|((yy>114)&(yy<117))); put(o,k,'#fff0a0')
        if i<6: # prapory mezi sloupy
            cx=x+52; c0=['#d83c5c','#3c9cd8','#e8a830','#58b860','#9c58d0','#e87038'][i]; k=(np.abs(xx-cx)<15)&(yy>12)&(yy<84-np.abs(xx-cx)*.9+0); w=np.sin(xx*.5+yy*.06)*.18; b=hx(c0); o[k]=(b*(.82+w)[...,None])[k]; k2=k&(np.abs(np.abs(xx-cx)-12.5)<1); put(o,k2,'#fff0b0'); d=np.hypot(xx-cx,yy-44); put(o,(d<9)&(d>6.6),'#fff8e0'); put(o,d<3,'#fff8e0'); put(o,k&(yy<15),'#7c4c1c')
    for x in(110,240,370): rays(o,x,-10,'#e8f0ff',2,.26,2.2,x,226)
    # diváci
    rn=np.random.RandomState(7)
    for r_ in range(3):
        for i in range(74): x=i*6.7+rn.uniform(-2,2)+r_*3; y=97+r_*8+rn.uniform(-1.5,1.5); c=['#e8a888','#c87858','#ffd4b0','#8c5440'][rn.randint(4)]; k=np.hypot(xx-x,yy-y)<2.8; put(o,k,c); put(o,(np.hypot(xx-x,yy-y+1.8)<2.8)&(yy<y-.6),['#402818','#1c1428','#c87830','#e0c060','#6c2c50'][rn.randint(5)]); put(o,(np.abs(xx-x)<3.6)&(yy>y+2.4)&(yy<y+8),['#d84860','#4888d8','#58b070','#e8b040','#a868d0','#e8e8f0'][rn.randint(6)])
    put(o,(yy>=118)&(yy<126),'#c89030'); put(o,(yy>=118)&(yy<120),'#fff0a0'); put(o,(yy>=124)&(yy<126),'#6c4414')
    dp=np.clip((yy-126)/194,0,1); u=(xx-240)/(.20+dp); v=1/(.16+dp); ch=(np.floor(u/62)+np.floor(v*4.2))%2; b=grad(np.clip(.25+dp*.55+(n-.5)*.35+ch*.16,0,1),['#7c90dc','#5c70c4','#4454a4','#2c3c80','#1c2860'],10,.7); k=yy>=126; o[k]=b[k]; g=(np.abs(u/62-np.round(u/62))<.018/(.3+dp))|(np.abs(v*4.2-np.round(v*4.2))<.03); put(o,k&g,'#1c2458',.6)
    rf=np.exp(-(((xx-xx.round(-1)*0-240)%76-38)/9)**2)*np.clip(1-dp*1.5,0,1)*.28*k; rf=(np.round(rf*20+DI)/20).clip(0,1)[...,None]; o[:]=o*(1-rf)+hx('#c8d8ff')*rf
    d=np.sqrt(ell(240,196,196,60)); put(o,np.abs(d-1)<.014,'#fff0a0'); put(o,np.abs(d-.93)<.008,'#e8b848')
    pl2(o,top=['#2c4c9c','#4068bc','#5c88d8','#8cb0f0'],rim='#fff0a0',side=['#5c3c10','#a07020','#e0b040','#fff0a0'],seed=9,tex=.25,edge='#ffe890'); vig(o,.3); return o
# ------------------------------------------------------------------ krystalová jeskyně
def crystals(o,x,y,s,cols,seed,n=6):
    rn=np.random.RandomState(seed); im=Image.fromarray(np.clip(o,0,255).astype(np.uint8)); d=ImageDraw.Draw(im)
    for i in sorted(range(n),key=lambda i:-abs(i-n/2)): a=(i-(n-1)/2)*.30+rn.uniform(-.1,.1); L=s*rn.uniform(.6,1.1)*(1-abs(i-(n-1)/2)/n*.7); w=s*.13*rn.uniform(.8,1.3); ux,uy=math.sin(a),-math.cos(a); px,py=-uy,ux; b=(x+(i-(n-1)/2)*s*.10,y); t=(b[0]+ux*L,b[1]+uy*L); q=(b[0]+ux*L*.78,b[1]+uy*L*.78); A_=[(b[0]-px*w,b[1]-py*w),(q[0]-px*w,q[1]-py*w),t,(q[0]+px*w,q[1]+py*w),(b[0]+px*w,b[1]+py*w)]; f=lambda c:tuple(int(v) for v in hx(c)); d.polygon(A_,fill=f(cols[1])); d.polygon([A_[0],A_[1],t,(q[0]-px*w*.2,q[1]-py*w*.2),(b[0]-px*w*.2,b[1]-py*w*.2)],fill=f(cols[2])); d.polygon([A_[1],t,(q[0]-px*w*.2,q[1]-py*w*.2)],fill=f(cols[3])); d.line([*A_,A_[0]],fill=f(cols[0])); d.line([(b[0]-px*w*.6,b[1]-py*w*.6),(q[0]-px*w*.6,q[1]-py*w*.6)],fill=(255,255,255))
    o[:]=np.array(im)
def cave():
    n=fbm(3,9,9); o=grad(np.clip(.5-np.hypot((xx-250)/330,(yy-76)/130)*.6+(n-.5)*.5,0,1),['#0c0a1c','#1c1838','#34305c','#544c84','#7c70ac'],10)
    # vrstvy skal: strop se stalaktity, zadní stěna
    for y0,amp,sd,cs,s in((52,46,5,['#1c1834','#2c2850','#443c70','#645894'],10),(30,44,8,['#100e22','#1c1a38','#302c54','#4c4478'],7)):
        r=y0*.35+amp*line1(sd,s)**1.6+7*line1(sd+1,2)+amp*.6*(np.abs(np.arange(W)-240)/240)**2; k=yy<r[None,:]; c=grad(np.clip(.35+(yy-r[None,:]+30)/60+(fbm(sd+3,3,4)-.5)*.8,0,1),cs,7,.6); o[k]=c[k]; e=k&(yy>r[None,:]-1.6); put(o,e,cs[3])
    r=126-22*line1(15,16)-6*line1(16,3); k=(yy>r[None,:])&(yy<140); c=grad(np.clip(.8-(yy-r[None,:])/30+(fbm(17,3,4)-.5)*.9,0,1),['#141028','#241f44','#3c3464','#5c5088'],7,.6); o[k]=c[k]
    for x,y,s,cs,sd in((60,122,52,['#0c3c5c','#1c8cb8','#58d8f0','#c8fcff'],1),(150,120,30,['#3c1464','#8838c8','#c480ff','#f0d8ff'],2),(430,124,60,['#3c1464','#8838c8','#c480ff','#f0d8ff'],3),(300,118,26,['#0c3c5c','#1c8cb8','#58d8f0','#c8fcff'],4),(476,132,44,['#0c3c5c','#1c8cb8','#58d8f0','#c8fcff'],5),(10,134,58,['#5c1450','#c03898','#ff80d0','#ffe0f4'],6),(232,117,20,['#5c1450','#c03898','#ff80d0','#ffe0f4'],7)): glowd(o,x,y-s*.5,s*1.7,cs[2],.42); crystals(o,x,y,s,cs,sd)
    ground(o,126,['#8478b0','#685c98','#4c447c','#342e5c','#201c3c'],41,1.2,1.3)
    # jezírko odráží krystaly
    q=ell(300,196,120,22); w=noise(43,.8,8); k=q<1+.12*(w-.5); c=grad(np.clip(.2+w*.9,0,1),['#0c1c40','#1c4878','#3c98c0','#a0f0ff'],7,.7); o[k]=c[k]; put(o,(np.abs(np.sqrt(q)-1)<.02)&(w>.3),'#a898e0')
    for x,y,s,cs,sd in((470,232,54,['#0c3c5c','#1c8cb8','#58d8f0','#c8fcff'],11),(300,300,40,['#3c1464','#8838c8','#c480ff','#f0d8ff'],12),(438,310,70,['#5c1450','#c03898','#ff80d0','#ffe0f4'],13)): glowd(o,x,y-s*.5,s*1.4,cs[2],.35); crystals(o,x,y,s,cs,sd,7)
    pl2(o,top=['#4c4480','#645a9c','#8478bc','#b0a4e0'],rim='#d8ccff',side=['#141028','#2c2650','#4c4478','#7468a4'],seed=12,tex=.6); rays(o,250,-20,'#c8d8ff',4,.26,1.2,5,230); vig(o,.36); return o
# ------------------------------------------------------------------ pobřeží
def beach():
    o=grad(yy/92,['#1c78d0','#4cacec','#98dcf8','#fff4dc'],14); glowd(o,392,30,120,'#fff8d0',.75); put(o,np.hypot(xx-392,yy-30)<13,'#fffce8')
    for i,(cx,cy,z) in enumerate(((70,60,30),(210,44,24),(300,72,26),(455,74,22),(140,86,14),(0,84,20))): cumulus(o,cx,cy,z,140+i,['#8cb4dc','#bcd8f0','#e4f2fc','#ffffff','#ffffff'])
    mountains(o,96,26,53,40,['#3c7c94','#58a4a8','#88c8b8','#c0e8d0'],base='#a0dcf0'); k=(yy>=93)&(yy<200); wt=grad((yy-93)/110,['#1c70b8','#2c94d4','#44bce4','#7ce0ec'],14); o[k]=wt[k]; w=noise(55,.75,10)
    for y in range(94,205): a=(y-94)/110; s=w[y]>.72-.06*a; o[y][s]=o[y][s]*.5+hx('#d8f8ff')*.5; s=w[y]<.26; o[y][s]*=.88; l=(np.abs(xx[y]-392)<8+a*46)&(w[y]>.50); o[y][l]=o[y][l]*.35+hx('#fffce0')*.65
    # písek, pěna
    r=182+10*np.sin(np.arange(W)*.020+1)+5*np.sin(np.arange(W)*.061); k=yy>r[None,:]; dp=np.clip((yy-180)/140,0,1); n=fbm(57,2,4); s=grad(np.clip(.2+dp*.5+(n-.5)*.6,0,1),['#fff0c0','#f8dc9c','#ecc47c','#d4a45c','#b88444'],9,.7); o[k]=s[k]; wet=k&(yy<r[None,:]+13+4*noise(58,1,9)); o[wet]=o[wet]*.72+hx('#9c8c6c')*.28
    for d,c,a in((0,'#ffffff',1),(-5,'#d8f8ff',.8),(-15,'#c0f0fc',.6)): q=np.abs(yy-(r[None,:]+d+4*(noise(59+abs(d),1,7)-.5)))<(2.6 if d==0 else 1.4); put(o,q&(noise(63,1,3)>.22),c,a)
    # palmy
    im=Image.fromarray(np.clip(o,0,255).astype(np.uint8)); d=ImageDraw.Draw(im); f=lambda c:tuple(int(v) for v in hx(c))
    for x,y,h,s in((26,216,150,1),(-6,226,120,1),(462,200,118,-1)):
        P=[(x+s*(t/20)**2*34,y-h*t/20) for t in range(21)]
        for i in range(20): w=7-i*.18; (x0,y0),(x1,y1)=P[i],P[i+1]; d.polygon([(x0-w,y0),(x0+w,y0),(x1+w*.9,y1),(x1-w*.9,y1)],fill=f('#8c5c34' if i%2 else '#a87444')); d.line([(x0-w,y0),(x0-w*.2,y0)],fill=f('#dcb078'),width=2)
        tx,ty=P[-1]
        for j,a in enumerate((-2.9,-2.4,-1.9,-1.3,-.75,-.25,.25,3.0)):
            L=62-abs(j-3.5)*2; Q=[(tx+math.cos(a)*L*t/12,ty+math.sin(a)*L*t/12+(t/12)**2*42) for t in range(13)]
            for i in range(12): (x0,y0),(x1,y1)=Q[i],Q[i+1]; lw=11*math.sin(math.pi*(i+1.6)/14); d.polygon([(x0,y0),(x1,y1),(x1-2,y1+lw)],fill=f('#1c6c34' if (i+j)%2 else '#2c8c3c')); d.polygon([(x0,y0),(x1,y1),(x1+1,y1-lw*.45)],fill=f('#6cc44c' if j<4 else '#4cac44')); d.line([(x0,y0),(x1,y1)],fill=f('#b8ec70'))
        for a,b in((-5,5),(5,7),(0,10)): d.ellipse((tx+a-5,ty+b-5,tx+a+5,ty+b+5),fill=f('#6c3c1c')); d.ellipse((tx+a-3,ty+b-4,tx+a,ty+b-1),fill=f('#c88c54'))
    # mušle a hvězdice
    for x,y,c in((300,286,'#ff8c68'),(230,220,'#ffb0c0'),(438,262,'#ff7c58'),(330,232,'#ffd0b0')):
        d.polygon([(x+math.cos(i*math.pi/5-1.57)*(8 if i%2==0 else 3.4),y+math.sin(i*math.pi/5-1.57)*(6 if i%2==0 else 2.6)) for i in range(10)],fill=f(c),outline=f('#a84830'))
    o=np.array(im).astype(float); pl2(o,top=['#e8c480','#f4d898','#fce8b4','#fff8d8'],rim='#ffffff',side=['#a07840','#c89c5c','#e4c080','#f8dca4'],seed=15,tex=.4); vig(o,.16); return o
# ------------------------------------------------------------------ chrám zatmění
def temple():
    n=fbm(7,6,6); o=grad(np.clip(yy/130+(n-.5)*.2,0,1),['#120818','#26102c','#421c44','#5c2c58'],12)
    # velké okno se zatměním
    glowd(o,240,58,150,'#ff9858',.5); d=np.hypot(xx-240,yy-58); a=np.arctan2(yy-58,xx-240); k=d<50; gl=grad(np.clip((np.sin(a*12)*.5+.5)*.5+d/110,0,1),['#c83048','#f07848','#ffc860','#8c3c98'],8,.4); o[k]=gl[k]; put(o,k&(np.abs(np.sin(a*6))<.07),'#2c1020'); put(o,np.abs(d-50)<3.4,'#e8b040'); put(o,np.abs(d-50)<1.2,'#fff0a0'); put(o,np.abs(d-33)<1.4,'#2c1020'); put(o,d<24,'#ffe8a0'); put(o,np.hypot(xx-243,yy-56)<21,'#180818')
    for i,x in enumerate((26,104,376,454)):
        k=(np.abs(xx-x)<20)&(yy<132); c=grad(np.clip(.9-np.abs(xx-x+7)/27+np.sin((xx-x)*1.1)*.13+(n-.5)*.25,0,1),['#1c0c24','#3c2044','#6c4470','#b088a8'],8,.6); o[k]=c[k]; put(o,(np.abs(xx-x)<26)&((yy<10)|((yy>120)&(yy<132))),'#8c5c78'); put(o,(np.abs(xx-x)<26)&((yy<3)|((yy>120)&(yy<123))),'#d8a8b8')
        fx,fy=x,66; glowd(o,fx,fy,46,'#ffb050',.6); put(o,(np.abs(xx-fx)<5)&(yy>fy+4)&(yy<fy+20),'#c89038'); 
        for q,c in((9,'#e84818'),(6.4,'#ff9828'),(3.6,'#fff0a0')): put(o,ell(fx+math.sin(i)*1.4,fy-q*.4,q*.66,q*1.5)<1,c)
    put(o,(yy>=126)&(yy<134),'#a87030'); put(o,(yy>=126)&(yy<128),'#ffe090')
    dp=np.clip((yy-134)/186,0,1); u=(xx-240)/(.2+dp); v=1/(.16+dp); k=yy>=134; ch=(np.floor(u/70)+np.floor(v*3.6))%2; b=grad(np.clip(.3+dp*.5+(n-.5)*.5+ch*.10,0,1),['#8c5880','#6c3c68','#4c284c','#301834','#1c0c20'],10,.7); o[k]=b[k]; g=(np.abs(u/70-np.round(u/70))<.016/(.3+dp))|(np.abs(v*3.6-np.round(v*3.6))<.03); put(o,k&g,'#1c0c20',.7)
    q=np.abs(xx-240)<(24+dp*70); m=k&q; o[m]=o[m]*.3+hx('#8c1c38')*.7*(.8+.4*n[m])[...,None]; put(o,k&(np.abs(np.abs(xx-240)-(24+dp*70))<1.4+dp*2),'#f0b848')
    m=np.clip(1-np.hypot((xx-240)/150,(yy-184)/74),0,1)*.42*k; m=(np.round(m*12+DI*.9)/12).clip(0,1)[...,None]; o=o*(1-m)+hx('#ff9860')*m
    pl2(o,top=['#5c1c3c','#7c2c50','#a4446c','#cc7090'],rim='#ffd070',side=['#2c0c1c','#5c2038','#8c3c54','#c07080'],seed=18,tex=.4,edge='#ffc060'); vig(o,.4); return o
# ------------------------------------------------------------------ vrchol nad mraky
def summit():
    o=grad(yy/128,['#080c30','#141c58','#2c3c90','#6c74c0','#d8a8c8'],16); rn=np.random.RandomState(3); o[(rn.rand(H,W)<.010)&(yy<96)]=hx('#e8ecff'); o[(rn.rand(H,W)<.0022)&(yy<90)]=hx('#fff4c0'); b=np.exp(-((xx*.5+yy*1.2-150)/30)**2)*fbm(9,8,10); m=np.clip(b*1.5-.3,0,.7)[...,None]*(yy<110)[...,None]; o=o*(1-m)+hx('#a8a0f0')*m
    for i in range(9): x,y=rn.randint(8,470),rn.randint(6,80); [o.__setitem__((max(0,y+q),x+p),hx('#ffffff')) for p,q in((0,0),(1,0),(-1,0),(0,1),(0,-1),(2,0),(-2,0),(0,2),(0,-2))]
    glowd(o,96,36,80,'#fff0c8',.6); k=(np.hypot(xx-96,yy-36)<19)&~(np.hypot(xx-104,yy-32)<16); put(o,k,'#fff8d8')
    mountains(o,130,70,63,74,['#1c2c64','#34508c','#5c80b8','#94b4dc'],['#8ca8dc','#c8dcf4','#ffffff'],base='#9c98cc'); mountains(o,136,38,73,46,['#24346c','#3c5890','#7094c4','#b0cce8'],['#a0b8e4','#dcE8f8'.lower(),'#ffffff'],base='#c0a8d0')
    # moře mraků
    for y0,sd,sz in((126,3,20),(136,5,26),(150,8,30)):
        for i in range(9): cumulus(o,i*62-10+sd*9%40,y0+(i%3)*4,sz,300+sd*10+i,['#8088c4','#a8acdc','#d0ccec','#f4ecfa','#ffffff'],14)
    ground(o,146,['#ffffff','#e4ecfc','#bccdf0','#94a8dc','#6c80c0'],65,1,1.2); 
    for x,y,h in((10,196,80),(470,190,70),(444,176,44),(40,182,50)): conifer(o,x,y,h,['#12264c','#1c3c64','#34607c','#5c8ca0'],['#f8fcff','#b8cce8'])
    for x,y,s,sd in((250,176,20,1),(420,268,34,2),(290,298,30,3)): crystals(o,x,y,s,['#2c4c9c','#5c90dc','#a0d0ff','#f0fcff'],sd,5)
    pl2(o,top=['#7c88cc','#98a8e0','#c0ccf4','#ecf0ff'],rim='#fff4c0',side=['#2c3874','#4c5c9c','#7c90cc','#b4c4ec'],seed=21,tex=.4,edge='#ffe8a0'); vig(o,.26); return o
# ------------------------------------------------------------------ sopka
def volcano():
    n=fbm(13,9,12); o=grad(np.clip(yy/122+(n-.5)*.35,0,1),['#180610','#480c18','#98241c','#e8602c','#ffb860'],14)
    for y0,t,c,a in((26,.55,'#30101c',.7),(50,.58,'#5c1c20',.6),(74,.62,'#8c3424',.5)): m=(fbm(int(y0),4,18)+DI*.05>t)&(np.abs(yy-y0)<18); put(o,m,c,a)
    glowd(o,338,34,110,'#ffc050',.7)
    # hlavní sopka
    x=np.arange(W); r=np.where(np.abs(x-338)<17,40+3*np.sin(x),np.where(x<338,40+(338-17-x)*.62*(1-.0009*(321-x)),40+(x-355)*.58)); r=r+5*line1(14,2)+7*line1(15,7); k=yy>r[None,:]; c=grad(np.clip(.60-(xx-338)/190-(yy-r[None,:])/150+(fbm(16,5,4)-.5)*.9,0,1),['#120810','#28121a','#442024','#6c3830','#a05c44'],8,.7); o[k]=c[k]
    for j,(x0,sl) in enumerate(((330,-.55),(342,.16),(352,.62))): # lávové proudy
        for y in range(42,132): X=x0+(y-42)*sl+math.sin(y*.13+j)*5; w=2+(y-42)*.05; put(o,(np.abs(xx-X)<w+1.6)&(yy==y),'#e84818'); put(o,(np.abs(xx-X)<w)&(yy==y),'#ffb030'); put(o,(np.abs(xx-X)<w*.4)&(yy==y),'#fff0a0')
    for i,(cx,cy,z) in enumerate(((330,20,18),(362,4,22),(300,2,16))): cumulus(o,cx,cy+8,z,500+i,['#1c0c14','#34141c','#5c2424','#a04430','#f08040'],18)
    mountains(o,132,34,83,40,['#14080e','#241018','#3c1c20','#64302c'],base='#a83820')
    ground(o,130,['#8c5044','#6c3834','#4c2428','#34161c','#200c14'],85,1.1,1.4)
    # puklá zem s lávou
    rn=np.random.RandomState(5); S=[(rn.uniform(0,1),rn.uniform(0,1)) for _ in range(90)]; dp=np.clip((yy-130)/190,.001,1); U=(xx-240)/(.25+dp)/480+.5; V=np.sqrt(dp); d1=np.full((H,W),9.); d2=d1.copy()
    for a,b in S: d=np.hypot((U-a*1.6+.3)*1.0,(V-b)*1.1); d2=np.where(d<d1,d1,np.minimum(d2,d)); d1=np.minimum(d,d1)
    e=(d2-d1); k=(yy>132)&(e<.014+noise(6,3,3)*.012); put(o,k,'#d83c14'); put(o,(yy>132)&(e<.008),'#ffa028'); put(o,(yy>132)&(e<.0035),'#fff0a0'); m=(yy>132)&(e<.045); o[m]=o[m]*.8+hx('#ff6820')*.2
    for x,y,s in((20,180,34),(458,196,44),(440,300,40)): 
        for q in range(4): k=ell(x+(q-1.5)*s*.4,y-s*.1*(q%2),s*.4,s*(.5+.2*(q%3)))<1; c=grad(np.clip(.7-(xx-x)/s*.5-(yy-y+s*.3)/s*.5+(n-.5),0,1),['#140a10','#2c161c','#50282c','#844c40'],6,.6); o[k&(yy<y+s*.3)]=c[k&(yy<y+s*.3)]
    pl2(o,top=['#4c2424','#683430','#8c4c3c','#bc7450'],rim='#ffb040',side=['#1c0a10','#3c181c','#a03418','#ff9028'],seed=24,tex=.7,edge='#ff8828'); vig(o,.34); return o
# ------------------------------------------------------------------ prales
def jungle():
    n=fbm(23,9,9); o=grad(np.clip(yy/126+(n-.5)*.3,0,1),['#0c3c38','#1c6c54','#4ca878','#b8e8a8','#f4ffd0'],14); glowd(o,250,60,150,'#fcffd8',.6)
    for y0,amp,sd,cs in((108,62,3,['#2c7860','#48987c','#74b894','#a8d8b0']),(120,54,6,['#145044','#24705c','#3c9068','#68b47c']),(132,40,9,['#0a3428','#145038','#247448','#44985c'])): r=y0-amp*line1(sd,13)-10*line1(sd+1,4)-4*line1(sd+2,1.3); k=(yy>r[None,:])&(yy<136); c=grad(np.clip(.72-(yy-r[None,:])/46+(fbm(sd+4,2.4,3)-.5)*1.2,0,1),cs,7,.6); o[k]=c[k]
    # vodopád
    for x0,w,y0 in((236,20,34),(262,10,50)): 
        k=(np.abs(xx-x0-2*np.sin(yy*.09))<w*(.8+yy/420))&(yy>y0)&(yy<140); f=noise(29,9,.9); c=grad(np.clip(.35+f*.8,0,1),['#4c98b0','#84c8d8','#c4eef4','#ffffff'],7,.6); o[k]=c[k]
    for i in range(12): cumulus(o,212+i*7,142+(i%3)*3,9,700+i,['#a0d4d8','#c8ecec','#ecfcfc','#ffffff'],8)
    ground(o,134,['#9cd860','#6cb84c','#44943c','#2c7434','#1c582c'],91,1,1.2)
    q=ell(262,162,110,20); w=noise(93,.8,8); k=(q<1+.1*(w-.5)); c=grad(np.clip(.1+w,0,1),['#1c6078','#2c90a0','#64c8c8','#d8fff8'],7,.7); o[k]=c[k]; put(o,np.abs(np.sqrt(q)-1.02)<.022,'#2c6c30')
    im=Image.fromarray(np.clip(o,0,255).astype(np.uint8)); d=ImageDraw.Draw(im); f=lambda c:tuple(int(v) for v in hx(c)); rn=np.random.RandomState(4)
    for x,w in((-4,26),(52,13),(440,15),(486,28)): # pralesní kmeny s kořeny
        for y in range(0,196): q=max(0,(y-140)/56); hw=w*(.8+q**2*1.1); [d.line([(x-hw+j*hw/4,y),(x-hw+(j+1)*hw/4,y)],fill=f(['#6c9468','#5c5838','#4c4428','#3c3420','#2c281c','#241f18','#1c1814','#181410'][j])) for j in range(8)]
        for j in range(9): yy0=rn.randint(6,160); d.arc((x-w*1.05,yy0,x+w*1.05,yy0+16),10,170,fill=f('#1c1810'))
    for x,L,s in((24,92,1),(84,60,-1),(130,40,1),(352,46,-1),(396,74,1),(462,96,-1),(190,30,1)): # liány
        P=[(x+math.sin(t*.35)*7*s,t*L/16) for t in range(17)]; d.line(P,fill=f('#1c4c24'),width=3); d.line([(a-1,b) for a,b in P],fill=f('#4c9c40'))
        for i,(a,b) in enumerate(P[2::2]): sg=1 if i%2 else -1; d.polygon([(a,b),(a+sg*11,b+2),(a+sg*7,b+8)],fill=f('#2c8038')); d.polygon([(a,b),(a+sg*11,b+2),(a+sg*6,b+3)],fill=f('#7cd058'))
        a,b=P[-1]; [d.ellipse((a+math.cos(q)*5-3.4,b+math.sin(q)*4-3.4,a+math.cos(q)*5+3.4,b+math.sin(q)*4+3.4),fill=f('#ff6ca0' if s>0 else '#ffa840')) for q in np.arange(5)*1.257]; d.ellipse((a-2,b-2,a+2,b+2),fill=f('#fff4a0'))
    def leafs(x,y,s,n,c): 
        for i in range(n):
            a=-math.pi*(.08+.84*i/(n-1)); L=s*(.8+.3*math.sin(i*2)); Q=[(x+math.cos(a)*L*t/9,y+math.sin(a)*L*t/9+(t/9)**2*s*.42) for t in range(10)]; up=[]; dn=[]
            for t,(p,q) in enumerate(Q): w=s*.17*math.sin(math.pi*(t+.6)/10); up.append((p-math.sin(a)*-w,q-math.cos(a)*w)); dn.append((p+math.sin(a)*-w,q+math.cos(a)*w))
            d.polygon(up+dn[::-1],fill=f(c[0]),outline=f(c[3])); d.polygon(up+Q[::-1],fill=f(c[1])); d.line(Q,fill=f(c[2]))
    for x,y,s,n_ in((8,214,64,7),(470,212,60,7),(418,170,30,6),(90,170,28,6),(452,322,86,8),(320,326,56,7)): leafs(x,y,s,n_,['#1c6c34','#48ac48','#b0ec70','#0c3c20'])
    o=np.array(im).astype(float); tufts(o,146,90,95,['#1c6c2c','#38982c','#7cc848','#c0f070'],.9,onp); flowers(o,150,26,96,['#ff70a8','#ffb040','#ffffff','#c078f0'],skip=lambda x,y:onp(x,y,1.1))
    pl2(o,top=['#2c7434','#409040','#60b04c','#94d868'],rim='#dcff90',side=['#2c2014','#50381c','#7c5c30','#ac8848'],seed=27,tex=.6); grass_plat(o,111,['#38982c','#7cc848','#c0f070']); rays(o,250,-30,'#fcffd0',8,.34,.9,9,236); vig(o,.34); return o
# ------------------------------------------------------------------ bouřný ostrov
def storm():
    n=fbm(31,8,16); o=grad(np.clip(yy/120+(n-.5)*.4,0,1),['#080a24','#181c48','#343c7c','#6468a4','#a8a0c8'],14)
    for i in range(16): cumulus(o,i*36-20,30+(i*13%26),26,800+i,['#0c0e28','#1c2048','#30366c','#505890','#8c90bc'],12)
    for i in range(9): cumulus(o,i*64-10,66+(i*7%14),17,840+i,['#1c2048','#34386c','#585c90','#888cb4','#c0bcd4'],10)
    im=Image.fromarray(np.clip(o,0,255).astype(np.uint8)); d=ImageDraw.Draw(im)
    for x,sd in((150,1),(318,5)):
        rn=np.random.RandomState(sd); P=[(x,34)]; 
        while P[-1][1]<112: P.append((P[-1][0]+rn.uniform(-15,15),P[-1][1]+rn.uniform(7,14)))
        for w,c in((7,(120,110,220)),(4,(220,214,255)),(2,(255,255,255))): d.line(P,fill=c,width=w)
        for i in(2,4): q=P[i]; Q=[q]; [Q.append((Q[-1][0]+(9 if i==2 else -9)+rn.uniform(-3,3),Q[-1][1]+8)) for _ in range(4)]; d.line(Q,fill=(200,196,255),width=2)
    o=np.array(im).astype(float); glowd(o,150,70,80,'#c8c0ff',.3); glowd(o,318,70,80,'#c8c0ff',.3)
    k=(yy>=112)&(yy<190); w=noise(33,1.2,9); c=grad(np.clip((yy-112)/70+(w-.5)*.9,0,1),['#24305c','#3c4c84','#2c3c74','#1c2858','#6c88b8'],10,.7); o[k]=c[k]
    for y0,a in((120,3),(132,5),(146,7),(160,9)): r=y0+a*np.sin(np.arange(W)*.05+y0)+3*line1(y0,5); e=(np.abs(yy-r[None,:])<.8+a*.08); put(o,e&(w>.44),'#e8f4ff'); put(o,(yy>r[None,:]+1)&(yy<r[None,:]+4+a*.3)&(w>.36),'#8ca4d0',.55)
    # maják na útesu
    for x0,x1,yt in((-30,96,104),(404,520,116)): x=np.arange(W); r=np.where((x>x0)&(x<x1),yt+7*line1(int(yt),4)+((x-(x0+x1)/2)/((x1-x0)/2))**4*30,999); k=(yy>r[None,:])&(yy<196-12*((np.arange(W)-(x0+x1)/2)/((x1-x0)/2))[None,:]**2); c=grad(np.clip(.8-(yy-r[None,:])/60+(fbm(35,4,3)-.5)*1.1,0,1),['#14162c','#262a4c','#444a78','#7478a4'],7,.6); o[k]=c[k]
    lx=52; k=(np.abs(xx-lx)<9-(yy-60)*-.05)&(yy>44)&(yy<108); c=grad(np.clip(.9-(xx-lx+9)/20,0,1),['#5c6488','#a0a8c8','#f0f4ff'],5,.4); o[k]=c[k]; put(o,k&(((yy-44)//11)%2==1),'#b83048'); put(o,(np.abs(xx-lx)<10)&(yy>32)&(yy<=44),'#fff0a0'); put(o,(np.abs(xx-lx)<13)&(np.abs(yy-45)<1.6),'#303858'); put(o,(np.abs(xx-lx)<12-(33-yy)*.9)&(yy>20)&(yy<=33),'#b83048'); m=((xx-lx)>0)&(np.abs((yy-38)-(xx-lx)*.06)<(xx-lx)*.13)&(yy<130); q=np.clip(1-(xx-lx)/330,0,1)*.42*m; q=np.clip(np.round(q*8+DI)/8,0,1)[...,None]; o=o*(1-q)+hx('#fff4b0')*q; glowd(o,lx,38,34,'#fff4b0',.8)
    sv=o.copy(); ground(o,166,['#8c90c4','#6c70a8','#50548c','#383c70','#242850'],99,1.2,1.4); r=176+5*np.sin(np.arange(W)*.024)+4*line1(77,8); k=yy<r[None,:]; o[k]=sv[k]; put(o,(np.abs(yy-r[None,:])<1.8)&(noise(78,1,3)>.3),'#e8f4ff'); put(o,(yy>r[None,:]+2)&(yy<r[None,:]+9),'#2c3464',.5)
    for x,y,rx,ry in((250,212,54,9),(330,276,80,12),(430,228,40,7)): q=ell(x,y,rx,ry); k=q<1; c=grad(np.clip(.3+w*.7-(yy-y)/ry*.2,0,1),['#30386c','#586cac','#98b4e0','#e4f0ff'],6,.7); o[k]=c[k]; [put(o,np.abs(np.sqrt(ell(x+a,y+b,s*3,s))-1)<.14,'#e8f4ff',.8) for a,b,s in((-20,0,3),(14,2,4),(30,-2,2.4))]
    tufts(o,178,70,101,['#383c70','#5c649c','#9098cc'],.8,onp)
    pl2(o,top=['#444884','#5c60a0','#7c80c0','#acb0e4'],rim='#fff0a0',side=['#141630','#2c3058','#4c5084','#7c80b0'],seed=30,tex=.5,edge='#ffe070'); vig(o,.36); return o
# ------------------------------------------------------------------ koloseum
def colos():
    n=fbm(37,8,8); o=grad(yy/60,['#1c78c8','#58b4f0','#b0e4fc'],10); [cumulus(o,x,y,z,900+i,['#9cc4e4','#cce4f4','#ffffff','#ffffff'],14) for i,(x,y,z) in enumerate(((90,30,18),(260,20,20),(410,34,18)))]
    for r_,(y0,y1) in enumerate(((22,76),(66,128))): # dvě patra oblouků
        c=np.abs(xx-240)/240; yt=y0+(1-c**2)*8*(1-r_*2)*-1; k=(yy>yt)&(yy<y1+8); b=grad(np.clip(.72-c*.22+(n-.5)*.4-(yy-y0)/150,0,1),['#6c4424','#a87840','#d8a864','#f4d494','#fff0c8'],9,.7); o[k]=b[k]; put(o,k&(yy<yt+5),'#fff0c8'); put(o,k&(yy>=yt+5)&(yy<yt+7),'#8c5c30')
        for i in range(13): x=i*40+(20 if r_ else 0); ay=y0+20; k2=((np.abs(xx-x)<11)&(yy>ay+10)&(yy<y1))|(np.hypot(xx-x,yy-ay-10)<11); put(o,k2,'#2c1420' if r_ else '#5c3428'); put(o,(np.abs(np.hypot(xx-x,yy-ay-10)-12)<1.4)&(yy<ay+10),'#8c5c30')
    rn=np.random.RandomState(7)
    for r_ in range(4):
        for i in range(62): 
            x=i*8+rn.uniform(-2,2)+r_*4; y=92+r_*9+rn.uniform(-2,2); c=['#e8a888','#c87858','#ffd4b0','#8c5440'][rn.randint(4)]; put(o,(np.abs(xx-x)<4)&(yy>y+2.4)&(yy<y+10),['#d84860','#4888d8','#58b070','#e8b040','#a868d0','#f0f0f8'][rn.randint(6)]); put(o,np.hypot(xx-x,yy-y)<3.1,c); put(o,(np.hypot(xx-x,yy-y+2)<3.1)&(yy<y-.6),['#402818','#1c1428','#c87830','#e0c060'][rn.randint(4)])
            if rn.rand()<.25: put(o,(np.abs(xx-x-3)<1.3)&(yy>y-9)&(yy<y+3),c)
    for i in range(7): # vlajky
        x=i*76+12; put(o,(np.abs(xx-x)<1.2)&(yy>2)&(yy<30),'#6c4424'); w=np.sin((xx-x)*.35+i)*2.4; put(o,(xx>x)&(xx<x+24)&(np.abs(yy-9-w)<6-(xx-x)*.12),['#d83c50','#f0b030','#3c8cd8','#58b060','#a858d0','#e87830','#e84888'][i])
    k=(yy>=126)&(yy<136); put(o,k,'#a03040'); put(o,(yy>=126)&(yy<128),'#ffe090'); put(o,(yy>=134)&(yy<136),'#5c1828'); [put(o,(np.abs(xx-(i*32+16))<5-(yy-128)*.6)&(yy>128)&(yy<135),'#f0c050') for i in range(15)]
    ground(o,136,['#fce0a0','#ecc47c','#d4a45c','#b48044','#8c5c30'],103,1.3,1); d=np.sqrt(ell(240,206,214,62)); put(o,np.abs(d-1)<.012,'#fff4d0',.8)
    for i in range(80): x,y=rn.randint(0,W),rn.randint(4,H-4); put(o,(np.abs(xx-x)<1.6)&(np.abs(yy-y)<1.0+(i%2)),['#ffd84a','#ff7898','#78c8f8','#90e070','#ffffff'][i%5])
    pl2(o,top=['#8c2438','#ac3448','#cc505c','#f08080'],rim='#fff0a0',side=['#6c4414','#b08024','#e8c050','#fff4b0'],seed=33,tex=.25,edge='#ffe080'); vig(o,.24); return o
# ------------------------------------------------------------------ Říše ztracených věcí a obloha snů
def lostq():
    n=fbm(41,9,12); o=grad(np.clip(yy/118+(n-.5)*.3,0,1),['#140c38','#2c1c64','#54349c','#9058c8','#e898d8'],14); rn=np.random.RandomState(3); o[(rn.rand(H,W)<.008)&(yy<100)]=hx('#fff0d0')
    for i in range(12): x,y=rn.randint(6,472),rn.randint(4,96); [o.__setitem__((max(0,y+q),x+p),hx('#fff4c0')) for p,q in((0,0),(1,0),(-1,0),(0,1),(0,-1))]
    import re,json
    LA=json.loads(re.search(r'LATL=(\{.*?\});?',open('game/meta.js').read(),re.S).group(1)); sh_=Image.open('game/assets/lost.png').convert('RGBA'); im=Image.fromarray(np.clip(o,0,255).astype(np.uint8)).convert('RGBA')
    for nme,x,y,z,an in(('clk',52,62,1.5,-12),('umb',128,40,1.35,16),('coi',178,86,1.0,8),('cup3',246,58,1.6,-6),('die1',302,92,1.05,14),('bal1',352,54,1.5,6),('but_g',410,80,1.1,-10),('hp1',440,34,1.4,18),('lmp',18,104,.9,-4),('bk1',204,24,.9,12)):
        q=LA[nme]; c=sh_.crop((q[0],q[1],q[0]+q[2],q[1]+q[3])); c=c.resize((int(q[2]*z),int(q[3]*z)),Image.NEAREST).rotate(an,Image.NEAREST,expand=True); gl=np.array(c).astype(float); gl[...,:3]=gl[...,:3]*.86+np.array([84,52,156])*.14; c=Image.fromarray(gl.astype(np.uint8)); im.alpha_composite(c,(max(0,int(x-c.width/2)),max(0,int(y-c.height/2))))
    o=np.array(im.convert('RGB')).astype(float)
    for i in range(10): cumulus(o,i*54-6,122+(i%3)*4,17,960+i,['#6c44a8','#9c6cd0','#d098e8','#f8c8f4','#fff0fc'],12)
    dp=np.clip((yy-124)/196,0,1); u=(xx-240)/(.18+dp); v=np.log(.06+dp)*7; k=yy>=124; iu,iv=np.floor(u/52).astype(int),np.floor(v*1.5).astype(int); pal=[['#c84860','#e87080','#ffa8a8'],['#3c78c8','#64a4e8','#a8d4ff'],['#d8a030','#f4c858','#ffeca0'],['#48a058','#78c878','#b8f0a0'],['#8c50c0','#b880e0','#e4b8ff']]; h=((iu*7+iv*13)%5+5)%5; fu,fv=u/52-iu,v*1.5-iv; kn=(np.sin((fu*7-.5)*math.pi*2)*np.sin((fv*4)*math.pi*2)); sh=np.clip(.52+(.5-fv)*.3+kn*.20*np.clip(dp*3,0,1),0,1)
    for q in range(5): c=grad(sh,pal[q],5,.6); m=k&(h==q); o[m]=c[m]
    put(o,k&((np.minimum(fu,1-fu)<.05)|(np.minimum(fv,1-fv)<.07)),'#fff0d0',.8); put(o,k&((np.minimum(fu,1-fu)<.05)|(np.minimum(fv,1-fv)<.07))&((np.floor(xx/4)+np.floor(yy/4))%2==0),'#a86c50'); t=np.clip(1-dp*2.4,0,.6)[...,None]*k[...,None]; o=o*(1-t)+hx('#b078d8')*t
    pl2(o,top=['#e8b868','#f4d088','#fce8ac','#fffbd8'],rim='#ff98a8',side=['#a04858','#d07078','#f0a0a0','#ffd0c8'],seed=36,tex=.2,edge='#ff98a8'); vig(o,.28); return o
def dreams():
    o=grad(yy/150,['#070a2c','#141858','#2c2c8c','#6050b8','#b888dc','#ffd0e0'],18); rn=np.random.RandomState(5); o[(rn.rand(H,W)<.010)&(yy<130)]=hx('#f0ecff'); glowd(o,96,60,110,'#fff0c0',.6); k=(np.hypot(xx-96,yy-58)<34)&~(np.hypot(xx-112,yy-50)<29); put(o,k,'#fff0b8'); put(o,k&(xx<74),'#ffd890'); put(o,(np.hypot(xx-78,yy-66)<2.4),'#e0a850')
    for x,y,s in((200,30,5),(268,64,4),(330,26,6),(420,44,5),(452,92,4),(24,20,4),(180,92,3),(384,84,3)): put(o,(np.abs(xx-x)*np.abs(yy-y)<s*.5)&(np.abs(xx-x)<s)&(np.abs(yy-y)<s),'#fff8d0'); glowd(o,x,y,14,'#fff0c0',.4)
    for L in range(6):
        y0=112+L*L*6+L*12; z=20+L*9
        for i in range(int(560/(z*2.1))+2): cumulus(o,i*z*2.1-20+(L%2)*z,y0+(i*17%9)+z*.35,z,1200+L*40+i,['#7060b8','#9c88d8','#ccb8f0','#f0e0ff','#ffffff'] if L<3 else ['#9880d0','#bca8ec','#dccffa','#f4ecff','#ffffff'],14)
    k=yy>300; put(o,k,'#e8dcfc')
    for cx,cy,rx,ry in((364,138,112,22),(116,238,128,26)): # polštáře
        e=ell(cx,cy+6,rx,ry*1.25); o[ell(cx+3,cy+16,rx*1.04,ry*1.3)<1]*=.80; k=e<1; c=grad(np.clip(.62-(yy-cy-6)/ry*.34+(cx-xx)/rx*.16+np.sin((xx-cx)*.16)*np.sin((yy-cy)*.34)*.12,0,1),['#a884d8','#d0b4f4','#f0e0ff','#ffffff'],8,.7); o[k]=c[k]; put(o,(np.abs(np.sqrt(e)-.97)<.03),'#ff98b8'); put(o,(np.abs(np.sqrt(e)-.97)<.03)&((np.floor((xx+yy)/5)%2)==0),'#ffd0dc'); [put(o,np.hypot((xx-cx-a*rx),(yy-cy-4-b*ry))<3.2,'#ffc860') for a,b in((-.45,0),(0,-.1),(.45,0))]
        for sx in(-1,1): tx=cx+sx*rx*1.0; [put(o,(np.abs(xx-tx-sx*j*2)<1.2)&(yy>cy+2+j)&(yy<cy+18+j),'#ffc860') for j in range(4)]
    vig(o,.16); return o
def quant(o,n=96): im=Image.fromarray(np.clip(o,0,255).astype(np.uint8)); return im.quantize(n,method=Image.Quantize.MEDIANCUT,dither=0).convert('RGB')
FN=[lambda:meadow(0),lambda:meadow(1),lambda:meadow(2),lambda:meadow(3),arena,cave,beach,temple,summit,volcano,jungle,storm,colos,lostq,dreams]
def one(i): return np.array(quant(FN[i]()))
if __name__=='__main__':
    from multiprocessing import Pool
    ks=[int(a) for a in sys.argv[1:]] or list(range(15))
    with Pool(2) as p: R=p.map(one,ks,chunksize=1)
    S=Image.new('RGB',(3*640,((len(ks)+2)//3)*427))
    for i,a in enumerate(R): Image.fromarray(a).save(f'/tmp/w/bg_{ks[i]}.png'); S.paste(Image.fromarray(a).resize((640,427),0),((i%3)*640,(i//3)*427))
    S.save('t/bg44.png'); print(S.size)
    if len(ks)==15:
        old=Image.open('game_v43/assets/battle.png').convert('RGB'); A=Image.new('RGB',(4*480,5*320))
        for i in range(17): im=Image.open(f'/tmp/w/bg_{i}.png') if i<15 else old.crop((i*240,0,i*240+240,160)).resize((480,320),0); A.paste(im,((i%4)*480,(i//4)*320))
        A.quantize(256,method=Image.Quantize.MEDIANCUT,dither=0) if 0 else None; A.save('game/assets/battle.png',optimize=True); print('atlas',A.size)
