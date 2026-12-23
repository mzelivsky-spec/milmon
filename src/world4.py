"""Verze 4.0: Říše ztracených věcí (mapa sen, trůn), pozadí soubojů 13 a 14"""
import json,random,numpy as np,cv2
from PIL import Image
T=28; L=json.load(open('src/lost.json')); LA=np.array(Image.open('game/assets/lost.png'))
def spr(n): x,y,w,h=L[n]; return LA[y:y+h,x:x+w]
def put(im,s,x,y):
    H,W=im.shape[:2]; h,w=s.shape[:2]; x0,y0=max(0,x),max(0,y); x1,y1=min(W,x+w),min(H,y+h)
    if x1<=x0 or y1<=y0: return
    q=s[y0-y:y1-y,x0-x:x1-x]; m=q[...,3]>127; im[y0:y1,x0:x1][m]=q[...,:3][m]
def shadow(im,cx,cy,rx,ry,k=.72):
    m=np.zeros(im.shape[:2],np.uint8); cv2.ellipse(m,(cx,cy),(rx,ry),0,0,360,1,-1); im[m>0]=(im[m>0]*k).astype(np.uint8)
R=np.random.RandomState(5)
def tile(z,x,y,w,h):
    """podlaha oblasti z ve čtverci T×T, souřadnice v bodech pro návaznost"""
    yy,xx=np.mgrid[y:y+T,x:x+T]; o=np.zeros((T,T,3),np.float32)
    if z=='p': # parkety
        k=yy//7; off=(k%2)*28+(k%3)*13; b=((xx+off)//42); v=((b*37+k*17)%5)/5; o[:]=(168,116,78); o*=(.88+.2*v)[...,None]; o[yy%7==0]=(112,70,52); o[(xx+off)%42==0]=(112,70,52); o[(yy%7==1)&(o[...,0]>130)]*=1.1
    elif z=='q': # deka z kousků látek
        P=T*2; a,b=x//P,y//P; r=random.Random(a*31+b*77); c=np.array(r.choice([(214,96,104),(92,140,206),(238,190,92),(112,176,120),(170,116,196),(236,150,170),(96,178,184)]),np.float32); c2=c*.78 if r.random()<.5 else np.minimum(c*1.25+14,255); lx,ly=xx%P,yy%P; o[:]=c; t=r.randint(0,4)
        if t==0: o[((lx+3)%14-7)**2+((ly+3)%14-7)**2<9]=c2
        elif t==1: o[(lx//6)%2==0]=c2
        elif t==2: o[((lx//7)+(ly//7))%2==0]=c2
        elif t==3: o[((lx+ly)//7)%2==0]=c2
        else: o[(lx%16<2)|(ly%16<2)]=c2
        e=(lx<2)|(ly<2); o[e]=c*.55; s=((lx==4)&(ly%6<4))|((ly==4)&(lx%6<4)); o[s]=(250,240,214)
    elif z=='k': # kuchyňské dlaždice
        c=((xx//T)+(yy//T))%2; o[:]=(236,226,204); o[c==1]=(110,176,178); m=(xx%T<1)|(yy%T<1); o[m]=(150,140,136); o[((xx%T==1)|(yy%T==1))&~m]*=1.08; o[((xx%T==T-1)|(yy%T==T-1))]*=.88
    elif z=='l': # koberec knihovny
        o[:]=(58,96,86); k=((xx%28-14)/9.)**2+((yy%28-14)/9.)**2; o[(np.abs(xx%28-14)+np.abs(yy%28-14))<10]=(74,118,102); o[(np.abs(xx%28-14)+np.abs(yy%28-14))<5]=(196,160,92); o[((xx+yy)%4==0)]*=.95
    elif z=='h': # pěnové puzzle
        C=[(240,122,112),(248,206,96),(122,196,132),(112,170,226),(206,140,216)]; o[:]=C[(x//T*2+y//T*3)%5]; 
        for ax,ay,s in((14,0,1),(0,14,1)): 
            n=C[((x//T-(ax==0))*2+(y//T-(ay==0))*3)%5]; m=((xx%T-ax)**2+(yy%T-ay)**2<26); o[m]=n; m2=((xx%T-ax)**2+(yy%T-ay)**2<36)&~m&((xx%T>0)&(yy%T>0)); o[m2]*=.8
        e=(xx%T==0)|(yy%T==0); o[e]*=.72
    elif z=='r': # pravítko
        o[:]=(246,212,110); o[(yy%T)%4==0]=(230,190,88); lx=xx%(4*T); o[(yy%7==0)&((xx-w)%112<8)]=(120,80,40); o[(yy%28==0)&((xx-w)%112<16)]=(90,56,30); o[(yy%7==0)&((xx-w)%112>=104)]=(120,80,40)
    return np.clip(o,0,255)
def build(rows,Z,W,H,seed=3):
    """složí obrázek: prázdno s hvězdami, vznášející se podlahy s hranou"""
    im=np.zeros((H*T,W*T,3),np.float32); yy,xx=np.mgrid[0:H*T,0:W*T]; n=cv2.resize(R.rand(H//4+2,W//4+2).astype(np.float32),(W*T,H*T),interpolation=cv2.INTER_CUBIC); n2=cv2.resize(R.rand(H//2+2,W//2+2).astype(np.float32),(W*T,H*T),interpolation=cv2.INTER_CUBIC); q=np.floor((n*.7+n2*.3)*6)/6; im[:]=(26,20,50); im+=q[...,None]*np.array((40,26,62),np.float32)
    r=random.Random(seed)
    for _ in range(W*H//2): x,y=r.randrange(W*T-3),r.randrange(H*T-3); c=r.choice([(255,250,220),(200,190,255),(150,140,210)]); im[y,x]=c; (r.random()<.25) and (im.__setitem__((slice(y-1,y+2),x),c),im.__setitem__((y,slice(x-1,x+2)),c)) if y>1 and x>1 else None
    fl=lambda x,y:0<=x<W and 0<=y<H and rows[y][x]!='#'
    for y in range(H):
        for x in range(W):
            if fl(x,y): im[y*T:y*T+T,x*T:x*T+T]=tile(Z(x,y),x*T,y*T,x,y)
    # hrany podlahy: čelo dolů, světlá linka nahoře, obrys
    for y in range(H):
        for x in range(W):
            if not fl(x,y): continue
            X,Y=x*T,y*T
            if not fl(x,y+1):
                h=min(16,H*T-(Y+T)); f=im[Y+T-1:Y+T,X:X+T].copy(); 
                for k in range(h): im[Y+T+k,X:X+T]=f[0]*(.52-.018*k)
                im[Y+T:Y+T+2,X:X+T]=f[0]*.34; (h>14) and im.__setitem__((slice(Y+T+h-2,Y+T+h),slice(X,X+T)),(14,10,30))
            if not fl(x,y-1): im[Y:Y+2,X:X+T]=(14,10,30); im[Y+2:Y+4,X:X+T]=np.minimum(im[Y+2:Y+4,X:X+T]*1.25+12,255)
            if not fl(x-1,y): im[Y:Y+T,X:X+2]=(14,10,30); im[Y:Y+T,X+2:X+3]=np.minimum(im[Y:Y+T,X+2:X+3]*1.15,255)
            if not fl(x+1,y): im[Y:Y+T,X+T-2:X+T]=(14,10,30); im[Y:Y+T,X+T-4:X+T-2]*=.8
    return im
def sen():
    W,H=40,38; g=[['#']*W for _ in range(H)]; z={}
    def R_(a,b,c,d,k,ch='.'):
        for y in range(b,d+1):
            for x in range(a,c+1): g[y][x]=ch; z[x,y]=k
    def cut(*P):
        for x,y in P: g[y][x]='#'
    R_(15,29,24,36,'p'); R_(17,27,22,29,'p'); R_(13,19,26,27,'p'); R_(2,18,11,31,'q'); R_(11,22,13,24,'q'); R_(28,18,37,31,'k'); R_(26,22,28,24,'k'); R_(2,4,15,15,'l'); R_(5,15,7,18,'l'); R_(24,4,37,15,'h'); R_(32,15,34,18,'h'); R_(18,1,21,19,'r')
    cut((2,18),(11,18),(2,31),(11,31),(3,31),(28,18),(37,18),(28,31),(37,31),(2,4),(2,15),(15,4),(15,15),(24,4),(37,4),(24,15),(37,15),(13,19),(26,19),(13,27),(26,27),(15,36),(24,36),(2,19),(37,30))
    def G(a,b,c,d):
        for y in range(b,d+1):
            for x in range(a,c+1):
                if g[y][x]=='.': g[y][x]='g'
    G(3,20,6,22); G(7,26,10,29); G(3,27,5,29); G(30,19,33,20); G(33,27,36,29); G(29,27,30,30); G(4,6,6,8); G(9,10,13,12); G(26,6,29,8); G(32,10,35,12); G(26,12,28,13)
    for y,(a,b) in {22:(33,35),23:(32,36),24:(32,35),25:(33,34)}.items():
        for x in range(a,b+1): g[y][x]='w'
    ov=[]; flat=[]
    def P(n,x,y,w=1,fl=0,h=1):
        """rekvizita: levý dolní dlaždicový roh x,y, šířka w"""
        (flat if fl else ov).append([n,x+w/2,y+1])
        if not fl:
            for i in range(w):
                for j in range(h): 
                    if g[y-j][x+i] in '.g': g[y-j][x+i]='-'
    # předsíň
    P('war2',19,36 if 0 else 35,2,1); P('umb',15,31); P('key1',21,33,3); P('but_r',16,34); P('umb2',24,30)
    # náves s kobercem
    P('lmp',14,20); P('lmp',25,20); P('sp1',14,26); P('but_g',25,26); P('mir',23,19,2); P('coi',16,19,2)
    # ponožkové pláně
    P('yarn2',9,19,2); P('yarn1',3,25,1); P('but_b',11,26); P('pen1',7,24,3); P('sp2',2,30 if 0 else 24)
    # kuchyně
    P('cup1',35,19,2); P('cup2',29,25,2); P('cup3',34,26,2); P('toa',30,22,2); P('toa',36,31 if 0 else 21,1)
    # knihovna
    for i,x in enumerate((3,5,7,9,11,13)): P(['bw1','bw2','bw3'][i%3],x,4,2)
    P('bk3',2,9); P('bk2',14,8,1); P('bk1',7,13,2); P('bk2',2,14 if 0 else 13); P('bk1',12,14,2); P('pen3',8,7,3)
    # hrací pokoj
    P('blk',25,5 if 0 else 10,2); P('blk',35,6,2); P('die1',30,5); P('die2',31,8); P('bal1',24,6); P('bal2',37,9); P('bal1',36,14); P('pen2',29,14,3); P('die1',24,14 if 0 else 13)
    # schody: hodiny
    P('clk',18,15); P('clk',21,15); P('coi2',18,9); P('coi2',21,9); P('clk',18,4); P('clk',21,4)
    for x in(19,20): g[1][x]='.'; g[36][x]='D'
    rows=[''.join(r) for r in g]; im=build(rows,lambda x,y:z[x,y],W,H)
    # kulatý koberec
    cx,cy=20*T,23*T+8; Y,X=np.ogrid[:H*T,:W*T]
    for r_,c in((132,(92,34,70)),(128,(196,70,92)),(116,(240,206,128)),(112,(120,44,86)),(84,(240,206,128)),(81,(196,70,92)),(48,(240,206,128)),(45,(76,60,130)),(18,(250,232,170))):
        m=((X-cx)/(r_*1.1))**2+((Y-cy)/(r_*.72))**2<=1; im[m]=c
    for k in range(24): a=k*np.pi/12; cv2.circle(im,(int(cx+98*1.1*np.cos(a)),int(cy+98*.72*np.sin(a))),4,(250,232,170),-1)
    # čajová louže
    for y in range(H):
        for x in range(W):
            if g[y][x]=='w': im[y*T:y*T+T,x*T:x*T+T]=(176,100,40)
    wm=np.array([[c=='w' for c in r] for r in rows],np.uint8); m=cv2.resize(cv2.GaussianBlur(cv2.resize(wm.astype(np.float32),None,fx=7,fy=7,interpolation=0),(0,0),2.4),(W*T,H*T)); base=build(rows,lambda x,y:z[x,y],W,H) if 0 else None
    for y in range(H):
        for x in range(W):
            if g[y][x]=='w' : im[y*T:y*T+T,x*T:x*T+T]=tile('k',x*T,y*T,x,y)
    im[(m>.42)]=(120,62,26); im[(m>.47)]=(178,104,42); im[(m>.62)]=(200,126,56); im[(m>.62)&(((X//2+Y//1)%23)<2)]=(236,176,104)
    im=np.clip(im,0,255).astype(np.uint8)
    r=random.Random(8)
    # papíry v knihovně, drobky v kuchyni
    for _ in range(26):
        x,y=r.randrange(3*T,14*T),r.randrange(6*T,15*T); 
        if rows[y//T][x//T]=='.': a=r.uniform(0,3); b=np.array([[x+9*np.cos(a)*i-6*np.sin(a)*j,y+7*np.sin(a)*i*.9+5*np.cos(a)*j] for i,j in((-1,-1),(1,-1),(1,1),(-1,1))],np.int32); cv2.fillPoly(im,[b],(250,244,226)); cv2.polylines(im,[b],True,(120,104,90)); cv2.line(im,tuple(int(v) for v in(b[0]*.7+b[2]*.3)),tuple(int(v) for v in(b[1]*.7+b[3]*.3)),(150,140,150))
    for _ in range(60):
        x,y=r.randrange(28*T,37*T),r.randrange(19*T,31*T)
        if rows[y//T][x//T]=='.': cv2.rectangle(im,(x,y),(x+2,y+1),(150,96,48),-1)
    for n,x,y in flat: s=spr(n); shadow(im,int(x*T),int(y*T)-3,s.shape[1]//2,5); put(im,s,int(x*T-s.shape[1]/2),int(y*T-s.shape[0]))
    for n,x,y in ov: s=spr(n); shadow(im,int(x*T)+2,int(y*T)-4,int(s.shape[1]*.46),7)
    for y in range(H):
        for x in range(W):
            if g[y][x]=='g': s=spr('hp%d'%((x*7+y*3)%4)); shadow(im,x*T+14,y*T+21,13,6,.8); put(im,s,x*T+14-s.shape[1]//2,y*T+25-s.shape[0])
    im=im[:, :]; Image.fromarray(im).quantize(200,dither=0).save('game/assets/sen.png')
    IT={'36,24' if 0 else '37,26':['ether',3],'10,21':['lepid',2],'3,7' if 0 else '3,11':['kniha',1],'37,7':['uball',5],'16,30':['maxp',2],'13,14' if 0 else '4,14':['v_mag',1],'27,14':['star',2]}
    for k in IT: x,y=map(int,k.split(',')); assert g[y][x] in '.g',(k,g[y][x])
    return dict(grid=rows,w=W,h=H,exit=[19,35],items=IT,ov=[[n,x,y] for n,x,y in ov],warps={'19,1':['tron',8,15,1],'20,1':['tron',9,15,1]})
def tron():
    W,H=18,18; g=[['#']*W for _ in range(H)]; z={}
    def R_(a,b,c,d,k):
        for y in range(b,d+1):
            for x in range(a,c+1): g[y][x]='.'; z[x,y]=k
    R_(3,3,14,12,'p'); R_(4,2,13,13,'p'); R_(7,12,10,16,'r'); ov=[]
    def P(n,x,y,w=1): ov.append([n,x+w/2,y+1]); [g[y].__setitem__(x+i,'-') for i in range(w)]
    P('dra',7,4,4); P('coi',4,4,2); P('coi',12,4,2); P('coi2',3,7,1); P('coi2',14,7,1); P('lmp',5,12); P('lmp',12,12); P('key1',3,10,3) if 0 else P('key1',12,9,2); P('umb2',4,10); P('clk',3,5 if 0 else 11); g[3][8]=g[3][9]='-'
    g[16][8]=g[16][9]='D'; rows=[''.join(r) for r in g]; im=build(rows,lambda x,y:z[x,y],W,H,9)
    for y in range(5,17): im[y*T:y*T+T,8*T-2:10*T+2]=(150,44,74); im[y*T:y*T+T,8*T+4:10*T-4]=(190,64,92); im[y*T:y*T+T,8*T+3:8*T+5]=(246,212,130); im[y*T:y*T+T,10*T-5:10*T-3]=(246,212,130)
    im=np.clip(im,0,255).astype(np.uint8)
    for n,x,y in ov: s=spr(n); shadow(im,int(x*T)+2,int(y*T)-4,int(s.shape[1]*.46),7)
    Image.fromarray(im).quantize(160,dither=0).save('game/assets/tron.png'); return dict(grid=rows,w=W,h=H,exit=[8,16],items={},ov=ov,warps={'8,16':['sen',19,2,0],'9,16':['sen',20,2,0]})
def bgs():
    H,W=160,240; out=[]; r=random.Random(4)
    def pads(o,a,b,c,d):
        for cx,cy,rx,ry in((176,92,56,13),(56,148,70,17)):
            cv2.ellipse(o,(cx,cy+3),(rx,ry),0,0,360,d,-1); cv2.ellipse(o,(cx,cy),(rx,ry),0,0,360,c,-1); cv2.ellipse(o,(cx,cy-1),(rx-4,ry-3),0,0,360,b,-1); cv2.ellipse(o,(cx,cy-2),(rx-12,ry-6),0,0,360,a,-1)
    # říše ztracených věcí
    o=np.zeros((H,W,3),np.float32)
    for y in range(58): k=int(y/58*8)/8; o[y]=(44+70*k,30+44*k,84+70*k)
    for _ in range(70): o[r.randrange(56),r.randrange(W)]=(240,230,255)
    q=np.clip(o,0,255).astype(np.uint8)
    for n,x,y,s in(('clk',26,10,.7),('umb',70,2,.8),('but_g',112,16,.7),('cup1',150,2,.6),('key1',196,14,.7),('bal1',216,4,.9),('die1',94,28,.6)):
        a=spr(n); a=cv2.resize(a,None,fx=s,fy=s,interpolation=cv2.INTER_NEAREST); a=a.copy(); a[...,:3]=(a[...,:3]*.5+np.array((86,60,130))*.5).astype(np.uint8); put(q,a,x-a.shape[1]//2,y)
    fl=np.zeros((H-52,W,3),np.uint8); C=[(196,96,116),(98,130,196),(226,180,100),(112,164,128),(158,112,186),(220,144,166)]
    for y in range(H-52):
        d=(y+10)/(H-42); 
        v=int((1/d)*7); 
        for x in range(W): u=int(((x-120)/d)//34)+40; c=np.array(C[(u*3+v*2)%6],float); k=((x-120)/d)%34; fl[y,x]=c*(.62+.4*d) if 1.6<k<32.4 else c*.5
    q[52:]=fl; q[52:54]=(60,36,80); pads(q,(250,226,170),(214,150,150),(170,104,130),(96,56,96)); out.append(q)
    # věž snů
    o=np.zeros((H,W,3),np.float32)
    for y in range(H): k=int(y/H*12)/12; o[y]=(22+150*k*k,24+100*k*k,70+120*k)
    q=np.clip(o,0,255).astype(np.uint8)
    for _ in range(90): y=r.randrange(90); x=r.randrange(W); q[y,x]=(255,250,230)
    for _ in range(8): x,y=r.randrange(6,W-6),r.randrange(4,60); q[y-2:y+3,x]=(255,250,230); q[y,x-2:x+3]=(255,250,230)
    cv2.circle(q,(44,30),19,(255,240,190),-1); cv2.circle(q,(52,25),16,tuple(int(v) for v in q[4,120]),-1)
    for cx,cy,w,h in((20,70,40,12),(90,64,50,11),(160,72,60,13),(226,66,40,12),(60,92,70,13),(190,110,80,16),(20,128,60,14),(120,134,90,16),(230,140,60,14)):
        for dx,dy,a in((0,0,1),(-w//3,-h//2,.6),(w//4,-h//2-1,.7)): cv2.ellipse(q,(cx+dx,cy+dy+3),(int(w*a),int(h*a)),0,0,360,(150,130,200),-1)
        for dx,dy,a in((0,0,1),(-w//3,-h//2,.6),(w//4,-h//2-1,.7)): cv2.ellipse(q,(cx+dx,cy+dy),(int(w*a),int(h*a)),0,0,360,(206,190,236),-1)
        cv2.ellipse(q,(cx-2,cy-3),(int(w*.8),int(h*.55)),0,0,360,(240,230,252),-1)
    pads(q,(255,250,240),(236,220,250),(190,168,226),(120,100,170)); out.append(q)
    P=np.array(Image.open('game_v31/assets/battle.png').convert('RGB')); assert P.shape[1]==240*13,P.shape; Image.fromarray(np.concatenate([P]+out,1)).save('game/assets/battle.png'); return np.concatenate(out,1)
if __name__=='__main__':
    r=json.load(open('game/rooms.json')); r['sen']=sen(); r['tron']=tron(); json.dump(r,open('game/rooms.json','w')); b=bgs(); Image.fromarray(b).resize((960,320),0).save('t/bg4.png')
    im=np.array(Image.open('game/assets/sen.png').convert('RGB'))
    for n,x,y in sorted(r['sen']['ov'],key=lambda q:q[2]): s=spr(n); put(im,s,int(x*T-s.shape[1]/2),int(y*T-s.shape[0]))
    Image.fromarray(im).save('t/sen.png'); i2=np.array(Image.open('game/assets/tron.png').convert('RGB'))
    for n,x,y in sorted(r['tron']['ov'],key=lambda q:q[2]): s=spr(n); put(i2,s,int(x*T-s.shape[1]/2),int(y*T-s.shape[0]))
    Image.fromarray(i2).save('t/tron.png'); print('\n'.join(r['sen']['grid']))
