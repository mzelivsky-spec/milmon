"""Verze 4.6: skutečné modely zad pro postavy s rukama (předtím jen přemalovaný otočený předek)"""
import sys
import zada3
from zada3 import *
from new4a import lathe,cyl,box,disc
from new3 import ring
from fenix import fwing,feather
import kit
_ch=Mon.chain
def _chain(s,mat,grp,pts,rs,k=3,mode=0):
    if len(rs)!=len(pts): rs=list(np.interp(np.linspace(0,1,len(pts)),np.linspace(0,1,len(rs)),rs))
    return _ch(s,mat,grp,pts,rs,k,mode)
Mon.chain=_chain
YW,PT=68,11
V=camera('b',YW,PT); R_,U_v,F_v=V; TAU=math.tau
def P4(o,a,b,d=0): return tuple(A(*o)+R_*a+U_v*b+F_v*d)
def ruka(m,mat,g,p,d,palm,r=4.2,n=4,claw=None,cl=5,curl_=.5,L=1.6,spread=.34,th=1):
    """ruka: zápěstí p, prsty ve směru d, dlaň otočená ke směru palm (hřbet je naproti)"""
    p=A(*p); d=N(A(*d)); q=N(A(*palm)-d*(A(*palm)@d)); s=np.cross(d,q); c=p+d*r*.7
    m.ell(mat,g,tuple(c),(r,r*.95,r),None,2)
    for i in range(n):
        k=i-(n-1)/2; e=N(d+s*k*spread*.55); a=c+d*r*.55+s*k*r*.52; b=a+e*r*L*.62*(1-.10*abs(k)); f=b+N(e+q*curl_)*r*L*.62; m.chain(mat,f'{g}f{i%2}',[tuple(a),tuple(b),tuple(f)],[r*.36,r*.34,r*.26],1)
        if claw: h=N(e+q*curl_*1.6); m.crystal(claw,f'{g}c{i%2}',tuple(f),tuple(f+h*cl),r*.26,5,.85,.3,1)
    if th: e=N(d*.45+s*th*.9+q*.35); a=c+s*th*r*.6; m.chain(mat,f'{g}t',[tuple(a),tuple(a+e*r*.8),tuple(a+e*r*1.2+d*r*.5)],[r*.40,r*.36,r*.26],1)
def runa(m,mat,o,r,n=None,g='rn',w=1.1,dbl=1):
    """zářící kruhová runa ležící na zádech"""
    n=N(A(-1,.05,0) if n is None else A(*n)); u=N(np.cross((0,1,0),n)); v=np.cross(n,u); C=lambda q:[tuple(A(*o)+u*q*math.cos(a)+v*q*math.sin(a)) for a in np.linspace(0,TAU,17)]
    m.chain(mat,g,C(r),[w]*17,0); dbl and m.chain(mat,g,C(r*.52),[w*.9]*17,0); m.ell(mat,g,o,(w*1.3,)*3,None,0)
def kamen(m,L,mat='st'): [m.rock(mat,f'kv{i}',P4(*q[:1],*q[1]),(q[2],q[2]*1.2,q[2]),40+i,13,0,(0,i*40,i*25)) for i,q in enumerate(L)]
ROCK=dict(st=(['#201c1a','#443c34','#6c6050','#8f8068','#ae9e80','#cfc09c'],dict(t=(.18,.33,.50,.68,.88),pat=('rock',9,.10))),s2=(['#1c1918','#3a332d','#5a5044','#7c6f5a','#988a70','#bcae8c'],dict(t=(.18,.33,.50,.68,.88))),dk=['#141214','#28242a','#3e3a40','#58525a','#767078','#a09aa0'],gl=(['#107048','#22a878','#48dca4','#84f8cc','#c4ffe8','#ffffff'],dict(w=1.6,t=(.02,.06,.18,.45,.80),glow=2)),gr=['#1c3c14','#34601c','#4c8428','#6ca83c','#94c85c','#c8ec94'])
# ================================================================ kamenní obři
def megalith():
    m=Mon(); mt(m,**ROCK)
    m.rock('st','ch',(0,68,0),(17,17,31),1,17,.12); m.rock('s2','cl',(1,52,0),(14,11,21),3,16,.1); m.rock('dk','nk',(2,84,0),(9,6,11),5,13,.1); m.rock('st','hd',(3,98,0),(12.6,15,13.6),7,16,.12,(0,0,-3))
    runa(m,'gl',(-18.6,69,0),8.4); [m.ell('gl','rn2',(-18,y,z),(1.6,2.6,2.6),None,0) for y,z in((78,17),(77,-18),(58,13),(58,-14))]
    m.chain('gl','rh',[(-10.4,104,0),(-10.6,96,0)],[1.2,1.2],0); m.chain('gl','rh',[(-10.4,100,-4),(-10.4,100,4)],[1,1],0)
    for z in(1,-1):
        m.rock('st',f'sh{z}',(-1,84,z*42),(14,18,13),11+z,16,.0,(z*8,0,0)); runa(m,'gl',(-14.4,85,z*43),4.6,(-1,.1,z*.12),f'rs{z}',1,0); m.ell('gl',f'jo{z}',(1,62,z*43.5),(7.4,7.6,7.4)); m.rock('st',f'fa{z}',(4,41,z*46),(12.6,17,12.6),21+z,17,.1,(z*3,0,8)); m.chain('gl',f'rf{z}',[(-9.6,48,z*48),(-9.4,41,z*50),(-8.8,34,z*48)],[1.3,1.6,1.2],0)
        m.rock('s2',f'hd{z}',(7,20.6,z*46.6),(10.6,8.6,11.6),31+z,15,.1)
        for q in range(4): m.rock('st',f'fn{z}{q}',(11,11.4,z*46.6+(q-1.5)*5.8),(5,6.4,3.2),41+q,13,.1,(0,0,-8))
        m.rock('st',f'th{z}',(12,17,z*34.6),(5,6,3.6),51+z,13,.1,(z*-16,0,0))
    m.ell('gl','mi',(0,38,0),(8,6,8.6)); m.rock('st','pv',(0,27,0),(13.4,9.4,17),61,16,.1); m.crystal('s2','tp',(0,22,0),(0,-3,0),10,6,.55,.3,.9); m.ell('gl','tp',(-6,8,0),(4,2.4,4),None,0,mode=1)
    kamen(m,[((0,66,0),(-24,42,0),4.6),((0,66,0),(30,38,0),3.6),((0,66,0),(-24,-52,8),3.4),((0,66,0),(26,-54,6),3.6),((0,66,0),(-62,6,0),3.4),((0,66,0),(63,0,0),3.6)]); return m
def gaiathon():
    m=Mon(); mt(m,**ROCK,wa=(['#1c5c94','#3890cc','#68c0ec','#a0e0fc','#d8f6ff','#ffffff'],dict(t=(.06,.14,.28,.45,.65),glow=2)),rb=['#3c4420','#687434','#94a050','#bcc478','#dce0a4','#f8f8d8']); m.mats['st']['pat']=('rock',10,.12)
    m.rock('st','ch',(0,78,0),(21,22,37),1,18,.12); m.rock('s2','cl',(1,58,0),(17,13,26),3,16,.1); m.ell('gr','ch',(-4,99,0),(22,7,34),None,0,mode=1); 
    # límec kolem hlavy a hlava v něm
    for i,a in enumerate(np.linspace(0,TAU,10)[:-1]): m.rock('s2' if i%2 else 'st',f'li{i%3}',(4+13*math.cos(a),101,17*math.sin(a)),(6.6,8.6,7),71+i,13,.1)
    m.rock('dk','hd',(4,110,0),(12,11,12),9,16,.0); m.rock('st','hd2',(2,120,0),(12,8.6,12.6),10,16,.0); m.crystal('st','hd2',(1,124,0),(-3,137,0),6,6,.6,.3,.9); m.chain('gl','rn1',[(-10.6,124,0),(-11,116,0)],[1.2,1.2],0)
    # páteř z krystalů a velká runa
    for i,(y,r,l) in enumerate(((94,4.4,13),(84,5.4,17),(73,5,15),(63,4,11))): m.crystal('gl',f'sp{i}',(-15,y,0),(-19-l*.7,y+l*.7,0),r,6,.45,i,.85)
    for z in(1,-1): m.chain('gl',f'rn{z}',[(-19.6,92,z*10),(-20.4,84,z*17),(-19.6,75,z*13),(-19,67,z*18)],[1.3,1.5,1.3,1],0)
    for z in(1,-1):
        m.rock('st',f'sh{z}',(-2,102,z*55),(17,26,16),11+z,18,.0,(z*10,0,0)); m.rock('s2',f'sg{z}',(-2,86,z*56),(15,13,17),13+z,16,.1); m.crystal('st',f'sm{z}',(-3,118,z*57),(-5,142,z*62),9,6,.6,.4,1); m.ell('gr',f'sm{z}',(-5,143,z*62),(9,11,9),None,0,mode=1); runa(m,'gl',(-17.6,103,z*57),5.6,(-1,.1,z*.1),f'rs{z}',1.2,0)
        m.rock('dk',f'ua{z}',(2,68,z*60),(10,10,10),23+z,15,.1); m.ell('gl',f'jo{z}',(3,57,z*62),(6,5,6))
        m.rock('st',f'fa{z}',(5,40,z*65),(14,18,14.6),21+z,18,.1,(z*5,0,8)); m.chain('gl',f'rf{z}',[(-9,48,z*66),(-9.6,40,z*69),(-8.6,32,z*66)],[1.6,2,1.4],0); m.rock('s2',f'hb{z}',(8,18,z*66),(11.6,9,13),31+z,15,.1)
        for q in range(4): m.rock('st',f'fn{z}{q}',(12,8,z*66+(q-1.5)*6.4),(5.4,7,3.5),41+q,13,.1,(0,0,-8))
        m.rock('st',f'th{z}',(13,15,z*52.6),(5.4,6.6,4),51+z,13,.1,(z*-16,0,0))
        W=A(-13,92,z*37); m.chain('wa',f'wf{z}',[W,W+A(-7,-8,0),W+A(-8,-36,0),W+A(-8,-66,0)],[3.4,3.4,2.8,1],1)
    m.rock('gr','mi',(0,44,0),(13,8,17),62,14,.1); m.chain('gl','mr',[(-13.6,46,-8),(-14,41,0),(-13.6,46,8)],[1.3,1.6,1.3],0); m.rock('st','pv',(0,30,0),(16,12,21),61,17,.1); m.crystal('s2','tp',(0,22,0),(0,-6,0),11,6,.55,.3,.9)
    for z in(1,-1): m.crystal('st',f'tq{z}',(0,22,z*13),(0,4,z*15),5,6,.55,.6,.9)
    # runové stuhy krouží kolem
    for i,(a,b,s) in enumerate(((-86,30,1),(-92,-6,1),(86,34,-1),(94,-4,-1))): S4.ribbon(m,'rb',f'rt{i}',bez([P4((0,76,0),a,b+9,-14),P4((0,76,0),a-14*s,b+2,2),P4((0,76,0),a-8*s,b-9,12),P4((0,76,0),a+14*s,b-12,14)],9),3.8,F_v)
    kamen(m,[((0,76,0),(-30,56,0),4),((0,76,0),(24,-66,8),3)]); return m
