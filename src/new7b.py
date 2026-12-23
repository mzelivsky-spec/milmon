"""Verze 4.4: džin z vodnice (Shishling, Shishimmer, Shishultan), suši samuraj (Nigirin, Makironin, Omakaiju) a společná legenda Duorion."""
from new7a import *
GLS=['#0c1c5c','#1c40a4','#3474dc','#6cacf8','#b4dcff','#ffffff']; SMK=['#54448c','#8272b8','#ac9cdc','#d2c6f4','#efe8ff','#ffffff']; HOS=['#4c0838','#8c1858','#cc3078','#f0609c','#ffa4c4','#ffdce8']
def smat_(m): mats(m,gl=(GLS,dict(gloss=.90)),g2=(['#380c50','#68208c','#9c44c4','#cc7cec','#ecb8ff','#ffffff'],dict(gloss=.90)),go=(GO,G_),sm=(SMK,dict(w=1.1,t=(.1,.24,.4,.58,.78))),s2=(['#4c3c88','#7864b8','#a494dc','#ccc0f4','#ece6ff','#ffffff'],{}),ho=(HOS,{}),no=(['#0c0820','#1a1438','#2c2458','#483c80','#7468b0','#b0a8e0'],{}),fi=(FI,L_),em=(['#380808','#7c1408','#c43408','#f47414','#ffb83c','#fff0a0'],dict(w=1.5)),gh=GH,wh=(WH,{}),re=(RD,G_),te=(TE,G_),dk=(['#2c1410','#54281c','#844830','#b4704c','#dca47c','#fcdcb8'],{}),pk=(PK,{}),fe=(['#0c4c4c','#109080','#38ccac','#84f0d0','#ccfff0','#ffffff'],{}),mo_=(['#4c1848','#843060','#c45c80','#f090a0','#ffc4c4','#ffe8e4'],{})); pat(m,sm=('mot',7,.09),s2=('mot',7,.09),ho=('stripe',4.2,.30,'go',(.5,.8,.4))); return m
def coal(m,g,p,r,seed=0): m.rock('em',g,p,(r,r*.8,r),seed,12,.6); m.ell('fi',g+'h',(p[0],p[1]+r*.5,p[2]),(r*.72,r*.4,r*.72),None,0)
def hose(m,g,P,r,tip=1,n=18):
    Q=bez(P,n); m.chain('ho',g,Q,[r]*len(Q),0); d=N(A(*Q[-1])-A(*Q[-2])); m.ell('go',g+'j',tuple(Q[0]),(r*1.6,)*3,None,0)
    if tip: e=A(*Q[-1]); m.chain('go',g+'t',[tuple(e),tuple(e+d*4),tuple(e+d*11)],[r*1.5,r*1.2,r*.6],0); m.ell('re',g+'g',tuple(e+d*3),(r*1.7,)*3,None,0)
    return Q
def filig(m,mat,g,y,r,n,h=5,k=1.1,a0=0): [m.chain(mat,f'{g}{i}',[((r)*math.cos(a-.5*TAU/n),y,(r)*math.sin(a-.5*TAU/n)),((r+.8)*math.cos(a),y+h,(r+.8)*math.sin(a)),((r)*math.cos(a+.5*TAU/n),y,(r)*math.sin(a+.5*TAU/n))],[k*.8,k,k*.8],0) for i,a in enumerate(a0+np.arange(n)*TAU/n)]
def bub(m,g,L): [m.ell('gh',f'{g}{i}',p,(r,r,r),None,0) for i,(p,r) in enumerate(L)]
def sring(m,g,p,r,w,ax=(0,1,0)): n=N(ax); u=N(np.cross(n,(0,0,1) if abs(n[2])<.9 else (1,0,0))); v=np.cross(n,u); m.chain('sm',g,[tuple(A(*p)+u*r*math.cos(t)+v*r*math.sin(t)) for t in np.linspace(0,TAU,15)],[w*(1+.25*math.sin(i*2.1)) for i in range(15)],1)
# ---------------------------------------------------------------- vodnice 1
def shishling():
    m=smat_(Mon()); lathe(m,'gl','b',[(10,3),(17,7),(19.6,13),(19,20),(14.6,28),(9,34),(7.6,39)]); lathe(m,'go','b0',[(12,1.4),(12.6,4)]); lathe(m,'go','b1',[(9.6,38),(8.4,42),(5,43)]); filig(m,'go','f',7,18.2,10,4,1); ring(m,'go','r1',(0,29,0),14.2,14.2,1.1,24); filig(m,'go','f2',30,13.6,9,4.6,.9)
    [m.ell('go',f'ft{i}',(15*math.cos(a),3,15*math.sin(a)),(5,3.4,5),None,1) for i,a in enumerate((.45,-.75,2.0,-2.2))]
    lathe(m,'go','s',[(3.4,43),(3.4,50)]); m.ell('re','sj',(0,48,0),(5,3.4,5),None,0); disc(m,'go','pl',(0,52,0),(0,1,0),13.4,1.3); ring(m,'go','plr',(0,52.6,0),13.4,13.4,1.2,24); lathe(m,'dk','bw',[(4.4,53),(6,56),(9,61),(9.4,64)]); ring(m,'go','bwr',(0,63.6,0),9.4,9.4,1.2,18); coal(m,'c1',(2.6,66.4,3),4.4,2); coal(m,'c2',(-3,66,-2.4),4,5)
    for z in(1,-1): m.ell('no',f'y{z}',(17.4,20,z*7.6),(3.2,5.6,4.2),(0,z*-22,0),0); m.ell('gh',f'y{z}g',(19.4,19,z*8),(2,3.6,2.8),(0,z*-22,0),0); m.ell('no',f'y{z}p',(20.8,19.2,z*8.4),(1,2,1.3),None,0); m.ell('wh',f'y{z}w',(21,21.8,z*8.6),(1,1.3,1.2),None,0); m.ell('pk',f'ck{z}',(18.4,12.8,z*10.6),(1.4,1.5,2.2),None,0)
    m.ell('no','mo',(20.4,12.6,0),(1.6,3,3.2),None,0); m.ell('mo_','mo2',(21.4,11.4,0),(1.2,1.4,2),None,0); bub(m,'bb',(((14,26,9),1.8),((16.6,25,5),1.3),((12,10,15.6),1.6),((15,27,-3),1.5),((11.4,24.6,13),1.2)))
    hose(m,'h1',[(1,40,8),(-4,38,24),(-26,22,26),(-22,4,30),(2,6,34),(16,14,32),(20,34,30)],2.6); m.chain('sm','pf',bez([(0,70,0),(-8,80,2),(6,86,-2),(-6,96,0)],8),[4,5.4,6,5.6,4.8,4,3,2,1],3); m.ell('sm','pf',(7,76,3),(4.4,4,4.4),None,3); m.ell('sm','pf',(-9,80,-2),(5,4.4,5),None,3); sring(m,'sr',scr((0,60,0),20,30,0),5,1.7,sdir(.35,1,.3)); return m
