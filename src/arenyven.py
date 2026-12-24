"""Verze 6.3: každá aréna má vlastní budovu (196×118, čtyři roční období). python3 arenyven.py složka → přepíše budovy v assets/objects.png"""
import numpy as np, math, sys, json, re
from PIL import Image
from scipy import ndimage as ndi
import cv2
D=sys.argv[1]; W,H=196,118; yy,xx=np.mgrid[:H,:W].astype(float); B4=np.array([[0,8,2,10],[12,4,14,6],[3,11,1,9],[15,7,13,5]])/16-.47; DI=np.tile(B4,(30,49))[:H,:W]
hx=lambda s:np.array([int(s[i:i+2],16) for i in(1,3,5)],float) if isinstance(s,str) else np.asarray(s,float)
def vn(c,seed,cy=None): cy=cy or c; r=np.random.RandomState(seed).rand(H//cy+4,W//c+4).astype(np.float32); return np.clip(cv2.resize(r,None,fx=c,fy=cy,interpolation=cv2.INTER_CUBIC)[:H,:W],0,1)
def ramp(C,v,k=.30): C=np.array([hx(c) for c in C]); return C[np.clip(np.floor(v*(len(C)-1)+.5+DI*k),0,len(C)-1).astype(int)]
OUT='#2c1a2c'
class A:
    def __init__(s,sez): s.a=np.zeros((H,W,4)); s.s=sez; s.st=np.zeros((H,W),bool)   # st = místa, kde leží sníh (střechy)
    def put(s,m,c,strecha=0): c=np.asarray(c,float); s.a[m,:3]=(c[m] if c.ndim==3 else c); s.a[m,3]=255; s.st[m]=bool(strecha)
    def f(s,x,y,w,h,c): x,y,w,h=map(int,(x,y,w,h)); s.put((xx>=x)&(xx<x+w)&(yy>=y)&(yy<y+h),hx(c))
    def ob(s,m,c=OUT): e=m&~ndi.binary_erosion(m); s.a[e,:3]=hx(c); s.a[e,3]=255
    def zed(s,x,y,w,h,C,bw=9,bh=6,seed=1,sv=.55,var=.22,ob=1,strecha=0):
        m=(xx>=x)&(xx<x+w)&(yy>=y)&(yy<y+h); j=((yy-y)//bh).astype(int); u=(xx-x+(j%2)*(bw//2)); i=(u//bw).astype(int); q=np.random.RandomState(seed).rand(60,60)[j%60,i%60]; uu,vv=u%bw,(yy-y)%bh; v=sv+(q-.5)*var-((xx-x)/w-.35)*.22+(vn(4,seed+3)-.5)*.10
        v=np.where(vv==1,v+.10,v); v=np.where((uu==0)|(vv==0),v-.24,v); v=np.where(yy-y<5,v-.20*(1-(yy-y)/5),v); s.put(m,ramp(C,v),strecha); 
        if ob: s.ob(m)
        return m
    def val(s,x,y,w,h,C,bh=6,seed=1,bw=9):   # válcová věž
        m=(xx>=x)&(xx<x+w)&(yy>=y)&(yy<y+h); n=np.clip((xx-x-w/2+.5)/(w/2),-1,1); L=np.arcsin(n)*w/2; pr=np.sqrt(np.clip(1-n*n,0,1))*2.4; Y=yy-y+2.4-pr; j=(Y//bh).astype(int); u=L+400+(j%2)*(bw/2); i=(u//bw).astype(int); q=np.random.RandomState(seed).rand(90,90)[j%90,i%90]
        v=.72-np.abs(n+.35)*.42+(q-.5)*.16; v=np.where((Y%bh<1)|(u%bw<1),v-.18,v); v=np.where(Y%bh//1==1,v+.05,v); v=np.where(yy-y<6,v-.22*(1-(yy-y)/6),v); s.put(m,ramp(C,v)); s.ob(m); return m
    def kuzel(s,cx,y0,y1,rw,C,rada=6,supiny=0,ex=1.0,seed=5):   # kuželová střecha s taškami
        t=np.clip((yy-y0)/(y1-y0),0,1); hw=rw*t**ex+.6; n=np.clip((xx-cx)/np.maximum(hw,.6),-1,1); m=(yy>=y0)&(yy<y1+3*np.sqrt(np.clip(1-n*n,0,1)))&(np.abs(xx-cx)<=hw); L=np.arcsin(n)*rw*.5; Y=yy-y0-3*np.sqrt(np.clip(1-n*n,0,1)); j=(Y//rada).astype(int); u=L+300+(j%2)*3.5; v=.70-np.abs(n+.38)*.46; q=np.random.RandomState(seed).rand(80,120)[j%80,(u//7).astype(int)%120]; v+=(q-.5)*.12
        d=(u%7-3)**2/9+((Y%rada)/rada)**2; v=np.where(d>1.05 if supiny else (Y%rada<1)|(u%7<1),v-.20,v); v=np.where(Y%rada//1==1,v+.06,v); s.put(m,ramp(C,v),1); s.ob(m); return m
    def sikma(s,x0,x1,y0,y1,ux,C,rada=6,supiny=0,seed=8):   # sedlová střecha z boku (lichoběžník)
        t=np.clip((yy-y0)/(y1-y0),0,1); a,b=x0+ux*(1-t),x1-ux*(1-t); m=(yy>=y0)&(yy<y1)&(xx>=a)&(xx<=b); j=((yy-y0)//rada).astype(int); u=xx+(j%2)*4; q=np.random.RandomState(seed).rand(40,60)[j%40,(u//8).astype(int)%60]; v=.70-t*.26-((xx-x0)/(x1-x0)-.3)*.16+(q-.5)*.14; Y=(yy-y0)%rada; d=((u%8-3.5)**2)/12+(Y/rada)**2
        v=np.where(d>1.05 if supiny else (Y<1)|(u%8<1),v-.20,v); v=np.where(Y//1==1,v+.07,v); s.put(m,ramp(C,v),1); s.ob(m); return m
    def kop(s,cx,cy,rx,ry,C,zebra=0,strecha=1):
        nx,ny=(xx-cx)/rx,(yy-cy)/ry; m=(nx*nx+ny*ny<=1)&(yy<=cy); z=np.sqrt(np.clip(1-nx*nx-ny*ny,0,1)); v=np.clip(-nx*.38-ny*.36+z*.42+.16,0,1); 
        if zebra: L=np.arcsin(np.clip(nx/np.sqrt(np.clip(1-ny*ny,.02,1)),-1,1))/math.pi*zebra; v=np.where((L%1)<.12,v-.22,v)
        s.put(m,ramp(C,v),strecha); s.ob(m); return m
    def oblouk(s,cx,y0,y1,w,c): m=(np.abs(xx-cx+.5)<w/2)&(yy<y1)&((yy>=y0+w/2)|(((xx-cx+.5)/(w/2))**2+((yy-y0-w/2)/(w/2))**2<=1)); (s.put(m,c) if c is not None else None); return m
    def okno(s,cx,y0,y1,w,ram,C,fn=None):
        o=s.oblouk(cx,y0-2,y1+2,w+4,hx(ram)); s.ob(o); m=s.oblouk(cx,y0,y1,w,None); v=.75-(yy-y0)/(y1-y0)*.6+(np.abs((xx-cx+yy)*.5%9-4)<1.2)*.18; s.put(m,ramp(C,v)); s.ob(m,hx(ram)*.45); fn(m) if fn else None; return m
    def dvere(s,cx,C,kam,sv='#fff0b0',w=26,y0=80):
        for k,c in((8,hx(kam)*.42),(6,hx(kam)),(1,hx(kam)*.36)): m=s.oblouk(cx,y0-k/2,H-1 if k>1 else H-1,w+k,c)
        o=s.oblouk(cx,y0-3,H-1,w+6,None)&~s.oblouk(cx,y0-.5,H-1,w+1,None); an=np.arctan2(yy-y0-w/2,xx-cx+.5); g=o&(((yy<y0+w/2)&(np.abs((an*3.2)%1)<.16))|((yy>=y0+w/2)&((yy%7)==0))); s.a[g,:3]=hx(kam)*.62; l=o&~np.roll(o,1,0); s.a[l,:3]=np.minimum(255,hx(kam)*1.25)
        m=s.oblouk(cx,y0+1,H-2,w-1,None); v=.62-np.abs((xx-cx+.5)/(w/2)+.2)*.25+(vn(2,31,9)-.5)*.24; s.put(m,ramp(C,v)); z=m&(((xx-cx+20)%5)<1); s.a[z,:3]*=.72; z=m&(np.abs(xx-cx+.5)<1); s.a[z,:3]*=.45
        for y in(y0+12,H-11): z=m&(yy>=y)&(yy<y+2); s.a[z,:3]=hx('#5c5468'); z=m&(yy==y); s.a[z,:3]=hx('#a8a0b8')
        for a in(-4,3): s.f(cx+a-.5,H-19,2,3,sv); 
        sh=m&~np.roll(m,3,0); s.a[sh,:3]*=.55; s.f(cx-w/2-5,H-3,w+10,3,'#1c1424'); s.f(cx-w/2-4,H-3,w+8,2,'#a8a4b4'); s.f(cx-w/2-4,H-3,w+8,1,'#dcd8e4')
    def rims(s,x,y,w,c,h=5): c=hx(c); s.f(x,y,w,h,c*.35); s.f(x+1,y+1,w-2,h-2,c); s.f(x+1,y+1,w-2,1,np.minimum(255,c*1.28)); s.f(x+1,y+h-2,w-2,1,c*.72)
    def sloup(s,x,y,w,h,c):
        c=hx(c); m=(xx>=x)&(xx<x+w)&(yy>=y)&(yy<y+h); n=(xx-x-w/2+.5)/(w/2); k=1.1-np.abs(n+.35)*.42; k=np.where(((xx-x).astype(int)%3)==2,k-.10,k); s.put(m,np.clip(c[None,None]*k[...,None],0,255)); s.ob(m); s.rims(x-2,y-3,w+4,c,5); s.rims(x-2,y+h-4,w+4,c,5)
    def prapor(s,x,y,h,c,z='#ffe8a0'): c=hx(c); s.f(x-2,y-2,13,3,OUT); s.f(x-1,y-1,11,1,'#e8b850'); m=(xx>=x)&(xx<x+9)&(yy>=y+1)&(yy<y+h-np.abs(xx-x-4)*-.9-3.6); s.put(m,c); s.a[m&(xx==x+1),:3]=np.minimum(255,c*1.3); s.a[m&(xx==x+7),:3]=c*.72; s.ob(m); s.f(x+3,y+5,3,5,z); s.f(x+2,y+6,5,3,z)
    def vlajka(s,x,y,c,d=1): s.f(x,y,1,14,'#e8d8c0'); s.f(x-1,y-1,3,2,'#ffd860'); [s.f(x+1 if d>0 else x-9+k,y+1+k//3,9-k if d>0 else 9-k,1,c) for k in range(0)]; m=(xx>x)&(xx<x+11)&(np.abs(yy-y-5-np.sin((xx-x)*.8)*1)<4-(xx-x)*.30); s.put(m,hx(c)); s.a[m&(yy<y+4),:3]=np.minimum(255,hx(c)*1.25)
    def znak(s,im,cx,cy): h,w=im.shape[:2]; x,y=int(cx-w/2),int(cy-h/2); m=np.zeros((H,W),bool); q=np.zeros((H,W,3)); a=max(0,-y); m[y+a:y+h,x:x+w]=im[a:,:,3]>110; q[y+a:y+h,x:x+w]=im[a:,:,:3]; d=ndi.binary_dilation(m)&(s.a[...,3]>0)&~m; s.a[d,:3]*=.5; s.put(m,q)
    def konec(s,seed):
        m=s.a[...,3]>0; e=m&~ndi.binary_erosion(m,np.array([[0,1,0],[1,1,1],[0,1,0]])); s.a[e,:3]=hx(OUT)
        r=np.random.RandomState(seed)
        if s.s==3:   # sníh na všech střechách
            n=2.4+vn(5,seed+1)[0]*7+vn(2,seed+2)[0]*1.6; st=s.st; c=np.zeros((H,W)); 
            for y in range(1,H): c[y]=np.where(st[y],np.where(st[y-1],c[y-1]+1,1),0)
            z=st&(c<=n[None]); s.a[z,:3]=hx('#f2f7ff'); z2=st&(c>n[None]-1.6)&(c<=n[None]); s.a[z2,:3]=hx('#bcd2ec'); z3=st&(c>n[None])&(c<=n[None]+1); s.a[z3,:3]*=.72; z4=st&(c==1); s.a[z4,:3]=hx(OUT); z5=st&(c==2); s.a[z5,:3]=hx('#ffffff')
        else:
            Y,X=np.where(s.st)
            if s.s in(0,2) and len(Y): 
                for k in r.randint(0,len(Y),16 if s.s==2 else 9): c=(['#ffb0cc','#ffffff'] if s.s==0 else ['#f0a030','#d85c28','#f8d050'])[r.randint(2 if s.s==0 else 3)]; s.f(X[k],Y[k],2,1,c)
        s.a[s.a[...,3]<128]=0; return np.clip(s.a,0,255).astype(np.uint8)
def kvitky(s,pts,C,r,G=('#2c6c34','#4c9c40')):
    for x,y in pts: s.f(x-2,y,5,2,G[0]); s.f(x-1,y-1,3,2,G[1])
    for x,y in pts[::2]: c=C[r.randint(len(C))]; s.f(x-1,y-1,3,1,c); s.f(x,y-2,1,3,c); s.f(x,y-1,1,1,'#fff4b0')
KV=[['#ff8cb8','#ffd84a','#ffffff'],['#f04848','#ffb040','#ff70a0'],['#f08828','#e04c28','#f8c040'],['#d83040','#ffffff']]
GR=[['#1c4c2c','#2c6c34','#4c9c40','#84c850'],['#1c4c2c','#286830','#40903c','#6cb848'],['#54481c','#7c6824','#a88c30','#d8b048'],['#1c4038','#2c5c4c','#4c8068','#e4f0f8']]
KAM=['#4c4458','#6c6478','#9088a0','#b4acc0','#d4cce0','#ece8f4']; KRM=['#6c5444','#94785c','#bc9c78','#dcc09c','#f0dcbc','#fcf0d8']
def gym(s,z):   # skleník plný květin
    r=np.random.RandomState(3+s.s); P=['#3c2458','#5c3c84','#7c58a8','#9c7cc8','#bca0e4','#dcc8f8']; s.zed(74,98,120,19,KAM,11,6,4); m=(((xx-134)/59)**2+((yy-99)/74)**2<=1)&(yy<99); s.put(m,hx('#1c5058'))
    G=GR[s.s]
    for k in range(150):   # listí uvnitř
        a,b=r.randint(78,190),r.randint(46,99); q=((xx-a)/r.randint(5,10))**2+((yy-b)/r.randint(4,7))**2<1; v=.55-(yy-b)*.06-(b-70)*.006; w=m&q&(yy>54+ (np.abs(xx-134)*.12)); s.a[w,:3]=ramp(G,v)[w]
    for k in range(34):
        a,b=r.randint(82,186),r.randint(60,96); c=KV[s.s][r.randint(len(KV[s.s]))]
        if m[b,a]: s.f(a-1,b,3,1,c); s.f(a,b-1,1,3,c); s.f(a,b,1,1,'#fff8c0')
    g=np.clip(.30+(99-yy)/74*.42,0,1); s.a[m,:3]=s.a[m,:3]*(1-g[m][:,None]*.55)+hx('#a8e8f0')*(g[m][:,None]*.55); l=m&(np.abs((xx-134)/59+.52+((yy-99)/74)**2*.30)<.055); s.a[l,:3]=s.a[l,:3]*.35+hx('#ffffff')*.65
    for t in(-1,-.80,-.46,0,.46,.80,1): X=134+59*t*np.sqrt(np.clip(1-((yy-99)/74)**2,0,1)); e=m&(np.abs(xx-X)<1.5); s.a[e,:3]=hx('#efe6fb'); e=m&(xx-X>=.5)&(xx-X<1.5); s.a[e,:3]=hx('#a894cc')
    for Y in(76,54,38): e=m&(np.abs(yy-Y-((xx-134)/59)**2*3)<1.1); s.a[e,:3]=hx('#efe6fb'); e=m&(yy-Y-((xx-134)/59)**2*3>=.3)&(yy-Y-((xx-134)/59)**2*3<1.1); s.a[e,:3]=hx('#a894cc')
    e=m&~ndi.binary_erosion(m,iterations=3)&(yy<97); s.a[e,:3]=ramp(P[2:],.9-(xx-75)/118*.7)[e]; s.st|=e&(yy<60); s.rims(72,96,123,'#9c7cc8',6); s.rims(122,20,24,'#9c7cc8',6); s.kop(134,21,9,12,P); s.f(133,3,2,7,'#e8b850'); s.f(132,2,4,3,'#ffe890')
    for x in range(80,190,8): kvitky(s,[(x,112),(x+4,114)],KV[s.s],r,(G[1],G[2]))
    s.zed(9,38,62,79,KRM,10,6,6,.60); m=(yy>=3)&(np.abs(xx-39.5)<=(yy-3)*.92+1)&(yy<43); j=((yy)//6).astype(int); u=xx+(j%2)*4; v=.66-(xx-39)/39*.20+(np.random.RandomState(7).rand(20,40)[j%20,(u//8).astype(int)%40]-.5)*.16; v=np.where((yy%6<1)|(u%8<1),v-.2,v); s.put(m,ramp(P,v),1); s.ob(m); s.f(38,0,4,4,'#e8b850')
    s.sloup(9,46,7,69,'#ece0f8'); s.sloup(63,46,7,69,'#ece0f8'); s.dvere(40,['#4c2c18','#744824','#a06c38','#c89454'],'#d8cce8'); s.znak(z,40,50)
    p=[(40+math.cos(a)*19,97+math.sin(a)*21) for a in np.linspace(math.pi*1.02,math.pi*1.98,13)]; kvitky(s,[(int(a),int(b)) for a,b in p]+[(20,104),(21,110),(60,104),(59,110)],KV[s.s],r,(G[1],G[2]))
def gym2(s,z):   # vodní palác s akvárii
    P=['#0c3c54','#14606c','#1c8c94','#34b4b4','#70dcd0','#c0fcec']; BL=['#4c6078','#7488a0','#a0b4c8','#c8d8e4','#e8f2f8','#ffffff']; s.zed(74,64,120,53,BL,12,7,11,.66); s.rims(72,62,124,'#e8f2f8',6)
    r=np.random.RandomState(5)
    for k,cx in enumerate((97,134,171)):
        def ryby(m,k=k,cx=cx):
            for q in range(3): a,b,c=cx+r.randint(-9,8),84+q*8+r.randint(-2,3),('#ff9c40','#ffd850','#ff70a0')[(q+k)%3]; d=1 if (q+k)%2 else -1; [s.f(a+t*d,b-(1 if t in(1,2) else 0),1,3 if t in(1,2) else 1,c) for t in range(4)]; s.f(a-2*d,b-1,1,3,c); s.f(a+3*d,b,1,1,'#ffffff')
            for q in range(5): a,b=cx+r.randint(-11,11),r.randint(76,106); s.f(a,b,1,1,'#d0fcff')
            for q in(-10,-6,7,10): h=r.randint(5,12); [s.f(cx+q+(t//2)%2,109-t,1,1,'#38a860') for t in range(h)]
        s.okno(cx,71,110,27,'#f0dca0',['#0c3470','#1458a0','#1c84c8','#38b4e4','#90ecf8'],ryby)
    for cx in(78,115.5,153,190): s.sloup(cx-3,70,6,46,'#e4eef4')
    s.rims(74,112,120,'#8ca4bc',5); s.sikma(74,195,40,64,10,P,6,1)
    for k in range(6):   # hřeben z vln
        cx=92+k*17; m=((xx-cx)**2/72+(yy-41)**2/64<1)&(yy<43); v=.86-(yy-33)*.06-(xx-cx)*.02; s.put(m,ramp(P,v),1); s.ob(m); q=((xx-cx-3)**2+(yy-38)**2<10); s.put(q&m,hx('#0c4c60')); q=((xx-cx-2)**2+(yy-38.5)**2<3.4); s.put(q&m,hx('#c0fcec')); s.f(cx-6,36,4,1,'#ffffff')
    s.val(10,36,60,81,BL,7,12,12); s.kuzel(40,0,36,35,P,7,1,.92); s.f(39,0,2,3,'#ffe890'); s.dvere(40,['#0c3c54','#14606c','#2090a0','#48c0c0'],'#f0dca0'); s.znak(z,40,58)
    for x,h in((14,14),(66,11)):   # praménky do kamenné mísy
        m=(np.abs(xx-x)<2)&(yy>=104-h)&(yy<112); s.put(m,hx('#70d4f0')); s.f(x-1,104-h,1,h+8,'#e8fcff'); s.f(x-5,111,11,6,OUT); s.f(x-4,112,9,4,'#a0b4c8'); s.f(x-4,111,9,2,'#90ecf8')
def gym3(s,z):   # ledový hrad
    I=['#2c3c78','#4c64a4','#7c9ccc','#a8c8e8','#d4ecfc','#ffffff']; P=['#141448','#24246c','#383c98','#5458c0','#7c84e0','#b4bcff']; s.zed(74,68,120,49,I,12,8,21,.60)
    for x in range(75,190,12): s.zed(x,61,8,9,I,20,20,22,.74,strecha=1)
    s.zed(118,40,34,77,I,12,8,23,.66); s.kuzel(135,2,41,22,P,6,0,1.05); 
    for cx,y in((91,30),(179,24)): s.val(cx-13,y+22,26,117-y-22,I,8,24+cx,10); s.kuzel(cx,y-6,y+22,16,P,6)
    G=['#8c5418','#d89030','#ffd050','#fff4b0']
    for cx,y0,y1,w in((91,72,96,11),(179,68,94,11),(135,58,84,14)): s.okno(cx,y0,y1,w,'#e4f4ff',G)
    def hv(cx,cy,R,c1,c2): an=np.arctan2(yy-cy,xx-cx+.01)+math.pi/2; k=(an/math.tau*5)%1; rad=R*(.44+.56*np.abs(k-.5)*2); m=np.hypot(xx-cx,yy-cy)<=rad; s.put(m,hx(c1)); s.a[m&(k>=.5),:3]=hx(c2); s.ob(m,'#6c4418')
    hv(135,95+3,9,'#fff0a0','#e0a838'); hv(135,5,6,'#fff4b0','#f0c048')
    for x in range(78,192,7):   # rampouchy
        h=3+(x*7)%6; [s.f(x+t//3,76+t if 74<x<118 or x>152 else 0,max(1,3-t//2),1,'#eefaff') for t in range(h) if not 118<=x<153]
    s.val(10,38,60,79,I,8,28,12); s.kuzel(40,0,38,36,P,6,0,.95); s.f(39,0,2,2,'#ffffff'); s.dvere(40,['#1c1c58','#30348c','#4c54b8','#7480dc'],'#dceeff'); s.znak(z,40,60)
    for cx,sz in((82,9),(152,8),(189,10)): [s.put((np.abs(xx-cx-a)<w_*(1-(117-yy)/h))&(yy>117-h)&(yy<117),ramp(I[1:],.85-(xx-cx-a)*.09)) for a,h,w_ in((-3,sz+4,3.4),(2,sz+9,3.8),(5,sz,3))]
def gym4(s,z):   # stupňovitá pyramida
    K=['#2c3428','#4c5840','#6c785c','#909c7c','#b4bc9c','#d4d8bc']; G=GR[s.s] if s.s!=3 else GR[1]; r=np.random.RandomState(9)
    for k,(w,y) in enumerate(((122,100),(104,83),(86,66),(68,49),(50,32))): s.zed(134-w/2,y,w,17+(1 if k==0 else 0),K,13,8,30+k,.56); s.rims(134-w/2-2,y-2,w+4,'#c0c8a4',5); s.st[int(y-1):int(y+1),int(134-w/2-1):int(134+w/2+1)]=1
    s.zed(118,14,32,18,K,8,6,37,.62); s.rims(113,9,42,'#c0c8a4',6); s.st[9:13,114:154]=1; s.f(126,18,16,14,'#141c14'); s.f(128,20,4,3,'#ffd850'); s.f(136,20,4,3,'#ffd850'); s.f(130,26,8,2,'#ffa030')
    for y in range(34,117,4): s.f(124,y,20,4,'#5c6850'); s.f(124,y,20,1,'#d4d8bc'); s.f(124,y+3,20,1,'#38402c')   # schodiště
    for x in(120,144): s.f(x,33,4,84,'#39432f'); s.f(x+1,33,2,83,'#a8b08c')
    for q,(x,y) in enumerate(((104,58),(164,58),(94,75),(174,75),(84,92),(184,92))): s.f(x-5,y-6,10,10,'#2c3428'); s.f(x-4,y-5,8,8,'#8c986c'); s.f(x-3,y-3,2,2,'#1c2418'); s.f(x+1,y-3,2,2,'#1c2418'); s.f(x-2,y+1,4,1,'#1c2418')
    n=vn(6,41)
    for k in range(46):   # mech a liány
        x=r.randint(76,192); Y=[y for w,y in((122,100),(104,83),(86,66),(68,49),(50,32)) if abs(x-134)<w/2-2]
        if not Y or 118<x<150: continue
        y=Y[r.randint(len(Y))]; L=r.randint(4,15); X=x
        for t in range(L): X=x+int(round(math.sin(t*.6+x)*1)); s.f(X,y+t,2,1,G[1]); s.f(X,y+t,1,1,G[2]); (s.f(X-2+(t//3%2)*3,y+t,3,1,G[3]) if t%3==1 else None)
    m=(xx>=6+(117-yy)*.05)&(xx<74-(117-yy)*.05)&(yy>=32)&(yy<117); s.zed(6,32,68,85,K,12,8,44,.58); s.rims(2,26,76,'#c0c8a4',8); s.rims(12,14,56,'#c0c8a4',7); s.zed(16,18,48,10,K,8,8,45,.60); s.st[14:17,13:67]=1; s.st[26:29,3:77]=1
    for x in(8,64): s.zed(x,36,8,81,K,8,9,46,.74)
    s.dvere(40,['#2c2414','#4c3c1c','#74602c','#a08c44'],'#a8b088'); s.znak(z,40,54)
    for k in range(26):
        x=r.randint(6,74); L=r.randint(5,22); 
        if 25<x<56: L=min(L,5)
        for t in range(L): X=x+int(round(math.sin(t*.5+x)*1.2)); s.f(X,33+t,2,1,G[1]); s.f(X,33+t,1,1,G[2]); (s.f(X-2+(t//3%2)*3,33+t,3,1,G[3]) if t%3==1 else None)
    s.zed(181,56,15,61,K,15,12,48,.70); m=(yy>=44)&(yy<57)&(np.abs(xx-188)<=(yy-44)*.62+.6); s.put(m,ramp(['#8c5418','#d89030','#ffd050','#fff4b0'],.9-(xx-183)*.07)); s.ob(m); s.rims(179,54,17,'#c0c8a4',5)
    for y in(64,76,88,100): s.f(185,y,7,7,'#39432f'); s.f(186,y+1,5,5,'#8cc850' if y%24==16 else '#ffd050'); s.f(187,y+2,3,3,'#39432f')
    for x,y in((70,116),(8,116)):   # kapradí u paty
        for a in np.linspace(-2.7,-.45,8): [s.f(round(x+math.cos(a)*t),round(y+math.sin(a)*t*.9+t*t*.035),2,1,G[1+(t>4)+(t>8)]) for t in range(12) if 0<=x+math.cos(a)*t<194]
def gym5(s,z):   # kovárna v sopce
    K=['#1c1018','#342028','#50343c','#704c50','#946c68','#bc948c']; P=['#4c1010','#78201a','#a83824','#d05830','#ec8848','#ffc080']; L=['#8c2010','#d84818','#ff8c28','#ffd050','#fff8c0']; r=np.random.RandomState(12)
    for cx,y,w in((104,16,24),(166,8,28)):   # komíny
        m=(np.abs(xx-cx)<w/2*(.72+.28*(yy-y)/60))&(yy>=y)&(yy<70); n=(xx-cx)/(w/2); j=((yy-y)//6).astype(int); v=.64-np.abs(n+.35)*.42+(np.random.RandomState(cx).rand(30,40)[j%30,((xx+j%2*4)//8).astype(int)%40]-.5)*.2; v=np.where(((yy-y)%6<1)|((xx+j%2*4)%8<1),v-.2,v); s.put(m,ramp(K,v)); s.ob(m); s.rims(cx-w*.36-4,y-3,w*.72+8,'#8c6460',7); s.f(cx-w*.36,y-3,w*.72,2,'#ff9c30'); s.f(cx-w*.36+2,y-3,w*.72-4,1,'#fff0a0')
        g=m&(np.abs(vn(7,60+cx,9)-.5)<.035)&(yy>y+8); s.a[g,:3]=hx('#ff7820')
    s.zed(74,66,120,51,K,13,8,51,.52); s.sikma(72,196,44,68,14,P,6)
    I=np.abs(vn(13,53,9)-.5); g=(I<.045)&(xx>75)&(xx<193)&(yy>70)&(yy<114); s.a[g,:3]=hx('#c83c18'); g=(I<.020)&(xx>75)&(xx<193)&(yy>70)&(yy<114); s.a[g,:3]=hx('#ffa030')
    for cx in(94,134,174):
        def zar(m,cx=cx): v=(yy-78)/30+np.sin(xx*.7+cx)*.12+(vn(3,54+cx,4)-.5)*.3; s.a[m,:3]=ramp(L,v)[m]; g=m&((xx-cx+20)%6<1); s.a[g,:3]=hx('#241018'); g=m&(np.abs(yy-93)<1); s.a[g,:3]=hx('#241018')
        s.okno(cx,76,108,22,'#a47c74',L,zar)
    for x in(74,111,151,187): s.zed(x,66,7,51,K,7,9,57,.78)
    s.rims(74,112,120,'#8c6460',5)
    m=(xx>=8)&(xx<72)&(yy>=34)&(yy<117); s.zed(8,34,64,83,K,12,8,58,.60)
    # koruna z plamenů nad vchodem
    for cx,h,w in((16,20,9),(28,27,10),(40,34,12),(52,27,10),(64,20,9)):
        t=np.clip((36-yy)/h,0,1); c=cx+np.sin(t*3+cx)*2*t; m=(yy>36-h)&(yy<37)&(np.abs(xx-c)<w*.72*(1-t)**.75+.6); v=.85-t*.55-np.abs(xx-c)/w*.4; s.put(m,ramp(P,v),1); s.ob(m)
    s.rims(4,32,72,'#a47c74',7); s.dvere(40,['#2c1418','#4c2420','#743c28','#a86038'],'#bc948c','#ffd050'); s.znak(z,40,58)
    for x in(12,68): g=np.hypot((xx-x),(yy-84)*.8); s.f(x-3,88,7,5,OUT); s.f(x-2,89,5,3,'#8c6460'); [s.f(x-w//2,y,w,1,c) for y,w,c in((87,5,'#e85820'),(86,5,'#ff8c28'),(85,5,'#ffb040'),(84,3,'#ffd860'),(83,3,'#ffd860'),(82,1,'#fff0a0'),(81,1,'#ff9c30'))]
def gym6(s,z):   # bouřková elektrárna
    K=['#1c1840','#342c64','#50468c','#7468b4','#a094d8','#d0c8f8']; P=['#241044','#40206c','#643498','#8c54c4','#b484e8','#e0c0ff']; M=['#2c3048','#4c5470','#74809c','#a4b0c8','#d4dcec','#ffffff']; s.zed(74,66,120,51,K,20,13,61,.56,.14)
    for x in range(76,192,20):
        for y in(69,82,95,108): s.f(x+2,y,2,2,'#d0c8f8'); s.f(x+3,y+1,1,1,'#1c1840')
    s.rims(72,62,124,'#a094d8',6)
    def civka(cx,y0,y1,w,R):
        n=0
        for y in range(y0,y1,5): k=.55+.45*(y-y0)/(y1-y0); hw=w*k; m=(np.abs(xx-cx)<hw)&(yy>=y)&(yy<y+4); v=.85-np.abs((xx-cx)/hw+.35)*.6-(yy-y)*.06; s.put(m,ramp(['#5c3010','#94541c','#d08834','#f4c060','#fff0b0'],v)); s.f(cx-hw,y+4,hw*2,1,'#1c1840')
        m=(np.abs(xx-cx)<w+1)&(yy>=y0)&(yy<y1); s.kop(cx,y0,R*1.25,R*.62,M,0,1); m=((xx-cx)/R)**2+((yy-y0+R*.86)/R)**2<1; v=.84-(xx-cx)/R*.3-(yy-y0+R*.86)/R*.36; s.put(m,ramp(M,v),1); s.ob(m)
    civka(134,28,62,15,11); civka(92,42,62,9,7); civka(176,42,62,9,7)
    def blesk(p):
        for w,c in((3,'#5c8cff'),(1,'#f0ffff')):
            for (a,b),(c_,d) in zip(p,p[1:]):
                n=int(max(abs(c_-a),abs(d-b)))+1
                for t in range(n+1): s.f(round(a+(c_-a)*t/n)-w//2,round(b+(d-b)*t/n)-w//2,w,w,c)
    blesk([(98,35),(104,29),(108,33),(114,22),(118,27),(123,19)]); blesk([(170,35),(164,28),(160,33),(154,21),(150,26),(145,19)])
    for cx in(94,134,174):
        def ok(m,cx=cx): g=m&(np.abs((xx-cx)+np.where((yy//5)%2<1,(yy%5)-2,2-(yy%5)))<1.2); s.a[g,:3]=hx('#fff8b0')
        s.okno(cx,77,106,21,'#a4b0c8',['#141c54','#1c3c94','#2c74d0','#58c0f8','#c0f8ff'],ok)
    s.f(75,111,118,3,'#1c2c60'); s.f(75,112,118,1,'#58d0ff'); 
    s.zed(8,36,64,81,K,20,12,66,.62,.14); m=(yy>=2)&(yy<40)&(np.abs(xx-39.5)<=np.minimum(37,10+(yy-2)*1.1)); v=.70-(xx-39)/37*.26-(yy-2)/38*.14; v=np.where(np.abs((xx-39.5)/(10+(yy-2)*1.1)%.5)<.04,v-.2,v); s.put(m,ramp(P,v),1); s.ob(m); s.rims(2,37,75,'#a094d8',6); s.f(38,0,3,4,'#ffe890')
    for x in(9,63): s.f(x,44,7,72,'#1c1840'); s.f(x+1,45,5,71,'#50468c'); s.f(x+3,46,1,69,'#58d0ff')
    s.dvere(40,['#141c48','#28346c','#445498','#6c80c4'],'#a4b0c8','#58d0ff'); s.znak(z,40,60)
def kolo(s,z):   # palác velmistrů
    M=['#5c4c6c','#8c7c9c','#b8a8c4','#dcd0e4','#f4ecf8','#ffffff']; P=['#6c4010','#a06c1c','#d09830','#f0c450','#ffe48c','#fff8d0']; V=['#3c1440','#602060','#8c3480','#b850a0','#dc80c4','#ffc0ec']
    s.zed(76,58,118,59,M,14,8,71,.52); m=(yy>=58)&(yy<117)&(xx>=80)&(xx<190); 
    for cx in(98,122,146,170): s.okno(cx+.5,72,106,13,'#f0c450',['#3c1440','#702870','#b04c90','#e88cb8','#ffe0d0'])
    for x in(83,107,131,155,179): s.sloup(x-1,66,9,48,'#f4ecf8')
    s.rims(74,111,122,'#dcd0e4',6); s.rims(74,57,122,'#f0c450',8); m=(yy>=26)&(yy<58)&(np.abs(xx-135)<=(yy-26)*1.92+3); v=.62-(xx-135)/60*.12+(vn(5,73)-.5)*.1; s.put(m,ramp(M,v),0); e=m&(np.abs(np.abs(xx-135)-((yy-26)*1.92+3))<9); s.put(e,ramp(P,.75-(xx-75)/120*.35)); s.st|=e; s.ob(m)
    for a in range(9): an=math.pi*(1+a/8); [s.f(round(135+math.cos(an)*t*1.5),round(54+math.sin(an)*t*.86),2,1,'#f0c450') for t in range(8,18)]
    q=((xx-135)/9)**2+((yy-50)/8)**2<1; s.put(q,ramp(P,.9-(xx-128)*.03-(yy-43)*.04)); s.ob(q)
    s.f(131,19,9,9,OUT); s.f(132,20,7,7,'#d09830'); s.f(134,12,3,8,'#f0c450'); q=((xx-135)/7)**2+((yy-8)/7)**2<1; s.put(q&(yy>=4),ramp(P,.95-(xx-129)*.05)); s.ob(q&(yy>=4)); s.f(127,5,2,5,'#d09830'); s.f(142,5,2,5,'#d09830')   # pohár na štítu
    for x,c in((82,'#d84060'),(184,'#4878d8')): s.vlajka(x,42,c)
    s.zed(9,40,62,77,M,13,8,75,.60); s.kop(40,40,35,36,P,9); s.rims(4,38,73,'#f0c450',7); s.f(38,0,5,6,OUT); s.f(39,0,3,5,'#ffe48c'); s.sloup(9,48,8,67,'#f4ecf8'); s.sloup(63,48,8,67,'#f4ecf8'); s.dvere(40,V[:4],'#f0c450'); s.znak(z,40,61)
def strom(s,x,y,G):
    q=((xx-x)/7)**2+((yy-y+9)/9)**2<1; s.f(x-1,y-4,3,5,'#6c4428'); s.put(q,ramp(G,.74-(xx-x)*.035-(yy-y+9)*.04+(vn(2,int(x))-.5)*.5)); s.ob(q,'#16301c')
def center(s,z):   # léčebna
    R=['#5c1424','#8c2030','#c03840','#e05c54','#f48c78','#ffc4b0']; B=['#7c6c70','#ac9c98','#d4c8c0','#efe8e0','#fbf8f4','#ffffff']; s.zed(74,60,120,57,B,16,9,101,.66,.12); s.sikma(72,196,26,62,12,R,7); s.rims(70,60,126,'#f4ecec',6)
    s.f(160,12,16,26,OUT); s.f(161,13,14,24,'#b06048'); [s.f(161,y,14,1,'#7c4034') for y in range(16,38,4)]; s.rims(158,9,20,'#d8ccc4',6); s.st[9:11,158:178]=1
    for cx in(96,172): s.okno(cx,72,98,24,'#c87048',['#1c4c6c','#2c7898','#58b0c8','#a8e4ec','#e8fcff'],lambda m,cx=cx:(s.a.__setitem__((m&(np.abs(xx-cx)>8)&(yy>74),slice(0,3)),hx('#ff9ca4')),s.a.__setitem__((m&(np.abs(xx-cx)<1),slice(0,3)),hx('#c87048')),s.a.__setitem__((m&(np.abs(yy-85)<1),slice(0,3)),hx('#c87048')))); s.f(cx-14,100,28,6,OUT); s.f(cx-13,101,26,4,'#a86c3c'); s.f(cx-13,101,26,1,'#d89c5c'); r=np.random.RandomState(int(cx)); kvitky(s,[(cx-11+q*4,99) for q in range(6)],KV[s.s],r,(GR[s.s][1],GR[s.s][2]))
    q=(np.abs(xx-134)<16)&(np.abs(yy-88)<16); s.put(q,hx('#2c8c5c')); s.ob(q); q=(np.abs(xx-134)<14)&(np.abs(yy-88)<14); s.put(q,hx('#ffffff')); q=((np.abs(xx-134)<4)&(np.abs(yy-88)<11))|((np.abs(yy-88)<4)&(np.abs(xx-134)<11)); s.put(q,hx('#38b070')); s.a[q&~np.roll(q,1,0),:3]=hx('#90e8b0')
    s.f(75,111,118,6,'#a89898'); s.f(75,111,118,1,'#e0d4d0'); m=(yy>=36)&(yy<48)&(np.abs(xx-134)<20-(48-yy)*.2)&(yy>36); s.kop(134,56,17,20,R); s.okno(134,44,55,13,'#f4ecec',['#1c4c6c','#58b0c8','#e8fcff'])
    s.zed(9,40,62,77,B,16,9,102,.70,.10); m=(yy>=5)&(yy<42)&(np.abs(xx-39.5)<=(yy-5)*.80+7); j=(yy//7).astype(int); u=xx+(j%2)*4; v=.68-(xx-39)/39*.20+(np.random.RandomState(17).rand(20,40)[j%20,(u//8).astype(int)%40]-.5)*.14; v=np.where((yy%7<1)|(u%8<1),v-.2,v); s.put(m,ramp(R,v),1); s.ob(m); s.rims(2,40,76,'#f4ecec',6); s.dvere(40,['#2c6c84','#4c9cb0','#84d0dc','#d0f4f8'],'#f0d8c8','#ffffff'); s.znak(z,40,50); strom(s,14,116,GR[s.s]); strom(s,66,116,GR[s.s])
def lab(s,z):   # laboratoř
    P=['#143060','#1c4c8c','#3070b8','#5498d8','#88c4f0','#c8ecff']; B=['#5c6880','#8c9cb4','#bccad8','#e0eaf2','#f4f9fc','#ffffff']; M=['#3c4460','#6c7890','#9caabe','#ccd8e4','#f0f6fa','#ffffff']; s.zed(74,56,120,61,B,24,11,103,.66,.10); s.rims(70,52,126,'#5498d8',8)
    # hvězdářská anténa, solární panely a komínek
    s.f(96,34,3,18,'#6c7890'); m=(((xx-97)*.80+(yy-26)*.6)/16)**2+((-(xx-97)*.6+(yy-26)*.80)/6)**2<1; s.put(m,ramp(M,.75-(xx-97)*.02-(yy-26)*.02),1); s.ob(m); s.f(96,18,2,9,'#3c4460'); s.f(95,15,4,4,'#ff6070')
    for x in(118,140): m=(yy>=34)&(yy<52)&(xx>=x+(52-yy)*.4)&(xx<x+18+(52-yy)*.4); s.put(m,ramp(P,.35+(52-yy)*.02),1); s.a[m&(((xx-(52-yy)*.4-x)%6<1)|((yy-34)%6<1)),:3]=hx('#88c4f0'); s.ob(m)
    s.f(162,14,13,39,OUT); s.f(163,15,11,37,'#9caabe'); s.f(163,15,3,37,'#e0eaf2'); s.f(163,26,11,3,'#3070b8'); s.f(163,38,11,3,'#3070b8'); s.rims(160,10,17,'#ccd8e4',6); s.st[10:12,160:177]=1
    r=np.random.RandomState(23)
    for cx in(101,166):   # výlohy s baňkami
        w=44; m=(np.abs(xx-cx)<w/2+2)&(yy>=66)&(yy<104); s.put(m,hx('#3070b8')); s.ob(m); m=(np.abs(xx-cx)<w/2)&(yy>=68)&(yy<102); s.put(m,ramp(['#143050','#1c4c74','#2c7098','#68b8d0'],.8-(yy-68)/34*.6)); s.f(cx-w/2,89,w,2,'#c8d8e4')
        for q,c in enumerate(('#58e08c','#ff70a0','#ffd050','#70d8ff')):
            X=cx-16+q*11
            if q%2: s.f(X-1,78,3,4,'#e8f8ff'); t=((xx-X-.5)**2+(yy-85)**2<18); s.put(t,hx('#e8f8ff')); t=((xx-X-.5)**2+(yy-85)**2<9)|((np.abs(xx-X-.5)<3)&(yy>84)&(yy<88)); s.put(t&(yy>83),hx(c))
            else: s.f(X-2,75,5,14,'#e8f8ff'); s.f(X-1,80,3,8,c); s.f(X-1,78,3,1,'#ffffff')
        s.f(cx-w/2+2,95,14,6,'#6c7890'); s.f(cx-w/2+4,96,5,3,'#58e08c'); s.f(cx+4,93,12,8,'#9caabe'); s.f(cx+6,95,8,3,'#143050'); s.f(cx+7,96,3,1,'#58e08c'); q=m&(np.abs((xx-cx)*.8+yy-84)<3); s.a[q,:3]=s.a[q,:3]*.7+76
    s.rims(74,110,120,'#8c9cb4',7); s.val(9,40,62,77,B,10,104,14); s.kop(40,42,36,36,P,10); s.rims(3,40,74,'#e0eaf2',6); s.f(39,0,2,7,'#e0eaf2'); s.f(38,0,4,3,'#ff6070'); s.dvere(40,['#1c4c74','#3088b0','#68c0dc','#c8f0fc'],'#c8d8e4','#ffffff'); s.znak(z,40,55); strom(s,14,116,GR[s.s]); strom(s,66,116,GR[s.s])
SPO=dict(gym=KRM,gym2=['#4c6078','#7488a0','#a0b4c8','#c8d8e4'],gym3=['#2c3c78','#4c64a4','#7c9ccc','#a8c8e8'],gym5=['#1c1018','#342028','#50343c','#704c50'],gym6=['#1c1840','#342c64','#50468c','#7468b4'],kolo=['#5c4c6c','#8c7c9c','#b8a8c4','#dcd0e4'],center=['#7c6c70','#ac9c98','#d4c8c0','#efe8e0'],lab=['#5c6880','#8c9cb4','#bccad8','#e0eaf2'])
if __name__=='__main__':
    Zd=Image.open('game/assets/objects.png').convert('RGBA'); O=Image.open(f'{D}/assets/objects.png').convert('RGBA'); t=open(f'{D}/meta.js').read(); At={m[0]:list(map(int,m[1].split(','))) for m in re.findall(r'"(\w+)":\[(\d+,\d+,\d+,\d+)\]',t[t.index('ATLAS'):t.index('ROWH')])}
    n0=json.load(open('t/znaky.json')) if 0 else None; L=['gym','gym2','gym3','gym4','gym5','gym6','kolo','center','lab']; S=Image.new('RGBA',(196*4+30,122*9),(112,168,96,255))
    import os
    if not os.path.exists('t/znaky.npz'):
        q={}
        for k in L:
            x=At[k][0]; c=np.array(Zd.crop((x+71,12,x+125,68))); Y,X=np.mgrid[:56,:54]; m=np.hypot(X-26.5,Y-28.5)<25.4; c[np.hypot(X-26.5,Y-28.5)>=(23.3 if k=='kolo' else 25.4)]=0; q[k]=c
        np.savez('t/znaky.npz',**q)
    zn=np.load('t/znaky.npz')
    for i,k in enumerate(L):
        for sez in range(4):
            s=A(sez); (s.zed(64,86,16,31,SPO[k],8,6,99,.34) if k in SPO else None); globals()[k](s,zn[k]); a=Image.fromarray(s.konec(80+i)); O.paste(a,(At[k][0],sez*122)); S.alpha_composite(a,(sez*206,i*122+2))
    O.save(f'{D}/assets/objects.png'); S.convert('RGB').resize((S.size[0]*2,S.size[1]*2),0).save('t/arv.png'); print(S.size)