# ================================================================ hliněný totem
def idolith():
    m=Mon(); mt(m,cy=(['#3c1408','#6c2c14','#984824','#bc683c','#d88c58','#f4b888'],dict(pat=('mot',7,.07))),c2=['#2c0e08','#4c1c10','#6c2c18','#8c4024','#a85838','#cc7c54'],be=['#4c4848','#807870','#b0a494','#d8ccb8','#f4ecdc','#ffffff'],b2=['#443c3c','#645a58','#847874','#a0948e','#c0b4ac','#dcd4cc'],sm=(['#a09494','#bcb0ac','#d4c8c0','#e8dcd0','#f8f0e4','#ffffff'],dict(t=(.05,.15,.3,.5,.7),glow=2,w=.8)))
    lathe(m,'cy','lo',[(15,0),(17,4),(22,14),(23.4,24),(21,34),(16.6,40)]); lathe(m,'cy','up',[(17,41),(20.4,47),(21.6,58),(20,70),(16,77),(17.6,82),(19.4,85)]); disc(m,'c2','in',(0,85.4,0),(0,1,0),15.6,.8)
    for y,r in((6,18.6),(33,21.6),(41,17.6),(49,21.2),(69,20.4),(78,16.8)): ring(m,'c2','bn',(0,y,0),r,r,1.3,28)
    ring(m,'cy','rm',(0,85.4,0),17.8,17.8,2.4,26)
    for y,R0,g in((20,23.2,'v1'),(59,21.6,'v2')):   # vyrytý vzor po obvodu
        for a in np.linspace(math.pi*.5,math.pi*1.5,7): c=(R0*math.cos(a),y,R0*math.sin(a)); u=A(-math.sin(a),0,math.cos(a)); m.chain('c2',g,[tuple(A(*c)+u*x+A(0,h,0)) for x,h in((3.6,-4.6),(3.6,4),(-3.4,4),(-3.4,-2),(.8,-2),(.8,1))],[.95]*6,0)
    for z in(1,-1):
        for y in(24,62): m.ell('cy',f'er{y}',(0,y,z*24.4),(4,8,4.4),None,2); m.ell('c2',f'er{y}',(-3.4,y,z*25),(2,4.6,2.2),None,0,mode=1)
        p=(0,26,z*42); m.cap('cy',f'hn{z}',(0,29,z*36),(0,24,z*45),6.6,6,2); m.chain('c2',f'cu{z}',[tuple(A(0,30.4,z*34.6)+A(1,0,0)*6.8*math.cos(t)+N(A(0,.9,z*.45))*6.8*math.sin(t)) for t in np.linspace(0,TAU,15)],[1.7]*15,0); ruka(m,'cy',f'hn{z}',p,(.05,-.5,z*.9),(1,.1,0),8,4,None,0,.34,1.7,.60,th=-1 if z>0 else 1)
    n=30
    for i in range(n): a=i*TAU/n; p=(46*math.cos(a)*.62,56+8*math.cos(a),46*math.sin(a)); (box(m,'be','ob%d'%(i%2),p,(4.4,4.4,1.6),u=(-math.sin(a)*.62,0,math.cos(a)),e=.8) if i%2 else m.ell('b2','oc',p,(3.2,3.2,3.2),None,1))
    wispS(m,'sm','sm',[(0,86,0),(4,100,-9),(2,106,12),(-2,124,4),(0,128,18)],7); return m
def wispS(m,mat,g,P,r,k=2): Q=bez(P,10); m.chain(mat,g,[tuple(q) for q in Q],[r*(.6+.4*math.sin(math.pi*min(1,i/7)))*(1-(i/(len(Q)-1))**2.6*.9) for i in range(len(Q))],k)
# ================================================================ oblak, džin, pán větrů
CLO=dict(cl=(['#6c80b4','#98acd4','#c0d0ec','#e0ecfa','#f8fcff','#ffffff'],dict(t=(.16,.32,.50,.68,.84))),c2=(['#5c70a8','#8498c8','#a8bce0','#c8d8f0','#e4f0fc','#ffffff'],dict(t=(.16,.32,.50,.68,.86))),go=(['#5c3c10','#987028','#cc9c48','#ecc474','#fce4a8','#fffce0'],dict(w=1.5)))
def nimbo():
    m=Mon(); mt(m,**CLO)
    for i,a in enumerate(np.linspace(0,TAU,13)[:-1]): m.ell('cl' if i%3 else 'c2',f'b{i%3}',(26*math.cos(a),8+2*math.sin(a*3),29*math.sin(a)),(11,9.6+(i%3),11.4),None,2)
    m.ell('cl','b0',(0,10,0),(24,10,26),None,2); [m.ell('cl',f'bt{z}',(0,7,z*39),(8,5,7),None,2) for z in(1,-1)]; m.cap('c2','bt-1',(0,7,-43),(0,5,-55),4,.8,2)
    m.ell('cl','bd',(-1,27,0),(14,13,16)); m.ell('cl','bd',(-3,22,0),(15,10,18),None,5)
    for z in(1,-1): m.chain('cl',f'a{z}',[(-1,33,z*13),(0,26,z*20),(9,20,z*18),(16,19,z*9)],[6.4,6,5.2,4.6],3); ring(m,'go',f'g{z}',(8,21,z*18.4),4.4,4.8,1.6,14,ty=3)
    for i,(x,y,z,r) in enumerate(((2,50,0,17),(-2,46,9,11),(-2,46,-9,11),(0,60,5,11),(1,60,-6,11),(1,68,0,9))): m.ell('cl','hd',(x,y,z),(r,r*.92,r),None,4)
    wispS(m,'cl','cu',[(1,72,0),(0,80,-3),(1,84,-10),(2,90,-15)],5.4); None
    for s,(a,b) in((1,(44,24)),(-1,(-44,26))): m.chain('cl',f'sp{s}',[P4((0,28,0),a+s*6*math.cos(t),b+7*math.sin(t),0) for t in np.linspace(-1.9,2.1,9)],[1,2.6,3.8,4.6,4.8,4.4,3.4,2.2,.9],1)
    return m
SK=dict(sl=['#2c3864','#3c4c80','#4c6098','#6078ac','#7890c0','#a0b8dc'],sk=(['#34406c','#50649c','#7088bc','#94acd8','#b8d0ec','#e4f4ff'],dict(t=(.17,.33,.50,.68,.88))))
def galejinn():
    m=Mon(); mt(m,**CLO,**SK,bt=['#543c34','#8c6854','#bc9878','#e0c09c','#f8e0c0','#fffaec'],wi=(['#2c6ca0','#4c9cc8','#7cc8e4','#b0e8f8','#e0fcff','#ffffff'],dict(t=(.04,.12,.28,.5,.75),glow=2)))
    # trup: široká ramena, úzký pas; ruce zkřížené vpředu, zezadu jsou vidět jen paže a lokty
    m.ell('sk','bd',(0,50,0),(10,12,14)); m.ell('sk','bd',(0,61,0),(11,10,19),None,5); m.cap('sk','bd',(0,66,0),(1,74,0),7,6.4,4)
    for z in(1,-1): m.ell('sk',f'a{z}',(1,63,z*20),(7.6,7.6,7.4)); m.chain('sk',f'a{z}',[(1,63,z*20),(3,48,z*25.6)],[7,5.8],3); m.chain('sk',f'f{z}',[(3,47,z*25.4),(14,49,z*11)],[5.8,4.8],3); m.ell('sk','bd',(-7,60,z*8),(5,8,6.4),None,4)
    m.chain('sl','bd',[(-12,70,0),(-12.6,58,0),(-11,44,0)],[1.0,1.2,.8],0,mode=1); [m.chain('sl','bd',[(-11,64,z*5),(-12.4,58,z*9),(-11,53,z*7)],[.7,1.0,.7],0,mode=1) for z in(1,-1)]
    # hlava s uchem, náušnicí a turbanem
    m.ell('sk','hd',(3,86,0),(14,12.6,15.4))
    for z in(1,-1): m.blade('sk',f'e{z}',(2,87,z*14),(-3,93,z*27),4.4,2,side=(0,1,0),sharp=1.2); ring(m,'go',f'er{z}',(1,78,z*17.4),.6,3.4,1.2,14); m.chain('go',f'er{z}',[(1,78+3.4*math.cos(a),z*17.4+3.4*math.sin(a)) for a in np.linspace(0,TAU,11)],[1.3]*11,0)
    for i,(y,r,h) in enumerate(((93,18.6,6.6),(100,19.6,7),(107,18,7),(113,14,6.6))): m.ell('cl',f'tu{i%2}',(1,y,0),(r,h,r*1.04),(0,0,(-1)**i*9),1.4)
    for i in range(3): m.chain('c2','tl',[(1-19.4*math.cos(t)*(1-i*.05),95+i*6+t*4*(-1)**i,20*math.sin(t)*(1-i*.05)) for t in np.linspace(-1.3,1.3,11)],[.8]*11,0)
    wispS(m,'cl','tc',[(1,116,0),(0,124,6),(-2,120,16),(0,128,24)],6.4)
    # místo nohou oblak
    for i,(y,z,r) in enumerate(((38,0,15),(33,9,13),(32,-9,13),(24,3,15),(15,0,13),(8,-6,10))): m.ell('cl' if i%2 else 'c2',f'cb{i%2}',(-1,y,z),(r*.9,r*.8,r),None,3)
    wispS(m,'c2','ct',[(0,6,-6),(0,0,-22),(0,14,-30),(0,8,-46)],8); m.chain('wi','sw',[P4((0,40,0),20+26*math.sin(t),-6-10*math.cos(t),4) for t in np.linspace(-.5,2.4,14)],[.6,1.2,1.8,2.3,2.7,2.9,3,2.8,2.4,2,1.6,1.2,.8,.4],0)
    L=A(*P4((0,60,0),-54,-4,0)); m.ell('bt','lp',tuple(L),(9,5.4,9)); m.chain('bt','lp',[tuple(L+R_*x+U_v*y) for x,y in((6,0),(13,3),(19,8))],[3.4,2.4,1.2],1); m.chain('bt','lh',[tuple(L+R_*x+U_v*y) for x,y in((-7,2),(-13,12),(-8,24),(2,28),(10,26))],[2.4,3,3.2,2.6,1.6],1); m.ell('go','lp',tuple(L+U_v*6),(3,2.4,3),None,0); return m