# ---------------------------------------------------------------- vodnice 2
def shishimmer():
    m=smat_(Mon()); lathe(m,'g2','b',[(12,3),(20,8),(23,15),(22,23),(16,31),(10,37),(9,42)]); lathe(m,'go','b0',[(16,1),(17,4)]); lathe(m,'go','b1',[(11.6,41),(10,46),(7,47)]); filig(m,'go','f',8,21.4,11,5,1.1); filig(m,'go','f2',32,15.6,10,5,1); ring(m,'go','r1',(0,31,0),16.6,16.6,1.3,24); [gem(m,'te' if i%2 else 're',f'gm{i}',(23.4*math.cos(a),18,23.4*math.sin(a)),2.3,n=(math.cos(a),0,math.sin(a))) for i,a in enumerate(np.arange(8)*TAU/8+.2)]
    [m.ell('go',f'ft{i}',(18*math.cos(a),3,18*math.sin(a)),(6,3.6,6),None,1) for i,a in enumerate((.45,-.75,2.0,-2.2))]; bub(m,'bb',(((18,27,8),2),((20.6,22,10),1.5),((15,28.6,-4),1.6),((19,12,15),1.7),((21.6,26,-2),1.3)))
    # trup z dýmu
    m.chain('sm','b',[(0,46,0),(-3,56,0),(-2,68,0),(3,80,0)],[9,12,15.4,14.6],6); m.ell('sm','b',(4,78,0),(14,12,18),None,5); m.ell('s2','b',(12,72,0),(6,10,11),None,3,mode=1); [m.chain('sm',f'w{i}',bez([(0,52,z*8),(-14,46,z*18),(-20,58,z*24),(-12,64,z*24)],7),[5,4.6,4,3.4,2.8,2,1.4,.8],3) for i,z in enumerate((1,-1))]
    for z,p in((1,(30,64,27)),(-1,(33,82,-22))): m.chain('sm',f'a{z}',[(2,82,z*17),(11,66 if z>0 else 72,z*28),p],[7.6,6,4.8],3); ring(m,'go',f'br{z}',(23 if z>0 else 25,65 if z>0 else 77,z*(27 if z>0 else 24.4)),6.4,6.4,2,14,ty=5); ghand(m,'sm',f'a{z}',tuple(A(*p)+A(4,1,0)),(.9,.3 if z<0 else .1,0),1.14,op=.2)
    m.ell('go','nk',(4,88,0),(10,3.4,12),None,1); gem(m,'te','ng',(15,84,0),3,n=(1,0,0))
    # hlava s turbanem, na něm korunka s uhlíky
    m.at((5,98,0),(0,-12,0)); m.ell('sm','h',(6,98,0),(12,12.6,12)); m.ell('sm','h',(12,93,0),(8,6.4,9),None,4)
    for z in(1,-1): m.ell('no',f'y{z}',(16.4,100,z*5.4),(2.4,3.4,3.4),(0,z*-20,z*0-8),0); m.ell('fi',f'y{z}g',(18.2,99.8,z*5.8),(1.4,2.2,2.2),None,0); m.cap('s2','h',(16,104.4,z*2.6),(14.6,105.4,z*9),1.7,1.2,1); m.chain('sm',f'ms{z}',bez([(18.6,93,z*2),(20,90,z*7),(17,88,z*14),(15,93,z*19)],6),[2.2,2.4,2.2,1.8,1.4,1,.6],1); m.crystal('sm',f'er{z}',(4,98,z*11),(-3,105,z*21),3.6,6,.85); ring(m,'go',f'eh{z}',(0,94.6,z*15),2.6,2.6,.8,10,ty=0)
    m.chain('no','mo',[(20,89.6,-4),(20.6,88.2,0),(20,89.6,4)],[.8,1.1,.8],0); m.chain('sm','bd',bez([(17,86,0),(18,76,0),(12,68,3),(16,62,2)],6),[4.4,4,3.4,2.6,2,1.3,.7],2)
    for i,(y,r) in enumerate(((108,14.6),(112.6,14),(117,11.4))): ring(m,'ho' if i==1 else 'wh',f'tb{i}',(4-i*.6,y,0),r-3.4,r-2.6,4.4-.3*i,16,ty=(-1)**i*1.6)
    gem(m,'te','tg',(18.6,111.4,0),3.2,n=(1,.1,0)); m.blade('fe','tf',(17.6,113,0),(13,137,-2),5.4,1.2,side=(0,0,1),curve=-3); lathe(m,'go','bw',[(5,119),(8.4,124)],o=(2.4,0,0)); coal(m,'c1',(4.6,127,2.6),3.8,2); coal(m,'c2',(-.6,126.6,-2.6),3.6,5); m.home()
    hose(m,'h1',[(-2,43,10),(-14,40,26),(-40,26,22),(-40,60,18),(-26,92,16),(-8,94,22),(2,84,24)],3,tip=0); hose(m,'h2',[(2,44,-9),(10,36,-26),(38,24,-28),(46,46,-20),(40,70,-20),(42,84,-20)],2.8); sring(m,'sr1',scr((0,70,0),44,38,0),8,2.3,sdir(.4,1,.3)); sring(m,'sr2',scr((0,70,0),50,56,0),5,1.7,sdir(.4,1,.3)); return m
