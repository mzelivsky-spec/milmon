"""Verze 6.3: jeskynní místnosti a arény 4 až 6 znovu, pořádnou pixelovou texturou. Půdorysy z rooms.json, chůze beze změny. python3 jeskyne.py složka [jména]"""
import numpy as np, json, math, sys, re, os
from PIL import Image
from scipy import ndimage as ndi
import cv2
D=sys.argv[1]; T=28; J=json.load(open(f'{D}/rooms.json')); PR=np.load('props.npz') if os.path.exists('props.npz') else {}
B4=np.array([[0,8,2,10],[12,4,14,6],[3,11,1,9],[15,7,13,5]])/16-.47
hx=lambda s:np.array([int(s[i:i+2],16) for i in(1,3,5)],float)
def vn(h,w,c,seed,cy=None): cy=cy or c; r=np.random.RandomState(seed).rand(h//cy+4,w//c+4).astype(np.float32); return np.clip(cv2.resize(r,None,fx=c,fy=cy,interpolation=cv2.INTER_CUBIC)[:h,:w],0,1)
def voro(h,w,cx,cy,seed,jit=.8,hexa=1):
    """buňky: id, vzdálenost od hranice, posun od středu"""
    r=np.random.RandomState(seed); gh,gw=h//cy+4,w//cx+4; jx=(r.rand(gh,gw)-.5)*jit; jy=(r.rand(gh,gw)-.5)*jit; yy,xx=np.mgrid[:h,:w].astype(np.float32); gy=(yy/cy).astype(int)+1; gx=(xx/cx).astype(int)+1
    d1=np.full((h,w),9e9,np.float32); d2=d1.copy(); ID=np.zeros((h,w),int); X=np.zeros((h,w),np.float32); Y=X.copy()
    for a in(-1,0,1):
        for b in(-1,0,1):
            i,j=np.clip(gy+a,0,gh-1),np.clip(gx+b,0,gw-1); px=(j-1+.5+jx[i,j]+(.5 if hexa else 0)*(i%2)-(.25 if hexa else 0))*cx; py=(i-1+.5+jy[i,j])*cy; dx,dy=(xx-px)/cx,(yy-py)/cy; d=np.hypot(dx,dy); n=d<d1; d2=np.where(n,d1,np.minimum(d2,d)); ID=np.where(n,i*gw+j,ID); X=np.where(n,dx,X); Y=np.where(n,dy,Y); d1=np.where(n,d,d1)
    return ID,(d2-d1)*min(cx,cy),X,Y,r.rand(gh*gw+9)
def ramp(C,v,k=.55):
    C=np.array([hx(c) for c in C]); h,w=v.shape; i=np.clip(np.floor(v*(len(C)-1)+.5+np.tile(B4,(h//4+1,w//4+1))[:h,:w]*k),0,len(C)-1).astype(int); return C[i]
def kameny(h,w,cx,cy,seed,C,base=.52,bev=.42,var=.26,gap=1.5,tx=.14,jit=.8,spara=None):
    I,e,X,Y,q=voro(h,w,cx,cy,seed,jit); v=base+(q[I]-.5)*var-(X*.45+Y*.75)*bev+(vn(h,w,3,seed+1)-.5)*tx; v=np.where((e<gap+1.5)&(X+Y*1.4<0),v+.15,v); v=np.where((e<gap+1.7)&(X+Y*1.4>.1),v-.13,v); o=ramp(C,v); m=e<gap; o[m]=hx(spara or C[0]); return o,I,e,q,m
class M:
    def __init__(s,n,G,deco):
        s.n=n; s.G=[list(r) for r in G]; s.H,s.W=len(G),len(G[0]); s.h,s.w=s.H*T,s.W*T; k=lambda f:np.kron(np.array([[f(c) for c in r] for r in s.G],np.uint8),np.ones((T,T),np.uint8)).astype(np.float32)
        hr=(vn(s.h,s.w,7,3)-.5)*.34; s.b=cv2.GaussianBlur(k(lambda c:c=='#'),(0,0),4.5)+hr*.8>.5; ww=k(lambda c:c=='w'); s.wb=(cv2.GaussianBlur(ww,(0,0),5)+hr*.7>.45)&~s.b if ww.any() else np.zeros((s.h,s.w),bool); s.deco=deco
        s.face=s.b&~np.roll(s.b,-30,0); s.face[-30:]=False; s.top=s.b&~s.face; s.fl=~s.b&~s.wb; s.yy,s.xx=np.mgrid[:s.h,:s.w]; s.a=np.zeros((s.h,s.w,3)); s.d=ndi.distance_transform_edt(s.b)
        s.fy=np.zeros((s.h,s.w))  # výška nad patou stěny
        nz=ndi.distance_transform_cdt(np.vstack([s.b,np.zeros((1,s.w),bool)]),metric='taxicab')
        c=np.zeros(s.w)
        for y in range(s.h-1,-1,-1): c=np.where(s.b[y],c+1,0); s.fy[y]=c
        s.fw=ndi.distance_transform_edt(~s.b)
    def el(s,cx,cy,rx,ry,c,al=1.):
        m=((s.xx-cx)/rx)**2+((s.yy-cy)/ry)**2<=1; s.a[m]=s.a[m]*(1-al)+(hx(c) if isinstance(c,str) else c)*al
    def f(s,x,y,w,h,c): x,y=int(x),int(y); s.a[max(0,y):y+h,max(0,x):x+w]=hx(c) if isinstance(c,str) else c
    def sp(s,o,x,y):
        h,w=o.shape[:2]; x,y=int(x-w/2),int(y-h)
        for j in range(h):
            for i in range(w):
                if o[j,i,3]>110 and 0<=y+j<s.h and 0<=x+i<s.w: s.a[y+j,x+i]=o[j,i,:3]
    def vrch(s,C,cx=30,cy=24,seed=21,tma='#0a0812',hl=70):
        o,I,e,q,m=kameny(s.h,s.w,cx,cy,seed,C,.46,.40,.30,1.6,.20); o2,_,e2,_,m2=kameny(s.h,s.w,11,9,seed+7,C,.40,.34,.24,1.0,.16); mix=(q[I]>.62); o[mix]=o2[mix]; k=np.clip((s.d-6)/hl,0,1); k=np.round(k*7+np.tile(B4,(s.h//4+1,s.w//4+1))[:s.h,:s.w]*.9)/7; k=np.clip(k,0,1)[...,None]*.80; o=o*(1-k)+hx(tma)*k; s.a[s.top]=o[s.top]
    def okraj(s,sv,tm):
        lip=s.face&(~np.roll(s.face,3,0)|~np.roll(s.face,1,0)); s.a[lip]=hx(sv); l2=s.face&~np.roll(s.face,5,0)&~lip; s.a[l2]=hx(sv)*.62; e=s.b&~ndi.binary_erosion(s.b); s.a[e]=hx(tm)
        for i in range(1,12): sh=~s.b&np.roll(s.b,i,0)&~np.roll(s.b,i-1,0)&(np.arange(s.h)[:,None]>=i); s.a[sh]*=.52+.045*i
        for i in(1,2,3): sh=s.fl&(np.roll(s.b,i,1)&~np.roll(s.b,i-1,1)); s.a[sh]*=.74+.07*i
    def stena(s,o): s.a[s.face]=o[s.face]; k=np.clip(s.fy/30,0,1); s.a[s.face]*=(.66+.44*k)[s.face][:,None]
    def uloz(s,barev=140):
        for k_,x,y in s.deco:
            if k_ in PR: s.el(x*T+15,y*T+25,13,3,s.a[min(s.h-1,y*T+25),min(s.w-1,x*T+14)]*.55); s.sp(PR[k_],x*T+14,y*T+27)
        A=np.clip(s.a,0,255).astype(np.uint8); m=np.zeros((s.h,s.w),bool)
        for k_,x,y in s.deco:
            if k_ in PR: h,w=PR[k_].shape[:2]; m[max(0,y*T+27-h):y*T+28,max(0,x*T+14-w//2):x*T+14+w//2+1]=True
        q=lambda a,n:Image.fromarray(a).quantize(n,method=Image.Quantize.MEDIANCUT,dither=0); a1=q(A,barev); p1=np.array(a1.getpalette()[:barev*3],np.uint8).reshape(-1,3); p2=np.zeros((0,3),np.uint8)
        if m.any(): z=q(A[m][None],80); p2=np.array(z.getpalette()[:240],np.uint8).reshape(-1,3)
        P=np.vstack([p1,p2]); i=np.array(a1); 
        if len(p2): i[m]=np.argmin(((A[m][:,None].astype(int)-P[None].astype(int))**2).sum(2),1)
        im=Image.fromarray(i.astype(np.uint8),'P'); im.putpalette(P.tobytes()); im.save(f'{D}/assets/{s.n}.png'); print(s.n,im.size)
    def lava(s):
        if not s.wb.any(): return
        I,e,X,Y,q=voro(s.h,s.w,17,13,77,.9); wv=(vn(s.h,s.w,9,78)-.5)*3; d=ndi.distance_transform_edt(s.wb); g=np.clip(1-(e+wv)/6.5,0,1); v=.18+g*.82; v=np.where(q[I]>.52,np.clip(.62+(vn(s.h,s.w,6,79)-.5)*.6+g*.3,0,1),v); v=np.where(d<5,np.maximum(v,.86-d*.03),v); s.a[s.wb]=ramp(['#5c1410','#8c2414','#c83c14','#f06818','#ff9c28','#ffd050','#fff4a8'],v,.7)[s.wb]
        r=ndi.binary_dilation(s.wb,iterations=4)&~s.wb&~s.b; s.a[r]=hx('#2c1418'); r2=ndi.binary_dilation(s.wb,iterations=2)&~s.wb&~s.b; s.a[r2]=hx('#7c2818')
        dd=ndi.distance_transform_edt(~s.wb); g=np.clip(1-(dd-3)/34,0,1); g=np.round(g*5+np.tile(B4,(s.h//4+1,s.w//4+1))[:s.h,:s.w])/5; g=np.clip(g,0,1)*(~s.wb); s.a+=g[...,None]*np.array([74,26,2])
    def voda(s,C=('#0c3c50','#145c70','#1c8490','#38b0b0','#7ce0d4'),okr='#c8fff0'):
        if not s.wb.any(): return
        d=ndi.distance_transform_edt(s.wb); v=.62-np.clip(d/26,0,1)*.42+(vn(s.h,s.w,13,61,5)-.5)*.34; s.a[s.wb]=ramp(C,v,.8)[s.wb]; w=vn(s.h,s.w,12,62,3); m=s.wb&(w>.72)&(d>4); s.a[m]=hx(C[4]); m=s.wb&(w>.84)&(d>5); s.a[m]=hx('#e8fffc')
        e=s.wb&(d<=1.5); s.a[e]=hx(okr); e=s.wb&(d>1.5)&(d<=4); s.a[e]=hx(C[1])*.8; t=s.wb&~np.roll(s.wb,5,0); s.a[t]=hx(C[0])*.7
        r=ndi.binary_dilation(s.wb,iterations=5)&~s.wb&~s.b; o,_,_,_,m=kameny(s.h,s.w,9,7,63,['#28342c','#4c5c50','#74847a','#a0b0a4'],.6,.5,.3,1.1,.1); s.a[r]=o[r]
def deska(s,seed,C,w=28,h=28,off=1,var=.22,tx=.16,spara=None,praskl=.2,x0=0,y0=0):
    """kamenné desky s hranou, prasklinami a odštípnutými rohy"""
    r=np.random.RandomState(seed); X=s.xx-x0; Y=s.yy-y0; j=(Y//h).astype(int); x=X+(j%2)*(w//2)*off; i=(x//w).astype(int); u=(x%w).astype(int); v_=(Y%h).astype(int); q=r.rand(90,90); Q=q[j%90,i%90]; v=.5+(Q-.5)*var+(vn(s.h,s.w,3,seed+1)-.5)*tx+(vn(s.h,s.w,17,seed+2)-.5)*.22
    v=np.where((u==1)|(v_==1),v+.18,v); v=np.where((u==2)|(v_==2),v+.07,v); v=np.where((u==w-1)|(v_==h-1),v-.18,v); v=np.where((u==w-2)|(v_==h-2),v-.07,v); o=ramp(C,v,.5); g=(u==0)|(v_==0); o[g]=hx(spara or C[0])
    for a in range(int(s.w*s.h/(w*h)*praskl)):
        X0,Y0=r.randint(6,s.w-6),r.randint(6,s.h-6); an=r.rand()*6.28
        for k in range(r.randint(8,22)):
            an+=r.uniform(-.7,.7); X0+=math.cos(an); Y0+=math.sin(an); a_,b_=int(Y0),int(X0)
            if 0<=a_<s.h-1 and 0<=b_<s.w-1: o[a_,b_]=hx(C[0]); o[a_+1,b_]=hx(C[-2])
    return o,Q,u,v_
def trs(s,n,seed,fn,kde):
    r=np.random.RandomState(seed); Y,X=np.where(kde)
    if len(Y): 
        for k in r.randint(0,len(Y),n): fn(int(X[k]),int(Y[k]),r)
def trava(s,x,y,r,C):
    for a in(-3,-1,1,3): h=r.randint(3,7); [s.f(x+a+(1 if a>0 else -1)*(k//3),y-k,1,1,C[min(len(C)-1,k//2+1)]) for k in range(h)]
def oblazek(s,x,y,r,C): w=r.randint(3,6); s.f(x,y+1,w,2,C[0]); s.f(x,y,w,2,C[2]); s.f(x,y,w-1,1,C[3])
def houba(s,x,y,c,r): h=r.randint(4,8); s.f(x,y-h,2,h,'#e8dcd0'); s.f(x-3,y-h-3,8,3,c); s.f(x-2,y-h-5,6,2,c); s.f(x-2,y-h-4,2,1,'#ffffff'); s.f(x+2,y-h-3,1,1,'#ffffff'); s.f(x-3,y-h,8,1,hx(c)*.55)
def pochoden(s,x,y):
    g=np.clip(1-np.hypot((s.xx-x),(s.yy-y+4)*1.1)/52,0,1); g=np.round(g*5+np.tile(B4,(s.h//4+1,s.w//4+1))[:s.h,:s.w])/5; s.a+=np.clip(g,0,1)[...,None]*np.array([66,38,12]); s.f(x-2,y,5,10,'#2c1810'); s.f(x-1,y,3,9,'#8c5430'); s.f(x-3,y-1,7,3,'#c8a048'); s.f(x-3,y-6,7,5,'#e85820'); s.f(x-2,y-9,5,7,'#ffa830'); s.f(x-1,y-7,3,5,'#fff0a0'); s.f(x,y-11,1,2,'#ffa830')
def paty(s,seed,C,n=1.):  # kamínky u paty stěny
    k=~s.b&np.roll(s.b,2,0); trs(s,int(k.sum()/26*n),seed,lambda x,y,r:oblazek(s,x-2,y+r.randint(-1,3),r,C),k)
def glow(s,x,y,R,c,al=.6): g=np.clip(1-np.hypot(s.xx-x,(s.yy-y)*1.2)/R,0,1); g=np.clip(np.round(g*5+np.tile(B4,(s.h//4+1,s.w//4+1))[:s.h,:s.w])/5,0,1)[...,None]*al; s.a=s.a*(1-g)+hx(c)*g
# ---------- jednotlivá místa
def puv(n,deco,orig):   # vrátí volná políčka pod dekoracemi
    G=[list(r) for r in J[n]['grid']]
    for k,x,y in deco:
        if orig is None or orig[y][x]!='#': G[y][x]='.'
    return G
def grd(f,n):
    t=open(f).read(); i=t.index(n); a=t.index('[',i); return eval(t[a:t.index(']',a)+1])
def zdeko(f,n): t=open(f).read(); i=t.index(n); a=t.index('[(',i); return eval(t[a:t.index(')]',a)+2])
def gym4():
    dc=zdeko('gym45.py',"rk('gym4'"); s=M('gym4',puv('gym4',dc,grd('gym45.py','j=[')),dc); G=['#1c3c24','#2c5830','#3c743c','#54904a','#74ac58','#98c468']
    v=.44+(vn(s.h,s.w,26,1)-.5)*.6+(vn(s.h,s.w,5,2)-.5)*.34; s.a[:]=ramp(G,v,.9); o,Q,u,w=deska(s,5,['#34443c','#54685a','#74887a','#94a694','#b4c4ac'],28,28,0,praskl=.5); z=(Q>.44)&((vn(s.h,s.w,6,9)-.5)*7+np.minimum(np.minimum(u,27-u),np.minimum(w,27-w))>2.2); s.a[z]=o[z]; mk=z&(vn(s.h,s.w,9,10)>.66); s.a[mk]=ramp(G,v+.06,.9)[mk]
    trs(s,int(s.fl.sum()/170),11,lambda x,y,r:trava(s,x,y,r,G),s.fl&~z&(s.fw>4)); trs(s,60,12,lambda x,y,r:[s.f(x-1,y,3,1,c) or s.f(x,y-1,1,3,c) or s.f(x,y,1,1,'#fff4a0') for c in [('#ff9cc0','#fff0f0','#ffd860')[r.randint(3)]]],s.fl&(s.fw>6))
    # stěna: staré kvádry s mechem a liánami
    o,Q,u,w=deska(s,15,['#28342c','#3c4c40','#586c58','#788c70','#9cac88'],22,15,1,praskl=.6); mk=(vn(s.h,s.w,8,16)+(s.fy/30-.5)*.7>.62); o[mk]=ramp(G,.5+(vn(s.h,s.w,3,17)-.5)*.8,.9)[mk]; s.stena(o); s.okraj('#a8d068','#101c14')
    def li(x,y,r):
        L=r.randint(12,28); X=x
        for k in range(L):
            X=x+int(round(math.sin(k*.35+x)*1.4)); s.f(X,y+k,2,1,'#1c4424'); s.f(X,y+k,1,1,'#58a040')
            if k%4==1: q=1 if (k//4)%2 else -3; s.f(X+q,y+k,4,2,'#2c6c30'); s.f(X+q,y+k,3,1,'#88cc50')
        if r.rand()<.35: s.f(X-2,y+L,5,3,'#e86898'); s.f(X-1,y+L,3,2,'#ffc0d8')
    trs(s,46,18,li,s.face&~np.roll(s.face,2,0))
    # koruny pralesa: chomáče listí v několika vrstvách
    r=np.random.RandomState(20); t=np.zeros((s.h,s.w,3)); t[:]=hx('#0c1c14'); P=[(y+r.randint(-6,7),x+r.randint(-8,9),r.randint(15,25)) for y in range(0,s.h+16,15) for x in range(0,s.w+16,21)]; C=['#081612','#0c2018','#102c20','#163c28','#205030','#30683a']
    n=vn(s.h,s.w,3,22)
    for y,x,R in P:
        d=np.hypot(s.xx-x,(s.yy-y)*1.18)+(n-.5)*7; m=d<R; k=np.clip((s.d[min(s.h-1,max(0,y)),min(s.w-1,max(0,x))]-10)/64,0,1); v=.52-((s.xx-x)*.35+(s.yy-y)*.8)/R*.62+(n-.5)*.42-k*.26; q=ramp(C,v,.5); t[m]=q[m]; e=m&(d>R-2.2); t[e]=hx('#06100e')
    s.a[s.top]=t[s.top]; e=s.top&(s.d<2.6); s.a[e]=hx('#040c0a'); s.voda(); 
    for x,y in((105,190),(76,212),(330,190),(352,212),(118,240),(318,238)):
        if s.wb[y,x]: s.el(x,y,7,4,'#145030'); s.el(x,y-1,6,3,'#4ca048'); s.f(x,y-1,6,1,'#145030'); s.f(x-3,y-3,4,2,'#ff9cc0'); s.f(x-2,y-4,2,1,'#ffe0ec')
    paty(s,23,['#1c2c20','#3c5040','#6c8468','#98ac88']); trs(s,30,24,lambda x,y,r:trava(s,x,y,r,['#1c3c24','#2c5c30','#4c8c40','#8ccc58']),s.fl&(s.fw<9)&(s.fw>3)); s.uloz(150)
BZ=['#1c1218','#2e2028','#443038','#5c444a','#785c5c','#987c74']
def cedic(s,seed=30):
    o,I,e,q,m=kameny(s.h,s.w,17,14,seed,BZ,.50,.34,.26,1.2,.16,.55); s.a[:]=o; dd=ndi.distance_transform_edt(~s.wb) if s.wb.any() else np.full((s.h,s.w),200.); k=(vn(s.h,s.w,40,31)*.8+np.clip(1-dd/80,0,1)*.6); z=m&(k>.60); s.a[z]=hx('#c83c18'); z=m&(k>.76); s.a[z]=hx('#ff8c28'); trs(s,int(s.fl.sum()/1500),32,lambda x,y,r:oblazek(s,x,y,r,BZ[1:]),s.fl&(s.fw>5))
def stbz(s,seed=33):   # čedičové sloupy s rozžhavenou patou
    I,e,X,Y,q=voro(s.h,s.w,11,60,seed,.35,0); xx=s.xx; w=9; i=xx//w; r=np.random.RandomState(seed); hh=r.rand(400); v=.62+(hh[i]-.5)*.3-((xx%w)/w-.4)*.55+(vn(s.h,s.w,2,34,5)-.5)*.2; o=ramp(['#241014','#401c1e','#64302c','#8c4a3c','#b4705a','#d89c80'],v,.6); o[(xx%w)==0]=hx('#1c0c10'); seg=((s.yy+(hh[i]*40).astype(int))%19==0); o[seg]=hx('#341618'); s.stena(o); h=s.face&(s.fy<7+4*hh[i])&((xx%w)<=1); s.a[h]=hx('#ff8c28'); h=s.face&(s.fy<3); s.a[h]=hx('#a02c18'); s.okraj('#e8a888','#140a0e')
def gym5():
    dc=zdeko('gym45.py',"rk('gym5'"); s=M('gym5',puv('gym5',dc,grd('gym45.py','v=["')),dc); cedic(s); s.vrch(['#120a10','#22141a','#341e24','#4a2c30','#643c3c'],28,22,36,'#0c060a'); stbz(s); s.lava(); paty(s,37,BZ[1:]); s.uloz()
def krater():
    dc=zdeko('world3.py',"rk('krater'"); s=M('krater',puv('krater',dc,grd('world3.py','k=["####')),dc); cedic(s,40); s.vrch(['#120a10','#22141a','#341e24','#4a2c30','#643c3c'],32,25,41,'#0c060a'); stbz(s,42); s.lava(); paty(s,43,BZ[1:],1.2); s.uloz()
def gym6():
    old=np.array(Image.open('game/assets/gym6.png').convert('RGB')).astype(float); dc=[('cryst',7,2),('cryst2',10,2),('cryst2',3,14),('cryst',14,9)]; s=M('gym6',puv('gym6',dc,None),dc); K=['#1c1840','#2e2a60','#443e80','#5c56a0','#7c78c0','#a4a4e0']
    o,Q,u,w=deska(s,50,K[:5],28,28,0,.16,.10,praskl=.12); s.a[:]=o
    for a,b in((4,4),(23,4),(4,23),(23,23)): m=(u==a)&(w==b); s.a[m]=hx('#a8a8e8'); m=(u==a+1)&(w==b+1)|((u==a)&(w==b+1)); s.a[m]=hx('#1c1840')
    # vsazené blesky, kterými teče proud
    z=(Q>.70); j=np.array([14,14,15,16,17,18,17,16,15,14,13,12,11,10,11,12,13,14,15,16,17,16,15,14,14,14,14,14]); ju=np.where(((s.xx//28)*7+(s.yy//28)*3)%2==0,j[w],28-j[w]); m=z&(np.abs(u-ju)<=1)&(w>4)&(w<24); s.a[m]=hx('#3c6ccc'); m=z&(u==ju)&(w>4)&(w<24); s.a[m]=hx('#a8f0ff')
    s.vrch(['#0c0a20','#16143a','#242052','#36306c','#50488c'],26,22,51,'#06040f'); o,Q,u,w=deska(s,52,['#1c1840','#38306c','#54489a','#786cc0','#a498e4'],18,15,1,.2,.1,praskl=.2); s.stena(o); n=s.face&(s.fy>12)&(s.fy<=15); s.a[n]=hx('#1c2c60'); n=s.face&(s.fy==14)|s.face&(s.fy==13); s.a[n]=hx('#58c8ff'); n=s.face&(s.fy==14)&((s.xx//5)%3==0); s.a[n]=hx('#f0ffff'); s.okraj('#c4bcff','#0a081c')
    for k in J['gym6']['warps']:
        x,y=map(int,k.split(',')); X,Y=x*T+14,y*T+15; c=old[Y,X+6]; c=c if c.max()>200 else old[Y,X+7]; c=c if c.max()>200 else old[Y-5,X]; glow(s,X,Y,30,'#%02x%02x%02x'%tuple(int(v) for v in c),.42)
        for rx,ry,q in((13,10,hx('#141030')),(12,9,c*.45),(11,8,c),(9,6.4,c*.36),(7.4,5,c*.75),(5,3.4,c*.4),(3.4,2.2,np.array([255,255,240.]))): s.el(X,Y,rx,ry,q)
        for a in range(8): s.f(X+round(math.cos(a*.785)*10),Y+round(math.sin(a*.785)*7.2),1,1,'#ffffff')
        s.f(X-7,Y-6,5,1,np.minimum(255,c*1.3+40))
    paty(s,53,['#141030','#2e2a60','#5c56a0','#a4a4e0'],.6); s.uloz(150)
def cave():
    dc=zdeko('rooms2.py',"rockroom('cave'"); s=M('cave',puv('cave',dc,[r.ljust(36,'#') for r in grd('rooms2.py','cave=["')]),dc); C=['#24263c','#363a56','#4a5070','#626a8a','#7e88a6','#a0aac0']
    o,I,e,q,m=kameny(s.h,s.w,24,18,60,C,.46,.22,.20,1.1,.18,.9,'#2e324c'); hl=ramp(C,.46+(vn(s.h,s.w,22,61)-.5)*.5+(vn(s.h,s.w,4,62)-.5)*.26,.9); mk=vn(s.h,s.w,30,63)>.47; o[mk]=hl[mk]; s.a[:]=o
    trs(s,int(s.fl.sum()/700),64,lambda x,y,r:oblazek(s,x,y,r,C[1:]),s.fl&(s.fw>4)); s.vrch(['#0e0e1c','#1a1a30','#282a46','#3a3e5e','#545a7c'],30,24,65,'#080812')
    I,e,X,Y,q=voro(s.h,s.w,13,17,66,.8); v=.56+(q[I]-.5)*.36-(X*.5+Y*.6)*.5+(vn(s.h,s.w,2,67,4)-.5)*.22; o=ramp(['#1c1a30','#322e4c','#4e486c','#6e6890','#928cb0','#bcb6d0'],v,.6); o[e<1.2]=hx('#1c1a30'); s.stena(o); s.okraj('#c8c4dc','#0c0c18'); s.voda(('#0c2c5c','#14488c','#1c70b8','#3ca0dc','#88d8f8'),'#d0f4ff'); paty(s,68,C[1:],1.3)
    for x,y in((4,3),(20,10),(33,25)): pass
    ed=s.fl&(s.fw<8)&(s.fw>4)&np.roll(s.b,10,0); trs(s,26,69,lambda x,y,r:houba(s,x,y,('#48c8d8','#c870e0','#58d890')[r.randint(3)],r),ed)
    Y,X=np.where(s.face&(np.abs(s.fy-20)<1)); r=np.random.RandomState(70); L=[]
    for k in r.permutation(len(Y)):
        if all(abs(X[k]-a)+abs(Y[k]-b)>190 for a,b in L) and 8<X[k]<s.w-8 and s.face[Y[k],X[k]-7] and s.face[Y[k],X[k]+7]: L.append((X[k],Y[k]))
    for x,y in L: pochoden(s,int(x),int(y))
    s.uloz(170)
def kob(s,x,y0,y1,w,c,kr):   # běhoun se vzorem
    n=(vn(s.h,s.w,2,80)-.5)*.18+1; m=(s.xx>=x)&(s.xx<x+w)&(s.yy>=y0)&(s.yy<y1); s.a[m]=(hx(c)[None]*n[m][:,None]); u=s.xx-x; q=m&((u<2)|(u>=w-2)); s.a[q]=hx(c)*.45; q=m&(((u>=3)&(u<6))|((u>=w-6)&(u<w-3))); s.a[q]=hx(kr); q=m&((u==5)|(u==w-4)); s.a[q]=hx(kr)*.65; d=np.abs(u-(w-1)/2)+np.abs((s.yy-y0)%28-14); q=m&(d<9)&(d>=7); s.a[q]=hx(kr)*.9; q=m&(d<4); s.a[q]=hx(kr); q=m&(d>=13)&(np.abs(u-(w-1)/2)>12)&(np.abs(u-(w-1)/2)<17)&(((s.yy-y0)%28<3)); s.a[q]=hx(kr)*.75
def temple():
    dc=zdeko('rooms2.py',"rockroom('temple'"); s=M('temple',puv('temple',dc,grd('rooms2.py','temple=["')),dc); C=['#1c1430','#2e2246','#443460','#5c4a7c','#786698','#9a88b6']
    o,Q,u,w=deska(s,70,C[:5],28,28,1,.2,.14,praskl=.35); s.a[:]=o; z=(Q>.86)
    RU=["0011000 0100100 1000010 1011010 1000010 0100100 0011000".split(),"1000001 0100010 0010100 0001000 0001000 0011100 0001000".split(),"0001000 0010100 0100010 1111111 0001000 0001000 0011100".split(),"1111111 0000001 0011111 0010000 0011100 0000100 0011100".split()]; gl=((Q*1000).astype(int)%4); uu,vv=(u-7)//2,(w-7)//2; ok=z&(u>=7)&(u<21)&(w>=7)&(w<21)
    for q in range(4): B_=np.array([[c=='1' for c in r.ljust(7,'0')] for r in RU[q]]); m=ok&(gl==q); m2=m&B_[np.clip(vv,0,6),np.clip(uu,0,6)]; s.a[m2]=hx('#a45ce8'); m3=m2&((u+w)%4<2); s.a[m3]=hx('#d8a0ff')
    s.vrch(['#0c0816','#161026','#22183a','#32244e','#483468'],28,22,71,'#06040c'); o,Q,u,w=deska(s,72,['#201434','#38244e','#54386e','#745290','#9a76b4'],20,15,1,.22,.12,praskl=.3); s.stena(o); n=s.face&(s.fy>10)&(s.fy<=20)&(Q>.8)&(np.abs(u-10)<3)&(w>3)&(w<12); s.a[n]=hx('#d080ff'); s.okraj('#c8a0e4','#0a0614'); kob(s,10*T+2,6*T,23*T,2*T-4,'#8c2446','#e8b850')
    X,Y=11*T,3*T+22
    glow(s,X,Y,110,'#a040e0',.45)
    for r_,c in((64,'#140a20'),(62,'#e8b850'),(59,'#a87830'),(57,'#3c2454'),(43,'#1c0c2c'),(41,'#ffd070'),(38,'#a06820'),(36,'#0a0412')): s.el(X,Y,r_*1.15,r_*.72,c)
    for i in range(16): a=i/16*math.tau; x,y=X+math.cos(a)*57,Y+math.sin(a)*35.5; s.f(round(x)-2,round(y)-2,4,4,'#c070ff'); s.f(round(x)-1,round(y)-1,2,2,'#ffe8ff')
    dx,dy=(s.xx-X)/41.4,(s.yy-Y)/26; rr=np.hypot(dx,dy); an=np.arctan2(dy,dx); v=.5+.5*np.sin(an*3+rr*9); m=rr<.97; v=v*np.clip(rr*1.2,0,1)*.9; s.a[m]=ramp(['#0a0412','#1c0a34','#3c1468','#6c28a8','#a850e8','#e8a8ff'],v,.9)[m]; s.el(X,Y,7,4.4,'#040108')
    for x,y in((4.5*T,7*T),(17.5*T,7*T),(5.6*T,14*T),(16.4*T,14*T)):
        Yy=int(y)-15; pochoden(s,int(x),Yy) if s.face[min(s.h-1,Yy),int(x)] else None
    paty(s,73,C[1:],.8); s.uloz(150)
def kolo():
    dc=zdeko('world3.py',"rk('kolo'"); s=M('kolo',puv('kolo',dc,grd('world3.py','z=["####')),dc); C=['#5c4c78','#8474a0','#a898c0','#c8bcd8','#e4dcf0']; C2=['#241c40','#382e5c','#4e4278','#685a94','#8878b0']
    a,Q,u,w=deska(s,90,C,28,28,0,.10,.06,praskl=0); b,*_=deska(s,91,C2,28,28,0,.10,.06,praskl=0); ch=((s.xx//28+s.yy//28)%2).astype(bool); s.a[:]=np.where(ch[...,None],a,b)
    ve=np.abs(vn(s.h,s.w,19,92)+.35*vn(s.h,s.w,7,93)-.68)<.012; s.a[ve&ch]=hx('#a898c0'); s.a[ve&~ch]=hx('#7c6ca8'); d=(np.abs(u-14)+np.abs(w-14)<=3)&~ch; s.a[d]=hx('#e8b850')
    s.vrch(['#120c20','#1e1632','#2c2246','#40325e','#5c4a7c'],28,22,94,'#0a0614'); o,Q,u,w=deska(s,95,['#4c3444','#7c5c5c','#a88474','#ccaa8c','#ecd4ac'],24,15,1,.18,.08,praskl=.1); s.stena(o); p=s.face&(s.xx%56<9); s.a[p]=ramp(['#5c4030','#a87c48','#e8bc68','#fff0b0'],.75-np.abs(s.xx%56-3)/8.,.5)[p]; n=s.face&(s.fy>21)&(s.fy<25); s.a[n]=hx('#e8b850'); n=s.face&(s.fy==22); s.a[n]=hx('#8c6028'); s.okraj('#fff0c8','#140c1c')
    for x in range(6,12):   # praporce na zadní stěně
        if x in(6,11): c='#b83050'
        elif x in(7,10): c='#3c6cc8'
        else: continue
        X=x*T+14; Y=[k for k in range(s.h) if s.face[k,X]][0]+4; s.f(X-7,Y,14,18,hx(c)*.45); s.f(X-6,Y,12,17,c); s.f(X-6,Y,2,17,np.minimum(255,hx(c)*1.35)); s.f(X-6,Y+13,12,2,'#ffd870'); s.f(X-2,Y+4,4,4,'#ffd870'); s.f(X-1,Y+3,2,6,'#fff4c0'); s.f(X-8,Y-2,16,2,'#e8b850')
    kob(s,8*T+2,3*T,13*T,2*T-4,'#982844','#f0c860'); X,Y=9*T,5.4*T; an=np.arctan2((s.yy-Y)/.78,(s.xx-X)/1.12); R=np.hypot((s.xx-X)/1.12,(s.yy-Y)/.78)
    def pr(a_,b_,c): m=(R>=a_)&(R<b_); s.a[m]=(hx(c)[None]*(1+(vn(s.h,s.w,3,96)[m]-.5)*.16)[:,None])
    pr(0,114,'#1c1430'); pr(0,112,'#f0c860'); pr(0,109,'#a87830'); pr(0,107,'#3c2e64'); m=(R<104)&(R>=74); k=((an/math.tau*36)%1); s.a[m]=(ramp(['#54449a','#7464bc','#9c8cdc'],.5+(np.floor(an/math.tau*36)%2-.5)*.7+(vn(s.h,s.w,3,97)-.5)*.2,.4))[m]; g=m&((k<.05)|(np.abs(R-89)<.7)); s.a[g]=hx('#3c2e64'); pr(71,74,'#f0c860'); pr(69,71,'#a87830'); pr(0,69,'#2c2150')
    for q,(r1,r2,c1,c2) in enumerate(((64,26,'#f8d878','#c08c38'),)):   # osmicípá hvězda velmistrů
        k=(an+math.pi/2)/math.tau*8; f=np.abs((k%1)-.5)*2; rad=r2+(r1-r2)*np.where((np.floor(k+.5)%2)==0,1.,.72)*f**1.35; m=R<rad; s.a[m&((k%1)<.5)]=hx(c2); s.a[m&((k%1)>=.5)]=hx(c1); e=m&(R>rad-1.5); s.a[e]=hx('#6c4418')
    pr(0,27,'#6c4418'); pr(0,25,'#fff4cc'); pr(0,21,'#f0c860'); pr(0,17,'#a02c4c'); pr(0,14,'#d84868'); m=(R<9)&(s.yy<Y-1)&(s.xx<X); s.a[m]=hx('#ff90a4')
    for q in range(16): a_=q/16*math.tau; x,y=X+math.cos(a_)*63*1.12,Y+math.sin(a_)*63*.78; s.f(round(x)-1,round(y)-1,3,3,['#ff7088','#78b8ff','#8ce078','#ffd860'][q%4]); s.f(round(x)-1,round(y)-1,1,1,'#ffffff')
    paty(s,98,['#241c40','#4e4278','#8474a0','#c8bcd8'],.4); s.uloz(160)
if __name__=='__main__':
    for k in(sys.argv[2:] or('gym4','gym5','gym6','krater','kolo','cave','temple')): globals()[k]()