def kosa(m,g,p,d,b,L=70,bl=30,mats=('wd','go','bl'),bw=6):
    """kosa: násada p±d, ostří na horním konci míří směrem b"""
    p=A(*p); d=N(A(*d)); b=N(A(*b)); a,e=p-d*L*.5,p+d*L*.5; m.cap(mats[0],g,tuple(a),tuple(e),1.9,1.9,0); [m.ell(mats[1],g+'k',tuple(q),(3.2,3.2,3.2),None,0) for q in(a,e,p+d*L*.32)]; m.rock(mats[1],g+'h',tuple(e),(4.6,5.4,4.6),3,13,.1)
    P=bez([e,e+b*bl*.6+d*6,e+b*bl*1.05-d*bl*.35,e+b*bl*.95-d*bl*1.05],12); n=N(np.cross(b,d)); n=n if n@F_v>0 else -n
    for i in range(len(P)-1): t=N(P[i+1]-P[i]); w=bw*(1-(i/(len(P)-1))**1.5*.9); s=np.cross(n,t); s=s if s@(d+b*.2)<0 else -s; m.poly(mats[2],g+'b',tuple(P[i]),s,t,[(-w*.35,-1.4),(w*.7,-1.4),(w*.62,np.linalg.norm(P[i+1]-P[i])+1.4),(-w*.3,np.linalg.norm(P[i+1]-P[i])+1.4)],1.1,w*.5)
def zephyrlord():
    m=Mon(); mt(m,**CLO,**SK,wd=['#1c1a20','#302c34','#48424c','#605a64','#7c7680','#a49ea8'],bl=(['#4c6c98','#7ca0c8','#a8c8e4','#d0e8f8','#f0fcff','#ffffff'],dict(gloss=.95)),pu=['#3c2c84','#6450bc','#8c7ce0','#b8acf8','#e0dcff','#ffffff'],wi=(['#5c84b4','#8cb4d8','#b8daf0','#dcf2fc','#f8ffff','#ffffff'],dict(t=(.08,.2,.36,.55,.75))),ha=(['#a06c18','#dca030','#fcd058','#ffe890','#fff8c8','#ffffff'],dict(glow=2,w=1.5,t=(.02,.1,.3,.55,.8))))
    m.ell('sk','bd',(0,62,0),(9,12,11)); m.ell('sk','bd',(0,80,0),(11,12,17),None,6); m.ell('sk','bd',(-6,84,8),(6,8,8),None,4); m.ell('sk','bd',(-6,84,-8),(6,8,8),None,4); m.cap('sk','bd',(0,90,0),(1,98,0),5.6,5,3)
    m.chain('sl','bd',[(-11.4,90,0),(-12,78,0),(-9.6,64,0)],[1.0,1.2,.8],0,mode=1); [m.chain('sl','bd',[(-11,87,z*5),(-12.6,82,z*10),(-11,77,z*7)],[.7,1.0,.7],0,mode=1) for z in(1,-1)]; ring(m,'go','co',(0,92,0),9.6,12.4,2.6,20); ring(m,'go','be',(0,55,0),9.8,11.8,3.2,20); m.ell('pu','bg',(-10.6,55,0),(2,3.4,3.4),None,0)
    # hlava s rohatou korunou zezadu
    m.ell('sk','hd',(3,107,0),(9.4,11,9.6)); m.ell('sk','hd',(1,114,0),(8,8,8),None,4)
    for z in(1,-1):
        for i,(y,l,o) in enumerate(((108,13,1.1),(113,16,.7),(118,17,.34))): m.crystal('c2',f'hr{z}{i}',(1,y,z*(8-i*1.6)),tuple(A(1,y,z*(8-i*1.6))+N(A(-.3,1,z*o))*l),2.6,5,.8,.3,1)
    m.crystal('go','hc',(-1,118,0),(-3,132,0),3.4,5,.7,.3,1); C=A(1,132,0)
    m.chain('ha','hl',[tuple(C+A(math.cos(a)*15,0,math.sin(a)*20)) for a in np.linspace(0,TAU,31)],[2.2]*31,0); m.crystal('ha','hl2',tuple(C+A(-15,0,0)),tuple(C+A(-15,9,0)),2.4,4,.6,.3,1)
    # čtyři paže do stran, hřbety rukou k divákovi; dvě kosy
    for z in(1,-1):
        m.ell('sk',f'sd{z}',(0,86,z*17),(7,7,7),None,2)
        U1=[(0,86,z*17),(2,81,z*32),(8,92,z*44)]; m.chain('sk',f'u{z}',U1,[5.4,4.4,3.8],3); ring(m,'go',f'ug{z}',(7,90,z*42.4),4,4.6,1.7,12,ty=1); ruka(m,'sk',f'uh{z}',(9,93,z*45),(.2,1,z*.36),(1,0,0),4.2,4,None,0,.24,1.7,.6,th=-z)
        D1=[(0,76,z*15),(3,65,z*30),(8,66,z*43)]; m.chain('sk',f'd{z}',D1,[5,4.2,3.6],3); ring(m,'go',f'dg{z}',(7,66,z*40),4,4.6,1.7,12); ruka(m,'sk',f'dh{z}',(9,66,z*44),(.3,.1,z),(1,0,0),4,4,None,0,1.6,1.3,.3,th=z)
        kosa(m,f'ks{z}',(12,62,z*50),(0,1,z*-.24 if z>0 else .24*1),(0,.12,z),80,36,('wd','go','bl'),7.6)
        S4.ribbon(m,'wi',f'rb{z}',bez([(-6,90,z*8),(-14,112,z*34),(-12,76,z*30),(-12,58,z*24)],14),lambda t:1+2.6*math.sin(math.pi*min(1,t*.9+.06)),F_v)
        S4.ribbon(m,'wi',f'rc{z}',bez([(-4,48,z*10),(-8,34,z*34),(-6,22,z*46),(-6,40,z*56)],12),lambda t:1+2.4*math.sin(math.pi*min(1,t*.9+.06)),F_v)
    # místo nohou vír
    for i,(y,r) in enumerate(((47,11.4),(39,13),(31,14),(23,13),(15,11),(8,8),(2,5))): m.ell('sk' if i%2 else 'c2',f'vr{i%2}',(0,y,0),(r,6,r*1.1),None,1)
    for i,(y,r) in enumerate(((42,16),(32,19),(22,17),(12,13))): m.chain('wi',f'vs{i%2}',[(r*math.cos(a),y+3*math.sin(a+i),r*1.15*math.sin(a)) for a in np.linspace(1.4,1.4+4.3,15)],[max(.5,2.5*math.sin(math.pi*k/14)) for k in range(15)],0)
    for i,(a,b,mt_) in enumerate(((-54,56,'pu'),(-84,-6,'pu'))): p=A(*P4((0,70,0),a,b,0)); m.crystal(mt_,f'kr{i}a',tuple(p),tuple(p+U_v*11),6,6,.99,.3,.99); m.crystal(mt_,f'kr{i}b',tuple(p),tuple(p-U_v*11),6,6,.99,.3,.99)
    c=P4((0,70,0),66,56,0); m.ell('wi','ga',c,(5.4,5.4,5.4)); [m.chain('wi',f'gs{k%2}',[P4(c,(5+t*6)*math.cos(t*2+k*1.57),(5+t*6)*math.sin(t*2+k*1.57)) for t in np.linspace(0,1,7)],[2.6,2.4,2,1.6,1.2,.8,.4],0) for k in range(4)]; return m
# ================================================================ les: houbový šaman a strom
LES=dict(br=(['#24140c','#4c2c18','#6c4428','#8c6038','#ac7c4c','#d0a472'],dict(pat=('wood',5,.12))),b2=(['#1c100a','#3c2414','#583820','#74502e','#906a40','#b48c5c'],dict(pat=('wood',4,.12))),mo=(['#14300c','#2c5420','#447830','#649c40','#88bc54','#b8e080'],dict(pat=('fur',3,.16))),m2=['#0c2410','#1c4020','#30602c','#48803c','#68a04c','#98c870'],or_=(['#2c9c98','#58ccc4','#90ece0','#c4fcf0','#f0fffc','#ffffff'],dict(t=(.03,.1,.25,.5,.75),glow=2)))
def mycopsych():
    m=Mon(); mt(m,**LES,ca=(['#34104c','#5c2480','#8438ac','#ac50c8','#d070d0','#f0a0d8'],dict(t=(.17,.33,.50,.68,.88))),cu=(['#c878d8','#e098e8','#f0b8f0','#fcd8fc','#fff0ff','#ffffff'],dict(w=1.3)),gi=['#5c4030','#8c6c50','#b09070','#ccb090','#e4ccb0','#f8e8d0'],sp=(['#d8b888','#f0d8a8','#fce8c4','#fff4dc','#ffffff','#ffffff'],dict(t=(.05,.15,.3,.5,.75))))
    for z in(1,-1): m.chain('br',f'l{z}',[(0,26,z*9),(1,15,z*14),(3,4,z*13)],[7.6,5.6,4.6],3); [m.cap('br',f'l{z}',(3,3.6,z*13),(3+7*math.cos(t),1,z*13+7*math.sin(t)),2.8,.8,1) for t in(-.9,0,.9,2.2,4)]
    m.ell('br','bd',(0,35,0),(14,14,16)); m.ell('br','bd',(0,46,0),(10,9,12),None,4); m.ell('mo','bd',(-8,46,0),(9,12,12),None,0,mode=1)
    # mechové vlasy splývají přes ramena
    m.ell('mo','hd',(2,60,0),(13,14,14)); 
    for i,t in enumerate(np.linspace(math.pi*.42,math.pi*1.58,11)): c=A(2+11*math.cos(t),58,12.6*math.sin(t)); m.blade('mo' if i%2 else 'm2',f'vl{i%2}',tuple(c),tuple(c+A(math.cos(t)*7,-20-6*(i%3),math.sin(t)*8)),5,2.4,side=(-math.sin(t),0,math.cos(t)),k=0,sharp=1.2)
    # paže: levá volně dolů, pravá drží hůl
    m.chain('mo','a-1',[(1,50,-13),(2,40,-25),(5,29,-29)],[5.4,4.4,3.8],3); ruka(m,'mo','h-1',(5,29,-29),(.15,-1,-.12),(1,0,.3),4.6,3,None,0,.4,1.9,.8,th=1)
    m.chain('mo','a1',[(1,50,13),(4,40,27),(10,43,38)],[5.4,4.4,3.8],3); [m.blade('m2','a1f',(3,41,20+i*5),(1,30-i*2,21+i*5),2.6,1.4,side=(0,0,1)) for i in range(3)]
    H=A(13,44,41); m.chain('b2','st',[tuple(H+A(0,y,z)) for y,z in((-46,-3),(-20,0),(0,0),(22,3),(40,1),(54,6),(62,14),(58,23),(48,23),(46,16),(51,14))],[2.6,2.9,3,3,2.9,2.8,2.7,2.5,2.2,1.9,1.4],1); [m.ell('mo','h1',tuple(H+A(-1.6,2.6-i*2.6,0)),(3.6,1.7,4.6),None,1) for i in range(3)]
    for a,b in(((0,18,-2),(0,26,-12)),((0,24,3),(0,30,14))): list_(m,'m2',f'li{b[2]}',tuple(H+A(*a)),tuple(H+A(*b)),4,None,side=tuple(U_v))
    # klobouk
    K=[(41,68),(41.4,71),(38,78),(31,87),(22,95),(12,101),(3,104)]; [m.cap('ca','kl',(0,a[1],0),(0,b[1],0),1,1,0) for a,b in zip(K,K[1:])]; [ring(m,'ca','kl',(0,y,0),q*.86,q*.86,q*.16+2.2,26,k=3) for q,y in((34,72),(28,79),(20,87),(11,94))]; m.ell('ca','kl',(0,84,0),(30,19,30),None,3); m.ell('ca','kl',(0,74,0),(37,11,37),None,3); lathe(m,'gi','ku',[(12,62),(34,66)])
    for c_,r0,k in(((-.62,.62,-.36),9,1),((-.70,.42,.58),8,1),((-.30,.92,.24),6.4,0),((-.86,.22,.06),5,0)):
        n=N(A(*c_)); o=A(0,70,0)+n*A(38.6,32,38.6); nn=N(n/A(38,40,38)); u=N(np.cross((0,1,0),nn)); v=np.cross(nn,u); [m.chain('cu',f'kp{r0}',[tuple(o+u*q*math.cos(t)+v*q*math.sin(t)-nn*(q*q/90)) for t in np.linspace(0,TAU,15)],[1.3]*15,0) for q in((r0,r0*.52) if k else (r0*.55,))]; m.ell('cu',f'kp{r0}',tuple(o),(1.7,)*3,None,0)
    [m.ell('sp',f'sp{i}',P4((0,55,0),a,b,0),(q,q,q),None,0) for i,(a,b,q) in enumerate(((-52,40,4),(-44,8,3),(-56,-6,4.6),(30,50,2.4),(56,-20,2.6),(-34,54,2.2)))]; return m