# ---------------------------------------------------------------- vodnice 3
def shishultan():
    m=smat_(Mon()); c=(0,66,0)
    lathe(m,'gl','b',[(13,4),(24,9),(28,17),(27,26),(19,34),(12,40),(11,44)]); lathe(m,'go','b0',[(20,1),(22,3),(18,6)]); lathe(m,'go','b1',[(14,43),(12.4,48),(16,51),(9,53)]); filig(m,'go','f',9,26,12,6,1.3); filig(m,'go','f2',34.6,18.6,12,5,1.1); ring(m,'go','r1',(0,33.6,0),20,20,1.5,26); [gem(m,('re','te','g2')[i%3],f'gm{i}',(28.4*math.cos(a),20,28.4*math.sin(a)),2.8,n=(math.cos(a),0,math.sin(a))) for i,a in enumerate(np.arange(9)*TAU/9+.25)]
    [m.crystal('go',f'ft{i}',(17*math.cos(a),5,17*math.sin(a)),(27*math.cos(a),1,27*math.sin(a)),4.4,8,.5) for i,a in enumerate((.35,-.7,1.4,-1.8,2.6))]; bub(m,'bb',(((22,29,9),2.4),((25,24,13),1.8),((19,30.6,-5),2),((23.6,13,17),2),((26.6,27,-1),1.6),((16,32,14),1.5)))
    # obří dýmové tělo: spirála z hrdla, hruď, čtyři paže
    swirl(m,'sm','sp',(0,52,0),17,16,-.4,5.4,6.4,18); m.chain('sm','b',[(-1,52,0),(-6,64,0),(-6,80,0),(0,94,0)],[12,15,20,20],7); m.ell('sm','b',(0,94,0),(18,16,26),None,6); 
    for z in(1,-1): m.ell('sm','b',(12,92,z*9.6),(9.6,8.4,10.4),None,3); m.chain('s2','b',[(17,84,z*3),(18,76,z*3.4),(16,68,z*3)],[4.4,4,3.4],1.4,mode=1)
    for z,hi,p,d in((1,1,scr((0,66,0),47,42,-6),sdir(.5,.86,.1)),(-1,1,(42,116,-34),(.6,.8,0)),(1,0,(36,66,34),(.95,-.1,0)),(-1,0,(40,72,-28),(.95,.1,0))):
        g=f'a{z}{hi}'; y=100 if hi else 82; e=(scr((0,66,0),40,18,-2) if z>0 else (14,96,z*42)) if hi else (12,64,z*36); m.ell('sm',g,(-1,y,z*(23 if hi else 19)),(10,10,10),None,4); m.chain('sm',g,[(-1,y,z*(23 if hi else 19)),e,p],[9,7.4,6],4); q=(A(*e)*.38+A(*p)*.62); ring(m,'go',g+'r',tuple(q),8,8,2.6,16,ty=4 if hi else 5); ring(m,'go',g+'u',tuple(A(*e)*.5+A(-1,y,z*21)*.5),10,10,2.2,16,ty=3); ghand(m,'sm',g,tuple(A(*p)+N(d)*5),d,1.4,op=.6 if hi else .2)
        if hi: coal(m,g+'c',tuple(A(*p)+N(d)*21),6.4,3+z); flames(m,'fi',g+'f',tuple(A(*p)+N(d)*24),6,13,4,2+z,(0,1,0),.8)
    m.chain('go','ch',bez([(4,106,-19),(26,88,0),(4,106,19)],10),[2.2]*11,0); gem(m,'g2','cg',(20.6,93,0),5,n=(1,0,0)); [m.ell('re' if i%2 else 'te',f'cb{i}',p,(2.2,2.2,2.2),None,0) for i,p in enumerate(((17.6,96,8),(17.6,96,-8),(12,101,14),(12,101,-14)))]
    # hlava
    m.at((2,114,0),(0,-14,0)); m.ell('sm','h',(6,117,0),(14,15,14)); m.ell('sm','h',(14,111,0),(9.6,7.6,10.4),None,5)
    for z in(1,-1):
        m.ell('no',f'y{z}',(18.4,120,z*6.2),(2.6,3.2,4),(0,z*-20,0),0); m.ell('fi',f'y{z}g',(20.4,119.6,z*6.6),(1.6,2.2,2.8),None,0); m.cap('s2','h',(19,123.6,z*2.6),(16,126.6,z*11),2.4,1.6,1); m.crystal('sm',f'er{z}',(4,117,z*13),(-4,126,z*26),4.4,6,.85); ring(m,'go',f'eh{z}',(1,112,z*18),3.4,3.4,1,12)
        m.chain('wh',f'ms{z}',bez([(21,111,z*2),(24,107,z*9),(20,103,z*20),(17,111,z*27)],8),[3,3.4,3.4,3,2.6,2,1.5,1,.5],1)
    m.ell('sm','h',(23,114.6,0),(3,2.6,3.2),None,1); m.chain('no','mo',[(22.6,106.4,-5),(23.4,104.6,0),(22.6,106.4,5)],[1,1.6,1],0); [m.chain('wh',f'bd{i}',bez([(18,104,z),(24,92,z*1.4),(16,80,z*1.7+2),(23,72,z*2)],7),[6-abs(z)*.2,5.6,5,4.2,3.4,2.6,1.7,.8],2) for i,z in enumerate((0,-7,7))]; [ring(m,'go',f'bdr{i}',(20-i*2.4,88-i*8,1),5-i*.8,5-i*.8,1.3,12) for i in range(2)]
    for i,(y,r) in enumerate(((128,18.4),(133.6,18.8),(139,16),(143.4,11.6))): ring(m,('ho','wh','ho','wh')[i],f'tb{i}',(3-i*.8,y,0),r-4,r-3.2,5.4-.4*i,18,ty=(-1)**i*2)
    gem(m,'re','tg',(21,132.6,0),4.6,n=(1,.1,0)); [m.blade('fe',f'tf{i}',(19.6,136,(i-1)*2),(12-abs(i-1)*3,164-abs(i-1)*8,(i-1)*15),7,1.4,side=(0,0,1),curve=-3) for i in range(3)]; [m.ell('g2',f'te{i}',(12.6-abs(i-1)*3,156-abs(i-1)*7,(i-1)*13),(3.4,3.4,3.4),None,0) for i in range(3)]
    lathe(m,'go','bw',[(6,146),(10,152),(10.4,154)],o=(0,0,0)); [coal(m,f'c{i}',(4*math.cos(a),156.4,4*math.sin(a)),4.2,i+2) for i,a in enumerate((.4,2.5,4.5))]; flames(m,'fi','cf',(0,158,0),6,13,4,8,(-.1,1,0),.8); m.home()
    # hadice jako hadi
    for z,P in((1,[(-4,47,12),(-20,44,34),(-62,20,30),(-64,66,20),(-52,104,12),(-40,112,26),(-34,96,34)]),(-1,[(4,48,-11),(18,40,-34),(60,14,-36),(66,48,-26),(54,56,-24),(56,74,-22)])):
        Q=hose(m,f'hs{z}',P,3.8,tip=0,n=24); e=A(*Q[-1]); d=N(A(*Q[-1])-A(*Q[-3])); w=N(np.cross(d,(0,1,0))); m.chain('go',f'sh{z}',[tuple(e),tuple(e+d*6),tuple(e+d*15)],[5,6.4,3.4],1); [m.ell('re',f'se{z}{q}',tuple(e+d*8+w*q*4.4+A(0,2.6,0)),(1.7,1.7,1.7),None,0) for q in(1,-1)]; m.chain('re',f'st{z}',[tuple(e+d*16),tuple(e+d*23+A(0,-1,0))],[.9,.6],0); [m.crystal('wh',f'sf{z}{q}',tuple(e+d*14+w*q*1.8),tuple(e+d*15+w*q*2-A(0,5,0)),1,5,.85) for q in(1,-1)]
    for i,(a,b,r) in enumerate(((-58,-22,6),(60,52,8),(-60,62,7))): sring(m,f'sr{i}',scr(c,a,b,-6),r,r*.28,sdir(.3*(1 if a>0 else -1),1,.35))
    [m.ell('sm','fg',(x,3,z),(r*1.5,r*.42,r),None,2) for x,z,r in((-34,14,9),(-16,28,9),(12,32,9),(34,18,9),(38,-6,8),(16,-26,8),(-30,-14,9))]; return m
