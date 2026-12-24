"""Kulisy scén 6.3 (480×408, horních 88 řádků je jen na výšku drženém mobilu): fitko, restaurace, obývák s gaučem, obývák s krbem, zimní jezero, moře. python3 sceny.py složka_hry"""
import numpy as np, math, sys, json, re
from PIL import Image, ImageDraw
from scipy import ndimage as ndi
from epx import epx
D=sys.argv[1]; OY=88; W,H=480,408
src=open('pokoje.py').read(); P={'__name__':'p'}; exec(src[:src.index('def zrc')],P); R=P['R']; N=P['N']; hx=P['hx']
src=open('bg44.py').read().replace('W,H=480,320','W,H=480,408').replace('np.tile(B4,(80,120))','np.tile(B4,(102,120))'); B={'__name__':'b'}; exec(src[:src.index('def pl2')],B); src2=src[src.index('def glowd'):src.index('def grass_plat')]; exec(src2,B)
grad,noise,fbm,cumulus,mountains,conifer,glowd,put,DI,yy,xx=[B[k] for k in('grad','noise','fbm','cumulus','mountains','conifer','glowd','put','DI','yy','xx')]
At={0:Image.open('game/assets/mons.png'),1:Image.open('game/assets/mons.png')}; NM=[q['n'] for q in json.load(open('t/names.json'))]
def mon(n): k=NM.index(n); return np.array(At[0].crop((k%10*236,k//10*164,k%10*236+236,k//10*164+164)))
def platno(seed=1): s=R(1,1,seed); s.w,s.h=W,H; s.a=np.zeros((H,W,3)); return s
def uloz(s,n,barev=120):
    a=s.a if hasattr(s,'a') else s; im=Image.fromarray(np.clip(a,0,255).astype(np.uint8)).quantize(barev,method=Image.Quantize.MEDIANCUT,dither=0); im.save(f'{D}/assets/{n}.png'); print(n,im.size)
def ramecek(s,x,y,w,h,c='#c8923c',v='#1c2430',t=4):
    c=hx(c); s.mul(x+3,y+4,w,h,.62); s.f(x,y,w,h,c*.42); s.f(x+1,y+1,w-2,h-2,c); s.f(x+1,y+1,w-2,1,c*1.3); s.f(x+1,y+1,1,h-2,c*1.18); s.f(x+1,y+h-2,w-2,1,c*.7); s.f(x+w-2,y+1,1,h-2,c*.74); s.f(x+t-1,y+t-1,w-2*t+2,h-2*t+2,c*.42); s.f(x+t,y+t,w-2*t,h-2*t,v)
def cihly(s,y0,y1,c,c2,w=24,h=9,seed=5):
    rn=np.random.RandomState(seed); a,b=hx(c),hx(c2); s.f(0,y0,W,y1-y0,b)
    for j,y in enumerate(range(y0,y1,h)):
        for x in range(-(j%2)*(w//2),W,w):
            k=a*(1+rn.uniform(-.10,.09)); hh=min(h-1,y1-y); s.f(x,y,w-1,hh,k); s.f(x,y,w-1,1,k*1.13); s.f(x,y+hh-1,w-1,1,k*.84); s.f(x+w-2,y,1,hh,k*.86)
            for _ in range(3): s.f(x+rn.randint(1,w-5),y+rn.randint(1,max(2,hh-1)),rn.randint(1,4),1,k*(.88 if rn.rand()<.6 else 1.10))
def prkna(s,y0,y1,c,seed=3,h0=5,h1=13):
    """podlaha v perspektivě: prkna dopředu širší"""
    rn=np.random.RandomState(seed); c=hx(c); y=y0; i=0
    while y<y1:
        t=(y-y0)/max(1,y1-y0); h=int(round(h0+(h1-h0)*t)); x=-rn.randint(0,60)
        while x<W:
            w=int(rn.randint(50,110)*(.8+t*.7)); k=c*(1+rn.uniform(-.07,.06)); s.f(x,y,w,h,k); s.f(x,y,w,1,k*1.12); s.f(x,y+h-1,w,1,k*.74); s.f(x+w-1,y,1,h,k*.70)
            for _ in range(3+int(t*3)): a=rn.randint(3,max(4,w-20)); s.f(x+a,y+rn.randint(2,max(3,h-1)),rn.randint(8,26),1,k*.90)
            if rn.rand()<.2: a=rn.randint(8,w-8); s.f(x+a,y+h//2,4,2,k*.76); s.f(x+a+1,y+h//2,2,1,k*.62)
            x+=w
        y+=h
    for i in range(16): s.a[y0+i]*=1-.34*(1-i/16)**1.5
def stin(s,cx,cy,rx,ry,k=.72): m=((xx-cx)/rx)**2+((yy-cy)/ry)**2+DI*.25<1; s.a[m]*=k
def dv(k,flip=0): i=epx(N[k]); return i[:,::-1] if flip else i
def dej(s,k,x,y,flip=0,st=1): i=dv(k,flip); (stin(s,x+3,y-3,i.shape[1]/2+3,8) if st else None); s.spr(i,x,y)
def tapeta(s,y1,c,v,lam,orn='#e0b060',pan=58):
    c,v,L=hx(c),hx(v),hx(lam); s.f(0,0,W,y1,c)
    for x in range(0,W,40): s.f(x,0,20,y1,c*.91+v*.09); s.f(x,0,1,y1,c*.7+v*.3); s.f(x+20,0,1,y1,c*.74)
    o=hx(orn)
    for j,y in enumerate(range(8,y1-pan-10,30)):
        for x in range(10+(j%2)*20,W+20,40):
            k=c*.52+o*.48; k2=c*.75+o*.25
            for a,b in((0,-5),(0,-4),(-1,-3),(1,-3),(-2,-1),(2,-1),(-3,0),(3,0),(-2,1),(2,1),(-1,3),(1,3),(0,4),(0,5)): s.f(x+a,y+b,1,1,k)
            s.f(x-1,y-1,3,3,k2); s.f(x,y,1,1,o)
    s.a[:y1]*=np.linspace(.86,1.06,y1)[:,None,None]; y=y1-pan
    s.f(0,y-5,W,5,L*.5); s.f(0,y-4,W,2,L*1.35); s.f(0,y-2,W,1,L*.8); s.f(0,y,W,pan,L)
    for x in range(0,W,48):
        s.f(x+5,y+8,38,pan-20,L*.80); s.f(x+5,y+8,38,1,L*.55); s.f(x+5,y+8,1,pan-20,L*.60); s.f(x+5,y+pan-13,38,1,L*1.25); s.f(x+42,y+8,1,pan-20,L*1.18); s.f(x+8,y+11,32,pan-26,L*.90); s.f(x+8,y+11,32,1,L*1.10)
        for q in range(4): s.f(x+10+q*7,y+15+(q*5)%9,1,pan-38+(q*3)%7,L*.80)
    s.f(0,y1-7,W,6,L*.72); s.f(0,y1-7,W,1,L*1.2); s.f(0,y1-1,W,1,L*.35)
def okno(s,x,y,w,h,sc,ram='#e4c890',zav=None):
    """okno se scénou venku, křížem, parapetem a závěsy"""
    r=hx(ram); s.mul(x+3,y+4,w,h,.66); s.f(x,y,w,h,r*.42); s.f(x+1,y+1,w-2,h-2,r); s.f(x+1,y+1,w-2,2,r*1.12); s.f(x+1,y+h-3,w-2,2,r*.76); s.f(x+5,y+5,w-10,h-10,r*.42); s.a[y+6:y+h-6,x+6:x+w-6]=sc[:h-12,:w-12]
    s.f(x+w//2-2,y+6,4,h-12,r); s.f(x+w//2-2,y+6,1,h-12,r*1.12); s.f(x+w//2+1,y+6,1,h-12,r*.66); q=y+int(h*.44); s.f(x+6,q,w-12,4,r); s.f(x+6,q,w-12,1,r*1.12); s.f(x+6,q+3,w-12,1,r*.66)
    for i in range(7): s.a[y+6+i,x+6:x+w-6]*=.72+.04*i
    s.f(x-5,y+h-2,w+10,7,r*.42); s.f(x-4,y+h-1,w+8,5,r); s.f(x-4,y+h-1,w+8,1,r*1.12); s.f(x-4,y+h+3,w+8,1,r*.7)
    if zav:
        z=hx(zav); s.f(x-16,y-9,w+32,4,'#5c3418'); s.f(x-16,y-9,w+32,1,'#c88c4c'); s.f(x-20,y-10,5,6,'#d8a048'); s.f(x+w+15,y-10,5,6,'#d8a048')
        for a,sg in((x-14,1),(x+w-20,-1)):
            for i in range(34):
                hh=h+14-(i if sg>0 else 33-i)*.5; k=z*(.78+.30*math.sin(i*.75)+.08*math.sin(i*2.1)); s.f(a+i,y-5,1,hh,k)
            s.f(a,y+int(h*.62),34,4,'#e8b850'); s.f(a,y+int(h*.62)+3,34,1,'#a87424')
def noc(w,h,seed=3,mesto=1,snih=1):
    o=grad(np.repeat((np.arange(h)/h)[:,None],w,1),['#0c1040','#1c2468','#38408c','#6858a0'],12); rn=np.random.RandomState(seed); st=rn.rand(h,w)<.010; st[int(h*.7):]=0; o[st]=hx('#fff4d0')
    if mesto:
        for z,c in((0,'#2c3474'),(1,'#141a44')):
            x=-4
            while x<w:
                bw=rn.randint(9,17); bh=int(h*(.22 if z else .34)+rn.randint(0,int(h*.2))); o[h-bh:h,max(0,x):x+bw]=hx(c); o[h-bh:h-bh+1,max(0,x):x+bw]=hx('#e8f0ff') if snih and z else hx(c)*1.4
                if z:
                    for a in range(x+2,x+bw-3,4):
                        for b in range(h-bh+4,h-3,6):
                            if rn.rand()<.5 and 0<=a<w-1: o[b:b+3,a:a+2]=hx('#ffd878' if rn.rand()<.8 else '#ffb060')
                x+=bw+rn.randint(0,3)
    return o
def mesic(o,cx,cy,r,srp=0):
    y,x=np.mgrid[:o.shape[0],:o.shape[1]]; d=np.hypot(x-cx,y-cy); di=np.tile(B['B4'],(o.shape[0]//4+1,o.shape[1]//4+1))[:o.shape[0],:o.shape[1]]
    for q,a in((3.4,.10),(2.5,.13),(1.7,.18)): m=d+di*4<r*q; o[m]=o[m]*(1-a)+hx('#ffe8b8')*a
    m=d<r; m&=~(np.hypot(x-cx-r*.42,y-cy-r*.22)<r*.92) if srp else m; v=np.clip(.5-(x-cx)/r*.3-(y-cy)/r*.3+di*.25,0,1); c=grad(v,['#d8b880','#f4dca8','#fff4d4','#fffdf0'],5); o[m]=c[m]
def cinka(s,x,y,c,w=22):
    c=hx(c); s.f(x-w//2+6,y-1,w-12,3,'#8890a4'); s.f(x-w//2+6,y-1,w-12,1,'#d8e0f0')
    for sx in(x-w//2,x+w//2-7): s.f(sx,y-6,7,13,hx('#14141c')); s.f(sx+1,y-5,5,11,c); s.f(sx+1,y-5,2,11,c*1.25); s.f(sx+1,y+4,5,2,c*.7); s.f(sx+2,y-3,1,5,np.minimum(255,c*1.5))
def fitko():
    s=platno(11); y1=292; cihly(s,0,y1,'#38486c','#1e2844',26,10,4); s.a[:y1]*=np.linspace(.70,1.10,y1)[:,None,None]
    for x in(0,132,278,470): s.f(x-7,0,16,y1,'#2c3a58'); s.f(x-7,0,2,y1,'#5c7098'); s.f(x+7,0,2,y1,'#161e34'); [s.f(x-3,y,8,2,'#22304c') for y in range(20,y1,34)]
    s.f(0,186,W,7,'#8c1c30'); s.f(0,187,W,4,'#e84858'); s.f(0,187,W,1,'#ff8890'); s.f(0,194,W,2,'#f0b838')
    # spodní polstrovaný pás
    s.f(0,232,W,60,'#1c2236')
    for x in range(0,W,40): s.f(x+1,234,38,54,'#2c3450'); s.f(x+1,234,38,2,'#4c5880'); s.f(x+1,234,2,54,'#404a70'); s.f(x+37,236,2,52,'#1e2438'); s.f(x+1,286,38,2,'#161a2a'); [s.f(x+a,b,2,2,'#101424') for a,b in((5,239),(33,239),(5,281),(33,281))]
    # zářivky
    for x in(80,240,400): s.f(x-50,98,100,12,'#10141f'); s.f(x-48,99,96,9,'#a8b8d0'); s.f(x-46,101,92,6,'#f4fbff'); s.f(x-46,106,92,1,'#b8d8f8'); s.f(x-2,88,4,10,'#10141f')
    # zrcadlo
    ramecek(s,290,110,180,116,'#a8b4c8','#5c7898',5); m=(xx>=296)&(xx<464)&(yy>=116)&(yy<220); g=grad((yy-116)/104*.6+(xx-296)/168*.3,['#7c9cc0','#5c7ca4','#46628c','#3c5478'],10); s.a[m]=g[m]
    for a,b in((330,26),(372,8),(430,18)): q=m&(np.abs(xx+(yy-116)*.5-a)<b/2)&((DI>.0)|(b<10)); s.a[q]=s.a[q]*.72+hx('#cfe4ff')*.28
    # tabule a plakát
    ramecek(s,12,106,116,72,'#d0a040','#18202c',5); s.f(17,111,106,1,'#0c1018'); s.f(100,170,16,3,'#e8e8e0'); s.f(84,171,8,2,'#e05060')
    ramecek(s,140,104,136,76,'#f0e4c8','#f0a838',4); m=(xx>=144)&(xx<272)&(yy>=108)&(yy<176); an=np.arctan2(yy-150,xx-190)/math.tau*20; q=m&((an%1)<.5); s.a[q]=hx('#fcd070'); g=mon('Grizzlam'); ys,xs=np.where(g[...,3]>127); g=g[ys.min():ys.max()+1,xs.min():xs.max()+1]; g=g[:64]; 
    for j in range(g.shape[0]):
        for i in range(g.shape[1]):
            if g[j,i,3]>127 and 144<=148+i<272: s.a[112+j,148+i-8 if 148+i-8>=144 else 144]=g[j,i,:3]
    # podlaha: gumové dlaždice s barevnou drtí
    rn=np.random.RandomState(8); y=y1; j=0; hs=[14,17,20,23,26,29]
    for h in hs:
        w=int(34*(1+j*.20)); x0=240-w*8-(w//2 if j%2 else 0)
        for i in range(18):
            k=hx('#3a3442' if (i+j)%2 else '#46404e')*(1+rn.uniform(-.05,.05)); X=x0+i*w; s.f(X,y,w,h,k*.72); s.f(X+1,y+1,w-2,h-2,k); s.f(X+1,y+1,w-2,1,k*1.2)
        y+=h; j+=1
    q=(rn.rand(H,W)<.020)&(yy>y1+1); s.a[q]=s.a[q]*.5+hx('#8890a8')*.5; q=(rn.rand(H,W)<.007)&(yy>y1+1); s.a[q]=hx('#c84858')*.8; q=(rn.rand(H,W)<.007)&(yy>y1+1); s.a[q]=hx('#4c88c8')*.8
    for i in range(14): s.a[y1+i]*=1-.42*(1-i/14)**1.4
    # stojan s činkami
    stin(s,68,300,66,8)
    for x in(16,116): s.f(x,228,8,72,'#0c0e16'); s.f(x+1,229,3,70,'#5c6480'); s.f(x+4,229,3,70,'#2c3248')
    for y in(244,268,292): s.f(18,y,104,6,'#0c0e16'); s.f(19,y+1,102,2,'#6c7490'); s.f(19,y+3,102,2,'#363c54')
    for j,(y,C) in enumerate(((237,('#d84048','#3878c8','#38a058','#e8b830')),(261,('#606a80','#8850b8','#d87830','#38a0a8')),(285,('#303848','#303848','#c84060','#303848')))): [cinka(s,34+i*24,y,c) for i,c in enumerate(C)]
    # stojan na velkou činku a kotouče u zdi vpravo
    stin(s,452,300,34,7)
    for r_,c in((22,'#303848'),(17,'#b83040'),(11,'#e0b030')): cx,cy=452+(22-r_)*.5,300-r_; d=np.hypot(xx-cx,yy-cy); m=d<r_; s.a[m]=hx('#0c0e16'); m=d<r_-1; v=grad(np.clip(.6-(xx-cx)/r_*.3-(yy-cy)/r_*.35+DI*.2,0,1),[c,c],3)*(np.clip(.95-(xx-cx)/r_*.22-(yy-cy)/r_*.25,.6,1.35))[...,None]; s.a[m]=v[m]; m=(d<r_*.72)&(d>r_*.62); s.a[m]*=.7; m=d<3; s.a[m]=hx('#d8e0f0')
    q=((np.abs(yy-396)<12)&(np.abs(xx-240)<150)); uloz(s,'s_fit')
def restaurace():
    s=platno(12); y1=294; tapeta(s,y1,'#5c1c28','#8c3040','#6c3c20','#d89848',62)
    # police s lahvemi a talíři
    for x,w in((118,96),(268,96)):
        s.mul(x,190,w,8,.62); s.f(x,184,w,6,'#3c1c0c'); s.f(x,184,w,2,'#c8884c'); s.f(x+1,186,w-2,3,'#8c5428')
        for i in range(8):
            X=x+6+i*11
            if (i+x)%3==0: d=((xx-X-3)/6.5)**2+((yy-176)/7.5)**2; m=d<1; s.a[m]=hx('#3c3440'); m=d<.8; s.a[m]=hx('#f0f0f4'); m=(d<.42)&(d>.28); s.a[m]=hx('#4878c0')
            else: c=hx(['#2c7c4c','#a83c3c','#d8a040','#385c9c'][i%4]); hh=[22,18,25,20][i%4]; s.f(X-1,184-hh+7,9,hh-7,c*.4); s.f(X,184-hh+8,7,hh-8,c); s.f(X+1,184-hh+9,2,hh-11,np.minimum(255,c*1.55)); s.f(X+2,184-hh,4,8,c*.45); s.f(X+3,184-hh+1,2,7,c*1.1); s.f(X+2,184-hh-2,4,3,'#d8c088'); s.f(X+1,184-hh+13,5,4,'#f4ecd8')
    ramecek(s,26,166,66,56,'#c8923c','#22302c',5); [s.f(34,190+i*7,40-i*6,2,'#c8d8c0') for i in range(4)]; [s.f(80,190+i*7,5,2,'#f0d070') for i in range(4)]
    ramecek(s,390,166,64,56,'#d8a848','#7cc0e0',5); g=mon('Taya'); ys,xs=np.where(g[...,3]>127); g=g[ys.min():ys.min()+46,xs.min():xs.max()+1]
    for j in range(g.shape[0]):
        for i in range(g.shape[1]):
            if g[j,i,3]>127 and 395<=392+i<449 and j<44: s.a[173+j,392+i]=g[j,i,:3]
    # lampy
    for x in(104,240,376):
        s.f(x-1,0,2,134,'#2c0c10'); 
        for j in range(20): hw=6+j*1.15; m=(yy.astype(int)==134+j)&(np.abs(xx-x)<=hw); u=(xx-x)/hw; k=grad(np.clip(.62-u*.45+DI*.16,0,1),['#7c4410','#b87420','#e8a838','#ffe088'],7); s.a[m]=k[m]
        s.f(x-6,133,12,2,'#5c300c'); s.f(x-29,154,58,2,'#5c300c'); s.f(x-26,156,52,2,'#fff4c0')
    prkna(s,y1,H,'#7c4a28',5,6,15); s.a[y1:]*=.72; uloz(s,'s_jid')
    # stůl s ubrusem (průhledné okolí), řádky 182–254 hry
    o=np.zeros((76,W,4)); y0=4
    for j in range(76):
        if j<50: t=j/50; a,b=46-32*t,434+32*t; 
        else: a,b=14,466
        if j<2: continue
        for x in range(int(a),int(b)):
            u=(x-a)/(b-a)*14; k=int(u); 
            if j<50: r=int((j/50)**.8*4.0); red=(k+r)%2; c=hx('#d83c48') if red else hx('#fbf3ea'); c=c*(1.0 if (k%2==0)==(r%2==0) else .93); c=c*(1.03-.10*(1-t))
            else: f=math.sin(x*.23)*.5+math.sin(x*.071+2)*.5; red=k%2; c=(hx('#b42c3c') if red else hx('#e4d6cc'))*(.92+.13*f-(j-50)*.004)
            if ((x*7+j*13)%11)<2: c=c*.965
            o[j,x,:3]=np.clip(c,0,255); o[j,x,3]=255
    a=o[...,3]>0; e=a&~ndi.binary_erosion(a); o[e,:3]=hx('#5c1c24'); o[50,14:466,:3]=hx('#fff8f0'); o[51,14:466,:3]*=.86
    for x in(96,172,240,308,384):   # talíře
        Yc=36; X,Y=np.meshgrid(np.arange(W),np.arange(76)); 
        for rx,ry,dy,c in((31,10,4,'#7c2c34'),(30,10,0,'#8c98ac'),(29,9,0,'#f8fafc'),(22,6.4,.6,'#c8d2e0'),(20.6,5.4,1,'#eef2f8')): m=((X-x)/rx)**2+((Y-Yc-dy)/ry)**2<1; o[m,:3]=hx(c)*(.80 if c=='#7c2c34' else 1); o[m,3]=255
        m=(((X-x)/25.5)**2+((Y-Yc)/7.7)**2<1)&(((X-x)/24)**2+((Y-Yc)/7)**2>1); o[m,:3]=hx('#4880c8')
    Image.fromarray(np.clip(o,0,255).astype(np.uint8)).save(f'{D}/assets/s_stul.png')
def girlanda(s,y=98):
    for k in range(3):
        for i in range(161): u=i/160; Y=int(y+4*u*(1-u)*24); s.f(k*160+i,Y,1,2,'#1c3c24'); 
        for i in range(0,160,4): u=i/160; Y=y+4*u*(1-u)*24; s.f(k*160+i-1,Y-2,3,2,'#2c6c38'); s.f(k*160+i,Y+2,3,2,'#3c8c48')
def obyvak(krb):
    s=platno(13+krb); y1=294; tapeta(s,y1,'#46305c' if not krb else '#50304c','#6c4c84' if not krb else '#7c4c68','#6c4430','#e8b860',56)
    if not krb:
        o=noc(148-12,104-12,4); mesic(o,104,20,11,1); okno(s,166,108,148,104,o,zav='#b03854')
        for x,k in((58,'knih1'),(422,'knih3')): dej(s,k,x,300)
        prkna(s,y1,H,'#a0683c',6,6,14)
        kob(s,240,362,216,38,'#8c2848','#f0b850','#b83c5c')
        # gauč: opěradlo, sedák, područky, prošití
        def dil(x,y,w,h,c,r=5):
            c=hx(c); m=(xx>=x)&(xx<x+w)&(yy>=y)&(yy<y+h)&~((np.minimum(xx-x,x+w-1-xx)+np.minimum(yy-y,y+h-1-yy))<r-2); s.a[m]=hx('#0c1c28'); m2=ndi.binary_erosion(m); v=1.16-(yy-y)/h*.42-(xx-x)/w*.10+noise(21,1.2,1.2)*.12-.06; s.a[m2]=(c*v[...,None])[m2]; t=m2&~np.roll(m2,2,0); s.a[t]=np.minimum(255,c*1.5)
        stin(s,240,312,186,12)
        dil(70,212,340,64,'#2c6c80'); [dil(80+i*108,218,104,50,'#38849c',7) for i in range(3)]
        for i in range(3):
            for a,b in((28,16),(52,30),(76,16)): s.f(80+i*108+a,218+b,3,3,'#1c4c60'); s.f(80+i*108+a,218+b,2,1,'#78c0d4')
        [dil(80+i*108,262,104,26,'#4498b0',5) for i in range(3)]; dil(72,284,336,22,'#2c6c80'); dil(52,240,32,68,'#347c94',8); dil(396,240,32,68,'#347c94',8); s.f(64,308,10,6,'#3c2010'); s.f(406,308,10,6,'#3c2010')
        for x,c in((108,'#e8a848'),(372,'#d85878')): dil(x-16,238,32,28,c,7); s.f(x-6,250,12,2,'#fff0d0')
        dej(s,'stolek',240,356); girlanda(s); uloz(s,'s_obv')
    else:
        o=noc(128-12,96-12,9); 
        for i in range(8): x=4+i*15; h=10+(i*7)%12; [o.__setitem__((slice(84-h-8+j,84-h-7+j),slice(max(0,x-j),x+j+1)),hx('#e8f0ff')) for j in range(8)]; o[84-h:84,x-6:x+7]=hx('#141a44'); (o.__setitem__((slice(84-h+4,84-h+8),slice(x-2,x+2)),hx('#ffd880')))
        okno(s,296,104,128,96,o,zav='#2c7c50')
        prkna(s,y1,H,'#a0683c',7,6,14); kob(s,300,358,150,34,'#8c2440','#f0b850','#b43854')
        # krb: kámen, římsa, ohniště
        x0,yb=180,300; stin(s,x0+50,yb+2,62,8); s.f(x0+2,194,96,106,'#2c1c24'); rn=np.random.RandomState(4); y=196
        for j,h in enumerate((13,12,14,12,13,14,12,14)):
            x=x0+4
            while x<x0+96:
                w=rn.randint(14,26); w=min(w,x0+96-x); k=hx(['#8c6c70','#7c5c64','#9c7c78','#846870'][rn.randint(4)]); s.f(x,y,w-1,h-1,k); s.f(x,y,w-1,2,k*1.2); s.f(x,y,1,h-1,k*1.1); s.f(x,y+h-3,w-1,2,k*.76)
                for _ in range(3): s.f(x+rn.randint(1,max(2,w-4)),y+rn.randint(2,h-3),2,1,k*.86)
                x+=w
            y+=h
        m=(np.abs(xx-(x0+50))<33)&(yy>=236)&(yy<298)&((((xx-(x0+50))/33)**2+((yy-250)/16)**2<1)|(yy>250)); s.a[ndi.binary_dilation(m,iterations=3)&~m]=hx('#b89088'); s.a[m]=hx('#160c14'); q=m&(yy>280); s.a[q]=hx('#2c1414')
        for a,b,c in((-22,292,'#6c3c20'),(-6,290,'#84502c'),(8,293,'#5c3018')): s.f(x0+50+a,b,22,6,'#1c0c08'); s.f(x0+51+a,b+1,20,4,c); s.f(x0+51+a,b+1,20,1,'#b87844')
        s.f(x0-8,188,116,12,'#3c1c0c'); s.f(x0-7,189,114,9,'#9c6030'); s.f(x0-7,189,114,2,'#e0a060'); s.f(x0-7,196,114,2,'#6c3c1c'); s.f(x0-4,298,108,8,'#4c3438'); s.f(x0-3,299,106,3,'#a08488')
        for i in range(0,112,4): s.f(x0-6+i,186+(i//4)%2,5,4,'#2c6c38' if (i//4)%2 else '#3c9048')
        for i,c in enumerate(('#e04848','#f0c040','#4888e0','#e04848','#f0c040')): s.f(x0+6+i*22,190,4,4,c); s.f(x0+6+i*22,190,2,1,'#ffffff')
        for i,c in enumerate(('#d03840','#388c50','#3c6cc8','#e09830')):   # punčochy
            x=x0+12+i*23; c=hx(c); s.f(x-1,199,11,16,c*.4); s.f(x-1,212,16,9,c*.4); s.f(x,203,9,12,c); s.f(x,213,14,6,c); s.f(x,203,2,14,c*1.3); s.f(x,218,13,1,c*.7); s.f(x-1,199,11,5,'#f8f8f8'); s.f(x-1,203,11,1,'#c0c8d8')
        dej(s,'knih2',450,300); girlanda(s); uloz(s,'s_obs')
def kob(s,cx,cy,rx,ry,c,z,c2):
    e=((xx-cx)/rx)**2+((yy-cy)/ry)**2; q=np.sqrt(e); n=noise(31,1.1,1.6); m=e<1; s.a[((xx-cx-2)/rx)**2+((yy-cy-5)/ry)**2<1]*=.62; s.a[m]=(hx(c)*(.90+.24*n)[...,None])[m]
    for a,b,k in((.93,1,hx(c)*.55),(.84,.90,hx(z)),(.80,.84,hx(z)*.62),(.52,.56,hx(z))): r=(q>=a)&(q<b); s.a[r]=(k*(.9+.2*n)[...,None])[r]
    r=q<.52; s.a[r]=(hx(c2)*(.88+.26*n)[...,None])[r]; an=np.arctan2((yy-cy)/ry,(xx-cx)/rx)/math.tau*28; r=(q>.62)&(q<.74)&(np.abs(an%1-.5)<.22); s.a[r]=hx(z)*.92; r=(q<.30)&(np.abs(an%4-2)<.8); s.a[r]=hx(z)*.9
def jezero():
    o=grad(yy/250,['#0a0c30','#161c58','#343c8c','#6858a4','#b07ca8'],22); rn=np.random.RandomState(6); st=(rn.rand(H,W)<.0065)&(yy<220); o[st]=hx('#dfe8ff'); st=(rn.rand(H,W)<.0011)&(yy<190); [o.__setitem__((min(H-1,max(0,y+a)),min(W-1,max(0,x+b))),hx('#fff8d8')) for y,x in np.argwhere(st) for a,b in((0,0),(1,0),(-1,0),(0,1),(0,-1))]
    q=np.exp(-((yy-(70+22*np.sin(xx*.016)+9*np.sin(xx*.05)))/26)**2)*(.35+.65*noise(9,30,3)); q=np.round(q*6+DI)/6; o=o*(1-.42*np.clip(q,0,1)[...,None])+hx('#58e8c0')*.42*np.clip(q,0,1)[...,None]
    mesic(o,392,134,20)
    for x,y,r in((385,128,4),(398,140,5),(393,124,2.5),(383,141,2.5)): m=np.hypot(xx-x,yy-y)<r; o[m]=o[m]*.84+hx('#c8a878')*.16
    hor=262; mountains(o,hor-6,84,14,58,['#1c2458','#2c3878','#4c5c9c','#7c8cc4'],snow=['#8c9cd4','#c0d0f0','#f0f6ff','#ffffff'],base='#5c5c9c')
    mountains(o,hor-2,40,33,40,['#161c4c','#222c64','#344484'],snow=['#8898cc','#b8c8ec','#e4ecfc'],base='#3c4888')
    # vesnička v dálce
    for x in(150,164,181,196): h=9+(x*3)%5; o[hor-h:hor,x-6:x+6]=hx('#1c1c40'); [o.__setitem__((slice(hor-h-6+j,hor-h-5+j),slice(x-j-1,x+j+1)),hx('#eef4ff')) for j in range(7)]; o[hor-h+3:hor-h+6,x-3:x-1]=hx('#ffd070'); o[hor-h+3:hor-h+6,x+2:x+4]=hx('#ffb050')
    C=['#0c1c38','#14304c','#1c4860','#2c6474']; Sn=['#ffffff','#b8c8ec']
    for i in range(34): conifer(o,i*15+rn.randint(-5,6),hor+rn.randint(0,4),rn.randint(26,46),['#101a40','#182858','#24386c'],('#d0dcf8','#8898c8'))
    m=(yy>=hor)&(yy<hor+13+4*np.sin(xx*.03)+2*np.sin(xx*.11)); sn=grad(np.clip((yy-hor)/16+noise(5,1.5,5)*.4-.1,0,1),['#ffffff','#e4ecff','#b8c8f0','#8c9cd4'],7); o[m]=sn[m]
    for x,h in((20,84),(56,62),(452,92),(418,58),(94,48),(376,44)): conifer(o,x,hor+9+h*.06,h,C,Sn)
    # voda s odrazem lesa a měsíce
    y0=(hor+13+4*np.sin(xx*.03)+2*np.sin(xx*.11)); k=yy>=y0; dp=np.clip((yy-hor-12)/130,0,1); wt=grad(np.clip(dp*1.05+DI*.05,0,1),['#4858a0','#34489c','#243484','#182464','#101844'],14); o[k]=wt[k]; e=k&(yy<y0+2); o[e]=hx('#dce8ff'); e=k&(yy>=y0+2)&(yy<y0+4); o[e]=hx('#5c70b8')
    w=noise(21,.7,11); rf=k&(yy<hor+58)&(np.sin(xx*.42+np.sin(xx*.09)*3)*14+38+hor-yy>0)&(w>.30); o[rf]=o[rf]*.62+hx('#101c44')*.38
    for y in range(hor+16,H):
        a=(y-hor-16)/130; half=8+a*34+4*math.sin(y*1.3); l=k[y]&(np.abs(xx[y]-392)<half*(.4+w[y]*1.1))&(w[y]>.46); o[y][l]=o[y][l]*.25+hx('#fff0c8')*.75; q=k[y]&(w[y]>.72); o[y][q]=o[y][q]*.62+hx('#90a8e0')*.38; q=k[y]&(w[y]<.24); o[y][q]*=.82
    uloz(o,'s_jez',128)
def more():
    hor=238; o=grad(yy/hor,['#1868c8','#3c9ce8','#84d0f8','#d0f0fc','#fff4dc'],18); glowd(o,84,92,150,'#fff8d0',.8); put(o,np.hypot(xx-84,yy-92)<17,'#fffdf0')
    for i,(cx,cy,z) in enumerate(((170,60,38),(330,96,44),(452,54,32),(250,146,26),(40,176,30),(410,180,28),(130,196,18))): cumulus(o,cx,cy,z,240+i,['#7cacdc','#b0d4f0','#dcf0fc','#ffffff','#ffffff'])
    # sopečný ostrov
    m=(yy>hor-62+np.abs(xx-352)*.82+4*np.sin(xx*.4))&(yy<hor)&(yy>hor-54); c=grad(np.clip(.55-(xx-352)*.010+(noise(61,3,3)-.5)*.6,0,1),['#3c4c5c','#5c6c74','#88988c','#b8c4a4'],6); o[m]=c[m]; m2=m&(yy>hor-16+4*np.sin(xx*.5)); o[m2]=grad(np.clip(.5+(noise(62,2,2)-.5),0,1),['#2c6c4c','#48985c','#7cc470'],5)[m2]; q=m&(yy<hor-50); o[q]=hx('#e87838')
    cumulus(o,362,hor-66,16,77,['#6c7484','#949cac','#bcc4d0','#d8dce4'],18)
    k=yy>=hor; dp=(yy-hor)/(H-hor); wt=grad(np.clip(dp*1.05,0,1),['#48b4e4','#2c90d4','#1c70bc','#1854a0','#123c80'],18); o[k]=wt[k]; w=noise(71,.75,10); w2=noise(72,1.2,22)
    for y in range(hor,H):
        a=(y-hor)/(H-hor); q=w[y]>.70; o[y][q]=o[y][q]*.55+hx('#a8e4fc')*.45; q=w[y]<.25; o[y][q]*=.84; q=(w2[y]>.74)&(w[y]>.5); o[y][q]=hx('#e8fbff'); l=(np.abs(xx[y]-84)<10+a*60)&(w[y]>.56); o[y][l]=o[y][l]*.3+hx('#fffbe0')*.7
    o[hor:hor+1]=hx('#c8f0ff'); uloz(o,'s_mor',128)
def pouzdro():
    s=platno(15); prkna(s,88,408,'#6c4428',9,18,18); s.a[88:]*=.78; oy=88
    # dřevěný rám s kováním
    X,Y,w,h=20,36+oy,440,204; s.mul(X+5,Y+7,w,h,.5); s.f(X,Y,w,h,'#24120a'); s.f(X+1,Y+1,w-2,h-2,'#9c5c2c'); s.f(X+1,Y+1,w-2,2,'#e09c58'); s.f(X+1,Y+1,2,h-2,'#c87c40'); s.f(X+1,Y+h-3,w-2,2,'#5c3014'); s.f(X+w-3,Y+1,2,h-2,'#6c3c1c'); rn=np.random.RandomState(4)
    for i in range(150): a,b=X+rn.randint(4,w-30),Y+rn.randint(4,h-4); s.f(a,b,rn.randint(8,24),1,'#8c5024')
    for a,b in((X,Y),(X+w-22,Y),(X,Y+h-22),(X+w-22,Y+h-22)): s.f(a-1,b-1,24,24,'#3c2008'); s.f(a,b,22,22,'#d8a038'); s.f(a,b,22,2,'#ffe490'); s.f(a,b,2,22,'#f4c860'); s.f(a,b+20,22,2,'#8c5c18'); s.f(a+20,b,2,22,'#a87020'); s.f(a+8,b+8,6,6,'#7c4c10'); s.f(a+9,b+9,4,4,'#fff0b0'); s.f(a+11,b+11,2,2,'#c89030')
    x0,y0,w,h=X+10,Y+10,w-20,h-20; s.f(x0,y0,w,h,'#2c0c18'); m=(xx>=x0+2)&(xx<x0+w-2)&(yy>=y0+2)&(yy<y0+h-2); n=noise(41,.9,.9)*.10+noise(42,6,6)*.16+.44-((xx-x0)/w+(yy-y0)/h)*.10; q=((xx-x0+(yy-y0))%23<1)|((xx-x0-(yy-y0))%23<1); n=np.where(q,n-.10,n); v=grad(np.clip(n+DI*.12,0,1),['#4c0c24','#6c1430','#8c2040','#a83454','#c04c6c'],5); s.a[m]=v[m]
    for i in range(9): s.a[y0+2+i,x0+2:x0+w-2]*=.60+.044*i; s.a[y0+2:y0+h-2,x0+2+i]*=.70+.033*i
    bd=np.array(Image.open(f'{D}/assets/odznaky.png').convert('RGBA'))[...,3]>127
    for k in range(6):
        cx,cy=102+k%3*138,94+k//3*88+oy; e=np.hypot(xx-cx+.5,(yy-cy+.5)); s.a[(e<42)&(e>=40)]=hx('#f0c050')*.92; s.a[(e<41)&(e>=40)]=hx('#a87020'); s.a[e<40]*=.62; r=(e<40)&(e>=37)&((yy-cy)+(xx-cx)*.6<0); s.a[r]*=.66; r=(e<40)&(e>=38)&((yy-cy)+(xx-cx)*.6>10); s.a[r]=s.a[r]*1.5+12
        M=np.zeros((H,W),bool); M[cy-36:cy+36,cx-36:cx+36]=bd[:,k*72:k*72+72]; s.a[M]*=.48; t=M&~np.roll(M,2,0); s.a[t]*=.55; t=~M&np.roll(M,1,0)&(e<38); s.a[t]=s.a[t]*1.4+14
    im=Image.fromarray(np.clip(s.a[88:],0,255).astype(np.uint8)).quantize(120,method=Image.Quantize.MEDIANCUT,dither=0); im.save(f'{D}/assets/s_pouz.png')
if __name__=='__main__':
    J=dict(fitko=fitko,restaurace=restaurace,obv=lambda:obyvak(0),obs=lambda:obyvak(1),jezero=jezero,more=more,pouzdro=pouzdro)
    for k in(sys.argv[2:] or J): J[k]()