def gaiarchon():
    m=Mon(); mt(m,**LES,lo=(['#84285c','#bc4c84','#e478a8','#f8a4c4','#ffd0e0','#fff0f4'],dict(t=(.16,.32,.50,.68,.86))),gs=(['#1c3c14','#3c6c24','#5c9434','#84b844','#acd860','#dcf4a0'],dict(pat=('mot',6,.12))))
    # ostrůvek s kořeny
    m.ell('b2','os',(0,20,0),(32,12,40)); m.ell('gs','os',(0,30,0),(40,8.6,46),None,0,mode=1); [m.cap('b2',f'ko{i%3}',(24*math.cos(a),10,29*math.sin(a)),(22*math.cos(a),4-(i*5)%7,30*math.sin(a)),2.6,.6,0) for i,a in enumerate(np.linspace(0,TAU,15)[:-1])]; m.crystal('b2','ks',(0,12,0),(0,-3,0),9,6,.6,.2,.9)
    # sed se zkříženýma nohama: zezadu boky a kolena do stran
    m.ell('br','bd',(-3,37,0),(15,10,20)); [m.chain('br',f'n{z}',[(0,35,z*12),(9,33,z*33),(17,31,z*20)],[8.6,7,5.4],3) for z in(1,-1)]
    # trup z pletených kořenů, široká ramena
    m.cap('br','bd',(-1,42,0),(0,66,0),11.6,14,4); m.ell('br','bd',(0,70,0),(13,10,22),None,5)
    for i,(z0,z1) in enumerate(((-14,-3),(-9,4),(-3,-10),(3,10),(9,-4),(14,3))): m.chain('b2' if i%2 else 'br',f'pl{i%2}',bez([(-9,40,z0*.8),(-15,52,z0*.4+z1*.5),(-14,64,z1),(-6,84,z1*.8)],7),[2.6,3,3,2.8,2.6,2.4,2.2,2],1)
    m.cap('br','kr',(0,74,0),(0,92,0),9.6,12,4); [m.chain('b2',f'vt{i%2}',[(-3*math.cos(t)*1.0,86,8*math.sin(t)),(20*math.cos(t),99,26*math.sin(t))],[3,1.4],1) for i,t in enumerate(np.linspace(math.pi*.5,math.pi*1.5,7))]
    m.ell('mo','bd',(-8,70,14),(8,6,9),None,0,mode=1); m.ell('mo','bd',(-8,66,-16),(8,5,7),None,0,mode=1)
    for z in(1,-1):
        m.chain('mo',f'h{z}',[(0,72,z*20),(2,60,z*42),(6,70,z*62)],[5.4,4.4,3.6],3); ruka(m,'mo',f'hh{z}',(6,70,z*62),(.1,.42,z*.9),(.3,1,0),4,4,None,0,.5,1.8,.34,th=-z); m.ell('or_',f'o1{z}',(8,88,z*71),(7,7.4,7),None,0)
        m.chain('br',f'd{z}',[(-1,64,z*20),(0,48,z*38),(4,45,z*55)],[5.4,4.6,3.8],3); m.ell('mo',f'd{z}',(4,45,z*56),(6,6,6),None,0,mode=1); ruka(m,'mo',f'dh{z}',(4,45,z*56),(.1,.1,z),(.3,1,0),4,4,None,0,.5,1.8,.34,th=-z); m.ell('or_',f'o2{z}',(6,58,z*69),(6.4,6.8,6.4),None,0); [m.cap('mo',f'vs{z}',(3,43,z*(54+i*5)),(3,28-(i*5)%9,z*(55+i*5)),1.5,.5,0) for i in range(3)]
    # koruna stromu s lotosem a šlahouny
    m.ell('gs','ko',(0,97,0),(44,17,56)); m.ell('gs','ko',(0,100,22),(30,16,28),None,6); m.ell('gs','ko',(0,100,-22),(30,16,28),None,6); m.ell('m2','ko',(0,80,0),(60,14.4,72),None,0,mode=1)
    for i,a in enumerate((.40,.46,.55,.64,1.36,1.45,1.54,1.60)): a*=math.pi; p=(38*math.cos(a),93,50*math.sin(a)); m.chain('m2',f'sl{i%2}',[p,(p[0]*1.02,84-(i*7)%7,p[2]*1.02),(p[0],74-(i*11)%11,p[2])],[2,1.6,.7],0); 
    for ly,(n,R0,h,w) in enumerate(((11,19,13,8),(9,13,19,7.4),(6,7,23,6.4))): [m.blade('lo',f'lt{ly}{i%2}',(R0*.35*math.cos(a),111,R0*.35*math.sin(a)),(R0*1.2*math.cos(a),111+h,R0*1.2*math.sin(a)),w,2.2,side=(-math.sin(a),.1,math.cos(a)),k=0,sharp=1.5) for i,a in enumerate(np.linspace(0,TAU,n+1)[:-1]+ly*.3)]
    return m
# ================================================================ duchové
DU=dict(ro=(['#1c1a2c','#34304c','#504868','#6c5c88','#8c78ac','#b8a0d4'],dict(pat=('cloth',7,.13),t=(.18,.34,.52,.70,.90))),r2=['#14121e','#24223a','#383450','#4c4666','#646084','#8c88ac'],ha=['#4c3878','#7458a4','#9878c8','#b89ce4','#d8c4f8','#f4ecff'],la=['#1c1c28','#343444','#4c4c60','#68687c','#8c8ca0','#bcbccc'],gw=(['#2c9c54','#58c868','#90ec88','#c4fcac','#f0ffdc','#ffffff'],dict(glow=2,w=1.4,t=(.03,.1,.25,.5,.75))),fi=(['#3c8c70','#60b890','#88d8ac','#b0f0c8','#d8ffe4','#ffffff'],dict(glow=2,t=(.03,.1,.3,.55,.8))),fo=(['#5c4490','#7c60b4','#a084d4','#c4acf0','#e4d8ff','#ffffff'],dict(glow=1,t=(.05,.15,.35,.6,.8))))
def lucerna(m,g,p):
    x,y,z=p; lathe(m,'la',g,[(9,-3),(10.4,0),(9,2)],o=(x,y+12,z)); m.crystal('la',g,(x,y+13,z),(x,y+22,z),7.4,6,.8,.3,1); cyl(m,'gw',g+'s',(x,y-6,z),(x,y+11,z),7,7,12); [m.cap('la',g+'t',(x+7.4*math.cos(a),y-6,z+7.4*math.sin(a)),(x+7.4*math.cos(a),y+11,z+7.4*math.sin(a)),1,1,0) for a in np.arange(6)*TAU/6]; lathe(m,'la',g,[(6,-13),(9.6,-7),(9.6,-5)],o=(x,y,z)); wispS(m,'fo',g+'f',[(x,y+20,z),(x,y+27,z-6),(x,y+31,z+7),(x,y+41,z+1)],5)
def vaporwraith():
    m=Mon(); mt(m,**DU)
    # plášť s kapucí zezadu
    m.ell('ro','hd',(2,88,0),(21,23,22)); m.ell('ro','hd',(-7,92,0),(15,18,16),None,6); wispS(m,'ro','hd',[(-4,106,0),(-9,120,-6),(-10,112,-20),(-8,124,-36)],10,4)
    m.ell('ro','bd',(0,62,0),(18,15,25),None,6); m.ell('ro','bd',(0,71,0),(17,6,21),None,3); m.cap('ro','bd',(0,56,0),(0,32,0),17,15,5)
    for i,t in enumerate(np.linspace(math.pi*.45,math.pi*1.55,8)): c=A(15*math.cos(t),68,20*math.sin(t)); m.blade('ro' if i%2 else 'r2',f'ck{i%2}',tuple(c),tuple(c+A(math.cos(t)*5,-34-(i*7)%9,math.sin(t)*5)),8,2.2,side=(-math.sin(t),0,math.cos(t)),k=0,sharp=2)
    wispS(m,'ro','bd',[(0,34,0),(0,8,4),(0,4,-22),(0,18,-34),(0,16,-52)],15,4)
    m.chain('r2','hd',[(-19,108,2),(-23,94,1),(-19,76,0)],[1.2,1.5,1.1],0,mode=1); [m.chain('r2','hd',[(-15,104,z*9),(-19.6,92,z*11),(-15,78,z*9)],[.9,1.2,.9],0,mode=1) for z in(1,-1)]
    # rukávy do stran, dlouhé ruce visí hřbetem k nám
    for z in(1,-1):
        m.chain('ro',f'a{z}',[(1,66,z*20),(4,63,z*34),(9,62,z*44)],[9,9.6,11],3); m.ell('r2',f'a{z}',(12,61,z*51),(9,9,5),None,0,mode=1); m.chain('ha',f'w{z}',[(10,62,z*44),(12,62,z*54)],[4.6,4.4],2); ruka(m,'ha',f'h{z}',(12,62,z*54),(.25,-.62,z*.62),(1,-.2,0),7,4,None,0,.32,2.5,.52,th=-z)
    lucerna(m,'l1',P4((0,70,0),-66,14,-6)); lucerna(m,'l2',P4((0,70,0),64,26,-6))
    for i,P in enumerate((((-40,36),(-46,46),(-34,54),(-42,66)),((38,-14),(46,-22),(36,-32),(44,-42)),((-20,-34),(-24,-40),(-18,-46)))): m.chain('fi',f'fi{i}',[P4((0,60,0),a,b,6) for a,b in P],[1.4,4,3.6,1][:len(P)],2)
    return m