# ================================================================ suši
RI=['#a89c94','#d8d0c4','#f2ece0','#fdfaf2','#ffffff','#ffffff']; SA=['#a83010','#dc5418','#fa8038','#ffa868','#ffd0a4','#fff0e0']; NO=['#04140c','#0c2818','#184428','#2c6840','#549468','#9cd0a8']; TU=['#5c0818','#98142c','#d02c44','#f05c68','#ff9c9c','#ffd8d4']; WS=['#3c7c14','#68b024','#98dc48','#c4f47c','#e8ffb8','#ffffff']
def rmat(m): mats(m,ri=(RI,dict(w=1.05)),sa=(SA,G_),sw=(['#ffb088','#ffd0b0','#ffe8d8','#fff6ee','#ffffff','#ffffff'],{}),nr=(NO,G_),tu=(TU,G_),ws=(WS,{}),wg=(['#48a010','#84dc28','#bcff5c','#e8ffa8','#ffffff','#ffffff'],dict(w=1.6,b=.12,glow=1)),ik=(['#b83404','#f06808','#ffa028','#ffcc60','#fff0b0','#ffffff'],G_),pk=(['#c86478','#f094a4','#ffbcc4','#ffdce0','#fff4f4','#ffffff'],{}),ca=(['#7c6410','#c4a020','#f0d040','#fff080','#fffbc8','#ffffff'],G_),cg=(['#1c5410','#3c8c1c','#74c43c','#b0ec70','#e0ffb8','#ffffff'],{}),wd=(WD,{}),wb=(['#5a3018','#8c5430','#c08850','#e0b478','#f8dcac','#fff4d8'],{}),go=(GO,G_),no=(['#100810','#20121c','#382430','#5c4450','#8c747c','#c8b4b8'],{}),wh=(WH,{}),re=(RD,G_),bl=(BL,{}),wa=(['#0c3c84','#1c68c4','#3c9cf0','#84ccff','#d0f0ff','#ffffff'],{}),st=(ST,G_),mo_=(['#4c1020','#842038','#c44458','#f07c80','#ffb8b0','#ffe4dc'],{})); pat(m,sa=('stripe',6.4,.52,'sw',(1,.35,.45)),nr=('mot',5,.12),ri=('mot',3,.16),tu=('stripe',9,.80,'pk',(1,.3,.4)),wd=('wood',5,.12)); return m
def grain(m,g,c,r,n,s=1.,seed=0,cut=None):
    rn=np.random.RandomState(seed)
    for i in range(n):
        v=N(rn.normal(size=3)); p=A(*c)+v*A(*r)*.97
        if cut and not cut(p): continue
        t=N(np.cross(v,rn.normal(size=3))); m.cap('ri',g,tuple(p-t*1.5*s),tuple(p+t*1.5*s),1.35*s,1.35*s,.6)
def ikura(m,g,L,r): [m.ell('ik',f'{g}{i}',p,(r,r,r),None,0) for i,p in enumerate(L)]; [m.ell('wh',f'{g}w{i}',(p[0]+r*.5,p[1]+r*.55,p[2]+r*.3),(r*.3,)*3,None,0) for i,p in enumerate(L)]
def maki(m,g,p,n,r,t,fill=('sa','cg','ca')):
    n=N(n); u=N(np.cross(n,(0,1,0) if abs(n[1])<.9 else (1,0,0))); v=np.cross(n,u); cyl(m,'nr',g,tuple(A(*p)-n*t),tuple(A(*p)+n*t),r,r,18); disc(m,'ri',g+'r',tuple(A(*p)+n*t*1.02),tuple(n),r*.84,.8); [disc(m,f,f'{g}f{i}',tuple(A(*p)+n*(t*1.02+.9)+(u*math.cos(a)+v*math.sin(a))*r*.30),tuple(n),r*.30,.7) for i,(f,a) in enumerate(zip(fill,(.5,2.6,4.7)))]
def chop(m,g,a,b,r=1.7): a,b=A(*a),A(*b); d=b-a; m.cap('wd',g,tuple(a),tuple(b),r*1.15,r*.6,0); [m.cap('re' if i%2 else 'go',g+f'b{i}',tuple(a+d*(.05+i*.05)),tuple(a+d*(.085+i*.05)),r*1.4,r*1.4,0) for i in range(4)]
def slab(m,mat,g,P,w,t,side=(0,0,1)):
    Q=bez(P,8); [m.ell(mat,g,tuple(q),(5.6,t,w*(1-.18*abs(i-4)/4)),(0,0,math.degrees(math.atan2(*(A(*Q[min(i+1,8)])-A(*Q[max(i-1,0)]))[[1,0]]))),3) for i,q in enumerate(Q)]
