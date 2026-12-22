"""Záda čtvrtých podob podle druhé předlohy: kimono a zlaté ocasy (Tayanova), zbroj a ohnivé ocasy (Kimigeddon)"""
import sys; sys.path.insert(0,'/home/claude/m3')
import kit
from kit import *
from khead import khead,kmats
from shiba4 import hand,ribbon,lerp,noise1
import mons6 as M6
YAW=58; R,U,F=camera('b',YAW,13)
GOLD=['#6a3414','#ac6c2c','#dca050','#f4c878','#ffe0a4','#fff4d4']
def flametail(m,g,base,pts,rs,mats,white=None,n=14,tuft=True):
    """ocas jako plamen: silný uprostřed, špičatý konec s prohnutím"""
    Q=bez([tuple(base+R*x+U*y+F*f) for x,y,f in pts],n); r=[np.interp(i/n,np.linspace(0,1,len(rs)),rs) for i in range(n+1)]; m.chain(mats[0],g,Q,r,2)
    if white:
        for i in range(int(n*.60),n+1): m.ell(white,g,tuple(Q[i]),(r[i]+2.2,)*3,None,0,mode=1)
        for i in range(int(n*.42),int(n*.64)):
            t=N(Q[i+1]-Q[i-1]); nn=N(np.cross(t,F))
            for q in(1,-1): m.blade(white,g,tuple(Q[i]+nn*q*r[i]*.5+F*r[i]*.80+t*9),tuple(Q[i]+nn*q*r[i]*.45-t*7+F*r[i]*.88),2.4,1.5,side=tuple(nn),k=.6,sharp=1.2)
    if tuft:
        for i in range(3,n-1,2):
            t=N(Q[i+1]-Q[i-1]); nn=N(np.cross(t,F))
            for q in(1,-1): m.blade(white if white and i>n*.6 else mats[(i//2+(q>0))%len(mats)],g,tuple(Q[i]+nn*q*r[i]*.5),tuple(Q[i]+nn*q*(r[i]+2.4)+t*8),3,1.8,side=tuple(nn),k=1,sharp=1.2)
    return Q,r
def tay_body():
    m=Mon(); kmats(m)
    m.mat('kf',GOLD,t=(.16,.31,.48,.70,.92)); m.mat('kr',GOLD,t=(.16,.30,.46,.68,.92)); m.mat('kt',['#b07c48','#dcaa70','#f8d49c','#ffe8c0','#fff2d8','#ffffff'],t=(.10,.20,.34,.58,.86)); m.mat('kw',['#a07868','#d4ac94','#f2d8c0','#fdf2e2','#fffcf4','#ffffff'],t=(.08,.18,.30,.48,.74)); m.mat('ke',['#94485c','#c87888','#eca4ac','#fcc8c8','#ffe0dc','#fff4f0'])
    m.mat('kn',['#2c1420','#3a1c2c','#4a2438','#5c3048','#8c6078','#c8a8bc']); m.mat('kl',['#8c5040','#a4644c','#b8785c','#cc9070','#dca888','#ecc4a4']); m.mat('kg',['#a07868','#d0a890','#f0d4bc','#fcefdc','#fffaf0','#ffffff'])
    m.mat('wh',['#9c6c94','#c89cbc','#ecc8dc','#fbe6ee','#fff8f8','#ffffff'],t=(.12,.25,.40,.57,.80)); m.mat('pk',['#7c2c58','#b04c7c','#d8749c','#f09cb8','#fcc4d4','#ffe4ea'],t=(.13,.27,.42,.60,.82)); m.mat('go',['#7a4410','#b4781c','#e4ac3c','#fcd468','#fff0a0','#fffde0'],t=(.12,.26,.42,.6,.8),w=1.5); m.mat('ob',['#3c1448','#642468','#8c3c8c','#b060ac','#d490cc','#f0c4e8'],t=(.15,.3,.48,.68,.88))
    m.mat('te',['#5c7ca0','#88b4c8','#b4dcdc','#d4f0e8','#f0fcf4','#ffffff'],t=(.12,.26,.42,.6,.82)); m.mat('la',['#6c50a0','#9478c4','#baa0dc','#d8c4ee','#f0e4fa','#ffffff'],t=(.12,.26,.42,.6,.82)); m.mat('an',['#9c5870','#d08c9c','#f4bcc0','#fcdcd8','#fff2ea','#ffffff'],t=(.12,.26,.40,.56,.78),w=1.3); m.mat('cu',['#a4649c','#cc90bc','#ecb8d0','#fcd8dc','#fff0e4','#ffffff'],t=(.14,.28,.42,.58,.78))
    # doplňkové obláčky za kimonem
    for i,(u,f,r) in enumerate(((-34,-4,8),(-22,-8,10),(-9,-9,9),(4,-9,11),(18,-8,9),(31,-8,10),(44,-5,8),(-15,-3,8),(11,-2,9),(37,-1,8))): q=R*u-F*(-f)*1.0; m.ell('cu',f'cu{i%5}',(q[0],7+(i%3)*2.4,q[2]),(r*1.05,r*.86,r*1.05))
    # nohy a kimono
    for z,y0 in((5,9),(-5,5)): m.cap('kf',f'lg{z}',(-1,40,z),(0,y0+4,z*.9),5.6,3.2,2); m.cap('kw',f'lg{z}',(0,y0+4,z*.9),(1,y0,z*.9),3.4,3.0,1); m.ell('kw',f'lg{z}',(3,y0-2.4,z*.9),(4,2.6,3.4),(0,0,-20),1)
    for lay,(mt,y1,rad,w,n,ph) in enumerate((('pk',14,24,9.4,9,.35),('wh',19,22,9.0,9,0))):
        for i in range(n):
            a=ph+i*2*math.pi/n; c,s=math.cos(a),math.sin(a); short=max(0,c)*14*(lay+.4); b0=A(-3+rad*c*.9,y1+short,rad*s*1.10); m.blade(mt,f'sk{lay}{i}',(-2+7*c,54,8*s),tuple(b0),w,1.8,side=(-s,0,c),sharp=2.8)
            if lay: m.ell('go',f'sk{lay}{i}',tuple(b0-A(0,1.6,0)),(6,2.6,6),None,0,mode=1); m.ell('pk',f'sk{lay}{i}',tuple(b0+A(0,5,0)),(7,3.4,7),None,0,mode=1)
    m.ell('wh','dr',(0,74,0),(9.8,9.6,12.6)); m.ell('wh','dr',(-1,63,0),(8.8,8,10)); m.ell('ob','ob',(-1.6,56.4,0),(9.6,5.0,10.8)); m.ell('go','oc',(-1.6,56.4,0),(10.2,1.1,11.4))
    for z in(1,-1): m.blade('ob',f'bw{z}',(-10,57,z*.6),(-14,68,z*17),7.2,2.6,side=(0,1,-z*.4),sharp=2.4); m.blade('ob',f'bv{z}',(-10,56,z*.6),(-15,50,z*16),6.4,2.4,side=(0,1,z*.3),sharp=2.4); m.blade('go',f'bx{z}',(-11,55,z*1.4),(-17,24,z*8),2.6,1.4,side=(0,.2,1),sharp=2.4)
    m.ell('go','bk',(-12.6,57,0),(3.0,3.6,3.6))
    # rukávy
    SG={}
    for z,E,H_ in((1,(2,66,27),(9,60,42)),(-1,(-3,67,-25),(1,69,-38))):
        S=(0,79,z*11); g=f'ar{z}'; m.ell('wh',g,S,(6.2,6,6)); m.cap('wh',g,S,E,5.8,7.2,3); m.cap('wh',g,E,tuple(lerp(E,H_,.62)),7.2,7.8,3); m.cap('kf',f'{g}h',tuple(lerp(E,H_,.6)),H_,3.2,2.8,1); hand(m,'kw',f'hd{z}',H_,(.4,.2,z*.7),(0,1,0),3.4,None,0,3,.6)
        b=lerp(E,H_,.40); e=tuple(b+A(-7,-30,z*2)); m.blade('wh',f'{g}d',tuple(b+A(-1,3,0)),e,10,2,side=tuple(N(A(*H_)-A(*E))),sharp=2.8); m.ell('go',f'{g}d',tuple(A(*e)+A(0,0,z*1)),(13,3.2,13),None,0,mode=1); m.ell('pk',f'{g}d',tuple(A(*e)+A(0,5.6,0)),(12,3.4,12),None,0,mode=1); SG[z]=H_
    # límec, krk, vlající šerpa
    m.cap('kf','nk',(1,80,0),(4,92,0),6,5.8,3); [m.ell('go','cl',(1.6+7.4*math.cos(a),84.5-1.6*math.cos(a),8.0*math.sin(a)),(2.2,2.2,2.2)) for a in np.linspace(0,6.283,20)[:-1]]
    for i,sd in enumerate((1,-1)):
        P=bez([tuple(R*(x*sd)+U*y+F*f) for x,y,f in((3,82,11),(14,96,8),(32,100,2),(38,82,2),(20,72,6),(22,52,12),(32,38,12),(44,34,8),(50,20,6))],22); ribbon(m,'te' if sd>0 else 'la',f'rb{i}',P[:12],lambda t:2.0+2.0*math.sin(math.pi*min(1,t+.1)),F,tw=i); ribbon(m,'te',f'rc{i}',P[11:],lambda t:3.4+1.2*t,F,tw=i)
    # hlava
    m.at((5,92,0),(0,14,2)); s=1.10; P=lambda x,y,z:(9+x*s,101+y*s,z*s); khead(m,(9,101,0),s,0,.0,ear=1.18,flare=.08,v='b')
    for z in(1,-1):
        Q=bez([P(-2,10,z*7),P(-4,18,z*12),P(-3,24,z*20),P(-4,34,z*17)],6); m.chain('an',f'an{z}',Q,[2.2,2.1,1.9,1.7,1.5,1.3,1.0],1)
        for k,dy,dz,l in((2,1,-.4,7),(3,.4,1,7),(4,1,-.5,7),(5,.5,.9,5)): a=A(*Q[k]); m.cap('an',f'an{z}',tuple(a),tuple(a+N(A(0,dy,z*dz))*l*s),1.5,.8,1)
    m.home()
    for i,z in enumerate((-10,10,-5,5,0)): m.blade('kt' if i%2 else 'kf',f'mz{i}',(-3,98,z),(-8,80+abs(z)*.3,z*1.2),5.4,2.4,side=(0,0,1),sharp=1.3)
    # čtyři zlaté ocasy s bílou špičkou
    B0=A(-9,48,0)
    B0=A(-6,40,0)
    for i,(pts,rs) in enumerate((([(4,4,-6),(24,8,-8),(36,24,-8),(30,44,-8),(42,56,-8)],(4,7,8.6,6,.8)),([(5,2,-3),(30,-2,-4),(50,12,-4),(46,30,-4),(60,37,-4)],(4,7,8.8,6,.8)),([(5,0,1),(30,-14,1),(56,-10,1),(58,8,1),(72,8,1)],(4,7,8.8,6,.8)),([(4,-3,5),(24,-24,5),(48,-26,5),(58,-12,5),(68,-18,5)],(4,7,8.4,5.6,.8)))): flametail(m,f'tl{i}',B0,pts,rs,('kf',),'kw')
    return m,SG
def kimi_body(hand_px=None):
    m=Mon(); kmats(m); CH=['#120c12','#241c24','#3a303a','#544854','#786c78','#a89ca8']
    m.mat('kf',CH,t=(.18,.34,.54,.76,.95)); m.mat('kr',['#160a10','#30181c','#543028','#7c4c38','#a87450','#d0a078']); m.mat('kt',['#5c2c10','#9c5c20','#d09038','#f0b858','#ffd884','#fff0bc'],t=(.14,.28,.45,.64,.84)); m.mat('kw',['#6a3818','#a86c2c','#dca048','#f6c86c','#ffe09c','#fff4cc'],b=.05); m.mat('ke',['#3c0c10','#701c18','#a83420','#d85c30','#f48c50','#ffc088'])
    m.mat('ch',CH,t=(.18,.34,.54,.76,.95)); m.mat('yl',['#4c200c','#8c4c18','#c88430','#f0b04c','#ffd478','#fff0b8'],t=(.15,.30,.47,.67,.87)); m.mat('ar',['#0e0a10','#201c24','#38323c','#544c58','#7c7480','#b0a8b4'],t=(.17,.34,.52,.70,.88),b=-.13); m.mat('si',['#2c2830','#5c5660','#8c8690','#b4aeb8','#dcd8e0','#ffffff'],t=(.10,.24,.40,.58,.78),w=1.3); m.mat('co',['#3c1a10','#74381c','#ac6034','#d8905c','#f4c08c','#ffe8c8'],w=1.2)
    m.mat('cl2',['#1c0c10','#381820','#582a30','#743e40','#945a58','#b87e78']); m.mat('le',['#1c0e0a','#341c14','#50301f','#6e4830','#94684a','#c09474']); m.mat('ho',['#2c2014','#4e3c28','#786046','#a08868','#c8b08c','#ecdcb8']); m.mat('hd',['#1c140e','#362a1e','#544432','#766048','#9c8464','#c4ac88']); m.mat('hh',['#4e3420','#7c5a38','#a88458','#ccac7c','#ecd4a8','#fff4d8'])
    m.mat('fi',['#8c1c10','#d84018','#f87820','#ffac30','#ffdc64','#fff8c0'],t=(.02,.12,.28,.48,.72),glow=2); m.mat('fo',['#6c1410','#ac3014','#e0601c','#fc9430','#ffc860','#fff0b0'],t=(.10,.24,.42,.62,.84)); m.mat('mr_',['#24080e','#4c1016','#84201e','#b83a26','#e06a38','#f8a860'],t=(.12,.26,.44,.64,.86)); m.mat('la',['#c02c10','#e84818','#ff7820','#ff9c30','#ffc048','#ffe480'],t=(.02,.10,.30,.56,.80),glow=2); m.mat('dc',['#0c080a','#1c1618','#302828','#4c4240','#746862','#a89c92'])
    # nohy ve zbroji
    for z in(1,-1):
        g=f'lg{z}'; H_=(-4,46,z*11); K=(7,29,z*22); AN=(-5,12,z*25); FT=(2,3.6,z*27)
        m.ell('ch',g,tuple(lerp(H_,K,.45)),(11.5,13,11),(0,0,36),3); m.cap('ch',g,H_,K,11,7.8,3); m.cap('ar',f'{g}s',tuple(lerp(K,AN,.12)),AN,7.6,6.0,2); m.ell('si',f'{g}r',tuple(A(*AN)+A(0,0,0)),(6.8,1.7,6.8)); m.ell('si',f'{g}q',tuple(lerp(K,AN,.30)),(8.4,1.5,8.4),(0,0,-30)); m.rock('ar',f'{g}k',tuple(A(*K)+A(4,1,z*3)),(6.4,7.4,7),3+z,14); m.cap('yl',f'{g}f',tuple(A(*AN)-A(0,2,0)),FT,5.0,4.8,2); hand(m,'yl',f'ft{z}',FT,(1,-.06,z*.40),(0,1,0),5.8,'dc',6)
        # kyčelní pláty
        for i,(a_,l) in enumerate(((.2,15),(1.2,17),(2.2,16))): c=A(-3+12*math.cos(a_+1.2),50,z*13.4*max(.35,math.sin(a_+.5))); m.blade('ar',f'hp{z}{i}',tuple(c),tuple(c+A(-3+i*-1.5,-l,z*5)),7.0,2.4,side=(-.5,0,z),sharp=3); m.blade('si',f'hp{z}{i}',tuple(c+A(-3+i*-1.5,-l,z*5)*.72+F*.6),tuple(c+A(-3+i*-1.5,-l,z*5)*1.02+F*.6),6.4,1.8,side=(-.5,0,z),sharp=3)
    # trup
    m.ell('ch','bd',(-4,50,0),(11,10,13)); m.ell('ch','bd',(-2,63,0),(11.4,13,14),None,5); m.ell('ch','bd',(1,79,0),(15,15,22),(0,0,-10),6); m.ell('yl','bd',(13,70,0),(9,18,12),None,0,mode=1)
    for z in(1,-1): m.ell('ch','bd',(-7,82,z*9),(8,10,9.6),(0,0,8),2.4)
    for i,(y,z,l) in enumerate(((92,6,14),(92,-6,14),(86,0,15),(82,11,12),(82,-11,12),(75,5,13),(75,-5,13),(67,0,13),(62,8,9),(62,-8,9))): m.blade('ch' if i%3 else 'kf','bd' if i%2 else 'bf',(-13-(3 if y>75 else 0),y,z),(-16,y-l,z*.8),4.4,2,side=(0,0,1),sharp=1.2)
    m.ell('le','bl',(-3.6,48.6,0),(12.4,3.6,14.4)); [m.ell('si','bs',(-3.6+12.8*math.cos(a),48.6,14.8*math.sin(a)),(1.6,1.9,1.6)) for a in np.linspace(1.6,4.8,8)]
    for i,(z,l,w) in enumerate(((0,34,6.4),(7,27,5),(-7,27,5))): m.blade('cl2',f'cy{i}',(-15,47,z),(-19,47-l,z*1.2),w,1.6,side=(0,0,1),sharp=2.6)
    # paže: chrániče, ostny, pěst
    B=A(0,0,0); AR=[(1,(0,87,24),(-6,65,38),(6,44,44))]; H2=(20,48,-42) if hand_px is None else tuple(hand_px); AR.append((-1,(2,87,-24),tuple(lerp((2,87,-24),H2,.5)+A(-8,4,-6)),H2))
    for z,S,E,H_ in AR:
        g=f'ar{z}'; m.ell('yl',g,S,(10,10,10)); m.cap('yl',g,S,E,8.4,7.0,3); m.cap('yl',g,E,H_,6.6,5.0,3); a,b=lerp(E,H_,.22),lerp(E,H_,.78); m.cap('ar',f'{g}b',tuple(a),tuple(b),8.6,7.2,2); ax=N(b-a)
        for t in(.0,1.0): m.cap('si',f'{g}t{t}',tuple(a+(b-a)*t-ax*.9),tuple(a+(b-a)*t+ax*.9),9.4-1.2*t,9.2-1.2*t,0)
        for i,t in enumerate((.25,.62)):
            for q in(-1,1): n_=N(F*.7+R*z*.9*q*.6+U*.25); c=a+(b-a)*t; m.crystal('co',f'{g}p{i}{q}',tuple(c+n_*6),tuple(c+n_*14+U*2),2.4,6,.9,.4,1)
        hand(m,'yl',f'hd{z}',H_,(.5,-.8,z*.1),(1,0,0),6.4,'dc',5,4,.5)
        # nárameník
        c=A(*S)+A(-1,3,z*3); m.ell('ar',f'pa{z}',tuple(c),(13.4,11.4,13.6)); m.ell('ar',f'pb{z}',tuple(c+A(-1,-6,z*3.4)),(12.6,9,12.4)); 
        for i in range(12): a_=i*2*math.pi/12; m.ell('si',f'pr{z}',tuple(c+A(-1,-9.4,z*4)+A(12.6*math.cos(a_),1.6*math.sin(a_*2),12.4*math.sin(a_))),(2.5,1.9,2.5))
        for i,(dx,dy,dz,l) in enumerate(((-3,9,4,17),(-11,4,3,11),(-6,3,11,12),(4,8,8,12),(-11,-3,9,9))): p=c+A(dx,dy,z*dz)*.9; m.crystal('co',f'ps{z}{i}',tuple(p),tuple(p+N(A(dx*.6,dy+5,z*dz))*l),3.4,7,.92,.4,1)
    # ohnivá hříva
    for i,(x,y) in enumerate(((-20,8),(-13,15),(-5,19),(4,21),(13,18),(21,11),(27,3))): p=A(4,104,0)+R*x*.62+U*y*.35-F*9; m.blade(('fo','fi')[i%2],f'mf{i%2}',tuple(p),tuple(p+R*(x*.55+(-1)**i*3)+U*(27-abs(x-3)*.5-(i%2)*7)-F*(i%2)),6,2,side=tuple(R),sharp=1.2)
    # hlava s beraními rohy
    m.at((8,92,0),(0,14,3)); s=1.14; P,J=khead(m,(15,101,0),s,2,.72,ear=.9,flare=.5,v='b')
    for z in(1,-1):
        Q=bez([P(-2,7,z*9),P(-7,21,z*15),P(-20,20,z*24),P(-16,-3,z*27),P(-3,-9,z*25),P(5,0,z*21)],15); n=len(Q)
        for i in range(n-1): t=i/(n-1); rr=5.4*(1-t*.74); m.cap('hh' if t>.84 else ('ho' if i%2 else 'hd'),f'hn{z}{i}',tuple(Q[i]),tuple(Q[i+1]),rr+(.5 if i%2 else 0),rr*.95,0)
    m.stamp(P(9.2,1.8,9),["..KRr","KKoyR",".KRRK"],dict(K='#0a060a',R='#d01c14',o='#ff6a20',y='#ffd850',r='#7a0c14'),view='b'); m.stamp(P(12.4,-13.4,4.6),["KKKKKKKKK.","KWKWKWWKWK",".KMMMWWMWK",".KRRMMWMMK","..KRoRMMWK","..KKWRWMWK"],dict(K='#0e060a',W='#fff6e0',M='#2a060c',R='#8a1c14',o='#e85030'),view='b')
    m.home()
    # dva hořící ocasy
    B0=A(-13,45,0)
    for i,(pts,rs) in enumerate((([(0,0,6),(16,-10,10),(38,-8,10),(44,12,8),(58,20,6)],(4,7.6,9,6.4,1)),([(0,-2,8),(14,-20,12),(38,-26,12),(52,-10,10),(64,-14,8)],(4,7.4,8.6,6,1)))):
        Q,r=flametail(m,f'tl{i}',B0,pts,rs,('ch',),None,tuft=False); n=len(Q)
        for k in range(int(n*.42),n): m.ell('mr_' if k<n*.55 else 'fo' if k<n*.8 else 'fi',f'tl{i}',tuple(Q[k]),(r[k]+2.4,)*3,None,0,mode=1)
        for k,mt in((int(n*.42),'mr_'),(int(n*.55),'fo'),(int(n*.80),'fi')):
            t=N(Q[k+1]-Q[k-1]); nn=N(np.cross(t,F))
            for q in(-.75,-.25,.25,.75): p=Q[k]+nn*q*r[k]+F*r[k]*math.sqrt(1-q*q)*.86+t*3; m.blade(mt,f'tl{i}',tuple(p),tuple(p-t*(11+4*math.sin(q*9))),2.6,1.5,side=tuple(nn),sharp=1.2)
        for k in range(2,n-1):
            t=N(Q[k+1]-Q[k-1]); nn=N(np.cross(t,F)); hot=k>n*.30
            for q in(1,-1): m.blade(((('fi','fo') if k>n*.62 else ('fo','mr_'))[(k+(q>0))%2] if hot else 'ch'),f'tt{i}{k%2}',tuple(Q[k]+nn*q*r[k]*.4),tuple(Q[k]+nn*q*(r[k]+(4 if hot else 1.6))+t*(12 if hot else 7)+U*(4 if hot else 0)),3.8,1.6,side=tuple(nn),sharp=1.2)
    return m
def sel(o,polys,f,F_,org):
    q=np.zeros(o.shape[:2],np.uint8)
    for P in polys: cv2_.fillPoly(q,[np.array([[round((f(*p)[0]-org[0])/F_*16),round((f(*p)[1]-org[1])/F_*16)] for p in P],np.int32)],1,shift=4)
    return q>0
import cv2 as cv2_
def paste(I,o,x,y,m=None):
    a=(o[...,3]>0) if m is None else (o[...,3]>0)&m; ys,xs=np.where(a)
    for j,i in zip(ys,xs):
        if 0<=y+j<I.shape[0] and 0<=x+i<I.shape[1]: I[y+j,x+i]=o[j,i]
def body(m,scale):
    o=render(m,'b',scale=scale,W=260,H=210,SS=4,yaw=YAW); ox,oy=kit.LAST[2],kit.LAST[3]; return o,(lambda p:(float(A(*p)@R*scale+ox),float(oy-A(*p)@U*scale)))
def tay_back(k=1.0):
    Fm=4.76; o=M6.pixel('tn',M6.BT,M6.mask_taya(),Fm,76,1); org=M6.ORG['tn']; f=lambda u,v:((M6.T(u,v)[0]-org[0])/Fm,(M6.T(u,v)[1]-org[1])/Fm); px,py=16,24; I=np.zeros((o.shape[0]+py+8,o.shape[1]+2*px,4),np.uint8); cx,cy=f(727,635); M6.moongate(I,round(cx)+px,round(cy)+py,4.68/Fm)
    # mraky a lampiony z předlohy, prostředek překryje kimono
    q=sel(o,[[(40,980),(1420,980),(1420,1360),(40,1360)],[(50,700),(180,700),(180,970),(50,970)],[(1280,380),(1400,380),(1400,580),(1280,580)],[(1300,800),(1420,800),(1420,1010),(1300,1010)]],M6.T,Fm,org)&~sel(o,[[(520,975),(1195,975),(1195,1135),(985,1150),(850,1195),(760,1205),(755,1260),(670,1260),(590,1190)],[(285,975),(415,975),(415,1095),(285,1095)],[(470,1000),(560,1000),(560,1230),(480,1230)]],M6.T,Fm,org); paste(I,o,px,py,q)
    m,SG=tay_body(); b,pr=body(m,.84); gx,gy=f(712,1235); fx,fy=pr((0,3,0)); dx,dy=round(gx-fx)+px,round(gy-fy)+py; paste(I,b,dx,dy)
    hx_,hy=pr(SG[-1]); hx_+=dx; hy+=dy; sx,sy=f(328,328); tx,ty=f(514,1196); sx=round(sx)+px; sy=round(sy)+py; M6.staff(I,sx,sy,(tx+px,ty+py),(-1,-1)); j=(hy-(sy+20))/((ty+py)-(sy+20)); hx2=sx+3.2+(tx+px-sx-3.2)*j
    C=dict(K='#8c5a4c',w='#fff6e6',s='#e8c8b0'); M6.art(I,round(hx2)-3,round(hy)-3,[".KKKKK.","KwwwwsK","KwKwKsK","KwwwwsK",".KKKKK."],C)
    ys,xs=np.where(I[...,3]>0); return I[ys.min():ys.max()+1,xs.min():xs.max()+1]
def kimi_back():
    Fm=5.02; o=M6.kimigeddon(); org=M6.ORG['kg']; f=lambda u,v:((M6.K(u,v)[0]-org[0])/Fm,(M6.K(u,v)[1]-org[1])/Fm); H,W=o.shape[:2]; p=12; I=np.zeros((H+2*p,W+2*p,4),np.uint8); Y,X=np.mgrid[0:H,0:W]; u=((X*Fm+org[0])/2-880)*3.892; v=((Y*Fm+org[1])/2-400)*3.892; r=np.hypot(u-765,v-640)
    ring=((r>436)&(r<640)&(v<745)&~((v>690)&(u<200)))|((r>436)&(r<560)&(u<480)&(v<900)&(u>240)); slab=(v>1168)&~((u<480)&(v<1290)&(u<330+(v-1168)*1.2)); ring|=sel(o,M6.ROCK,M6.K,Fm,org); axe=sel(o,[[(30,690),(225,680),(250,925),(300,935),(400,870),(570,775),(620,815),(610,850),(475,925),(470,975),(385,985),(330,1000),(290,1040),(265,1090),(330,1180),(475,1265),(450,1300),(300,1300),(150,1170),(50,1140)]],M6.K,Fm,org)
    base=o.copy(); feet=sel(o,[[(410,1165),(560,1130),(650,1170),(650,1240),(560,1262),(420,1262)],[(905,1180),(1060,1180),(1080,1300),(905,1300)]],M6.K,Fm,org); src=np.roll(o,(3,round((720-520)/3.892*2/Fm)),(0,1)); 
    rock=['#3a2c30','#54424a','#6c565c']; rn=np.random.RandomState(4); yy,xx=np.where(feet&(v>1168)); 
    fl_=np.array([M6.hx(c) for c in rock]); nz=noise1(1600,5,6)
    for j,i in zip(yy,xx): base[j,i]=fl_[min(2,int(nz[i+j*7]*1.6+(.9 if j%6==0 else 0)))]
    from scipy import ndimage as ndi; keep_=ndi.binary_opening((ring|slab)&(o[...,3]>0),np.ones((2,2))); paste(I,base,p,p,keep_)
    hu,hv=f(410,925); sc=.80
    m=kimi_body(); b,pr=body(m,sc); gx,gy=f(745,1262); fx,fy=pr((-2,0,0)); dx,dy=gx-fx,gy-fy
    # poloha pravé tlapy tak, aby držela sekeru
    want=A(hu-dx,hv-dy); p0=A(18,48,-40); cur=A(*pr(p0)); d=(want-cur)/sc; h3=p0+R*d[0]-U*d[1]; m=kimi_body(h3); b2,pr=body(m,sc); fx,fy=pr((-2,0,0)); dx,dy=round(gx-fx),round(gy-fy); paste(I,b2,p+dx,p+dy); paste(I,o,p,p,axe)
    ys,xs=np.where(I[...,3]>0); return I[ys.min():ys.max()+1,xs.min():xs.max()+1]
if __name__=='__main__':
    o=[tay_back(),kimi_back()]; print([q.shape for q in o]); sheet(o,'c5.png',6)