def pandemort():
    m=Mon(); mt(m,**DU,tm=(['#141424','#24243c','#383454','#50446c','#745c94','#a88ccc'],dict(pat=('fur',4,.20),t=(.24,.42,.60,.78,.93))),t2=(['#1c1c34','#342c54','#54407c','#7c5ca4','#a884cc','#d8b8f4'],dict(t=(.2,.38,.56,.74,.9))),ko=['#141420','#28283c','#3c3c54','#54546c','#747490','#a4a4bc'],os=(['#5c4c84','#8874b0','#b4a0d8','#dcccf4','#f8f0ff','#ffffff'],dict(gloss=.95)),mk=['#3c7c84','#64a8ac','#94ccc8','#c0e8e0','#e8fff8','#ffffff'],ka=(['#38383c','#54545a','#747478','#949496','#b4b4b4','#d8d8d4'],dict(pat=('mot',5,.10))),gu=(['#1c7c58','#3cb080','#74dcac','#a8f4d0','#dcfff0','#ffffff'],dict(t=(.06,.18,.35,.58,.8),glow=1)),dg=['#0c3c2c','#0c3c2c','#0c3c2c','#0c3c2c','#0c3c2c','#0c3c2c'])
    # tělo z temného ohně: hlava s hřívou, široká ramena, ocas
    m.ell('tm','bd',(0,70,0),(17,17,24)); m.ell('tm','hd',(4,96,0),(17,19,18),None,4); m.cap('tm','bd',(0,60,0),(0,38,0),16,11,5); wispS(m,'tm','bd',[(0,40,0),(0,14,12),(0,2,-4),(0,14,-22)],12,4)
    rn=np.random.RandomState(7)
    def pramen(g,mm,p,d,l,w,c):
        q=[A(*p)+d*l*t+R_*c*math.sin(t*2.6)+U_v*l*.18*t*t for t in(0,.25,.5,.75,1)]; m.chain(mm,g,[tuple(x) for x in q],[w,w*.92,w*.7,w*.42,.5],2.2)
    for i,(a,y,l,w,c) in enumerate(((-52,100,30,5,3),(-28,108,30,5,3),(-6,111,34,5.4,2),(18,110,31,5,-3),(42,102,30,5,-3),(-66,86,24,4.4,3),(62,86,24,4.4,-3),(-40,88,25,4.6,2),(36,88,24,4.6,-2),(0,92,26,5,2),(-18,76,20,4,1),(20,76,20,4,-1))):
        t=math.radians(a); p=A(4,y,0)-F_v*15*math.cos(t)*.8+R_*15*math.sin(t); d=N(R_*math.sin(t)*1.0+U_v*(.95-abs(math.sin(t))*.35)-F_v*.25); pramen('hr' if i%2 else 'hd','t2' if i in(1,4,7,10) else 'tm',p,d,l,w,c)
    for i in range(0):
        t=rn.uniform(math.pi*.42,math.pi*1.58); y=rn.uniform(66,112); q=18*(1-max(0,(y-96)/24)**2*.6); p=A(4+q*math.cos(t)*.9,y,q*1.05*math.sin(t)); d=N(A(math.cos(t)*.6-.2,.9+rn.uniform(-.3,.5),math.sin(t)*1.0)); m.blade('t2' if i%3==0 else 'tm',f'hv{i%4}',tuple(p),tuple(p+d*rn.uniform(20,34)),4.8,2.4,side=tuple(np.cross(d,F_v)),k=2.6,sharp=1.0,curve=rn.uniform(-5,5))
    for i,(a,y,l) in enumerate(((-70,58,16),(70,58,16),(-74,44,15),(74,42,15),(-60,30,13),(66,28,13))): t=math.radians(a); pramen('bd','tm',A(0,y,0)+R_*11*math.sin(t)-F_v*6,N(R_*math.sin(t)+U_v*.5),l,3.6,2)
    for i in range(0): t=rn.uniform(math.pi*.5,math.pi*1.5); y=rn.uniform(30,62); p=A(13*math.cos(t),y,15*math.sin(t)); d=N(A(-.2,.5,math.sin(t)*1.2)); m.blade('tm',f'bd',tuple(p),tuple(p+d*19),4.2,2,side=tuple(np.cross(d,F_v)),k=3,sharp=1.0,curve=rn.uniform(-4,4))
    for z in(1,-1): m.crystal('mk',f'ro{z}',(9,106,z*10),(6,128,z*17),3.6,5,.8,.3,1)
    for z in(1,-1):
        m.chain('tm',f'a{z}',[(0,76,z*22),(3,66,z*36),(8,68,z*47)],[9,7.6,6.6],4); [m.blade('t2',f'af{z}',(1,72,z*(24+i*7)),(-3,82-i,z*(32+i*7)),4,1.8,side=(1,0,0),k=1) for i in range(3)]
        H=(11,68,z*52); m.ell('ha',f'h{z}',H,(7.4,7.6,7),None,1); [m.ell('ha',f'hf{z}{q%2}',(5.6,73.6-q*4,z*52.6),(3.6,2.2,6.4),None,.6) for q in range(4)]
        kosa(m,f'ks{z}',(11,66,z*54),(0,1,z*.36),(0,.10,z),84,38,('ko','ko','os'),8.6)
    for i,(a,b,q,rt) in enumerate(((-44,60,9,20),(50,58,9,-20),(70,-34,11,30),(-30,44,4,0),(64,64,4,40))): p=P4((0,64,0),a,b,-8); m.rock('ka',f'ka{i}',p,(q*.7,q*1.25,q*.9),10+i,14,.12,(rt,0,0))
    for i,(a,b,s,fl) in enumerate(((-72,-10,1,1),(-52,-44,1.1,-1),(70,0,1,-1))): p=A(*P4((0,64,0),a,b,4)); m.ell('gu',f'du{i}',tuple(p),(7*s,8*s,7*s)); m.chain('gu',f'du{i}',[tuple(p),tuple(p+R_*fl*5*s-U_v*9*s),tuple(p+R_*fl*13*s-U_v*13*s)],[6*s,4*s,1],3)
    return m
# ================================================================ kudlanka, drak, hvězdný, pán času
def mantikid():
    m=Mon(); mt(m,gr=(['#1c4010','#3c6c1c','#5c9428','#84bc38','#acd850','#dcf490'],dict(t=(.18,.34,.52,.70,.90))),g2=['#1c3c10','#34601c','#4c8024','#6ca430','#90c444','#c0e478'],be=['#5c5430','#8c8450','#b4ac74','#d4cc98','#ecE8c0'.lower(),'#ffffe8'],wi=(['#4c8474','#74ac98','#98ccb8','#bce4d0','#dcf4e4','#f8fff8'],dict(t=(.12,.28,.48,.70,.90))),ey=(['#30103c','#502468','#74388c','#9850ac','#c07ccc','#f0c8f4'],dict(gloss=.93)))
    # zadeček k nám, na něm složená křídla
    m.ell('gr','ab',(-16,24,0),(18,10,10.6),(0,0,24)); m.crystal('gr','ab',(-28,17,0),(-42,11,0),7.6,8,.7,.2,1); [ring(m,'g2','ab',(-20-i*7,22-i*3,0),1,9.6-i*1.6,1.1,18,mode=1) for i in range(3)]
    for z in(1,-1):
        for i,(L,w,dy) in enumerate(((36,7.6,0),(30,6.4,5))): a=A(-6,42+dy*.4,z*3.4); b=a+A(-8-i*4,-L*.62+i*24,z*(L*.62+i*5)); m.blade('wi',f'kr{z}{i}',tuple(a),tuple(b),w+1.6,1.3,side=tuple(np.cross(N(b-a),F_v)),k=0,sharp=1.8); m.cap('g2',f'kv{z}{i}',tuple(a*.94+b*.06+F_v*.9),tuple(a*.2+b*.8+F_v*.9),.8,.4,0)
    m.cap('gr','th',(-6,30,0),(4,50,0),7.4,6.2,4); m.cap('gr','th',(4,50,0),(6,58,0),5.4,4.6,3); m.chain('g2','th',[(-7,53,0),(-9.4,42,0),(-12,32,0)],[1,1.2,1],0,mode=1)
    # nohy
    for z in(1,-1):
        m.chain('g2',f'n1{z}',[(-4,29,z*6),(-7,33,z*19),(-6,3,z*24),(-1,1.6,z*27)],[3.4,3,2.4,1.8],1); m.chain('g2',f'n2{z}',[(2,31,z*6),(6,32,z*17),(8,3,z*20),(13,1.6,z*22)],[3.2,2.8,2.2,1.7],1)
        # loupeživé paže do stran a dopředu
        m.chain('gr',f'p{z}',[(4,48,z*6),(9,46,z*20),(13,60,z*30)],[4.4,4.6,4.4],2); m.chain('gr',f'q{z}',[(13,60,z*30),(18,46,z*35),(20,32,z*34)],[4.4,3.6,1.2],2); [m.crystal('g2',f'o{z}{i%2}',(14+i*1.6,55-i*6.4,z*(31+i*1.3)),(11+i*1.6,53-i*6.4,z*(27+i*1.3)),1.4,4,.8) for i in range(4)]
    # trojúhelníková hlava, oči po stranách
    m.ell('gr','hd',(9,68,0),(9.6,9.4,13)); m.ell('gr','hd',(12,61,0),(6.6,7,7),None,4)
    for z in(1,-1): m.ell('ey',f'ey{z}',(11,70,z*13),(7.4,9.4,6.4),(z*-14,0,0)); m.chain('g2',f't{z}',bez([(8,76,z*4),(5,90,z*8),(0,97,z*18)],7),[1.7,1.6,1.5,1.4,1.3,1.1,.9],0)
    m.chain('g2','hd',[(1.4,76,0),(-1,68,0),(2,60,0)],[1,1.1,.9],0,mode=1); return m