# ---------------------------------------------------------------- suši 1
def nigirin():
    m=rmat(Mon()); m.ell('ri','b',(0,20,0),(19,16,14.6)); m.ell('ri','b',(0,14,0),(18,11,14),None,4); grain(m,'b',(0,18,0),(19.6,16.6,15.4),70,1.05,3,lambda p:p[1]<27)
    slab(m,'sa','sl',[(23,32,0),(17,45,0),(-14,46,0),(-32,22,0)],15,4.6); [m.chain('nr','nb',[(x,y,z) for (y,z) in ((3.4,-14),(16,-16.4),(30,-16.6),(42,-13),(47.6,0),(42,13),(30,16.6),(16,16.4),(3.4,14))],[2.6]*9,1) for x in(-5,-9)]
    for z in(1,-1): m.ell('no',f'y{z}',(18,21,z*6.4),(2.4,4.2,3.4),(0,z*-18,0),0); m.ell('wh',f'y{z}w',(20,22.8,z*7),(1,1.5,1.3),None,0); m.cap('nr',f'eb{z}',(18.4,27.4,z*3.4),(16.4,29,z*9.4),1.5,1.2,0); m.ell('pk',f'ck{z}',(18,15,z*10),(1.4,1.6,2.2),None,0); m.ell('sa',f'ft{z}',(6,3,z*9),(8,3.4,5),None,2); m.cap('ri',f'ar{z}',(8,17,z*14.6),(17,15,z*17),3.8,3.2,2)
    m.chain('no','mo',[(20,14.6,-2.6),(20.8,13.4,-1.2),(20.6,14.2,0),(20.8,13.4,1.2),(20,14.6,2.6)],[.7]*5,0)
    m.chain('ws','wb',[(0,46,0),(1,50,0),(-2,54,1)],[5.4,3.8,1],2); m.blade('cg','lf',(-3,48,0),(-13,57,5),3.8,1.2,side=(0,0,1)); m.blade('cg','lf2',(2,49,-1),(9,59,-5),3.2,1.2,side=(0,0,1)); [m.blade('pk',f'gi{i}',(-14,42,9),(-14+10*math.cos(a),44+3*(i%2),9+10*math.sin(a)),4.4,1.2,side=(0,1,0)) for i,a in enumerate(np.arange(5)*TAU/5)]; m.ell('ca','gic',(-14,45,9),(2.2,2.2,2.2),None,0)
    chop(m,'cs',(19,31,23),(21,-1,17),1.5); ikura(m,'ik',[(12,46,8),(15.4,43.6,5),(12,44.6,3.4)],2.5); return m
# ---------------------------------------------------------------- suši 2
def makironin():
    m=rmat(Mon())
    for z,dx in((1,6),(-1,-7)): m.ell('ri',f'l{z}',(-2+dx*.5,30,z*9),(9.6,11,8),None,4); m.chain('nr',f'l{z}',[(-1+dx*.7,26,z*10),(1+dx,14,z*12),(0+dx,6,z*13)],[8,6.6,5.8],3); m.ell('wd',f'ft{z}',(5+dx,3,z*13),(10,2.6,6),None,1); m.ell('sa',f'ft{z}b',(5+dx,6,z*13),(7.6,2.6,4.8),None,1); m.blade('sa',f'tp{z}',(4,40,z*12),(8+dx,20,z*17),7,2.4,side=(0,0,1)); m.blade('nr',f'tq{z}',(-4,40,z*14),(-8+dx*.4,22,z*21),6,2.4,side=(1,0,0)); m.chain('go',f'kr{z}',[(6+dx,17,z*8),(9+dx,16,z*13),(4+dx,17,z*17)],[1.2]*3,0)
    cyl(m,'nr','b',(-1,36,0),(1,66,0),15,18,18); lathe(m,'ri','bt',[(17,66),(15,70),(8,72)]); [m.cap('go',f'bd{i}',(15.4+i*.9,42+i*8,-6),(15.4+i*.9,42+i*8,6),1.2,1.2,0) for i in range(3)]; ring(m,'pk','ob',(0,38,0),15.6,15.6,3.4,18); m.ell('ca','obk',(16,38,3),(2.6,3.4,3.4),None,0); ribb(m,'pk','obt',[(14,37,8),(20,28,11),(14,20,12),(20,12,13)],2.6)
    ikura(m,'ik',[(12*math.cos(a),71.6,12*math.sin(a)) for a in np.arange(9)*TAU/9],3)
    # ramena: velká kola maki
    for z in(1,-1): maki(m,f'sh{z}',(2,68,z*24),(.42,.34,z*.84),12.4,5.4); m.chain('ri',f'a{z}',[(2,64,z*22),(10,52,z*30),((25,50,28) if z>0 else (28,60,-24))],[6.4,5.4,4.8],3); cyl(m,'nr',f'aw{z}',(14,51.4 if z>0 else 54.6,z*(29.4 if z>0 else 28)),(21,50.6 if z>0 else 57.6,z*(28.6 if z>0 else 26)),6.6,6.2,14); m.ell('ri',f'a{z}',(28,50,28) if z>0 else (31,61.4,-23),(5,5,5),None,1)
    chop(m,'k1',(27,42,29),scr((3,84,0),33,16,18),2.3); chop(m,'k2',(27,54,-24),(66,76,-10),2.3); 
    # hlava s přilbou a srpkem citronu
    m.at((3,84,0),(0,-14,0)); m.ell('ri','h',(5,84,0),(13,12.4,12.6)); grain(m,'h',(5,83,0),(13.4,12.8,13),30,.95,5,lambda p:p[1]<86 and p[0]>3)
    for z in(1,-1): m.ell('no',f'y{z}',(16.6,84.6,z*5.4),(2.2,2.4,3.4),(0,z*-18,0),0); m.ell('ik',f'y{z}g',(18.4,84.4,z*5.6),(1.2,1.4,2),None,0); m.cap('nr',f'eb{z}',(18,87.4,z*2),(15.4,90,z*9),1.7,1.3,0); m.blade('nr',f'nk{z}',(-2,88,z*12),(-10,72,z*20),9,2.4,side=(1,0,0)); m.blade('sa',f'fk{z}',(6,92,z*13),(1,84,z*21),6,2,side=(1,0,0)); m.crystal('ca',f'hr{z}',(12,96,z*6),(17,117,z*23),3.4,8,.8)
    m.blade('sa','ms',(18,81,0),(15,70,0),8,3,side=(0,0,1)); m.chain('no','mm',[(20.4,77.4,-4),(20.8,78.6,0),(20.4,77.4,4)],[.8]*3,0); m.ell('nr','hm',(3,93,0),(15.6,10,15.4),None,3); ring(m,'go','hmr',(3,91,0),15.6,15.6,1.5,20); [m.cap('sa',f'hs{i}',(3+13*math.cos(a),97,13*math.sin(a)),(3,103.6,0),2.2,1.6,1) for i,a in enumerate(np.arange(8)*TAU/8)]; m.ell('ik','hk',(3,105,0),(4,4,4),None,0)
    m.poly('ca','cl',(18,99,0),(0,0,1),(.1,1,0),[(11*math.cos(t),11*math.sin(t)) for t in np.linspace(0,math.pi,12)],1.8,.8); m.poly('wh','clb',(18.8,99,0),(0,0,1),(.1,1,0),[(9*math.cos(t),9*math.sin(t)) for t in np.linspace(0,math.pi,12)],1.8,.4); [m.poly('ca',f'cs{i}',(19.8,99,0),(0,0,1),(.1,1,0),[(1.6*math.cos(t),1.6*math.sin(t)),(8*math.cos(t-.24),8*math.sin(t-.24)),(8.2*math.cos(t),8.2*math.sin(t)),(8*math.cos(t+.24),8*math.sin(t+.24))],1.4,.4) for i,t in enumerate(np.linspace(.34,math.pi-.34,4))]; m.home()
    ribb(m,'sa','sc',[(-6,74,6),(-24,76,12),(-34,58,12),(-50,64,10)],5.4); ribb(m,'sa','sc2',[(-6,74,-2),(-26,82,-2),(-38,70,-2),(-54,80,0)],4.6); c=(0,56,0); flames(m,'wg','wf',tuple(A(66,77,-10)),7,16,4,3,(.3,1,0),.7); [spark(m,'wg',f's{i}',scr(c,*p,2),3.8) for i,p in enumerate(((-44,30),(44,-18)))]; return m
# ---------------------------------------------------------------- suši 3
def omakaiju():
    m=rmat(Mon()); m.ell('nr','b',(-8,42,0),(24,27,23)); m.ell('nr','b',(2,70,0),(20,21,24),None,8); m.cap('nr','b',(-4,50,0),(3,70,0),21,20,8)
    for i,(y,w,x) in enumerate(((24,15,9),(33,17.6,12.6),(42,19,14.6),(51,19,16),(60,18,17.4),(69,16,18),(77,12.6,17.4))): m.ell('ri',f'be{i}',(x-3,y,0),(11,6.2,w),(0,0,8-i*3),0); grain(m,f'be{i}',(x-3,y,0),(11.4,6.6,w*1.02),14,1.0,i,lambda p:p[0]>x+1)
    for z in(1,-1):
        m.ell('nr',f'l{z}',(-6,30,z*20),(16,18,12),None,4); m.cap('nr',f'l{z}',(1,22,z*22),(-4,10,z*23),10,8,4); m.ell('nr',f'l{z}',(7,6.4,z*23),(13,6,10),None,3); [m.crystal('ca',f'c{z}{q}',(16,6,z*23+q),(26,2.4,z*23+q*1.3),2.9,6,.8) for q in(-5.4,0,5.4)]; maki(m,f'kn{z}',(4,34,z*31),(.35,.2,z*.9),8.6,2.6)
        y=64 if z>0 else 78; m.ell('nr',f'a{z}',(4,80,z*24),(11,10,9),None,4); m.cap('nr',f'a{z}',(5,78,z*26),(14,64 if z>0 else 72,z*35),8,6.6,4); m.cap('nr',f'a{z}',(14,64 if z>0 else 72,z*35),(30,y,z*28),6.6,5.8,3); m.ell('ri',f'aw{z}',(27,y,z*29),(6,7.4,7.4),None,1); m.ell('nr',f'a{z}',(34,y,z*26),(7,6,7),None,2); [m.crystal('ca',f'ac{z}{q}',(37,y+1,z*26+q),(48,y-4,z*25+q*1.5),2.5,6,.85) for q in(-4.6,0,4.6)]
        ikura(m,f'ik{z}',[(4+r*math.cos(a),88+(4 if r<6 else 0),z*24+r*math.sin(a)) for r,k in((0,1),(8,7)) for a in np.arange(k)*TAU/k],4.2)
    # hřbetní ploutve = plátky lososa a tuňáka
    B=[(-29,30,22),(-31,43,33),(-28,58,42),(-20,73,45),(-10,87,39),(-2,100,28)]
    for i,(x,y,L) in enumerate(B): d=N(A(-1,.55+i*.10,0)); [m.blade('sa' if (i+q)%2 else 'tu',f'fn{i}{q}',(x+6,y-3,q*5),tuple(A(x+6,y-3,q*5)+d*L*(1 if q==0 else .72)+A(0,0,q*9)),11-abs(q)*3,2.8,side=(0,1,0),k=0) for q in(0,1,-1)]
    # ocas jako kreveta
    T=bez([(-24,28,0),(-52,14,4),(-78,16,12),(-90,46,16)],12); 
    for i in range(12): m.cap('tu' if i%2 else 'pk',f'tl{i}',tuple(T[i]),tuple(T[i+1]),14-i*.86,13.4-i*.86,0)
    [m.blade('tu',f'tf{i}',tuple(T[-1]),tuple(A(*T[-1])+A(*q)),8,2,side=(0,0,1)) for i,q in enumerate(((-18,14,0),(-4,24,2),(12,16,3)))]
    # hlava
    m.cap('nr','b',(4,84,0),(12,98,0),16,14,6); m.at((14,102,0),(0,-10,-2)); m.ell('nr','h',(18,106,0),(15,12.6,14)); m.cap('nr','h',(24,104,0),(43,102,0),10,8,5); m.ell('nr','h',(45,104,0),(6.4,5.6,8.4),None,3); m.cap('nr','jw',(18,92,0),(39,86,0),8,5.8,4); m.ell('ri','jw2',(28,86,0),(13,4,7.4),None,2); m.ell('mo_','mt',(32,95,0),(13,5.6,8)); m.ell('tu','tg',(35,91.6,0),(10,2.6,4.6),(0,0,-10),0)
    for z in(1,-1):
        [m.crystal('wh',f'u{z}{i}',(27+i*5,97.4,z*(8.4-i*.5)),(27.6+i*5,91.4-(i==3)*2,z*(8.2-i*.5)),1.8,5,.85) for i in range(4)]; [m.crystal('wh',f'd{z}{i}',(26+i*4.8,89.6-i,z*(6.6-i*.5)),(26.4+i*4.8,94.4-i,z*(6.6-i*.5)),1.6,5,.85) for i in range(3)]
        m.ell('no',f'yo{z}',(26,110.6,z*10.6),(5,3.8,3),(0,0,-14),0); m.ell('wg',f'y{z}',(27.4,110.4,z*12),(3.6,2.6,2.2),(0,0,-14),0); m.ell('no',f'yp{z}',(28.6,110.4,z*13.6),(1,2.2,1.2),None,0); m.ell('nr',f'br{z}',(25,115,z*9.6),(9.6,3.4,4.4),(0,0,-16),2); m.blade('pk',f'gl{z}',(12,104,z*13),(-6,112,z*27),8,2,side=(0,1,.3)); m.blade('pk',f'gl2{z}',(11,98,z*13),(-6,98,z*25),6.4,2,side=(0,1,.3)); m.ell('no',f'ns{z}',(50,106,z*3.4),(1.3,1.2,1.4),None,0)
    flames(m,'wg','fr',(47,94,0),9,26,6,4,(1,.10,0),.9); m.ell('wg','frc',(42,94.6,0),(7,4,5.4),None,1)
    for i,t in enumerate(np.linspace(-.9,.9,5)): m.crystal('go',f'cr{i}',(12+3*math.cos(t),114,11*math.sin(t)),(8,130-abs(i-2)*3,18*math.sin(t)),3,6,.7); ikura(m,f'crk{i}',[(8,131-abs(i-2)*3,18*math.sin(t))],2.7)
    chop(m,'k1',(-4,112,20),(22,140,-22),2.2); chop(m,'k2',(-4,112,-20),(22,142,20),2.2); m.home()
    # dřevěné prkénko (geta) a mořská pěna
    box(m,'wb','pr',(-4,-3,0),(42,2.6,34),e=.6); [box(m,'wb',f'pg{i}',(-4+x,-8.4,0),(4,3.4,31),e=.6) for i,x in enumerate((-24,24))]
    for i,a in enumerate(np.arange(22)*TAU/22): R1=53+4*math.sin(i*2.3); m.ell('wa' if i%3 else 'wh','fo',(-4+R1*math.cos(a),-9+(1.6 if i%2 else 0),(R1-7)*math.sin(a)),(7.4,3.8+(i%3),6.8),None,2)
    return m