def kronomantis():
    m=Mon(); mt(m,sl=(['#141c2c','#28384c','#40586c','#5c788c','#8098ac','#b4ccd8'],dict(pat=('scale',5.4,.14),t=(.18,.34,.52,.70,.90))),s2=['#101826','#203044','#344c60','#4c687c','#6c8898','#98b4c0'],me=(['#2c6c74','#4c9c9c','#78c4bc','#a8e0d4','#e0d0dc','#f8e8f0'],dict(t=(.12,.28,.48,.68,.88))),m2=['#70587c','#a084a0','#c8a8bc','#e4ccd4','#f8e8ec','#ffffff'],gl=(['#5c94b8','#8cc0dc','#b4e0f4','#d8f4ff','#ffffff','#ffffff'],dict(gloss=.94,w=1.2)),cr=(['#3ca0bc','#68ccdc','#98ecf4','#c8fcff','#f0ffff','#ffffff'],dict(t=(.05,.15,.35,.6,.8),glow=1)),ho=['#1c2838','#384c60','#5c7488','#88a0b0','#b8ccd4','#e8f4f8'])
    # nohy
    for z in(1,-1):
        g=f'l{z}'; m.ell('sl',g,(-1,36,z*17),(13,15,11),(0,0,14),3); m.chain('sl',g,[(4,28,z*20),(-8,16,z*23),(-1,5,z*24)],[8,6,5.4],3); [m.crystal('gl',f'k{z}{i}',(4,4,z*24+i*4.6),(15,1.4,z*24+i*6.4),2.3,5,.8,.3,1) for i in(-1,0,1)]; m.ell('sl',g,(3,4.6,z*24),(8,4.6,8),None,2); m.crystal('gl',f'kz{z}',(-5,5,z*24),(-13,2,z*25),2,5,.8,.3,1)
    # trup ze zad: páteř s ostny
    m.ell('sl','bd',(-2,44,0),(13,14,16)); m.cap('sl','bd',(-1,48,0),(4,74,0),12,14,6); m.ell('sl','bd',(2,76,0),(13,11,21),None,6); [m.ell('s2','bd',(-8,72-i*9,z*8.6),(6,5,7),None,3) for z in(1,-1) for i in(0,1)]
    # ocas k nám a do strany
    T=bez([(-10,38,0),(-34,24,-6),(-30,8,-40),(-10,20,-66),(-8,46,-70)],14); rs=[9.6-.62*i for i in range(15)]; m.chain('sl','tl',[tuple(q) for q in T],rs,2.4); [m.crystal('s2',f'to{i%2}',tuple(T[i]+A(0,rs[i]*.6,0)),tuple(T[i]+A(-1,rs[i]+5.4,0)),2.4,4,.8) for i in range(1,12)]
    e=T[14]; [m.blade('gl',f'tc{i%2}',tuple(e),tuple(e+N(R_*a+U_v*b)*19),3.4,1.5,side=tuple(F_v),sharp=1.2) for i,(a,b) in enumerate(((-1,.6),(-.5,1),(.2,1.1),(.9,.7)))]
    for i,(y,x) in enumerate(((84,-9),(75,-12),(65,-13.4),(55,-14),(46,-15))): m.crystal('gl' if i<2 else 's2',f'pa{i}',(x+3,y,0),(x-10+i,y+11,0),3.6-i*.2,5,.8,.3,1)
    # křídla roztažená na obě strany
    for z in(1,-1): dwing(m,z,(-4,78,12),(-10,94,27),(-6,104,45),[(-4,128,92),(-10,104,94),(-12,80,80),(-10,62,56)],F_v,1.14,'w',('s2','me','m2','m2'),'gl')
    # kosa­té paže
    for z in(1,-1):
        g=f'a{z}'; m.ell('sl',g,(2,76,z*22),(9,9,8.6)); m.chain('sl',g,[(2,74,z*24),(4,60,z*34),(16,60,z*42)],[7,5.6,5],3); m.ell('ho',g,(4,60,z*35),(5,5,5),None,1); S4.hand(m,'sl',f'ah{z}',(17,60,z*43),(.6,-.3,z*.5),(0,1,0),4.4,'gl',6)
        P=bez([(12,62,z*44),(8,60,z*66),(6,34,z*68),(10,18,z*58)],10); n=N(F_v)
        for i in range(10): t=N(P[i+1]-P[i]); s=N(np.cross(n,t)); s=s if s@(R_*z+U_v*.3)>0 else -s; w=5.6*(1-(i/10)**1.6*.86); L=np.linalg.norm(P[i+1]-P[i]); m.poly('gl',f'ko{z}',tuple(P[i]),s,t,[(-w*.4,-1.2),(w*.7,-1.2),(w*.62,L+1.2),(-w*.36,L+1.2)],1.2,2)
    # hlava: týl s rohy a svítící hřebenem
    m.cap('sl','hd',(5,82,0),(11,94,0),9,8.4,4); m.ell('sl','hd',(14,100,0),(12.6,10,11)); m.ell('sl','hd',(25,96,0),(9,6.4,7),None,4)
    for z in(1,-1): m.crystal('ho',f'hr{z}',(9,105,z*7),(-9,121,z*15),3.4,6,.8,.3,1); m.crystal('ho',f'hs{z}',(8,98,z*10),(-6,104,z*22),2.6,6,.8,.3,1)
    for i,(z,l) in enumerate(((0,30),(5,25),(-5,25),(9,19),(-9,19))): m.blade('cr',f'hv{i%2}',(12,107,z),(-6-l*.35,107+l*.62-abs(z)*.6,z*2.0),6,2.2,side=(0,0,1),k=0,sharp=1.2)
    m.chain('cr','fo',bez([(4,112,0),(-16,124,-12),(-10,120,-34),(-12,128,-46)],11),[3,3,2.8,2.6,2.4,2.2,2,1.7,1.4,1.1,.8,.5],1); return m
def stellarius():
    m=Mon(); mt(m,bo=(['#14103c','#241c60','#382c84','#4c3ca4','#6c5cc8','#a094f0'],dict(pat=('star',5.2,.9,'hv'),t=(.20,.38,.58,.76,.92))),hv=(['#c8d0ff']*3+['#ffffff']*3,{}),ru=['#38207c','#5430a4','#7848c8','#9c70e4','#c4a0f8','#f0e0ff'],zl=(['#6c5434','#a08454','#ccb07c','#ecd8a8','#fff4d8','#ffffff'],dict(w=1.5)),pl=['#7c5c34','#b08c58','#d8b884','#f0d8a8','#fff0d0','#ffffff'],hw=(['#8cb4f0','#b8d8ff','#e0f0ff','#ffffff','#ffffff','#ffffff'],dict(glow=2,w=1.5,t=(.02,.1,.3,.5,.7))),ko=['#3c6c9c','#5c94c0','#84b8dc','#b0d8f0','#dcf4ff','#ffffff'])
    # noha jedna natažená, druhá pokrčená (baletní póza)
    m.chain('bo','n1',[(0,44,-5),(1,22,-4),(0,4,-2),(3,-6,-1)],[7.6,5.4,3.6,2.2],3); m.chain('bo','n2',[(0,44,6),(9,27,15),(-3,17,3)],[7.6,5.6,3.6],3); m.cap('ru','n2',(-3,17,3),(-7,14,-3),3.4,1.6,2); m.cap('ru','n1',(1,1,-2),(3,-6,-1),3.2,1.6,1)
    m.ell('bo','bd',(-1,48,0),(10.4,9.4,12.4)); m.ell('bo','bd',(0,60,0),(7.4,10,8.6),None,5); m.ell('bo','bd',(0,74,0),(8.6,9,14),None,5); m.cap('bo','bd',(0,80,0),(1,88,0),4.4,4,3); m.chain('ru','bd',[(-9.4,80,0),(-9.6,70,0),(-8.4,60,0)],[.8,1,.5],0,mode=1); [m.chain('ru','bd',[(-8.6,77,z*4),(-10,72,z*8),(-8.6,67,z*5)],[.6,.9,.6],0,mode=1) for z in(1,-1)]
    m.ell('bo','hd',(2,99,0),(12,12,12.6)); [m.crystal('bo','hd',(2,106,z),(0,118-abs(z)*.5,z*1.5),4.4,5,.8,.3,1) for z in(-9,-4,0,5,9)]
    AR=((1,[(0,78,13),(2,72,27),(8,87,36)],(.1,1,.12)),(1,[(0,73,13),(3,61,29),(9,63,42)],(.2,.1,1)),(-1,[(0,78,-13),(3,83,-25),(8,79,-35)],(.2,.2,-1)),(-1,[(0,73,-13),(3,60,-25),(6,50,-35)],(.1,-.5,-.9)),(-1,[(0,69,-10),(1,52,-20),(3,39,-22)],(.1,-1,-.1)))
    for i,(z,P,d) in enumerate(AR): m.chain('bo',f'a{i}',P,[4.4,3.7,3],2); ruka(m,'ru',f'h{i}',P[-1],d,(1,0,0),3.7,4,None,0,.3,1.7,.40,th=-z)
    # prstenec kolem pasu: vzadu zakrytý tělem, vpředu přes něj
    C=A(0,58,0); u=N(R_*.95-U_v*.30); w=N(F_v*.94+U_v*.30)
    for k,(q,mt_,r_) in enumerate(((56,'zl',1.9),(51,'pl',1.7),(46.6,'zl',1.1))): m.chain(mt_,f'pr{k}',[tuple(C+u*q*math.cos(t)+w*q*.62*math.sin(t)) for t in np.linspace(0,TAU,49)],[r_]*49,0)
    Q=[(t,P4((2,96,0),30*math.cos(t),4+30*math.sin(t),-4)) for t in np.linspace(-.35,math.pi+.35,8)]; m.chain('ko','so',[q for _,q in Q],[.6]*8,0); [m.ell('hw',f'so{i}',q,(2.6 if i%7 else 2,)*3,None,0) for i,(_,q) in enumerate(Q)]; m.ell('pl','pn',P4((0,58,0),-64,2,0),(6.4,6.4,6.4)); [m.ell('ko',f'km{i}',P4((0,58,0),a,b,0),(q*1.4,q,q)) for i,(a,b,q) in enumerate(((58,20,3),(-44,-36,4),(44,-34,2)))]; return m
def temporus():
    m=Mon(); mt(m,pl=(['#4c4c84','#7474ac','#9c9ccc','#bcbce4','#dcdcf8','#ffffff'],dict(pat=('cloth',7,.12),t=(.17,.33,.50,.68,.88))),p2=['#34406c','#4c5c8c','#6878a4','#8898bc','#acb8d4','#d8e0f0'],me=(['#3c2810','#6c4c1c','#a07c34','#ccaa58','#ecd48c','#fff4cc'],dict(w=1.3)),m2=['#2c1c0c','#4c3414','#745424','#987438','#bc9850','#e4c480'],sk=['#1c2438','#2c3850','#3c4c68','#546884','#7c90a8','#b4c4d4'],hw=(['#c8d8ff','#f0f4ff','#ffffff','#ffffff','#ffffff','#ffffff'],dict(glow=2,w=1.5)))
    m.ell('pl','hd',(2,92,0),(17,18,17.4)); m.ell('pl','hd',(-6,95,0),(12,15,13),None,6); wispS(m,'pl','hd',[(-3,104,0),(-6,118,-3),(-4,122,-13),(-6,130,-17)],9,4)
    m.ell('pl','lm',(0,76,0),(17,6,20),None,3); m.ell('pl','bd',(0,68,0),(13,12,18),None,5); m.cap('pl','bd',(0,62,0),(0,36,0),13,13.4,5)
    for i,(t,L) in enumerate(zip(np.linspace(math.pi*.42,math.pi*1.58,7),(46,40,52,44,50,38,48))): c=A(12*math.cos(t),70,16*math.sin(t)); m.blade('pl' if i%2==0 else 'p2',f'ck{i%2}',tuple(c),tuple(c+A(math.cos(t)*10,-L,math.sin(t)*17)),9.6,2.2,side=(-math.sin(t),0,math.cos(t)),k=0,sharp=2.2)
    wispS(m,'pl','oc',[(0,38,0),(0,10,3),(0,8,-14),(0,-2,-20)],12,3); m.chain('p2','hd',[(-19,104,1),(-20.6,92,0),(-17,80,0)],[1,1.2,.9],0,mode=1)
    for z in(1,-1): m.chain('pl',f'a{z}',[(1,70,z*17),(4,64,z*30),(10,66,z*40)],[7.4,7.8,8.6],3); m.ell('p2',f'a{z}',(12,66,z*46),(7,7,4),None,0,mode=1); [m.blade('pl',f'as{z}',(6,60,z*(32+i*6)),(4,42+i*4,z*(35+i*6)),4.4,1.6,side=(0,0,1),k=1) for i in range(2)]; ruka(m,'p2' if 0 else 'pl',f'h{z}',(11,66,z*43),(.2,.16,z),(.4,1,0),6.2,4,None,0,.4,1.7,.40,th=-z)
    # ozubený prstenec s hodinkami
    C=A(0,58,0); u=N(R_*.94-U_v*.33); w=N(F_v*.90+U_v*.42); n=N(np.cross(u,w)); pt=lambda t,q=56,h=0:C+u*q*math.cos(t)+w*q*.58*math.sin(t)+n*h
    m.chain('me','pr',[tuple(pt(t)) for t in np.linspace(0,TAU,49)],[3.0]*49,0); [m.ell('m2',f'pz',tuple(pt(t)+F_v*2.2),(1.5,1.5,1.5),None,0) for t in np.arange(26)*TAU/26]
    for i,(a,b,q) in enumerate(((-34,54,9.4),(50,44,10),(-56,6,7.4))):
        p=A(*P4((0,60,0),a,b,-4)); m.chain('me',f'ho{i}',[tuple(p+R_*q*math.cos(t)+U_v*q*math.sin(t)) for t in np.linspace(0,TAU,21)],[1.9]*21,0); [m.ell('me',f'ho{i}',tuple(p+R_*(q+2)*math.cos(t)+U_v*(q+2)*math.sin(t)),(1.9,1.9,1.9),None,0) for t in np.arange(6)*TAU/6]
        if i<2: m.poly('sk',f'hs{i}',tuple(p-F_v*1.4),R_,U_v,[((q-1)*math.cos(t),(q-1)*math.sin(t)) for t in np.arange(14)*TAU/14],.8,.4); m.cap('hw',f'hr{i}',tuple(p),tuple(p+U_v*q*.62),.9,.7,0); m.cap('hw',f'hr{i}',tuple(p),tuple(p+R_*q*.44),.9,.7,0)
    return m
# ================================================================ ohniví ptáci
def solkit():
    m=Mon(); mt(m,**FL,ku=(['#b04408','#e07818','#f8a428','#fcc840','#ffe474','#fff8b8'],dict(pat=('fur',2.8,.13),t=(.18,.34,.52,.70,.90))),ko=['#7c2408','#b84414','#e06c24','#f49040','#fcb468','#ffe0a8'])
    m.ell('ku','bd',(0,24,0),(16,15,16.6)); m.ell('ku','hd',(3,50,0),(17.6,17,18),None,2.4); [m.ell('ku','bd',(-10,15,z*6),(8,8,8),None,3) for z in(1,-1)]
    for y,z in((27,-6),(27,6),(21,0)): m.chain('ko','bd',[(-15.4,y+1.6,z-3.4),(-16.6,y-1.4,z),(-15.4,y+1.6,z+3.4)],[.8,1.1,.8],0,mode=1)
    plamen(m,'ch',(1,64,0),(-.12,1,0),30,9.6,n=5,sp=.5,sd=2); [plamen(m,f'cb{z}',(1,60,z*10),(-.1,1,z*.45),15,5.4,n=3,sp=.5,sd=4+z,mats=('f1','f2')) for z in(1,-1)]
    for z in(1,-1):
        for i,(a_,l) in enumerate(((.62,24),(.30,26),(-.04,24),(-.40,18))): c=A(-1,29,z*13); d=N(A(-.10,a_,z)); m.blade('f1' if i%2 else 'ku',f'kr{z}{i%2}',tuple(c),tuple(c+d*l),6,2.4,side=tuple(np.cross(d,F_v)),k=1,sharp=1.2)
        m.ell('ku',f'kr{z}0',(0,29,z*15),(6,6.4,7),None,2); m.chain('ko',f'n{z}',[(1,11,z*7),(2,2.6,z*7.6)],[2.6,2.2],1); [m.cap('ko',f'n{z}',(2,2.2,z*7.6),(9*math.cos(t)+1,1.2,z*7.6+7*math.sin(t)),1.8,.9,1) for t in(-.6,0,.6,3.1)]
    for i,(z,l) in enumerate(((0,22),(-6,18),(6,18))): m.blade(('ku','f1','f1')[i],f'oc{i}',(-13,15,z*.4),(-24,20+l*.5,z*1.7),4.4,2,side=(0,0,1),k=0,sharp=1.1)
    return m
def fenix(big_):
    m=Mon(); import fenix as X; X.base(m); mt(m,**{k:v for k,v in FL.items()}); m.mats['ob']['pat']=('fur',3,.14); F=F_v
    if big_==2: C=A(14,103,0)-F*20; m.poly('fr','cr0',tuple(C-F*4),R_,U_v,X.star(38,25,14),1.6,4); m.poly('fw','cr1',tuple(C-F*2),R_,U_v,X.star(31,25,28),1.6,4); m.ell('bk','ecl',tuple(C+F*1),(21,21,21)); m.chain('go','eri',[tuple(C+F*4+R_*22*math.cos(t)+U_v*22*math.sin(t)) for t in np.linspace(0,TAU,29)],[2.1]*29,0)
    elif big_: C=A(16,106,0)-F*20; m.poly('fl','cor',tuple(C-F*2),R_,U_v,X.star(27,20,14),1.6,4); m.ell('bk','ecl',tuple(C+F*1),(17,17,17)); m.chain('fw','eri',[tuple(C+F*4+R_*18*math.cos(t)+U_v*18*math.sin(t)) for t in np.linspace(0,TAU,27)],[1.8]*27,0)
    m.ell('ob','bd',(0,48,0),(14,17,13)); m.ell('ob','bd',(4,60,0),(12,12,12),None,5); m.cap('ob','bd',(4,64,0),(9,80,0),8.6,6.6,5); m.ell('ob','hd',(12,86,0),(9.6,8.6,8.6),None,3); m.crystal('go','bk1',(19,85,1),(31,79,4),3.4,6,.8,.4,1)
    # hříva z plamenů na týle a krku
    NP=[(3.6,93),(1.4,86),(1.0,79),(-1.6,72),(-6.6,64)]
    for y0,(x,y) in enumerate(NP):
        for z in(1,-1): m.blade('fr',f'hz{z}',(x+3,y,z*3.4),(x-3,y+6,z*(15-y0*.7)),4.6,2.2,side=(0,1,0),k=1,sharp=1.1,curve=z*2)
    for i,(x,y) in enumerate(NP): m.blade('fl' if i%2 else 'fw','hs',(x-1.2,y+5,0),(x-6.6,y-8.6,0),6.4,2.4,side=(0,0,1),k=0,sharp=1.2)
    for i,(z,l) in enumerate(((-9,13),(9,13),(-4.6,18),(4.6,18),(0,22))): m.blade(('fr','fr','fl','fl','fw')[i],f'ch{i//2}',(8-i*.8,91,z*.5),(2-i*.8,93+l,z*1.5),4.6,2.2,side=(0,0,1),k=1,sharp=1.1)
    for i,z in enumerate((0,3,-3)): m.blade(('fw','fl','fl')[i],f'cr{i}',(12,92,z),(4,112-abs(z)*2,z*2.6),4.4,1.8,side=(0,0,1),sharp=1.2)
    q=1.0 if big_ else .82
    for z in(1,-1):
        # křídlo: obsidiánové krovky, ohnivé letky
        S,E,W=(A(0,62,z*9),A(-8,76*1.0,z*30*q),A(-6,96*(.4+.6*q)+4,z*52*q)) if big_<2 else (A(0,62,z*9),A(-8,77,z*37),A(-6,92,z*66)); O=N(W-S); D=N(A(-.1,-1,z*.30)); D=N(D-O*(O@D)); nn=N(np.cross(O,D)); nn=nn if nn@F>0 else -nn; g=f'w{z}'
        for i in range(10): t=i/9; d=N(O*math.cos(t*1.45)+D*math.sin(t*1.45)); a=W+(E-W)*t*.35; l=(58 if big_ else 48)*(1-.035*i); feather(m,('fl','fr')[i%2] if not big_ else ('fl','fw')[i%2],f'{g}p{i}',a+nn*(-1.4+.24*i),d,l,6.4,nn,'fr' if not big_ else 'fl',1.4)
        for i in range(9): t=i/8; a=W+(E-W)*.35; a=a+(E-a)*min(1,t*2) if t<.5 else E+(S-E)*(t-.5)*2; feather(m,('fr','fl')[i%2] if not big_ else ('fw','fl')[i%2],f'{g}s{i}',a+nn*(.8-.1*i),N(O*(.14-.16*t)+D),(44 if big_ else 36)*(1-.18*t),6.2,nn,None,1.4)
        for ly,(l,off) in enumerate(((27*q,2.4),(18*q,3.8),(11*q,5))):
            for i in range(11): t=i/10*2; k=min(1,int(t)); pt=(W,E,S); a=pt[k]+(pt[k+1]-pt[k])*(t-k); th=1.1*(1-min(1,i/4)); feather(m,('ob','o2')[(i+ly)%2],f'{g}c{ly}{i%3}',a+nn*off,N(O*math.sin(th)+D*math.cos(th)),l*(1-.02*i),5.2,nn,None,1.2)
        if big_==2:
            for i in range(9): t=i/8; a=S+(E-S)*min(1,t*1.25)+(W-E)*max(0,t*1.25-1); feather(m,('vi','v2')[i%2],f'{g}v{i}',a-nn*(3-.1*i),N(O*(-.10+.30*t)+D),59-7*t,6.4,nn,'fl',1.4)
            m.ell('go',f'{g}zz',tuple(E+nn*5.4),(5.4,5.4,5.4),None,0); m.ell('ru',f'{g}zy',tuple(E+nn*9),(3,3,3),None,0)
        m.chain('ob',f'{g}a',[tuple(S),tuple(E),tuple(W)],[6.4,5.2,3.6],2)
        m.ell('ob',f'l{z}',(1,34,z*7),(7.4,10,6.6),None,3); m.cap('go',f'l{z}',(2,27,z*7.4),(5,14,z*8),3,2.4,1); [m.cap('go',f'l{z}',(5,13,z*8),(5+10*math.cos(t),9.4,z*8+8*math.sin(t)),1.9,.8,0) for t in(-.5,.1,.7,3.1)]
    if big_==2:
        # ocas zatmění: pět per s černým sluncem na konci
        for i,(q,l) in enumerate(((-1.0,30),(1.0,30),(-.52,38),(.52,38),(0,42))):
            P=bez([(-10,38,q*6),(-20,26,q*18),(-26,12,q*34),tuple(A(-24,36-l*.92,q*46))],9); m.chain(('fr','fr','fl','fl','fw')[i],f'oc{i}',[tuple(p) for p in P],[4.4,4.8,5,4.8,4.4,4,3.4,2.8,2.2,1.6],1)
            for k in range(2,9):
                for sg in(1,-1): t_=N(P[k]-P[k-1]); s_=N(np.cross(t_,F)); m.blade(('fl','fr')[(k+i)%2],f'ob{i}{k%2}{sg}',tuple(P[k]),tuple(P[k]+N(t_*.9+s_*sg*.8)*8),2.8,1.3,side=tuple(np.cross(F,N(t_*.9+s_*sg*.8))))
            e=P[7]+F*4; m.ell('go',f'oz{i}',tuple(e),(5.6,5.6,5.6)); m.ell('bk',f'oy{i}',tuple(e+F*3),(4,4,4)); m.ell('vi',f'ox{i}',tuple(e+F*6),(1.7,1.7,1.7))
        return m
    # ocas z ohně splývá k nám
    for i,(z,l,mt_) in enumerate(((0,62,'fw'),(-9,56,'fl'),(9,56,'fr'),(-17,44,'fr'),(17,44,'fl'))): P=bez([(-10,38,z*.3),(-22,24,z*.8),(-30,8,z*1.8),(-30+abs(z)*.6,14,z*2.8)],8); m.chain(mt_,f'oc{i}',[tuple(p) for p in P],[4.6,5.2,5.4,5.2,4.6,3.8,2.8,1.8,.7],1); [m.blade(('fl','fr','fw')[(k+i)%3],f'ob{i}{k%2}',tuple(P[k]),tuple(P[k]+N(P[k]-P[k-1])*8+A(0,3,(4 if k%2 else -4))),3.4,1.5,side=(0,0,1),sharp=1.2) for k in range(2,8)]
    return m