# ================================================================ Duorion: dva draci, jedno srdce
def lung(m,g,P,r,mb,mm,ml,mh,s=1.,flip=1,eye='gh',c=(0,64,0),n=30):
    """dlouhý drak podél křivky v rovině obrazovky; P = body (a,b,d), hlava na konci"""
    Q=[A(*scr(c,*q)) for q in bez(P,n)]; R_=[r*min(1,.18+1.5*(i/n))*(1-.12*max(0,(i/n-.8)/.2)) for i in range(n+1)]; m.chain(mb,g,[tuple(q) for q in Q],R_,3); F=A(*sdir(0,0,1))
    for i in range(1,n):
        d=N(Q[min(i+1,n)]-Q[i-1]); nn=N(np.cross(d,F))*flip; m.ell(ml,g,tuple(Q[i]-nn*R_[i]*.62+F*R_[i]*.2),(R_[i]*.72,)*3,None,1.5,mode=1)
        if i>3: m.blade(mm if i%3 else mh,g+'m',tuple(Q[i]+nn*R_[i]*.7),tuple(Q[i]+nn*(R_[i]*1.9+4*s)-d*8*s),3.8*s,2,side=F,k=1)
    for k in(int(n*.42),int(n*.72)):
        d=N(Q[k+1]-Q[k-1]); nn=N(np.cross(d,F))*flip; p=Q[k]-nn*R_[k]*.6+F*R_[k]*.7; q=p-nn*10*s+d*4*s+F*3; m.chain(mb,g+f'g{k}',[tuple(p),tuple(q),tuple(q-nn*4*s+d*7*s)],[4.4*s,3.4*s,2.8*s],2); [m.crystal(mh,g+f'gc{k}{j}',tuple(q-nn*5*s+d*(8+j)*s),tuple(q-nn*(9-j)*s+d*(13+j*2.4)*s),1.3*s,5,.85) for j in(-1,0,1)]
    # hlava
    h=Q[n]; d=N(Q[n]-Q[n-3]); u=N(np.cross(d,F))*flip; f=lambda a,b,z=0:tuple(h+(d*a+u*b+F*z)*s); m.ell(mb,g+'h',f(4,0,2),(10*s,)*3,None,3); m.cap(mb,g+'h',f(8,-1,2),f(23,-3,3),7*s,4.4*s,4); m.cap(ml,g+'j',f(6,-7,2),f(18,-9.6,3),4.6*s,2.8*s,2); m.cap('mo_',g+'mt',f(8,-5.4,3),f(19,-6.6,3.6),2.8*s,1.8*s,0); m.ell(mh,g+'n',f(26,-1.6,3),(2.4*s,)*3,None,0)
    m.ell('no',g+'yo',f(9.4,3.2,8.6),(3.6*s,3.2*s,3.4*s),None,0); m.ell(eye,g+'y',f(10,3.4,10.6),(2.4*s,)*3,None,0); m.ell('wh',g+'yw',f(9.4,4.8,12.6),(1*s,)*3,None,0)
    for k,(a,b,z) in enumerate(((-16,20,6),(-10,24,-6))): m.chain(mh,g+f'hn{k}',bez([f(0,8,z*.6),f(-6,14,z),f(-6,20,z),f(a,b+4,z*1.3)],6),[3*s,2.8*s,2.4*s,2*s,1.6*s,1.1*s,.5*s],1); m.chain(mh,g+f'hn{k}',[f(-6,16,z),f(1,22,z)],[1.8*s,.5],1)
    for k,(a,b) in enumerate(((-14,8),(-17,1),(-14,-6),(-9,-12))): m.blade(mm,g+'mn',f(-1,b*.4,4),f(a-6,b*1.5,8),5*s,2.4,side=F,k=1)
    m.chain(mh,g+'w1',bez([f(24,-4,6),f(34,-12,10),f(26,-24,12),f(36,-30,12)],8),[1.2*s]*7+[.8*s,.4],0); m.chain(mh,g+'w2',bez([f(24,0,6),f(36,4,10),f(38,16,12),f(30,22,12)],8),[1.2*s]*7+[.8*s,.4],0); m.crystal('wh',g+'t1',f(19,-5,5),f(19.4,-9.6,5),1.3*s,5,.85); m.crystal('wh',g+'t2',f(14,-5,6),f(14.4,-8.6,6),1.1*s,5,.85)
    t=Q[0]; d=N(Q[0]-Q[2]); [m.blade((mm,mh,mm)[j],g+'tt',tuple(t),tuple(t+(d*(20-abs(j-1)*4)+np.cross(d,F)*(j-1)*13)*s),6.4*s,2.2,side=F) for j in range(3)]; return Q
def duorion():
    m=Mon(); mats(m,la=(['#8c5c2c','#d09448','#f8c87c','#ffe8b8','#fffaec','#ffffff'],{}),lb=(['#a08c80','#d8ccc0','#f4eee4','#fffdf8','#ffffff','#ffffff'],{}),lm=(['#a04878','#e080a8','#ffb4cc','#ffdce8','#fff6fa','#ffffff'],{}),lh=(['#1c7c8c','#3cc0cc','#88f0ec','#ccfff8','#ffffff','#ffffff'],G_),ka=(['#14080c','#2c0c14','#541420','#8c2430','#cc4c48','#f49080'],{}),kb=(['#4c1410','#8c2c14','#d05c20','#f89840','#ffcc80','#fff0c8'],{}),km=(['#3c1060','#7428a8','#ac50e0','#d890ff','#f0ccff','#ffffff'],{}),kh=(['#8c3008','#d86410','#ffa030','#ffd070','#fff4b8','#ffffff'],G_),gh=GH,fi=(FI,L_),mo_=(['#4c1848','#843060','#c45c80','#f090a0','#ffc4c4','#ffe8e4'],{}),no=(['#0c0814','#1a1424','#2c243c','#483c5c','#746890','#b0a4c8'],{}),wh=(WH,{}),go=(GO,G_),he=(['#d83878','#ff70a0','#ffa8c4','#ffdce8','#ffffff','#ffffff'],dict(w=1.6,b=.15,glow=1)),pw=(['#e0a020','#ffd860','#fff4b0','#ffffff','#ffffff','#ffffff'],dict(b=.12,glow=1))); pat(m,la=('scale',4.6,.13),ka=('scale',4.6,.13)); c=(0,66,0)
    # srdce v srdci
    H=lambda k:[(16*math.sin(t)**3*k,(13*math.cos(t)-5*math.cos(2*t)-2*math.cos(3*t)-math.cos(4*t)+2.4)*k) for t in np.arange(40)*TAU/40]
    q=scr(c,0,-4,-4); m.poly('he','ht',q,sdir(1,0),(0,1,0),H(1.5),4.6,3); m.poly('wh','ht2',scr(c,0,-3,1),sdir(1,0),(0,1,0),H(.86),2.4,1.4); m.poly('pw','ht3',scr(c,0,-3,3.6),sdir(1,0),(0,1,0),[(((9 if i%2==0 else 3.4)*math.cos(math.pi*i/4+math.pi/2)),((9 if i%2==0 else 3.4)*math.sin(math.pi*i/4+math.pi/2))) for i in range(8)],2.4,.8)
    # dvojice stoupá zdola, kříží se a nahoře se na sebe podívá
    lung(m,'A',[(-6,-60,8),(-60,-58,6),(-74,16,2),(-46,62,-2),(-20,50,4),(-19,34,10)],9.6,'la','lm','lb','lh',1.06,-1,'gh',c); lung(m,'B',[(6,-58,-8),(60,-56,-6),(76,16,0),(46,64,-4),(21,54,2),(20,38,8)],9.6,'ka','km','kb','kh',1.06,1,'fi',c)
    m.chain('go','rg',[scr(c,60*math.cos(t),22*math.sin(t)-50,20*math.sin(t)) for t in np.linspace(math.pi,TAU,17)],[1.3]*17,0)
    for i,(p,mt) in enumerate((((-52,-34),'pw'),((52,-34),'fi'),((0,66),'pw'),((-22,-44),'gh'),((24,-46),'he'))): 
        if i<2: o=A(*scr(c,*p,14)); m.ell(mt,f'pw{i}',tuple(o),(4.4,3.6,4.4),None,0); [m.ell(mt,f'pw{i}{j}',tuple(o+A(*sdir(a,b))),(1.8,2,1.8),None,0) for j,(a,b) in enumerate(((-5,3.4),(-1.8,6),(2,6),(5.2,3.4)))]
        else: spark(m,mt,f's{i}',scr(c,*p,8),6)
    return m
B9=dict(shishling=(161,shishling,1.0,dict(b=1.14,yaw=44)),shishimmer=(162,shishimmer,.86,dict(b=1.06,yaw=44)),shishultan=(163,shishultan,.755,dict(b=1.04,yaw=46)),nigirin=(164,nigirin,1.22,dict(b=1.16,yaw=46)),makironin=(165,makironin,.98,dict(b=1.08,yaw=46)),omakaiju=(166,omakaiju,.84,dict(b=.98,yaw=44)),duorion=(167,duorion,.905,dict(b=1.04)))
import det; det.ALL.update(B9)
if __name__=='__main__': det.run6(sys.argv[1:],list(B9),'/home/claude/m3/t/new7b.png',3)