def selenarch():
    m=Mon(); import owl as O_; O_.base(m); F=F_v; feather=O_.feather; mt(m,mo=(['#9098c8','#bcc4e4','#dce2f4','#f2f4fc','#ffffff','#ffffff'],dict(b=.1,pat=('mot',9,.14)))); m.mats['in']['pat']=('fur',2.8,.15); m.mats['i2']['pat']=('fur',2.8,.14); m.mats['wh']['pat']=('scale',4.4,.10)
    C=A(4,96,0)-F*34; m.poly('mo','moon2',tuple(C),R_,U_v,[(37*math.cos(t),37*math.sin(t)) for t in np.arange(40)*TAU/40],1.4,1); [m.poly('mo',f'kr{i}',tuple(C+R_*x+U_v*y+F*1.2),R_,U_v,[(r*math.cos(t),r*.9*math.sin(t)) for t in np.arange(14)*TAU/14],.6,.3) for i,(x,y,r) in enumerate(((22,17,5),(-23,12,4.6),(20,-14,4)))]; [m.ell('te',f'hb{i}',tuple(C+R_*39.6*math.cos(t)+U_v*39.6*math.sin(t)+F),(2.3,2.3,2.3),None,0) for i,t in enumerate(np.arange(8)*TAU/8+.39)]
    m.ell('wh','bd',(4,46,0),(14,20,15)); m.ell('in','bd',(-5,50,0),(12,20,14.6),None,2); m.ell('in','bd',(0,66,0),(11,10,12.6),None,5)
    # křídla: indigové letky s tyrkysovými špičkami, u těla bílý pruh
    for z in(1,-1):
        S,E,W=A(0,64,z*10),A(-8,80,z*31),A(-6,103,z*52); O=N(W-S); D=N(A(-.1,-1,z*.30)); D=N(D-O*(O@D)); nn=N(np.cross(O,D)); nn=nn if nn@F>0 else -nn; g=f'w{z}'
        for i in range(10): t=i/9; d=N(O*math.cos(t*1.45)+D*math.sin(t*1.45)); a=W+(E-W)*t*.35; l=54*(1-.035*i); feather(m,('in','i2')[i%2],f'{g}p{i}',a+nn*(-1.4+.24*i),d,l,6.4,nn,'te',1.4); m.ell('go',f'{g}p{i}',tuple(a+nn*(-1.4+.24*i)+d*l*.72),(2.2,2.2,2.2),None,0,mode=1)
        for i in range(9): t=i/8; a=W+(E-W)*.35; a=a+(E-a)*min(1,t*2) if t<.5 else E+(S-E)*(t-.5)*2; feather(m,('i2','in')[i%2],f'{g}s{i}',a+nn*(.8-.1*i),N(O*(.14-.16*t)+D),42*(1-.18*t),6.2,nn,'te',1.4)
        for ly,(l,off,mm) in enumerate(((27,2.4,('te','te')),(22,3.4,('wh','wh')),(13,5,('in','i2')))):
            for i in range(11): t=i/10*2; k=min(1,int(t)); pt=(W,E,S); a=pt[k]+(pt[k+1]-pt[k])*(t-k); th=1.1*(1-min(1,i/4)); feather(m,mm[(i+ly)%2],f'{g}c{ly}{i%3}',a+nn*off,N(O*math.sin(th)+D*math.cos(th)),l*(1-.02*i),5.2,nn,None,1.2)
        m.chain('in',f'{g}a',[tuple(S),tuple(E),tuple(W)],[6.4,5.2,3.6],2); m.ell('wh',f'l{z}',(2,32,z*8),(8,12,7.4),None,3); m.cap('go',f'l{z}',(3,24,z*8.4),(6,14,z*9),3,2.4,1); [m.cap('go',f'l{z}',(6,13,z*9),(6+10*math.cos(t),9.4,z*9+8*math.sin(t)),2,.8,0) for t in(-.5,.1,.7,3.1)]
    # ocasní vějíř
    for i,q in enumerate((-.60,.60,-.40,.40,-.20,.20,0)): a=A(-14,40,q*9); d=N(-U_v+R_*q*1.0+F*.25); L=42-abs(q)*8; feather(m,'in' if i%2 else 'i2',f'oc{i}',a+F*i*.5,d,L,5.8,F,'te',1.6); m.ell('go',f'oc{i}',tuple(a+F*i*.5+d*L*.74),(2.3,2.3,2.3),None,0,mode=1)
    # bílý límec, kulatá soví hlava, dlouhé štětky a srpek
    [m.blade('wh',f'rf{i%2}',(2+6*math.cos(a),78,11*math.sin(a)),(0+15*math.cos(a),64,20*math.sin(a)),5.4,2.6,side=(-math.sin(a),0,math.cos(a))) for i,a in enumerate(np.linspace(math.pi*.45,math.pi*1.55,8))]
    m.ell('in','hd',(5,89,0),(15,14,16)); m.ell('in','hd',(1,96,0),(12,10,13),None,4); m.crystal('bk','beak',(20,86,0),(28,79,0),3.6,5,.8,.3,1)
    for z in(1,-1):
        for i in range(4): m.blade(('wh','in','te','i2')[i],f'e{z}{i}',(4-i*2,98-i*2.4,z*(7+i*2.2)),(-4-i*3,122-i*8,z*(18+i*6.4)),4.2,2,side=tuple(np.cross(N(A(0,24-i*6,z*12)),F)),k=1)
    m.poly('go','crown',tuple(A(2,117,0)-F*3),R_,U_v,O_.crescent(11.5,a0=.72,off=.36),2.4,2.2); m.ell('te','orb',tuple(A(2,118,0)-F*2),(3.4,3.4,3.4)); m.crystal('te','gem',tuple(A(4,102,0)),tuple(A(2,110,0)),3,6,.5,.3,.8)
    return m
def astro_hriva():
    m=Mon(); mt(m,hr=(['#1c1244','#32206c','#4a3090','#6848b0','#8c6ccc','#b89ce4'],dict(pat=('star',4.4,.9,'hv'),t=(.26,.46,.64,.82,.95))),h2=(['#1a1a50','#2a2f78','#3c4a9c','#5470bc','#7c9cd8','#acc8ec'],dict(pat=('star',4.4,.9,'hv'),t=(.26,.46,.64,.82,.95))),hv=(['#c8d0ff']*3+['#ffffff']*3,{}),zl=['#8a6c3c','#c09c5c','#e4c888','#fce8b8','#fff8e0','#ffffff'])
    m.ell('hr','a',(0,66,0),(9,10,10)); m.ell('hr','a',(-2,50,0),(9,14,14),None,6)
    for i,(z0,z1,y1,mm) in enumerate(((0,0,4,'hr'),(-6,-7,-8,'h2'),(6,7,-8,'h2'),(-10,-14,2,'hr'),(10,14,2,'hr'),(-12,-19,14,'h2'),(12,19,14,'h2'))): m.chain(mm,f'p{i%3}',[(-3,60,z0*.5),(-8,44,z0*1.1),(-9,24,(z0+z1)*.62),(-7,y1,z1)],[5.4,5.6,4.6,.8],3)
    for y,r_ in((45,2.6),(30,2.2),(16,1.7)): m.ell('zl','zd',(-19 if y>40 else -17,y,0),(1,r_,r_),None,0); 
    return m
def coronis(): return fenix(0)
def eclipseon(): return fenix(1)
def noctisol(): return fenix(2)
SC4=dict(megalith=(38,1.06),gaiathon=(39,.92),idolith=(46,1.02),nimbo=(57,1.12),galejinn=(58,1.02),zephyrlord=(59,.90),mycopsych=(61,1.08),gaiarchon=(62,.95),vaporwraith=(64,.96),pandemort=(65,.92),mantikid=(72,1.2),kronomantis=(74,.92),stellarius=(76,.98),temporus=(79,.98),solkit=(33,1.12),coronis=(34,1.0),eclipseon=(35,.98),selenarch=(32,.93),noctisol=(36,.905))
def zada(n,SS=4): return render(globals()[n](),'b',YW,PT,scale=SC4[n][1],W=340,H=280,SS=SS)
def ram(im):
    c=np.zeros((136,232,4),np.uint8); h,w=im.shape[:2]; h2=min(h,136); w2=min(w,232); c[136-h2:,(232-w2)//2:(232-w2)//2+w2]=im[:h2,(w-w2)//2:(w-w2)//2+w2] if h>136 else im[:,(w-w2)//2:(w-w2)//2+w2]; return c
if __name__=='__main__':
    if sys.argv[1]=='save':
        f='../src/over.npz'; o=dict(np.load(f))
        for n in(sys.argv[2:] or SC4): im=zada(n); o[f'{SC4[n][0]}_1']=ram(im); print(n,im.shape[:2],'POZOR velké' if im.shape[0]>136 or im.shape[1]>232 else '')
        np.savez_compressed(f,**o)
    else: ns=sys.argv[2:] or list(SC4); o=[zada(n) for n in ns]; print([q.shape[:2] for q in o]); from kit import grid; grid(o,sys.argv[1],3,3,234,140,lab=ns)
