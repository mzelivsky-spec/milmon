"""Verze 4.2: propracované verze Milmonů. Tvar a nápad zůstává, přibývá povrch, ozdoby a u posledních podob velké doplňky."""
import sys
from new4b import *
import new3
from new5 import wing,horns,flames,volcadrake5,magmatitan5,BA,LC
def pat(m,**k):
    for n,p in k.items():
        if n in m.mats: m.mats[n]['pat']=p
    return m
def add(m,**k): mats(m,**{n:v for n,v in k.items() if n not in m.mats}); return m
VW=['f',36]
def scr(c,a,b,d=0):
    """bod v rovině obrazovky: a doprava, b nahoru, d k divákovi (od středu c)"""
    y=math.radians(VW[1]); s_,c_=math.sin(y),math.cos(y); R=A(-c_,0,s_) if VW[0]=='f' else A(c_,0,s_); F=A(s_,0,c_) if VW[0]=='f' else A(-s_,0,c_); return tuple(A(*c)+R*a+A(0,1,0)*b+F*d)
def sdir(a,b,d=0): return tuple(A(*scr((0,0,0),a,b,d)))
def dots(m,mat,g,c,R,n,r,a0=0,k=0,sq=1): [m.ell(mat,g,(c[0]+R*math.cos(a),c[1],c[2]+R*math.sin(a)),(r*.6 if sq else r,r,r) if 0 else (r,r,r),None,k) for a in a0+np.arange(n)*TAU/n]
def gem(m,mat,g,p,r,go='go',n=(1,0,0)): m.ell(go,g,p,(r*1.35,)*3,None,0); m.ell(mat,g+'j',tuple(A(*p)+N(n)*r*.75),(r*.85,)*3,None,0)
def swirl(m,mat,g,c,R,h,t0,t1,r,n=16,tilt=0,ty=0):
    P=[(c[0]+R*math.cos(a),c[1]+h*(i/(n-1))+ty*math.sin(a),c[2]+R*math.sin(a)) for i,a in enumerate(np.linspace(t0,t1,n))]; m.chain(mat,g,P,[r*max(.25,math.sin(math.pi*(i+.6)/(n+.2))) for i in range(n)],1)
def spark(m,mat,g,p,r,n=4,inn=.3,t=1): star(m,mat,g,p,r,u=sdir(1,0),t=t,n=n,inn=inn)
def note(m,mat,g,p,s=1,two=0):
    u=sdir(1,0); f=lambda a,b:tuple(A(*p)+N(u)*a*s+A(0,1,0)*b*s); m.ell(mat,g,f(0,0),(3.4*s,2.6*s,3.4*s),(0,0,20),0); m.cap(mat,g,f(2.6,0),f(2.6,13),1*s,1*s,0)
    if two: m.ell(mat,g,f(10,-1),(3.4*s,2.6*s,3.4*s),(0,0,20),0); m.cap(mat,g,f(12.6,-1),f(12.6,12),1*s,1*s,0); m.cap(mat,g,f(2.6,13),f(12.6,12),1.7*s,1.7*s,0)
    else: m.chain(mat,g,[f(2.6,13),f(6,10),f(6.4,6)],[1.5*s,1.3*s,.6*s],0)
def card(m,g,p,n,s=1,suit='re',up=(0,1,0),back=0):
    n=N(n); u=N(np.cross(A(*up),n)); m.poly('wh',g,p,tuple(u),up,[(-5*s,-7.4*s),(5*s,-7.4*s),(5*s,7.4*s),(-5*s,7.4*s)],1*s,.8); q=tuple(A(*p)+n*.9*s); m.poly(suit,g+'s',q,tuple(u),up,[(0,4*s),(3*s,0),(0,-4*s),(-3*s,0)] if suit=='re' else [(0,4*s),(3.4*s,-1*s),(1*s,-1.6*s),(1.6*s,-4*s),(-1.6*s,-4*s),(-1*s,-1.6*s),(-3.4*s,-1*s)],.9*s,.3)
def sword(m,g,p,d,L=40,w=4.4,st='st',go='go',gl=None):
    d=N(d); u=N(np.cross(d,(1,0,.3))); m.poly(st,g,tuple(A(*p)+d*L*.5),tuple(u),tuple(d),[(-w,-L*.34),(w,-L*.34),(w*.86,L*.34),(0,L*.5),(-w*.86,L*.34)],1.7,w*.6); gl and m.poly(gl,g+'r',tuple(A(*p)+d*L*.48),tuple(u),tuple(d),[(-w*.26,-L*.3),(w*.26,-L*.3),(0,L*.36)],2.1,.5); m.chain(go,g+'g',[tuple(A(*p)+d*L*.14-u*w*2),tuple(A(*p)+d*L*.12),tuple(A(*p)+d*L*.14+u*w*2)],[1.5,2.4,1.5],0); m.cap('le' if 'le' in m.mats else go,g+'h',tuple(A(*p)+d*L*.1),tuple(A(*p)-d*L*.08),1.7,1.5,0); m.ell(go,g+'h',tuple(A(*p)-d*L*.11),(2.4,)*3,None,0)
def coin(m,g,p,r,rot=(0,0,0),mat='go'): m.at(p,rot); m.poly(mat,g,p,(1,0,0),(0,0,1),[(r*math.cos(a),r*math.sin(a)) for a in np.arange(14)*TAU/14],1.5,.7); m.poly(mat,g+'i',(p[0],p[1]+.7,p[2]),(1,0,0),(0,0,1),[(r*.55*math.cos(a),r*.55*math.sin(a)) for a in np.arange(5)*TAU/5],1.5,.3); m.home()
def leafv(m,mat,g,a,b,w,vein='gl',side=None): m.blade(mat,g,a,b,w,1.5,side=side)
# ======================================================================= čajová souprava
def d_cuppin():
    m=add(cuppin(),re=(RD,G_),wh=(WH,{}),gr=(GR,{})); pat(m,po=('mot',9,.05))
    dots(m,'go','c',(0,9.6,0),12.6,12,1); 
    for i,a in enumerate(np.arange(7)*TAU/7+.25): star(m,'bl',f'fl{i}',(20.4*math.cos(a),24.6,20.4*math.sin(a)),3.6,u=(-math.sin(a),0,math.cos(a)),t=1.5,n=5,inn=.55); m.ell('go',f'fl{i}c',(21.6*math.cos(a),24.6,21.6*math.sin(a)),(1.1,1.1,1.1),None,0)
    ring(m,'go','pl',(0,5,0),26,25,1,30); box(m,'wh','su1',(16,7.6,20),(3.6,3,3.6),e=.8); m.at((21,7.4,13),(0,30,0)); box(m,'wh','su2',(21,7.4,13),(3,2.6,3),e=.8); m.home()
    m.chain('go','sp',[(-20,6.6,20),(-6,6.6,26),(6,6.8,27)],[1,1,1.2],0); m.ell('go','sp',(9,6.8,26.6),(4.4,1.4,3)); m.chain('go','ha2',bez([(-24,34,0),(-39,34,0),(-34,16,0)],6),[1.3]*7,0); m.blade('gr','mi',(9,38,-7),(17,44,-12),3,1.2,side=(0,0,1)); m.blade('gr','mi2',(9,38,-7),(5,45,-14),3,1.2,side=(1,0,0)); return m
def d_teapotle():
    m=add(teapotle(),re=(RD,G_),gr=(GR,{}),wh=(WH,{}),pa=(['#8a7c5c','#c4b088','#e8d8b0','#f8eed0','#fffaec','#ffffff'],{})); pat(m,po=('mot',11,.05))
    dots(m,'go','c',(0,20.6,0),27.4,20,1.1); dots(m,'bl','c',(0,48.6,0),21.8,18,1.3); [m.chain('gr',f'vi{s}',bez([(27*math.cos(.9*s),16,27*math.sin(.9*s)),(30*math.cos(.4*s),24,30*math.sin(.4*s)),(29*math.cos(.7*s),34,29*math.sin(.7*s)),(25*math.cos(1.1*s),43,25*math.sin(1.1*s))],8),[1]*9,0) for s in(1,-1)]
    [m.blade('gr',f'lf{i}',(29*math.cos(a),y,29*math.sin(a)),(33*math.cos(a),y+6,33*math.sin(a)),2.4,1,side=(-math.sin(a),0,math.cos(a))) for i,(a,y) in enumerate(((.72,20),(.55,30),(.95,38),(-.7,22),(-.6,33)))]
    [star(m,'go',f'li{i}',(14*math.cos(a),60,14*math.sin(a)),2.8,u=(-math.sin(a),0,math.cos(a)),t=1.3,n=4,inn=.4) for i,a in enumerate(np.arange(8)*TAU/8)]; gem(m,'re','kn2',(1.6,66,2.6),2.2,n=(.7,.3,.7))
    m.chain('wh','tb',[(12,54,14),(20,46,20),(23,34,21)],[.7,.7,.7],0); m.poly('pa','tg',(24,28,21.6),(-.6,0,.8),(0,1,0),[(-4.4,-5.4),(4.4,-5.4),(4.4,3.4),(0,6.4),(-4.4,3.4)],1.1,.6); m.ell('re','tg2',(25,27.4,22),(1.8,2,1.8),None,0); m.chain('go','ha3',bez([(-24,48,0),(-43,50,0),(-44,24,0),(-26,22,0)],8),[1.5]*9,0); return m
def d_samovarn():
    m=add(samovarn(),wh=(WH,{}),te=(['#4a1c08','#8a4010','#c06c1c','#e0983c','#f4c06c','#ffe8b0'],G_),bw=(['#1c4c94','#3074cc','#58a0ec','#98ccfc','#dcf0ff','#ffffff'],G_)); pat(m,go=('mot',12,.06))
    for y,r,mt in((36.6,25.6,'re'),(62,34.6,'bl'),(84,28.6,'re')): dots(m,mt,f'dg{y}',(0,y,0),r,18,1.7,.1)
    [m.chain('cr',f'fl{i}',[(29.4*math.cos(a),46,29.4*math.sin(a)),(34.6*math.cos(a),58,34.6*math.sin(a))],[1.3,1.1],0) for i,a in enumerate(np.arange(16)*TAU/16)]; [star(m,'cr',f'st{i}',(33.4*math.cos(a),74,33.4*math.sin(a)),4,u=(-math.sin(a),0,math.cos(a)),t=1.6,n=6,inn=.45) for i,a in enumerate((1.15,1.75,2.4,-1.1,-1.7,-2.4))]
    ring(m,'cr','grl',(0,24,0),20.6,20.6,1.2,20); [m.cap('dk',f'gb{i}',(20.4*math.cos(a),15,20.4*math.sin(a)),(17*math.cos(a),28,17*math.sin(a)),1,1,0) for i,a in enumerate(np.linspace(-1,1.5,8))]
    # pára obtáčí celé tělo, kolem létají šálky
    P=[scr((0,60,0),46*math.cos(a),44*math.sin(a),-26) for a in np.linspace(-.9,1.35,12)]; m.chain('st','sw1',P,[2,3.4,4.6,5.4,5.8,5.8,5.4,4.8,4,3,2,1],2); P=[scr((0,60,0),-44*math.cos(a),46*math.sin(a),-26) for a in np.linspace(-.5,1.2,10)]; m.chain('st','sw2',P,[1.4,2.6,3.6,4.4,4.8,4.6,4,3,2,1],2)
    for i,(p,rot) in enumerate(((scr((0,60,0),50,38,4),(18,0,14)),(scr((0,60,0),-46,46,0),(-14,0,-16)),(scr((0,60,0),54,-14,8),(10,0,20)))):
        m.at(p,rot); lathe(m,'wh',f'q{i}',[(3.4,-6),(5.4,-3),(7.4,2),(8,6)],o=p); m.ell('te',f'q{i}t',(p[0],p[1]+5.6,p[2]),(6.8,.9,6.8),None,0); ring(m,'cr',f'q{i}r',(p[0],p[1]+6.2,p[2]),7.6,7.6,.9,16); ring(m,'bw',f'q{i}b',(p[0],p[1],p[2]),7,7,.9,16); m.chain('wh',f'q{i}h',[(p[0]-7,p[1]+4,p[2]),(p[0]-12,p[1]+2,p[2]),(p[0]-6,p[1]-3,p[2])],[1.2]*3,0); m.home()
    [m.ell('te',f'dp{i}',(43.4,28-i*6,0),(1.8-i*.3,2.6-i*.4,1.8-i*.3),None,0) for i in range(3)]; return m
# ======================================================================= masožravka
def spots(m,mat,g,c,r,L,s=2.6): [m.ell(mat,g,(c[0]+r[0]*math.cos(a)*math.cos(b),c[1]+r[1]*math.sin(b),c[2]+r[2]*math.sin(a)*math.cos(b)),(s*q,s*q*.8,s*q),None,0) for a,b,q in L]
GD=dict(gd=[('fur',3,.12,None,(1,-.2,0))],gr=('stripe',9,.72,'gl_',(1,.5,.2)))
def d_snaplet():
    m=add(snaplet(),gl_=(['#2c5c1c','#4c8c28','#78bc3c','#a8dc60','#d8f49c','#f8ffdc'],{}),wh2=(WH,{}),dirt=(['#1c100c','#382018','#583828','#7c5440','#a47c5c','#ccac84'],{})); pat(m,gr=('stripe',8,.70,'gl_',(1,.6,.2)),gd=('fur',2.6,.12),br=('wood',5,.12))
    [m.chain('wh2','pz',[(15.4*math.cos(a),10,15.4*math.sin(a)),(16.2*math.cos(a+.2),14,16.2*math.sin(a+.2)),(15.4*math.cos(a+.4),10,15.4*math.sin(a+.4))],[.9,.9,.9],0) for a in np.arange(16)*TAU/16*1.0]; [m.ell('dirt',f'dr{i}',(12*math.cos(a),23.4,12*math.sin(a)),(3.6,2.4,3.4),None,1) for i,a in enumerate((.4,1.4,2.6,-.8,-2))]
    spots(m,'pu','sp',(-6,54,0),(10,11,11),((1.2,.5,1),(2,.9,.8),(1.8,.1,1),(-1.6,.6,.9),(2.6,.4,.9))); [m.crystal('wh','th%d'%i,p,q,1.2,5,.8) for i,(p,q) in enumerate((((-9,32,3),(-13,34,7)),((-8,40,-2),(-13,43,-3))))]; [m.blade('gd',f'sm{i}',(2,23,z),(9,32,z*2),3,1.2,side=(0,0,1)) for i,z in enumerate((9,-8))]; return m
def d_snapvine():
    m=add(snapvine(),gl_=(['#2c5c1c','#4c8c28','#78bc3c','#a8dc60','#d8f49c','#f8ffdc'],{}),go=(GO,{}),dw=(['#58a8d8','#98dcf4','#d8f8ff','#ffffff','#ffffff','#ffffff'],G_)); pat(m,gr=('stripe',9,.70,'gl_',(1,.6,.2)),gd=('fur',2.8,.12))
    for i,t in enumerate((.12,.3,.5,.7,.88)): p=A(*bez([(0,30,0),(-14,42,0),(-12,58,0),(-4,68,0)],20)[int(t*20)]); [m.crystal('wh',f'th{i}{s}',tuple(p+A(-2,0,s*4)),tuple(p+A(-7,3,s*9)),1.8,5,.8) for s in(1,-1)]
    spots(m,'pu','sp',(-8,76,0),(13,14,14),((1.2,.5,1),(2,.9,.8),(1.7,.1,1.2),(-1.6,.6,.9),(2.6,.4,.9),(2.3,-.2,1))); spots(m,'pu','sp2',(0,20,0),(14,14,14),((1.4,.5,1),(2.2,.2,1.2),(-1.6,.4,1),(1.8,-.4,.9)))
    [m.blade('pu',f'pt{i}',(10*math.cos(a),31,10*math.sin(a)),(20*math.cos(a),38,20*math.sin(a)),5,1.4,side=(-math.sin(a),0,math.cos(a))) for i,a in enumerate(np.arange(8)*TAU/8)]; [m.ell('dw',f'dw{i}',p,(1.8,2.4,1.8),None,0) for i,p in enumerate(((30,66,6),(26,60,-2),(-14,48,24)))]; return m
def d_carnivorex():
    m=add(carnivorex(),gl_=(['#2c5c1c','#4c8c28','#78bc3c','#a8dc60','#d8f49c','#f8ffdc'],{}),go=(GO,{}),dw=(['#58a8d8','#98dcf4','#d8f8ff','#ffffff','#ffffff','#ffffff'],G_),pk=(PK,{}),yl=(YE,L_)); pat(m,gr=('stripe',11,.66,'gl_',(1,.6,.2)),gd=('fur',3.2,.14),pu=('fur',3,.12),re=('fur',3,.10,None,(1,0,.2)))
    # velký květ u kořenů
    for k,(n,R0,h,w,mt) in enumerate(((11,34,20,10,'pk'),(9,24,30,9,'pu'))): [m.blade(mt,f'pe{k}{i}',(12*math.cos(a),14+k*6,12*math.sin(a)),(R0*1.15*math.cos(a),h,R0*1.15*math.sin(a)),w,1.8,side=(-math.sin(a),.2,math.cos(a))) for i,a in enumerate(np.arange(n)*TAU/n+k*.3)]
    dots(m,'yl','po',(0,45,0),13,12,1.8)
    for i in range(6): p=A(*bez([(-2,44,0),(-24,58,0),(-20,80,0),(-6,90,0)],20)[3+i*3]); [m.crystal('wh',f'th{i}{s}',tuple(p+A(-5,0,s*7)),tuple(p+A(-14,4,s*15)),2.6,5,.8) for s in(1,-1)]
    spots(m,'pu','sp',(-12,106,0),(19,20,21),((1.1,.5,1.3),(2,.9,1),(1.6,.05,1.6),(-1.6,.6,1.2),(2.6,.4,1.2),(2.2,-.1,1.4),(1.5,.9,.9),(2.9,-.3,1.1)),3); [m.ell('dw',f'dw{i}',p,(2,3.2,2),None,0) for i,p in enumerate(((42,92,14),(36,84,22),(26,88,26),(34,62,-40)))]
    # další dvě hlavičky vzadu
    for s,(e,y) in((1,((-40,86,50),96)),(-1,((-42,70,-52),80))): P=bez([(-10,40,s*14),(-40,46,s*30),(-46,70,s*46),e],7); m.chain('gr',f'xv{s}',P,[6.6,6,5.6,5.2,5,5,5.2,5.6],2); trap(m,f'xh{s}',(e[0]-4,e[1]+4,e[2]),12.6,26,6)
    [m.ell('yl',f'sr{i}',p,(1.5,1.5,1.5),None,0) for i,p in enumerate(((30,40,40),(44,56,-14),(-54,40,30),(20,120,34),(-36,118,24)))]; return m
# ======================================================================= kostky
def corners(m,c,s,rot,g,k=4.6,mat='go'):
    m.at(c,rot); [m.ell(mat,g,(c[0]+a*s*.88,c[1]+b*s*.88,c[2]+d*s*.88),(k,k,k),None,0) for a in(1,-1) for b in(1,-1) for d in(1,-1)]; m.home()
def d_rollin():
    m=rollin(); add(m,gy=(['#a89888','#ccbca8','#e4d8c8','#f4ece0','#ffffff','#ffffff'],{}),bk=(DK,G_)); pat(m,wh=('vein',15,0,'gy',.03)); corners(m,(0,30,0),19.6,(0,0,-6),'co',2.5)
    card(m,'cd',(9,62,11),(.75,.1,.6),.86,'re',(-.25,1,.12)); m.ell('go','hb',(11.4,54.6,4),(2,2.6,2.6),None,0); [m.blade('re',f'bw{z}',(19.6,15,0),(21,15,z*11),4,1.8,side=(0,1,0)) for z in(1,-1)]; m.ell('go','bwk',(21,15,0),(2.4,2.6,2.6)); coin(m,'c1',(22,1.6,18),5.4,(0,0,6)); coin(m,'c2',(20,4,17),5.4,(6,0,-4),'re'); return m
def d_hazardon():
    m=hazardon(); add(m,gy=(['#a89888','#ccbca8','#e4d8c8','#f4ece0','#ffffff','#ffffff'],{}),bl=(BL,G_),gr=(GR,G_)); pat(m,wh=('vein',18,0,'gy',.028),pu=('cloth',9,.16),dk=('mot',9,.05)); corners(m,(2,34,0),17.6,(0,0,0),'co2',2.4)
    # monokl s řetízkem, motýlek, hodinky
    ring(m,'go','mo',(29.4,77.6,11),1.6,7.6,1.4,18,ty=7.6); m.chain('go','mc',bez([(28,71,17),(24,60,24),(20,56,18)],7),[.8]*8,0); [m.blade('re',f'bw{z}',(20,50,0),(22,51,z*15),6,2.2,side=(0,1,0)) for z in(1,-1)]; m.ell('go','bwk',(22,50.6,0),(3,3.4,3.4)); m.chain('go','wc',bez([(19.6,34,-8),(21,24,0),(19.6,32,9)],6),[.9]*7,0)
    # límec, zlatý lem pláště
    [m.blade('pu',f'cl{z}',(-6,54,z*16),(4,72,z*36),11,2,side=(1,0,.4)) for z in(1,-1)]; [m.chain('go',f'hm{i}',[(-27+abs(z)*.1,6,z*1.5-6),(-29,3,z*1.5),(-27,6,z*1.5+6)],[1.1]*3,0) for i,z in enumerate((-19,-7,7,19))]
    # vějíř karet krouží kolem
    for i,a in enumerate(np.linspace(-.55,3.7,11)): card(m,f'cr{i}',scr((0,66,0),58*math.cos(a),56*math.sin(a),-22),sdir(.25*math.cos(a*3),.1,1),1.35,'re' if i%2 else 'bl',sdir(math.cos(a),math.sin(a)))
    for i,(x,z,n) in enumerate(((26,30,4),(32,-20,3))): [coin(m,f'ch{i}{k}',(x+(k%2)*.8,2+k*3,z),7,(0,0,0),('re','go','bl','gr')[k%4]) for k in range(n)]
    return m
# ======================================================================= meč
def d_daggit():
    m=daggit(); add(m,wh=(WH,{})); pat(m,sh=('fur',2.6,.18),le=('wood2',3,.2)); [m.poly('gl',f'rn{i}',(2.0-i*.9,44+i*8.6,0),(0,0,1),(0,1,0),[(-2.6,0),(0,2),(2.6,0),(0,-2)],3.6,.4) for i in range(3)]
    flames(m,'gl','ff',(-22,10,3),5,13,4,2,(-.5,1,0)); [spark(m,'gl',f's{i}',p,3) for i,p in enumerate(((14,52,14),(-14,44,-10),(16,34,-20)))]; return m
def d_excalibrand():
    m=excalibrand(); add(m,wh=(WH,{}),re=(RD,{})); pat(m,sh=('fur',3,.18),dk=('cloth',8,.16),go=('mot',7,.07))
    # mračno mečů za zády
    for i,a in enumerate((-.32,.22,.76,2.38,2.92,3.46)): sword(m,f'sw{i}',scr((0,64,0),26*math.cos(a),26*math.sin(a),-26),sdir(math.cos(a),math.sin(a)),(44,54,58,58,54,44)[i],5,gl='gl')
    P=[scr((0,64,0),34*math.cos(a),34*math.sin(a),-27) for a in np.linspace(0,TAU,31)]; m.chain('gl','hr',P,[1.2]*31,0); flames(m,'gl','ff',(-42,24,12),7,24,6,3,(-.3,1,0)); flames(m,'gl','fe',(-34,8,6),5,14,5,4,(-.6,1,0))
    for z in(1,-1): [m.crystal('go',f'pk{z}{i}',(-6+i*3,64,z*(29+i)),(-10+i*3,76-abs(i-1)*4,z*(39+i*2)),3,6,.75) for i in range(3)]; ring(m,'st',f'pl{z}',(-3,56,z*28),9,8,1.4,14); m.chain('go',f'hm{z}',[(-24,11,z*12),(-28,8,z*22),(-24,12,z*31)],[1.4]*3,0)
    ring(m,'go','shr',(24.6,28,41),4.6,14.6,1.5,20,ty=17); gem(m,'ge','shg',(27,32,42),2.6,n=(1,0,.3)); m.chain('go','bl1',[(12,27,-16),(16,25,0),(12,27,16)],[2,2.4,2],0); m.ell('go','bk',(17,25,0),(2.6,4,4)); [spark(m,'gl',f's{i}',p,4) for i,p in enumerate(((20,112,24),(-10,132,-20),(24,84,-36)))]; return m
B1=dict(cuppin=(108,d_cuppin,1.15),teapotle=(109,d_teapotle,1.1),samovarn=(110,d_samovarn,.90),snaplet=(111,d_snaplet,.95),snapvine=(112,d_snapvine,.95),carnivorex=(113,d_carnivorex,.92),rollin=(114,d_rollin,1.05),hazardon=(115,d_hazardon,.93),daggit=(116,d_daggit,1.12,dict(yaw=58,yb=44)),excalibrand=(117,d_excalibrand,.88,dict(yaw=60,yb=40)))
# ======================================================================= knihy
def rings_(m,mat,g,P,r): [m.chain(mat,g,[tuple(p)]*2,[r,r],0) for p in P]
def d_pagelet():
    m=pagelet(); add(m,wd=(WD,{}),ink=(['#141838','#242c5c','#3c4888','#6470b4','#94a0d8','#d0d8f8'],{}),re=(RD,{}),wh=(WH,{}),w2=(['#1c3c14','#34641c','#548c24','#7cb43c','#b0dc70','#e4f8b8'],{})); pat(m,wo=('stripe',6.2,.55,'w2',(.35,1,0)),cv=('mot',5,.08))
    for s_ in(1,-1):
        a=math.radians(24)
        for i in range(6): e=A(-11+i*4.6,9+3.4+math.sin(a)*13+2.8,s_*math.cos(a)*13); m.poly('ink',f'tx{s_}{i}',tuple(e),(0,math.sin(a),s_*math.cos(a)),(1,0,0),[(-8+(i%3),-.6),(8-(i*5)%6,-.6),(8-(i*5)%6,.6),(-8+(i%3),.6)],1,.2)
    m.poly('re','bm',(20,6,8),(0,0,1),(.5,-1,0),[(-2.4,-6),(2.4,-6),(2.4,7),(0,4.6),(-2.4,7)],1,.4); m.chain('go','pn',[(-8,40,12),(8,54,15)],[1.5,1.5],0); m.crystal('wd','pn2',(8,54,15),(13,58.4,16),1.7,6,.9); m.ell('re','pn3',(-9,39,12),(2,2,2),None,0)
    [m.ell('wo',f'bl{i}',(p[0],p[1],p[2]),(1,1,1),None,0) for i,p in enumerate(((17,38,10),))]; [m.poly('pg',f'fl{i}',p,sdir(1,.3),sdir(-.3,1),[(-4,-5),(4,-5),(4,5),(-4,5)],.8,.4) for i,p in enumerate((scr((0,34,0),30,18,0),scr((0,34,0),-32,8,0)))]; return m
def d_tomelin():
    m=tomelin(); add(m,re2=(['#5c1420','#982430','#cc3c40','#ec6860','#fca090','#ffd8cc'],{}),ink=(['#141838','#242c5c','#3c4888','#6470b4','#94a0d8','#d0d8f8'],G_),wh=(WH,{})); pat(m,cv=('mot',6,.09),pg=('wood2',2.6,.16))
    for w,h,r in((18,24,1),(15.4,21.4,.7)): m.chain('go',f'fr{w}',[(13.4,40-h,-w),(13.4,40+h,-w),(13.4,40+h,w),(13.4,40-h,w),(13.4,40-h,-w)],[r]*5,0)
    star(m,'go','em',(13.8,63,0),4.6,u=(0,0,1),t=1.2,n=8,inn=.5); [m.ell('go',f'nl{y}{z}',(14.6,y,z),(1.4,1.6,1.6),None,0) for y in(16,64) for z in(18,-18)]
    m.chain('dk','st',[(-12,22,25),(12.6,22,25)],[1.8,1.8],0); m.at((15,82,16),(0,0,0)); m.home()
    # kalamář na opasku a brk
    m.ell('ink','iw',(10,20,27),(4.6,4.4,4.6)); cyl(m,'go','iw',(10,24,27),(10,27,27),2.6,2.6,12); P=bez([(12,26,28),(16,38,32),(8,54,36)],7); m.chain('wh','qu',P,[.9]*8,0); [m.blade('wh',f'qf{i}{s_}',tuple(A(*P[i])),tuple(A(*P[i])+A(s_*4-1,6,1)),1.8,1,side=(1,0,0)) for i in range(2,8) for s_ in(1,-1)]
    [m.poly('pg',f'fl{i}',scr((0,44,0),*p),sdir(math.cos(t),math.sin(t)),sdir(-math.sin(t),math.cos(t)),[(-5,-6.4),(5,-6.4),(5,6.4),(-5,6.4)],.8,.4) for i,(p,t) in enumerate((((40,30,-6),.4),((46,2,-6),-.3),((-42,34,-6),-.5)))]; return m
def d_grimoirex():
    m=grimoirex(); add(m,wh=(WH,{}),ge=(['#1c0c60','#4020b0','#7850f0','#b098ff','#e4dcff','#ffffff'],G_)); pat(m,cv=('mot',7,.10),pg=('mot',10,.05))
    # magický kruh za knihou
    for R0,r in((60,1.7),(50,1.1)): m.chain('fi',f'mc{R0}',[scr((-6,64,0),R0*math.cos(a),R0*math.sin(a),-30) for a in np.linspace(0,TAU,41)],[r]*41,0)
    for k in range(12): a=k*TAU/12+.13; c=scr((-6,64,0),55*math.cos(a),55*math.sin(a),-30); u=sdir(math.cos(a),math.sin(a)); v=sdir(-math.sin(a),math.cos(a)); m.poly('fi',f'ru{k}',c,u,v,[[(-3,-3),(3,0),(-3,3)],[(0,-4),(3,0),(0,4),(-3,0)],[(-3,-1),(3,-3),(3,3)]][k%3],1,.3)
    for k in range(3): a=[k_*TAU/3+math.pi/2 for k_ in range(4)]; m.chain('fi',f'tr{k}',[scr((-6,64,0),50*math.cos(a[k]),50*math.sin(a[k]),-31),scr((-6,64,0),50*math.cos(a[k+1]),50*math.sin(a[k+1]),-31)],[1,1],0)
    [m.poly('pg',f'fl{i}',scr((-6,64,0),R1*math.cos(t),R1*math.sin(t),10*math.sin(i*2)),sdir(math.cos(t*2),math.sin(t*2)),sdir(-math.sin(t*2),math.cos(t*2)),[(-6,-7.6),(6,-7.6),(6,5),(3,7.6),(-6,7.6)],.9,.5) for i,(R1,t) in enumerate(((72,.35),(74,-.35),(66,2.7),(70,3.3),(58,1.05)))]
    for s_ in(1,-1):
        a=.42; u=A(-math.sin(a),0,s_*math.cos(a)); q=A(-6,64,0)+u*27+A(math.cos(a),0,s_*math.sin(a))*9.6; m.chain('go',f'fr{s_}',[tuple(q+u*x+A(0,y,0)) for x,y in((-23,-30),(22,-30),(22,30),(-23,30),(-23,-30))],[.8]*5,0); [m.crystal('go',f'cs{s_}{y}',tuple(A(-6,64,0)+u*54+A(0,y,0)),tuple(A(-6,64,0)+u*63+A(0,y*1.16,0)),3,5,.8) for y in(-34,34)]
    # řetězy a zámek
    m.chain('go','lc',bez([(6,40,-34),(16,34,0),(6,40,34)],10),[1.7,1.1]*5+[1.7],0); box(m,'go','lk',(14,32,0),(3,5,5),e=1); m.ell('dk','lk2',(17,32,0),(1,1.8,1.4),None,0); return m
# ======================================================================= sopky
RKC=dict(pat=('rock',9,.24,'lc',.05))
def d_cratlet():
    m=cratlet(); add(m,lc=(LC,dict(b=-.08)),gr=(GR,{}),wd=(WD,{}),wh=(WH,{})); pat(m,rk=('rock',9.4,.26,'lc',.045)); [m.blade('gr',f'g{i}',(20*math.cos(a),4,20*math.sin(a)),(24*math.cos(a+q),11,24*math.sin(a+q)),2,1,side=(-math.sin(a),0,math.cos(a))) for i,(a,q) in enumerate(((.2,.1),(.3,-.1),(1.7,.1),(1.85,-.1),(2.5,.1),(-.9,.1),(-1.05,-.1)))]
    m.cap('wd','tr',(-9,24,17),(-10,32,19),1.4,1,0); [m.crystal('gr',f'tr{i}',(-9.6,29+i*4,18.6),(-10,37+i*4,19.4),4.6-i*1.2,7,.95) for i in range(3)]; [m.ell('la',f'em{i}',p,(1.6,2,1.6),None,0) for i,p in enumerate(((-9,54,6),(10,60,-6),(-4,64,-2)))]; return m
def d_calderon():
    m=calderon(); add(m,lc=(LC,dict(b=-.08)),wd=(WD,{}),wh=(WH,{})); pat(m,rk=('rock',11,.26,'lc',.05)); [m.crystal('rk',f'hc{i}',(-16-i*2,64-i*10,-6+i*7),(-28-i*2,72-i*9,-8+i*10),5.4,6,.8) for i in range(3)]; [m.crystal('la',f'cr{i}',(12*math.cos(a),72,12*math.sin(a)),(17*math.cos(a),82,17*math.sin(a)),2.8,6,.75) for i,a in enumerate(np.arange(7)*TAU/7+.5)]
    for z,y in((1,26),(-1,44)): [m.ell('la',f'kn{z}{i}',(28,y+3-i*.6,z*32-4+i*4),(2.2,1.6,1.4),None,0) for i in range(3)]
    [m.blade('gr',f'gr{i}',(-14+i*3,53+i,15),(-18+i*4,63,21-i*2),2.6,1.1) for i in range(4)]; [m.ell('la',f'em{i}',p,(1.8,2.4,1.8),None,0) for i,p in enumerate(((16,88,8),(-22,92,-8),(10,100,-10),(-8,112,6)))]; return m
# ======================================================================= toustovač, gramofon
def d_toastik():
    m=toastik(); add(m,wh=(WH,{}),bz=(['#1c5cc0','#40a0f0','#90dcff','#e0f8ff','#ffffff','#ffffff'],L_)); pat(m,st=('plate',11,.22),cu=('mot',4,.16),br=('mot',5,.12)); [m.ell('dk',f'rv{i}',(x,y,14.6),(1.1,1.1,.8),None,0) for i,(x,y) in enumerate(((-14,31),(14,31),(-14,16),(14,16)))]; m.chain('ho','el',[(10,36,-6),(-10,36,-6)],[1.1,1.1],0)
    m.chain('wh','sm',bez([(-4,60,-4),(-12,68,-2),(-4,74,-6)],5),[1.6,2,2.2,2,1.4,.8],1); [m.chain('bz',f'z{i}',[scr((-37,3,13),0,0,2),scr((-37,3,13),5+i*3,5-i*7,2),scr((-37,3,13),6+i*4,1-i*8,2),scr((-37,3,13),12,4-i*11,2)],[.9,.9,.9,.4],0) for i in range(2)]; ring(m,'go','dl',(19,12,9),.6,2.4,.8,10,ty=2.4); return m
def bolt(m,mat,g,c,L,r=1.8,seed=0,d=-10):
    """blesk v rovině obrazovky; L = [(a,b)…]"""
    rn=np.random.RandomState(seed); Q=[]
    for (a,b),(e,f) in zip(L,L[1:]): n=3; nx,ny=-(f-b),(e-a); q=math.hypot(nx,ny); Q+=[(a+(e-a)*i/n+nx/q*rn.uniform(-3.4,3.4),b+(f-b)*i/n+ny/q*rn.uniform(-3.4,3.4)) for i in range(n)]
    Q.append(L[-1]); m.chain(mat,g,[scr(c,a,b,d) for a,b in Q],list(np.linspace(r,.4,len(Q))),0)
def d_toastron():
    m=toastron(); add(m,wh=(WH,{}),bz=(['#1c5cc0','#40a0f0','#90dcff','#e0f8ff','#ffffff','#ffffff'],L_)); pat(m,st=('plate',13,.22),cu=('mot',4.6,.16),br=('mot',6,.12),re=('mot',8,.07))
    [m.ell('dk',f'rv{i}',(x,y,22.4),(1.4,1.4,1),None,0) for i,(x,y) in enumerate(((-17,72),(17,72),(-17,38),(17,38)))]; ring(m,'dk','dl',(25.6,52,13),.8,5,1.2,14,ty=5); m.cap('ho','dl2',(26.4,52,13),(26.6,55.4,14.6),.9,.7,0); [m.ell(c_,f'bt{i}',(26,50.4,-5-i*4.6),(1.4,1.7,1.7),None,0) for i,c_ in enumerate(('ho','bz','re'))]
    # antény a výboje
    for z in(1,-1): m.chain('dk',f'an{z}',[(-10,76,z*21),(-14,104,z*30)],[1.5,1.2],0); [ring(m,'go',f'an{z}r{i}',(-11-i*1.2,84+i*6,z*(24+i*1.8)),3.6-i*.6,3.6-i*.6,1.1,10) for i in range(3)]; m.ell('bz',f'an{z}b',(-14.6,107,z*31),(4,4,4),None,0)
    a=A(*(-14.6,107,31)); b=A(*(-14.6,107,-31)); rn=np.random.RandomState(3); m.chain('bz','arc',[tuple(a+(b-a)*t+A(0,14*math.sin(math.pi*t)+rn.uniform(-4,4),0)) for t in np.linspace(0,1,11)],[1.7]*11,0)
    bolt(m,'bz','b1',(0,60,0),[(34,46),(54,52),(62,34),(74,40)],2.2,1); bolt(m,'bz','b2',(0,60,0),[(-34,48),(-52,60),(-66,50)],2.2,2); bolt(m,'bz','b3',(0,60,0),[(40,6),(60,0),(66,-20)],2,4)
    [m.ell('cu',f'cb{i}',scr((0,60,0),x,y,-4),(1.7,1.4,1.7),None,0) for i,(x,y) in enumerate(((22,66),(-16,70),(34,60),(-28,62),(6,74)))]; [flames(m,'ho',f'jf{z}',(-26,60+z*2,z*13),4,16,5,z+3,(-1,-.7,0)) for z in(1,-1)]; [cyl(m,'dk',f'jt{z}',(-20,66,z*13),(-27,60,z*13),6,7,12) for z in(1,-1)]; return m
def d_gramolin():
    m=gramolin(); add(m,wh=(WH,{}),bl=(BL,G_)); pat(m,wd=('wood',5,.18),go=('mot',6,.06)); ring(m,'vi','v3',(0,25,0),13.4,13.4,.6,22); ring(m,'vi','v4',(0,25,0),8,8,.6,20); m.poly('go','fi',(18.6,14,0),(0,0,1),(0,1,0),[(-9,0),(-5,3.6),(0,1.4),(5,3.6),(9,0),(5,-3.6),(0,-1.4),(-5,-3.6)],1,.4); [m.ell('re',f'gm{z}',(19.6,14,z*12.6),(1.4,1.8,1.8),None,0) for z in(1,-1)]
    [m.chain('go',f'lp{i}',[(15,49+12*math.sin(a),12*math.cos(a)),(15.4,49+17.6*math.sin(a),17.6*math.cos(a))],[.6,.9],0) for i,a in enumerate(np.arange(10)*TAU/10+.3)]; note(m,'dk','n1',scr((0,40,0),34,34,0),.8); note(m,'bl','n2',scr((0,40,0),-38,30,0),.8,1); return m
def d_operaphon():
    m=operaphon(); add(m,bl=(BL,G_),yl=(YE,L_),gd=(GO,G_),w1=(['#fff0b0','#fff6d0','#fffbe4','#ffffff','#ffffff','#ffffff'],dict(w=.6,b=.3))); pat(m,pu=('cloth',11,.16),re=('mot',9,.06),go=('mot',7,.06))
    # notová osnova se vine kolem, reflektory, létající desky
    for k in range(5): m.chain('gd',f'so{k}',[scr((0,62,0),70*math.cos(a),-12+k*3.4+11*math.sin(a*2+.6),-28) for a in np.linspace(.05,math.pi-.05,24)],[.75]*24,0)
    for i,a in enumerate((.25,.75,1.25,1.95,2.5,2.95)): note(m,('bl','yl','re')[i%3],f'n{i}',scr((0,62,0),70*math.cos(a),-8+11*math.sin(a*2+.6)+(i%3)*4,-20),1.05,i%2)
    for i,(x,y,r) in enumerate(((58,44,11),(-56,40,10),(64,8,8))): c=scr((0,62,0),x,y,-22); u=sdir(1,.25); v=sdir(-.25,1); C=[(r*math.cos(a),r*math.sin(a)) for a in np.arange(20)*TAU/20]; m.poly('vi',f'rc{i}',c,u,v,C,1.4,.6); m.poly(('lb','bl','go')[i],f'rl{i}',tuple(A(*c)+A(*sdir(0,0,1))*.8),u,v,[(p*.38,q*.38) for p,q in C],1.4,.3); m.chain('st',f'rg{i}',[tuple(A(*c)+A(*sdir(math.cos(a),math.sin(a)))*r*.7+A(*sdir(0,0,1))*1.4) for a in np.linspace(.4,1.5,6)],[.5]*6,0)
    [m.ell('gd',f'be{i}',(14.4*math.cos(a),44.6,14.4*math.sin(a)),(1.6,1.8,1.6),None,0) for i,a in enumerate(np.arange(14)*TAU/14)]; [m.chain('go',f'hg{i}',[(31*math.cos(a)-3*math.sin(a),4,31*math.sin(a)+3*math.cos(a)),(32*math.cos(a),1,32*math.sin(a)),(31*math.cos(a)+3*math.sin(a),4,31*math.sin(a)-3*math.cos(a))],[1.1]*3,0) for i,a in enumerate(np.arange(9)*TAU/9)]
    [m.chain('go',f'lp{i}',[(20.4,102+17*math.sin(a),17*math.cos(a)),(21,102+24*math.sin(a),24*math.cos(a))],[.7,1.1],0) for i,a in enumerate(np.arange(11)*TAU/11+.28)]; gem(m,'re','nk1',(16.4,69,0),2.6); return m
# ======================================================================= pantofle
def d_pantofel():
    m=pantofel(); add(m,go=(GO,G_),gr=(GR,{}),pl=(['#5c1c30','#8c2c40','#c04050','#e06860','#f8a890','#ffd8c8'],dict(fur=.03))); pat(m,re=('stripe',8.6,.55,'pl',(1,0,.55)),cr=('fur',2.2,.18),so=('wood',4,.16)); m.poly('gr','zp',(12,21,12.4),(1,-.2,0),(0,.7,.7),[(-4,-4),(4,-4),(4,4),(-4,4)],1.2,.5); [m.chain('cr',f'zs{i}',[(12+4.6*math.cos(a),21+3.4*math.sin(a),13+2.6*math.sin(a)),(12+3*math.cos(a),21+2*math.sin(a),13.4+2*math.sin(a))],[.7,.7],0) for i,a in enumerate(np.arange(8)*TAU/8)]
    tuft(m,'cr','pp',(14,29),(6,6),6,5,2.2,20,340,z=0,curl=.3); [m.ell('go',f'c{i}',p,(1.4,1,1.4),None,0) for i,p in enumerate(((36,1,8),(-30,1,16),(40,1,-4)))]; return m
def d_pantoflon():
    m=pantoflon(); add(m,go=(GO,G_),gr=(GR,{}),bl=(BL,{}),pl=(['#5c1c30','#8c2c40','#c04050','#e06860','#f8a890','#ffd8c8'],dict(fur=.03))); pat(m,re=('stripe',9,.55,'pl',(1,0,.55)),cr=('fur',2.4,.18),so=('wood',4,.16))
    ring(m,'bl','sc',(1,52,0),12,12,3.4,14,ty=1); m.blade('bl','sc2',(-6,52,10),(-24,38,20),5,2.2,side=(0,1,0)); m.blade('bl','sc3',(-6,52,8),(-26,48,18),4.4,2.2,side=(0,1,0)); m.poly('gr','zp',(9,38,11.4),(-.7,0,.7),(0,1,0),[(-4.4,-4.4),(4.4,-4.4),(4.4,4.4),(-4.4,4.4)],1.2,.5); [m.cap('cr',f'zs{i}',(9-3.3*q,38+3*w,11.6+3.3*q),(9-4*q,38+4.4*w,12+4*q),.7,.6,0) for i,(q,w) in enumerate(((1,1),(1,-1),(-1,1),(-1,-1)))]
    for z,y in((1,26),(-1,48)): [m.crystal('wh',f'cl{z}{q}',(26,y,z*25+q),(31.4,y-2.4,z*25+q*1.5),1.5,5,.85) for q in(-3,0,3)]
    return m
def d_pantozaur():
    m=pantozaur(); add(m,gr=(GR,{}),bl=(BL,{}),pl=(['#5c1c30','#8c2c40','#c04050','#e06860','#f8a890','#ffd8c8'],dict(fur=.03)),p2=(['#301050','#50207c','#7438ac','#9c5cd4','#c890f0','#ecd0ff'],{})); pat(m,re=('stripe',10,.55,'pl',(1,0,.55)),pu=[('scale',6.4,.17)],cr=('fur',2.6,.20),so=('wood',5,.18))
    # hřeben z chlupatých střapců a zářící znaky
    for i,(x,y) in enumerate(((-22,104),(-28,90),(-32,76),(-34,62))): m.crystal('gl',f'bk{i}',(x+8,y-4,0),(x-8,y+8,0),4.4-i*.3,6,.8)
    [m.poly('gl',f'rn{z}{i}',(-6+i*9,58-i*4,z*(20.4-i)),(1,0,0),(0,1,0),[(-3,0),(0,5),(3,0),(0,-5)],30,.3,mode=1) for z in(1,-1) for i in range(2)]; [m.poly('gl',f'rl{z}',(0,34,z*26),(1,0,0),(0,1,0),[(-3,0),(0,6),(3,0),(0,-6)],30,.3,mode=1) for z in(1,-1)]
    for x,y,z,s_ in((8,96,0,7),(22,125,0,9)): tuft(m,'cr',f'tf{y}',(x,y),(s_,s_),7,6,3,10,350,z=0,curl=.3)
    m.poly('gr','zp',(6,60,18.6),(.9,0,-.3),(0,1,0),[(-5,-5),(5,-5),(5,5),(-5,5)],1.6,.6); [m.cap('cr',f'zs{i}',(6+q*4,60+w*3.4,19.4-q),(6+q*5.4,60+w*5.4,20-q*1.6),.8,.7,0) for i,(q,w) in enumerate(((1,1),(1,-1),(-1,1),(-1,-1)))]
    # dech ve tvaru fialového plamene, úlomky klik
    P=[(48,92,2),(62,88,4),(76,92,6),(88,86,8)]; m.chain('gl','br',P,[4,6,5,1.6],2); [m.ell('gl',f'bs{i}',p,(1.8,1.8,1.8),None,0) for i,p in enumerate(((70,100,4),(84,98,8),(92,92,2),(64,80,6)))]
    for z in(1,-1): [m.crystal('wh',f'tc{z}{q}',(27,3,z*20+q),(33,1.4,z*20+q*1.2),2,5,.85) for q in(-5,0,5)]
    return m
B2=dict(pagelet=(118,d_pagelet,1.05),tomelin=(119,d_tomelin,1.05),grimoirex=(120,d_grimoirex,.92,dict(yaw=66,yb=50)),cratlet=(121,d_cratlet,1.15),calderon=(122,d_calderon,1.0),magmatitan=(123,magmatitan5,.755,dict(yaw=42)),toastik=(124,d_toastik,1.1),toastron=(125,d_toastron,.94),gramolin=(126,d_gramolin,1.05),operaphon=(127,d_operaphon,.92),pantofel=(128,d_pantofel,1.15),pantoflon=(129,d_pantoflon,1.0),pantozaur=(130,d_pantozaur,.90))
# ======================================================================= truhla
SU=['#8c5cb0','#b07cd0','#d4a4ec','#f0ccfc','#fceaff','#ffffff']
def suckers(m,mat,g,P,r,up=(0,0,1)):
    for i,p in enumerate(P): m.ell(mat,f'{g}{i}',p,(r*(1-i*.07),)*3,None,0)
def d_truhlin():
    m=truhlin(); add(m,bl=(BL,G_)); pat(m,wd=('wood2',4.4,.18),go=('mot',6,.07)); [m.ell('go',f'rv{x}{z}',(x,y,z*25.6 if 0 else z),(1.5,1.5,1.5),None,0) for x,y,z in((14.6,9,-18),(14.6,9,18),(14.6,20,-9),(14.6,20,9))]
    [coin(m,f'cc{i}',p,4.2,r) for i,(p,r) in enumerate((((26,2,-18),(0,0,20)),((18,2,26),(14,0,0)),((-4,26,14),(20,0,20)),((-6,26,-6),(-20,0,10))))]; m.crystal('ge','gm1',(-4,24,2),(-3,33,3),3.4,6,.4); m.crystal('bl','gm2',(23,3,14),(26,9,16),2.4,6,.4); m.chain('go','pl',bez([(-12,20,24),(2,10,29),(10,17,24)],9),[1.3]*10,0)
    for z in(1,-1): m.chain('go',f'hd{z}',bez([(-6,18,z*24),(0,11,z*29),(6,18,z*24)],5),[1.5]*6,0); return m
def d_mimicrown():
    m=mimicrown(); add(m,bl=(BL,G_),su=(SU,{}),fi=(['#3010a0','#6830f0','#a070ff','#d0b0ff','#f0e4ff','#ffffff'],L_)); pat(m,wd=('wood2',6,.18),go=('mot',8,.07),dk=('mot',7,.10))
    for i,a in enumerate((.4,1.3,2.4,-.5,-1.4,-2.5)):
        P=bez([(10*math.cos(a),22,14*math.sin(a)),(34*math.cos(a),26,34*math.sin(a)),(36*math.cos(a+.2),4,38*math.sin(a+.2)),(46*math.cos(a+.2),6,46*math.sin(a+.2))],12); suckers(m,'su',f'su{i}',[tuple(A(*p)+A(-math.sin(a)*4.4,-1.6,math.cos(a)*4.4)) for p in P[4:11]],2.1)
    # vlna mincí kolem a poklad ve víku, řetěz, zlaté pásy s nýty
    rn=np.random.RandomState(4)
    for i in range(18): a=rn.uniform(-1.9,2.6); R1=rn.uniform(40,62); coin(m,f'pc{i}',(R1*math.cos(a),1.6+rn.uniform(0,2.4),R1*math.sin(a)),5,(rn.uniform(-22,22),0,rn.uniform(-22,22)))
    for i,(x,y,rt) in enumerate(((52,30,.3),(60,6,1.2),(48,52,2),(-52,26,.6),(-60,2,1.4),(-46,54,.2),(8,70,1),(26,64,2.2))): c=scr((0,56,0),x,y,-4); m.poly('go',f'fc{i}',c,sdir(math.cos(rt),math.sin(rt)*.6,.5),sdir(-math.sin(rt),math.cos(rt)),[(5*math.cos(t),5*math.sin(t)) for t in np.arange(12)*TAU/12],1.5,.8)
    [m.crystal(c_,f'gg{i}',(-4+i*3,60,-10+i*9),(-4+i*3,73+(i%2)*4,-11+i*10),4,6,.4) for i,c_ in enumerate(('bl','pk'))]; m.chain('go','nk',bez([(18,54,-24),(28,38,-10),(24,34,6),(22,54,22)],12),[1.9,1.3]*6+[1.9],0); gem(m,'pk','nkg',(29,37,-3),3)
    [m.ell('go',f'rv{y}{z}',(23.6,y,z),(1.8,2,2),None,0) for y in(27,48) for z in(-30,-14,14,30)]; flames(m,'fi','of',(-6,60,0),7,22,9,2,(-.1,1,0),1.6); return m
# ======================================================================= maják
def beamc(m,mat,g,p,d,L,r0,r1): d=N(d); m.crystal(mat,g,tuple(A(*p)+d*3),tuple(A(*p)+d*L),r1,12,.02,.2,r0/r1)
def d_beamlet():
    m=beamlet(); add(m,go=(GO,G_),pk=(PK,{}),bk2=(['#8c949c','#b0b8c0','#d4dadf','#eef2f4','#ffffff','#ffffff'],{}),fo=(WH,dict(w=.9))); pat(m,rk=('rock',8,.24),wh=('plate',9,.10)); m.poly('dk','dr',(14.2,10,-1),(0,0,1),(0,1,0),[(-2.6,-5),(2.6,-5),(2.6,2.6),(0,5),(-2.6,2.6)],1.2,.5); [m.poly('gl',f'wi{i}',(8.6,33-i*0,z),(.8,0,-.6),(0,1,0),[(-1.4,-1.8),(1.4,-1.8),(1.4,1.8),(-1.4,1.8)],1,.4) for i,z in enumerate((9.4,))]
    beamc(m,'be','bm',scr((0,45.6,0),0,0,0),sdir(-1,.18,.2),30,3,9); [m.ell('fo',f'fo{i}',(23*math.cos(a),4,22*math.sin(a)),(3.4,1.8,3.4),None,0) for i,a in enumerate(np.arange(9)*TAU/9+.2)]; m.ell('pk','hv',(16,8,16),(3,2,3)); [m.chain('pk',f'hv{i}',[(16,8,16),(16+4*math.cos(a),9,16+4*math.sin(a))],[1.6,.6],0) for i,a in enumerate(np.arange(5)*TAU/5)]; m.chain('dk','fl',[(0,61,0),(0,72,0)],[.8,.8],0); m.blade('re','fl2',(0,70,0),(-11,68,6),3,1,side=(0,1,0)); return m
def d_pharosaur():
    m=pharosaur(); add(m,go=(GO,G_),pk=(PK,{}),wa2=(['#3c8cd4','#70bcf0','#a8e0fc','#dcf6ff','#ffffff','#ffffff'],{}),fo=(WH,dict(w=.9)),gr=(TE,{})); pat(m,rk=('rock',11,.26),wh=('plate',12,.12),re=('plate',12,.12),wa=('scale',5,.18))
    L_c=scr((0,95,0),0,0,0); beamc(m,'be','b1',L_c,sdir(-1,.16,.25),62,5,19); beamc(m,'be','b2',L_c,sdir(1,.20,-.35),58,5,17)
    [m.crystal('wa2',f'sp{i}',tuple(A(*p)+A(-4,4,0)),tuple(A(*p)+A(-13,11,0)),3.4,6,.8) for i,p in enumerate(bez([(24,24,0),(38,26,0),(38,44,0),(38,58,0)],4))]
    # velká vlna, pěna, korály, racek, kotva
    for i,(a,h) in enumerate(((.1,26),(.75,22),(1.4,28),(2.2,24),(-.6,24),(-1.3,20),(2.9,22))): m.blade('wa2',f'wv{i}',(40*math.cos(a),2,37*math.sin(a)),(52*math.cos(a+.24),h,47*math.sin(a+.24)),9,2,side=(-math.sin(a),0,math.cos(a)),curve=5); m.ell('fo',f'wf{i}',(52*math.cos(a+.24),h,47*math.sin(a+.24)),(4,3,4))
    [m.ell('fo',f'fo{i}',(45*math.cos(a),4,41*math.sin(a)),(5,2.6,5),None,1) for i,a in enumerate(np.arange(14)*TAU/14)]
    for i,(x,y,z,c_) in enumerate(((10,30,27,'pk'),(-14,31,24,'gr'),(22,28,-16,'pk'))): [m.chain(c_,f'co{i}{k}',[(x,y,z),(x+4*math.cos(k*2.1),y+7,z+4*math.sin(k*2.1)),(x+6*math.cos(k*2.1),y+12,z+6*math.sin(k*2.1))],[2.2,1.7,1.2],0) for k in range(3)]
    for i,(x,y) in enumerate(((34,40),(-44,48),(46,24))): c=scr((0,60,0),x,y,6); [m.blade('fo',f'gu{i}{q}',c,tuple(A(*c)+A(*sdir(q*11,5+i))),2.4,1.2,side=sdir(0,1)) for q in(1,-1)]
    m.chain('dk','ac',[(13,20,30),(13,8,36)],[1,1],0); m.chain('st','ac2',bez([(6,10,36),(8,3,37),(18,3,37),(20,10,36)],6),[1.4,1.9,2.2,2.3,2.2,1.9,1.4],0); m.chain('go','cl',[(50,38,-8),(54,37,0),(50,38,9)],[1.8,2,1.8],0); return m
# ======================================================================= balon
def d_balloonie():
    m=balloonie(); add(m,bl=(BL,G_),gr=(GR,{})); pat(m,bs=('plate',4,.20),re=('mot',9,.05)); [star(m,'wh',f'st{i}',(20.6*math.cos(a),48,20.6*math.sin(a)),3.4,u=(-math.sin(a),0,math.cos(a)),t=1.4,n=5,inn=.45) for i,a in enumerate((1.5,2.1,-1.0,-1.6))]; ring(m,'bl','bd',(0,38.4,0),18.2,18.2,1.5,22)
    for i,a in enumerate(np.arange(8)*TAU/8+.2): m.poly(('bl','ye','gr','re')[i%4],f'fg{i}',(9.8*math.cos(a),10.4,9.8*math.sin(a)),(-math.sin(a),0,math.cos(a)),(0,-1,0),[(-2.6,0),(2.6,0),(0,4.4)],.9,.4)
    [m.ell('ro',f'sb{i}',(9.6*math.cos(a),4,9.6*math.sin(a)),(2.4,3,2.4)) for i,a in enumerate((.2,1.5,-1.2))]; [m.ell('cl',f'cl{i}',scr((0,40,0),*p,-14),(5,2.6,4)) for i,p in enumerate(((26,-14),(31,-15),(-29,20),(-34,18)))]; return m
def d_zeppelord():
    m=zeppelord(); add(m,go=(GO,G_)); pat(m,pu=('plate',13,.16),bs=('wood2',4,.18),re=('mot',9,.06)); 
    for y in(-1,1): m.chain('go',f'st{y}',[(-38+i*7,62+y*14*math.sqrt(max(0,1-((-38+i*7)/46)**2)),21.4*math.sqrt(max(0,1-((-38+i*7)/46)**2))) for i in range(12)],[.9]*12,0)
    star(m,'go','em',(-4,63,25.4),8.4,u=(1,0,0),t=1.6,n=5,inn=.48); star(m,'re','em2',(-4,63,27),4,u=(1,0,0),t=1.2,n=5,inn=.48)
    # mraky pod lodí, vlajky na laně, lucerny, světlomet
    for i,(x,y,r) in enumerate(((-40,-34,13),(-20,-38,16),(4,-40,17),(26,-37,15),(44,-32,11),(56,-36,8),(-54,-38,8))): m.ell('cl',f'cu{i}',scr((0,50,0),x,y,-26),(r,r*.52,r*.8))
    P=[scr((0,62,0),-46*math.cos(t),30*math.sin(t)+6,-10) for t in np.linspace(.35,2.8,13)]; m.chain('dk','rp',P,[.7]*13,0); [m.poly(('re','ye','wh','go')[i%4],f'fl{i}',tuple(A(*P[i+1])),sdir(1,0),sdir(0,-1),[(-3.4,0),(3.4,0),(0,7)],.9,.4) for i in range(11)]
    [m.chain('dk',f'lt{i}',[(-12+i*11,25,9),(-12+i*11,20,10)],[.6,.6],0) or m.ell('fi',f'lt{i}l',(-12+i*11,17.6,10),(2.6,3,2.6),None,0) for i in range(3)]; [m.ell('go',f'rv{i}',(-18+i*8,37.6,9),(1.3,1.3,1.3),None,0) for i in range(6)]; m.poly('wh','sc',(-34,44,24),(1,.3,0),(0,1,0),[(-10,-3),(8,-3),(14,2),(-6,4)],1,.5) if 0 else None
    flames(m,'fi','th',(-52,62,0),6,18,6,3,(-1,0,0)); return m
# ======================================================================= dort
def sprinkle(m,g,c,r,n,sd=0,mt=('gl','bl','gr','ch'),lo=.15,hi=1.3):
    rn=np.random.RandomState(sd)
    for i in range(n): a=rn.uniform(-1.2,2.9); b=rn.uniform(lo,hi); p=A(c[0]+r[0]*math.cos(b)*math.cos(a),c[1]+r[1]*math.sin(b),c[2]+r[2]*math.cos(b)*math.sin(a)); d=A(rn.uniform(-1,1),rn.uniform(-.4,.4),rn.uniform(-1,1))*1.7; m.cap(mt[i%len(mt)],f'{g}{i}',tuple(p-d),tuple(p+d),1,1,0)
def d_muffink():
    m=muffink(); add(m,go=(GO,G_),wa=(['#8a4c18','#b87830','#dca454','#f4cc88','#fff0c8','#ffffff'],{}),pr=(['#fff0a0','#ffffff','#ffffff','#ffffff','#ffffff','#ffffff'],L_)); pat(m,cc=('mot',4,.10)); sprinkle(m,'s1',(0,26,0),(22,8,21),9,1); sprinkle(m,'s2',(0,36,0),(17,7,16.4),7,2); m.at((-10,50,-7),(0,0,28)); cyl(m,'wa','wf',(-10,44,-7),(-10,66,-7),2.4,2.4,10); [m.chain('cc',f'wf{i}',[(-12.6,48+i*5,-7),(-10,50+i*5,-4.4),(-7.6,52+i*5,-7)],[.7,.7,.7],0) for i in range(3)]; m.home()
    m.chain('cc','dr',[(13,38,12),(16,33,14),(15,29,15)],[1.8,2,1.4],0); [spark(m,'pr',f'sp{i}',scr((0,40,0),*p,4),3.4) for i,p in enumerate(((24,20),(-24,26),(20,-8)))]; return m
def d_gateaugre():
    m=gateaugre(); add(m,go=(GO,G_),pr=(['#ffd040','#fff0a0','#ffffff','#ffffff','#ffffff','#ffffff'],L_),pu=(PU,G_)); pat(m,ca=('mot',4,.15),cc=('mot',5,.12)); sprinkle(m,'s1',(0,42,0),(33,5,33),14,1,lo=.3,hi=1); sprinkle(m,'s2',(0,70,0),(25,5,25),11,2,lo=.3,hi=1); 
    for y,r,n in((24,32.4,20),(57,24.4,16),(80,16.4,12)): dots(m,'go' if y!=57 else 'ch',f'dt{y}',(0,y,0),r,n,1.5,.1)
    [m.chain('cr',f'ga{i}',bez([(32.4*math.cos(a),38,32.4*math.sin(a)),(33.4*math.cos(a+.16),31,33.4*math.sin(a+.16)),(32.4*math.cos(a+.32),38,32.4*math.sin(a+.32))],4),[1.2]*5,0) for i,a in enumerate(np.arange(20)*TAU/20)]
    # velké plameny svíček, koruna cukroví kolem, létající třešně
    [flames(m,'gl',f'cf{i}',(9*math.cos(a),105,9*math.sin(a)),3,15,3,i,(0,1,0)) for i,a in enumerate(np.arange(5)*TAU/5+.3)]
    for i,a in enumerate(np.linspace(-.35,3.5,10)):
        c=scr((0,64,0),58*math.cos(a),52*math.sin(a),-24); k=i%3
        if k==0: m.ell('ch',f'fr{i}',c,(5,5,5)); m.chain('gr',f'fr{i}s',[tuple(A(*c)+A(0,4,0)),tuple(A(*c)+A(-2,10,0))],[.8,.7],0)
        elif k==1: u,v=sdir(1,0),sdir(0,1); m.poly('pu',f'fr{i}',c,u,v,[(6*math.cos(t),6*math.sin(t)) for t in np.arange(14)*TAU/14],2,1.2); m.chain('wh',f'fr{i}s',[tuple(A(*c)+A(*sdir(r_*math.cos(t),r_*math.sin(t),2.4))) for r_,t in((4.6,0),(4,1.2),(3.2,2.4),(2.4,3.6),(1.4,4.8),(.4,6))],[.8]*6,0)
        else: star(m,'pr',f'fr{i}',c,6,u=sdir(1,0),t=1.6,n=5,inn=.5)
    return m
# ======================================================================= sněžítko
def d_flurriball():
    m=flurriball(); add(m,pr=(['#a8d8ff','#e0f4ff','#ffffff','#ffffff','#ffffff','#ffffff'],L_)); pat(m,wd=('wood2',4,.18),re=('fur',2.4,.14),wh=('fur',2.2,.08)); [m.crystal('gr',f't{i}',(9-i*0,19+i*4,-9),(9,27+i*4,-9),5-i*1.3,7,.95) for i in range(3)]; ring(m,'re','sc',(0,14,0),16,16,2.6,18); m.blade('re','sc2',(8,13,14),(12,2,22),3.4,1.6,side=(1,0,0)); dots(m,'wh','bd',(0,3.4,0),18.4,14,1); [star(m,'pr',f'fl{i}',scr((0,34,0),*p,0),5,u=sdir(1,0),t=1.1,n=6,inn=.3) for i,p in enumerate(((28,14),(-28,18),(26,-10),(-24,-6)))]; return m
def d_globelisk():
    m=globelisk(); add(m,pr=(['#a8d8ff','#e0f4ff','#ffffff','#ffffff','#ffffff','#ffffff'],L_),au=(['#18a088','#40e0b0','#90fcd8','#d0fff0','#ffffff','#ffffff'],L_),av=(['#7038d0','#a870ff','#d0a8ff','#ecd8ff','#ffffff','#ffffff'],L_),pi=(['#14443c','#1c6450','#2c8868','#50ac84','#8cd0a8','#ccf0d8'],{})); pat(m,wd=('wood2',5,.18),go=('mot',7,.07))
    # polární záře kolem dokola
    for k,(mt,R0,dy) in enumerate((('au',58,0),('av',52,3),('pr',47,5))): m.chain(mt,f'ar{k}',[scr((0,60,0),R0*math.cos(a),(R0-6)*math.sin(a)+4*math.sin(a*5+k),-30) for a in np.linspace(-.35,3.5,28)],[2.6-k*.5+1.2*math.sin(i*1.1) for i in range(28)],1)
    [m.crystal('ic',f'ik{i}',(29*math.cos(a),20,29*math.sin(a)),(41*math.cos(a),30+(i%2)*8,41*math.sin(a)),4.4,6,.75) for i,a in enumerate(np.arange(9)*TAU/9+.4)]; [star(m,'go',f'bs{i}',(31.6*math.cos(a),16,31.6*math.sin(a)),3.4,u=(-math.sin(a),0,math.cos(a)),t=1.3,n=6,inn=.4) for i,a in enumerate(np.arange(10)*TAU/10+.1)]
    m.poly('gl','win',(31.4,48.6,-17),(0,0,1),(0,1,0),[(-1.4,-1.8),(1.4,-1.8),(1.4,1.8),(-1.4,1.8)],1.4,.3); m.ell('wh','rf',(26,57,-20),(6,2.4,6)); m.ell('wh','sm',(24,66,-22),(2.4,2,2.4)); m.ell('wh','sm2',(23,70,-23),(3,2.4,3)); [star(m,'pr',f'fl{i}',scr((0,60,0),*p,-6),4.6,u=sdir(1,0),t=1,n=6,inn=.3) for i,p in enumerate(((60,20),(-58,26),(54,-20),(-52,-16),(40,52),(-36,54)))]
    ring(m,'go','rm',(0,97,0),6,6,2,12) if 0 else None; return m
# ======================================================================= prostěradlo
def d_sheetle():
    m=sheetle(); add(m,go=(GO,G_)); pat(m,wh=('cloth',10,.13)); [m.chain('dk',f'st{i}{k}',[(17.8*math.cos(a)-1.2*math.sin(a)*q,30+i%3*6-4+w,17.6*math.sin(a)+1.2*math.cos(a)*q),(18.8*math.cos(a)-1.2*math.sin(a)*q*1.6,30+i%3*6-4+w*1.5,18.6*math.sin(a)+1.2*math.cos(a)*q*1.6)],[.6,.6],0) for i,a in enumerate((1.25,2.2,-1.3)) for k,(q,w) in enumerate(((3,3),(-3,3),(3,-3),(-3,-3)))]
    m.chain('bl','hm',[(20*math.cos(a),6+(i%2)*4,19*math.sin(a)) for i,a in enumerate(np.arange(21)*TAU/20)],[.8]*21,0); [flames(m,'gl',f'w{i}',scr((0,30,0),*p,-6),3,9,2.4,i,(0,1,0)) for i,p in enumerate(((26,14),(-26,20)))]; m.ell('go','bl',(16,22,8),(2.4,2.6,2.4)); return m
def d_phantasheet():
    m=phantasheet(); add(m,mo=(['#c8b060','#e8d488','#fcf0b8','#fffce4','#ffffff','#ffffff'],dict(b=.15)),st=(ST,G_)); pat(m,wh=('cloth',11,.15),mo=('mot',9,.10))
    # měsíc za zády, bludičky, řetěz s koulí
    c=scr((0,74,0),4,8,-40); m.poly('mo','mn',c,sdir(1,0),sdir(0,1),[(56*math.cos(t),56*math.sin(t)) for t in np.arange(40)*TAU/40],1.4,1)
    for i,(x,y,k) in enumerate(((58,10,1.1),(52,-28,.9),(-56,-10,1),(-48,-38,.8),(40,56,.9),(-40,54,.9))): p=scr((0,66,0),x,y,-8); m.ell('gl',f'wp{i}',p,(4*k,4.4*k,4*k)); flames(m,'gl',f'wq{i}',tuple(A(*p)+A(0,2,0)),3,13*k,3*k,i,(0,1,0))
    m.chain('st','ch',bez([(20,46,20),(34,26,30),(40,10,34)],8),[1.9,1.2]*4+[1.9],0); m.ell('st','bl',(44,8,36),(8,8,8)); [m.crystal('st',f'bs{i}',(44+7*d[0],8+7*d[1],36+7*d[2]),(44+12*d[0],8+12*d[1],36+12*d[2]),2,5,.8) for i,d in enumerate(((1,.3,0),(0,1,.2),(0,.2,1),(-.7,.6,.4),(.6,.6,.6)))]
    m.chain('bl','hm',[(38*math.cos(a+.15),9+(i%3)*6,37*math.sin(a+.15)) for i,a in enumerate(np.arange(29)*TAU/28)],[1]*29,0) if 0 else None; ring(m,'go','nk',(0,68,0),24,23,1.7,20); [m.ell('go',f'nb{i}',(24.6*math.cos(a),66,23.6*math.sin(a)),(2,2.4,2),None,0) for i,a in enumerate(np.arange(10)*TAU/10+.3)]; m.ell('gl','cg',(9,109,3),(2.4,3,2.6),None,0); return m
# ======================================================================= origami
def crane(m,g,c,s,mats_=('pa','wh','go')):
    f=lambda a,b,d=0:tuple(A(*c)+A(*sdir(a*s,b*s,d*s))); tri(m,mats_[0],g+'w',f(-3,0),f(5,0),f(4,11,-2),.7); tri(m,mats_[1],g+'v',f(-3,0,1),f(3,0,1),f(-1,10,2),.7); tri(m,mats_[0],g+'n',f(-3,0),f(-1,-2),f(-10,6),.7); tri(m,mats_[1],g+'t',f(4,0),f(3,-2),f(11,5),.7); tri(m,mats_[2],g+'b',f(-10,6),f(-9,4),f(-13,3),.6)
def d_foldle():
    m=foldle(); add(m,cr=(['#7c2440','#a83c58','#cc5c70','#e07c88','#f0a0a0','#fcc8c0'],{}),pr=(['#ffd040','#fff0a0','#ffffff','#ffffff','#ffffff','#ffffff'],L_)); pat(m,pa=('plate',7,.10)); 
    for z in(1,-1): m.chain('cr',f'fw{z}',[(2,23,z*4),(-6,50,z*23.6)],[.6,.5],0); m.chain('cr',f'fn{z}',[(7,18,z*4.4),(24,49,.6*z)],[.6,.5],0); [m.ell('go',f'dt{z}{i}',(-5+i*2.4-1,30+i*6,z*(7+i*5)+z),(1.3,1.3,1.3),None,0) for i in range(3)]
    crane(m,'c1',scr((0,30,0),34,20,0),.95); crane(m,'c2',scr((0,30,0),-34,26,0),.85,('go','wh','pa')); return m
def d_originor():
    m=originor(); add(m,cr=(['#7c2440','#a83c58','#cc5c70','#e07c88','#f0a0a0','#fcc8c0'],{}),pr=(['#ffd040','#fff0a0','#ffffff','#ffffff','#ffffff','#ffffff'],L_),nv=(['#141c4c','#243478','#3c58a8','#6484d0','#9cb4ec','#d8e4fc'],{})); pat(m,pu=('scale',7,.16),wh=('plate',12,.08),nv=('scale',7,.20,'go') if 0 else ('scale',7,.20))
    # vějíř skládaných per za zády
    for i,a in enumerate(np.linspace(-.30,3.44,11)):
        o=A(*scr((-6,52,0),0,0,-24)); L=62 if i%2 else 70; f=lambda r_,t,d=0:tuple(o+A(*sdir(r_*math.cos(t),r_*math.sin(t)*.98,d))); w=.13
        tri(m,'nv' if i%2 else 'pu',f'pf{i}',f(10,a-w*2),f(L,a-w*.55),f(L+4,a+.02),1); tri(m,'pa' if i%2 else 'wh',f'pg{i}',f(10,a+w*2),f(L,a+w*.55),f(L+4,a+.02),1); tri(m,'go',f'ph{i}',f(L-15,a-w*.4,1.2),f(L-15,a+w*.4,1.2),f(L-3,a,1.2),1); m.ell('go',f'pi{i}',f(L+5,a),(2.2,2.2,2.2),None,0)
    for i,(x,y,s_) in enumerate(((66,-28,1.1),(-64,-16,1.1),(-50,40,.95))): crane(m,f'c{i}',scr((0,52,0),x,y,6),s_,(('pa','wh','go'),('go','wh','pa'),('wh','pa','go'))[i])
    for z in(1,-1): m.chain('cr',f'nf{z}',[(15,48,z*9),(37,97,z*.8)],[.8,.6],0)
    [tri(m,'go',f'cw{i}',(31-i*4,104-i*1.4,2.4),(31-i*4,104-i*1.4,-2.4),(24-i*7,120-i*3,0),1.2) for i in range(3)]; return m
B3=dict(truhlin=(131,d_truhlin,1.1),mimicrown=(132,d_mimicrown,.95),beamlet=(133,d_beamlet,1.08),pharosaur=(134,d_pharosaur,.96),balloonie=(135,d_balloonie,1.0),zeppelord=(136,d_zeppelord,1.0),muffink=(137,d_muffink,1.05),gateaugre=(138,d_gateaugre,.92),flurriball=(139,d_flurriball,1.0),globelisk=(140,d_globelisk,.96,dict(yaw=58,yb=44)),sheetle=(141,d_sheetle,1.05),phantasheet=(142,d_phantasheet,.865),foldle=(143,d_foldle,1.05),originor=(144,d_originor,.98))
# ======================================================================= legendy
def panel(m,g,c,w,h,mats_,d=0):
    """okno chyby v rovině obrazovky"""
    u,v=sdir(1,0),sdir(0,1); m.poly(mats_[0],g,c,u,v,[(-w,-h),(w,-h),(w,h),(-w,h)],1.2,.3); q=tuple(A(*c)+A(*sdir(0,h-2.4,1.4))); m.poly(mats_[1],g+'t',q,u,v,[(-w+1,-2),(w-1,-2),(w-1,2),(-w+1,2)],.8,.2); m.poly(mats_[2],g+'x',tuple(A(*q)+A(*sdir(w-3.4,0,.8))),u,v,[(-1.3,-1.3),(1.3,-1.3),(1.3,1.3),(-1.3,1.3)],.7,.2)
    [m.poly('bk',g+f'l{i}',tuple(A(*c)+A(*sdir(-1-(i%2)*1.6,h-7.6-i*3.6,1.3))),u,v,[(-w*.62,-.8),(w*.62,-.8),(w*.62,.8),(-w*.62,.8)],.6,.2) for i in range(max(1,int((h*2-9)/3.6)))]
def d_errorix():
    m=errorix(); add(m,gy=(['#3c4058','#6c7494','#a0a8c4','#d0d6e6','#f4f6fc','#ffffff'],{}),bz=(['#1c1c80','#3838d0','#6c70ff','#a8acff','#e0e2ff','#ffffff'],L_)); pat(m,bk=('plate',7,.30))
    for i,(x,y,w,h,mt) in enumerate(((58,34,15,11,('gy','bz','mg')),(-58,18,14,10,('gy','mg','cy')),(56,-14,13,9,('gy','cy','mg')),(-50,54,12,8,('gy','bz','mg')),(-60,-26,12,8,('gy','mg','cy')))): panel(m,f'pn{i}',scr((0,64,0),x,y,-14 if i%2 else 8),w,h,mt)
    # rozpadlý kruh z kostek a svislé proužky obrazu
    for i,a in enumerate(np.linspace(0,TAU,29)[:-1]):
        if i%7==3: continue
        k=(3.6,2.6,4.4,2)[i%4]; box(m,('mg','cy','bk','wh','gr')[i%5],f'hr{i}',scr((0,64,0),52*math.cos(a)+(i%3)*2,58*math.sin(a),-34),(k,k*.7,k),u=sdir(1,0),e=.5)
    for i in range(7): y=8+i*17; m.poly(('cy','mg')[i%2],f'sl{i}',scr((0,y,0),(-1)**i*(20+i*2),0,18-i*2),sdir(1,0),sdir(0,1),[(-11,-.9),(11,-.9),(11,.9),(-11,.9)],.7,.2)
    e=dict(R='#ff3060',W='#ffffff'); return m
def d_amalgon():
    m=amalgon(); add(m,su=(['#d07808','#f8a818','#ffd048','#fff090','#ffffff','#ffffff'],L_),mo=(['#5838b0','#8860e8','#b898ff','#e0d0ff','#ffffff','#ffffff'],L_),th=(['#c01070','#ff40a8','#ff90d0','#ffd0ec','#ffffff','#ffffff'],L_)); pat(m,li=('scale',6,.13),dk=('scale',6,.18)); c0=A(*scr((0,82,0),0,0,-34))
    f=lambda r_,t,d=0:tuple(c0+A(*sdir(r_*math.cos(t),r_*math.sin(t),d)))
    # za zády půl slunce, půl měsíce
    for i,t in enumerate(np.linspace(-math.pi/2,math.pi/2,9)): m.poly('su' if i%2==0 else 'go',f'sr{i}',f(48,t),sdir(-math.sin(t),math.cos(t)),sdir(math.cos(t),math.sin(t)),[(-6,-8),(6,-8),(0,16 if i%2==0 else 9)],1.4,.8)
    m.chain('su','sn',[f(42,t) for t in np.linspace(-math.pi/2,math.pi/2,17)],[2.8]*17,0); m.chain('mo','mn',[f(42,t) for t in np.linspace(math.pi/2,math.pi*1.5,17)],[1+4.6*math.sin(math.pi*i/16) for i in range(17)],0)
    for i,t in enumerate(np.linspace(math.pi/2+.25,math.pi*1.5-.25,7)): spark(m,'mo',f'ms{i}',f(56+(i%2)*6,t),5 if i%2 else 3.6)
    for R0 in(35,30): m.chain('cy' if R0==35 else 'co',f'in{R0}',[f(R0,t,2) for t in np.linspace(0,TAU,31)],[1.1]*31,0)
    # stehy podél švu a obíhající půlky
    for i in range(9): y=48+i*5.6; x=19.6-abs(i-5)*.5 if y<92 else 19-abs(y-106)*.3; [m.cap('th',f'sw{i}{q}',(x,y-1.2,-3.2*q),(x+.6,y+1.2,3.2*q),.8,.8,0) for q in((1,) if i%2 else (-1,))]
    for i,(x,y) in enumerate(((64,-34),(-60,-38),(30,62),(-34,60))): p=scr((0,78,0),x,y,0); k=5 if i<2 else 4; m.ell('li',f'or{i}a',tuple(A(*p)+A(*sdir(k*.35,0))),(k*.8,k,k)); m.ell('dk',f'or{i}b',tuple(A(*p)-A(*sdir(k*.35,0))),(k*.8,k,k)); m.chain('go',f'or{i}r',[tuple(A(*p)+A(*sdir(k*1.7*math.cos(t),k*.6*math.sin(t),k*1.4*math.sin(t)))) for t in np.linspace(0,TAU,13)],[.7]*13,0)
    return m
def d_hoardrake():
    m=hoardrake(); add(m,ge=(TE,G_),pr=(['#ffd040','#fff0a0','#ffffff','#ffffff','#ffffff','#ffffff'],L_)); pat(m,sc=('scale',6,.18),wd=('wood',4,.18),re=('mot',8,.07),st=('mot',6,.06)); rn=np.random.RandomState(7)
    # hora pokladů pod drakem
    m.ell('go','hill',(-14,3,0),(60,9,50)); m.mats['go']['pat']=('scale',5.4,.20)
    for i in range(34): a=rn.uniform(-2.0,2.9); R1=rn.uniform(.62,1.02); coin(m,f'pc{i}',(-14+60*R1*math.cos(a),3+7*math.sqrt(max(0,1.06-R1*R1)),50*R1*math.sin(a)),rn.uniform(4.4,6),(rn.uniform(-30,30),0,rn.uniform(-30,30)),'go' if i%6 else 'st')
    # pohár, korunka, drahokamy, kniha, kostka, klíč
    lathe(m,'go','gb',[(5,4),(2,8),(2,14),(7,19),(8.4,27)],o=(34,2,26)); m.ell('re','gb2',(34,28,26),(7,1.4,7),None,0); ring(m,'go','kr',(40,11,-14),7.6,7.6,2,14); [m.crystal('go',f'kr{i}',(40+7.6*math.cos(a),11,-14+7.6*math.sin(a)),(40+8.6*math.cos(a),21,-14+8.6*math.sin(a)),2.2,5,.7) for i,a in enumerate(np.arange(6)*TAU/6)]
    for i,(p,mt,h) in enumerate((((10,10,40),'ge',12),((24,9,42),'pu',10),((-30,10,38),'re',12),((46,6,8),'bl',10),((-52,8,22),'ge',10))): m.crystal(mt,f'gm{i}',p,(p[0]+3,p[1]+h,p[2]+2),4.6,6,.4)
    m.at((-10,14,40),(10,30,-14)); box(m,'re','bk',(-10,14,40),(9,3,7),e=.8); box(m,'wh','bk2',(-9,14,40),(8.6,2,6.4),e=.4); m.home()
    # řetízky, visačka ZTRACENO, medaile, šála na krku, jiskry
    m.chain('go','nc',bez([(12,84,-14),(26,72,0),(12,84,15)],8),[1.6,1.1]*4+[1.6],0); m.poly('wh','tg',(24,72,4),(-.3,0,1),(0,1,0),[(-6,-4),(6,-4),(6,4),(-6,4)],1.2,.5); [m.poly('re',f'tg{i}',(25.4,72,1+i*3),(-.3,0,1),(0,1,0),[(-.8,-2),(.8,-2),(.8,2),(-.8,2)],.6,.2) for i in range(3)]
    ring(m,'re','sf',(4,88,0),13.6,13,3.4,16,ty=2); m.blade('wh','sf2',(-6,88,10),(-20,66,24),5,2.4,side=(0,.2,1)); [spark(m,'pr',f'sp{i}',scr((0,40,0),*p,10),4.6) for i,p in enumerate(((44,-22),(-46,-20),(58,2),(-30,-30),(20,-26)))]; return m
def d_nebuwhale():
    m=nebuwhale(); add(m,go=(GO,G_),dp=(['#0a0c2c','#14184c','#202878','#3040a0','#5068cc','#8ca4f0'],{}),pr=(['#a8d8ff','#e0f4ff','#ffffff','#ffffff','#ffffff','#ffffff'],L_),pk=(['#c02890','#f060c0','#ff9cdc','#ffd0f0','#ffffff','#ffffff'],L_)); pat(m,sk=[('star',7.4,1.5,'pr'),('mot',16,.16)],be=('stripe',6.4,.62,'bg') if 0 else ('mot',9,.08))
    # prstenec jako Saturn, spirální galaxie, planetky
    for k,(R0,mt,r) in enumerate(((66,'go',1.8),(61,'ga',2.6),(56,'cy',1.4))): P=[(6+R0*.98*math.cos(t),62+12*math.sin(t+.5)-6*math.cos(t),R0*.78*math.sin(t)) for t in np.linspace(0,TAU,45)]; m.chain(mt,f'rn{k}',P,[r]*45,0)
    c=scr((-6,64,0),46,44,-20); [m.chain('pk' if q else 'cy',f'gx{q}',[tuple(A(*c)+A(*sdir((3+t*4.6)*math.cos(t+q*math.pi),(3+t*4.6)*.62*math.sin(t+q*math.pi)))) for t in np.linspace(0,3.6,14)],list(np.linspace(3,.6,14)),0) for q in(0,1)]; m.ell('pr','gxc',c,(3.6,3,3.6),None,0)
    for i,(x,y,r,mt) in enumerate(((-66,34,6,'pk'),(-60,-24,4.4,'cy'),(70,2,5,'go'),(-34,56,4,'gl'))): p=scr((0,62,0),x,y,-6); m.ell(mt,f'pl{i}',p,(r,r,r)); i%2==0 and m.chain('pr',f'pr{i}',[tuple(A(*p)+A(*sdir(r*1.8*math.cos(t),r*.5*math.sin(t)+r*.3*math.cos(t),r*1.5*math.sin(t)))) for t in np.linspace(0,TAU,17)],[.8]*17,0)
    [m.ell('ga',f'nb{i}',scr((0,50,0),x,y,-18),(r*1.3,r*.7,r)) for i,(x,y,r) in enumerate(((-44,-26,9),(-30,-32,10),(40,-30,11),(56,-24,8)))]; [spark(m,'pr' if i%2 else 'gl',f'st{i}',scr((0,62,0),*p,0),4.4) for i,p in enumerate(((-72,12),(72,26),(20,62),(-52,58),(60,-38),(-74,-10)))]
    [m.crystal('cy',f'dr{i}',(-10-i*9,90-i*2.6,0),(-18-i*10,100-i*2.4,0),3.4-i*.4,6,.8) for i in range(4)]; return m
def d_thundrum():
    m=thundrum(); add(m,wh=(WH,{}),bz=(['#1c5cc0','#40a0f0','#90dcff','#e0f8ff','#ffffff','#ffffff'],L_),gr=(TE,{})); pat(m,pu=('mot',10,.12),re=('wood2',4,.14),cl=('mot',12,.10),go=('mot',7,.06))
    # velký kruh bubnů v rovině obrazovky + blesky
    c0=A(*scr((0,72,0),0,0,-32)); f=lambda r_,t,d=0:tuple(c0+A(*sdir(r_*math.cos(t),r_*math.sin(t),d))); m.chain('go','bg',[f(56,t) for t in np.linspace(-.6,math.pi+.6,31)],[2.2]*31,0)
    for i,t in enumerate(np.linspace(-.5,math.pi+.5,9)): cyl(m,'re',f'bd{i}',f(56,t,-5),f(56,t,5),10.4,10.4,16); m.poly('sk',f'bd{i}s',f(56,t,5.6),sdir(1,0),sdir(0,1),[(8.4*math.cos(a),8.4*math.sin(a)) for a in np.arange(16)*TAU/16],1,.5); m.poly('bo',f'bd{i}z',f(56,t,7),sdir(1,0),sdir(0,1),[(1.4,6),(-4,-.8),(-.4,-.8),(-1.4,-6),(4,1),(.4,1)],.7,.3); [m.ell('go',f'bd{i}n{k}',tuple(A(*f(56,t,4))+A(*sdir(9.6*math.cos(a),9.6*math.sin(a)))),(1,1,1),None,0) for k,a in enumerate(np.arange(8)*TAU/8)]
    for i,L_x in enumerate(([(66,40),(80,26),(74,14),(90,-4)],[(-66,40),(-82,24),(-74,10),(-88,-8)],[(24,-52),(34,-66),(28,-74)],[(-20,-50),(-30,-64),(-26,-74)],[(46,-38),(62,-50),(58,-64)],[(-44,-36),(-60,-48),(-56,-66)])): bolt(m,'bo' if i%2 else 'bz',f'bl{i}',(0,72,0),L_x,2.8 if i<2 else 2.2,i,-10 if i<2 else 10)
    # pás, šerpa, náramky s ostny, vousy z blesku, vlající stuha
    ring(m,'go','bt',(0,38,0),21.4,20.4,2.8,20); m.ell('re','btg',(21.6,38,0),(3,5,5),None,0); m.poly('bo','btz',(24.6,38,0),(0,0,1),(0,1,0),[(1,4),(-2.6,-.6),(0,-.6),(-1,-4),(2.6,.6),(0,.6)],.7,.3); [m.blade('wh',f'ap{i}',(16-abs(z)*.3,38,z),(22-abs(z)*.4,18,z*1.3),6,1.6,side=(0,0,1)) for i,z in enumerate((-12,-4,4,12))]
    for z in(1,-1): [m.crystal('go',f'sp{z}{i}',(-2+i*5,84,z*27),(-6+i*7,97-abs(i-1)*4,z*(34+i)),3,6,.8) for i in range(3)]; P=bez([(-8,86,z*16),(-34,100,z*40),(-26,124,z*62),(-44,130,z*70)],8); m.chain('gr',f'rb{z}',P,[2,3.4,4.4,5,5,4.6,3.6,2.4,1],1)
    [m.crystal('bo',f'be{i}',(17,86-abs(z)*.3,z),(21,76-abs(z)*-.4,z*1.3),2.2,5,.8) for i,z in enumerate((-7,-3,3,7))]; return m
def d_milmo():
    m=milmo(); add(m,pr=(['#ffd040','#fff0a0','#ffffff','#ffffff','#ffffff','#ffffff'],L_),bz=(['#1c8cc0','#58c8f0','#a8ecff','#e8fcff','#ffffff','#ffffff'],L_),fg=(['#c08050','#e0b080','#f4d8b0','#fff0d4','#ffffff','#ffffff'],{})); pat(m,fu=('fur',2.3,.10),mi=('mot',5,.10))
    c0=A(*scr((0,46,0),0,0,-22)); f=lambda r_,t,d=0:tuple(c0+A(*sdir(r_*math.cos(t),r_*math.sin(t),d))); m.chain('bz','h1',[f(50,t) for t in np.linspace(0,TAU,41)],[1.5]*41,0)
    # osmnáct světel: každý typ jeden
    T18=['#a8a078','#f08030','#6890f0','#f8d030','#78c850','#98d8d8','#c03028','#a040a0','#e0c068','#a890f0','#f85888','#a8b820','#b8a038','#705898','#7038f8','#b8b8d0','#ee99ac','#4c60c0']
    for i,c in enumerate(T18): h=hx(c); L=['#%02x%02x%02x'%tuple(int(v*k+255*q) for v in h) for k,q in((.55,0),(.8,0),(1,0),(.65,.35),(.35,.65),(.1,.9))]; m.mat(f't{i}',L,w=1.4,b=.2,glow=1); t=math.pi/2+i*TAU/18; m.ell(f't{i}',f'or{i}',f(50,t,1),(3.6,3.6,3.6),None,0)
    [m.crystal('bz',f'ry{i}',f(57,t),f(64 if i%2 else 70,t),2,5,.8) for i,t in enumerate(np.arange(12)*TAU/12+.26)]; tuft(m,'fg','b',(8,33),(8,5),5,7,3,200,340,z=0,curl=.3); [m.poly('mi',f'mk{z}',(1,55,z*17.4),(1,0,0),(0,1,0),[(-4,0),(0,4),(4,0),(0,-4)],20,.3,mode=1) for z in(1,-1)]
    [spark(m,'pr',f'sp{i}',scr((0,46,0),*p,6),4) for i,p in enumerate(((26,30),(-30,26),(30,-20),(-28,-24)))]; m.ell('pk','bt',(20,31,18.6),(3.4,3.4,1.4)); [m.ell('go',f'bt{q}',(21+q,31,20.2),(.8,.8,.6),None,0) for q in(-1,1)]; return m
# ======================================================================= medvědi, můra, draci, kaktusy, sváteční
FB=dict(fu=('fur',2.5,.17),cr=('fur',2.5,.11))
def d_cubrawl():
    m=new3.cubrawl(); pat(m,**FB); pat(m,wr=('wood2',2.6,.16)); m.poly('wr','bp',(17,51,7),(-.5,.1,.85),(.2,1,.1),[(-4,-1.6),(4,-1.6),(4,1.6),(-4,1.6)],1.2,.4); star(m,'go','bd',(17.6,49,0),3.4,u=(0,0,1),t=1.4,n=5,inn=.5); [m.ell('st',f'dr{i}',p,(1.6,2.2,1.6),None,0) for i,p in enumerate(((2,60,16),(-6,56,18)))]; [m.cap('cr',f'cl{z}',(6,38+(0 if z>0 else 0),z*14.6),(12,37,z*16),.6,.6,0) for z in(1,-1)]; return m
def d_grizzlam():
    m=new3.grizzlam(); pat(m,**FB); pat(m,wr=('wood2',2.6,.16),st=('mot',6,.08)); add(m,mn=(['#241a2a','#3c2a34','#5c4044','#7c5850','#a07c68','#ccac8c'],{})); pat(m,mn=('fur',2.5,.16)); tuft(m,'mn','body',(-2,54),(18,14),8,8,4.4,60,200,z=0,curl=.5); m.chain('go','ch',bez([(14,50,-12),(20,42,0),(14,50,13)],7),[1.3,.9]*4,0); m.poly('go','md',(21,40,1),(0,0,1),(0,1,0),[(4.4*math.cos(a),4.4*math.sin(a)) for a in np.arange(12)*TAU/12],1.4,.6); [m.chain('cr',f'sc{i}',[(16-i*.5,34-i*4,8),(17-i*.5,32-i*4,13)],[.8,.8],0) for i in range(2)]; return m
def d_ursamaul():
    m=new3.ursamaul(); storm.BACK[0] and mats(m,re=(['#4c0c1c','#741828','#9c2434','#bc3440','#d44c50','#ec8074'],dict(pat=('cloth',8,.14),t=(.24,.42,.60,.78,.94)))); pat(m,**FB); pat(m,mn=('fur',2.8,.18),st=('plate',10,.16),go=('mot',6,.06)); add(m,re=(RD,{}),bz=(['#a83808','#f07818','#ffb038','#ffe07a','#fff8d0','#ffffff'],L_),dk=(DK,G_))
    # rozbitá zem a kruh energie, drátěné obojky, plášť, runy na rukavicích
    c0=A(*scr((0,62,0),0,0,-34)); f=lambda r_,t,d=0:tuple(c0+A(*sdir(r_*math.cos(t),r_*math.sin(t),d)))
    for i,t in enumerate(np.linspace(-.35,math.pi+.35,15)): m.crystal('bz' if i%2 else 'go',f'au{i}',f(50,t),f(66 if i%2 else 58,t+.04),4.4,5,.85)
    m.chain('bz','ar',[f(48,t) for t in np.linspace(-.5,math.pi+.5,25)],[1.6]*25,0); [m.rock('st',f'rk{i}',(p[0],4,p[1]),(7,5,7),i+3) for i,p in enumerate(((36,-30),(-30,-34),(-34,30),(10,44)))]
    [m.blade('re',f'cp{i}',(-20,82,z),(-34-abs(z)*.2,22,z*1.7),11,2,side=(0,0,1)) for i,z in enumerate((-18,-6,6,18))]; m.chain('dk','cl',bez([(14,80,-20),(28,72,0),(14,80,21)],10),[2.4,1.7]*5+[2.4],0); m.ell('go','clm',(25,73,0),(4,5.4,5.4)); star(m,'ho','cls',(28.6,73,0),3.6,u=(0,0,1),t=1.4,n=5,inn=.5); ring(m,'go','bl',(-3,26,0),20,19,2.8,18); m.ell('ho','blg',(17,26,0),(3.4,5,5),None,0)
    for z in(1,-1): y,zz,fx=(42,33,34) if z>0 else (66,31,38); [m.poly('ho',f'ru{z}{i}',(fx+2+i*6,y+11.4-i,z*zz),(1,0,0),(0,0,1),[(-1.8,-3),(1.8,0),(-1.8,3)],1.6,.3) for i in range(2)]; [m.crystal('st',f'es{z}{i}',(8,58+i*4,z*36),(0,62+i*5,z*46),2.8,6,.8) for i in range(2)]
    return m
def d_larvini():
    m=new3.larvini(); pat(m,bd=('fur',2.4,.13),fl=('fur',2.2,.10),gr=('mot',4,.12)); [spark(m,'ye',f's{i}',scr((0,26,0),*p,0),3.6) for i,p in enumerate(((30,18),(-30,24),(24,34)))]; [m.poly('w2',f'hh{i}{z}',(x,y+4,z*r*.8),(1,0,0),(0,1,z*-.6),[(0,-2.4),(2.4,1),(1.2,2.4),(0,1.4),(-1.2,2.4),(-2.4,1)],14,.3,mode=1) for i,(x,y,r) in enumerate(((-17,8,7.4),(3,12,9.4))) for z in(1,-1)]; return m
def d_cocoluna():
    m=new3.cocoluna(); pat(m,sl=('fur',2.4,.13,None,(.2,-.25,1)),ye=('mot',6,.10)); add(m,pr=(['#ffd040','#fff0a0','#ffffff','#ffffff','#ffffff','#ffffff'],L_)); c0=A(*scr((0,44,0),0,0,-22)); m.chain('bd','hr',[tuple(c0+A(*sdir(40*math.cos(t),42*math.sin(t)))) for t in np.linspace(-.6,math.pi*.75,20)],[.9]*20,0)
    for i,t in enumerate(np.linspace(-.6,math.pi*.75,7)): p=tuple(c0+A(*sdir(40*math.cos(t),42*math.sin(t)))); m.poly('ye',f'ph{i}',p,sdir(1,0),sdir(0,1),[(a*.42,b*.42) for a,b in new3.moon(8+i%3)],1.4,.5)
    [m.chain('w2',f'th{i}',bez([(16*math.cos(a),y,16*math.sin(a)),(24*math.cos(a),y-7,24*math.sin(a)),(22*math.cos(a+.5),y-14,22*math.sin(a+.5))],4),[.9,.9,.8,.7,.5],0) for i,(a,y) in enumerate(((1.4,30),(2.2,50),(-.6,26),(-1.4,46)))]; return m
def d_mothessa(back=False):
    m=new3.mothessa(back); pat(m,wg=('mot',9,.16),w2=('mot',8,.14),bd=('fur',2.4,.14),fl=('fur',2.4,.12)); add(m,pr=(['#ffd8ff','#ffffff','#ffffff','#ffffff','#ffffff','#ffffff'],L_)); c0=A(*scr((0,56,0),0,0,-34)); m.poly('ye','mn',scr((0,64,0),0,14,-34),sdir(1,0),sdir(0,1),[(a*1.5,b*1.5) for a,b in new3.moon(24)],1.8,.9); rn=np.random.RandomState(3)
    [m.ell('pr' if i%2 else 'ye',f'du{i}',scr((0,40,0),rn.uniform(-62,62),rn.uniform(-40,6),8),(1.6,1.6,1.6),None,0) for i in range(12)]; [spark(m,'pr',f'st{i}',scr((0,56,0),*p,0),4.6) for i,p in enumerate(((66,-16),(-66,-14),(30,-46),(-32,-44)))]
    s_=-1 if back else 1; ring(m,'ye','cr',(8,83,0),7,7,1.2,12); [m.crystal('ye',f'cr{i}',(8+7*math.cos(a),83,7*math.sin(a)),(8+8.6*math.cos(a),91,8.6*math.sin(a)),1.6,5,.7) for i,a in enumerate(np.arange(5)*TAU/5)]; return m
def d_cindrake():
    m=new3.cindrake(); pat(m,sk=('scale',4.4,.16),be=('scale',4,.12)); [m.ell('fi',f'em{i}',scr((0,24,0),*p,0),(1.8,2.4,1.8),None,0) for i,p in enumerate(((36,8),(30,20),(40,-4)))]; flames(m,'fi','tf2',(-32,24,4),4,14,4,2,(-.1,1,0)); return m
def d_drakindle(back=False):
    m=new3.drakindle(back); pat(m,sk=('scale',5,.17),be=('scale',5,.12),wi=('mot',8,.12)); flames(m,'fi','tf2',(-52,62,2),6,20,6,2,(-.1,1,0)); [m.ell('fi',f'em{i}',p,(2,2.6,2),None,0) for i,p in enumerate(((-44,78,6),(-62,72,0),(-50,86,4)))]; m.chain('fi','sm',[(50,72,0),(58,71,2),(64,75,3)],[2,2.6,1],1); [m.poly('fi',f'mk{z}{i}',(-20+i*12,48-i*2,z*13),(1,0,0),(0,1,0),[(-3,-3),(0,-.6),(3,-3),(1,4),(-1,4)],24,.2,mode=1) for z in(1,-1) for i in range(2)]; return m
def d_cactini():
    m=new3.cactini(); pat(m,ca=('mot',5,.12)); add(m,wd=(WD,{})); [m.blade('ln',f'g{i}',(17*math.cos(a),2,17*math.sin(a)),(22*math.cos(a+.1),9,22*math.sin(a+.1)),2,1,side=(-math.sin(a),0,math.cos(a))) for i,a in enumerate((.2,1.6,2.4,-.9,-1.8))]; ring(m,'po','bn',(0,32,0),16,15.6,2.2,18); m.blade('po','bn2',(-12,32,10),(-20,24,18),3.4,1.6,side=(0,1,0)); m.blade('ye','bn3',(-12,32,10),(-22,30,16),3,1.6,side=(0,1,0)); return m
def d_cactorro():
    m=new3.cactorro(); pat(m,ca=('mot',6,.12),hd=('wood2',3.2,.16)); add(m,wd=(WD,{}),st=(ST,G_)); [m.poly(c_,f'zz{i}',(1+21.6*math.cos(a),45,21*math.sin(a)),(-math.sin(a),0,math.cos(a)),(math.cos(a)*.3,1,math.sin(a)*.3),[(-2.4,0),(0,3),(2.4,0),(0,-3)],1.6,.3) for i,(a,c_) in enumerate((a,('ye','po','p2')[k%3]) for k,a in enumerate(np.arange(12)*TAU/12))]
    # maracas s červenou koulí, kytarka na zádech, notičky
    for z,p in((1,(26,60,26)),(-1,(26,86,-27))): m.cap('wd',f'mh{z}',p,(p[0]+3,p[1]+9,p[2]+z*2),1.7,1.7,0); m.ell('po',f'mb{z}',(p[0]+5,p[1]+16,p[2]+z*4),(6.4,7.6,6.4)); ring(m,'ye',f'mr{z}',(p[0]+5,p[1]+16,p[2]+z*4),6.6,6.6,1,14)
    m.ell('wd','gt',(-22,46,10),(5,13,11)); m.ell('wd','gt',(-22,60,16),(4.4,9,8)); m.cap('wd','gn',(-22,66,20),(-24,92,34),2,1.8,0); note(m,'po','n1',scr((0,60,0),44,40,0),.9); note(m,'p2','n2',scr((0,60,0),-42,48,0),.9,1); return m
def d_snowmil():
    m=new3.snowmil(); pat(m,sn=('mot',8,.09),re=('fur',2.4,.14),fl=('fur',2.2,.10),gr=('fur',2.4,.12)); add(m,wd=(WD,{}),pr=(['#a8d8ff','#e0f4ff','#ffffff','#ffffff','#ffffff','#ffffff'],L_)); m.chain('wd','br',[(8,56,-22),(20,30,-30),(26,8,-34)],[1.4,1.4,1.4],0); [m.blade('wd',f'bs{i}',(25,12,-34),(29+i*1.4,0,-38+i*3),1.8,1,side=(0,0,1)) for i in range(4)]; [m.ell('sn',f'pl{i}',(18*math.cos(a),2,20*math.sin(a)),(9,3,7),None,1) for i,a in enumerate(np.arange(8)*TAU/8)]; storm.BACK[0] or m.ell('go','bl',(-26.6,69,8.4),(2.6,2.8,2.6)); storm.BACK[0] or [m.crystal('pr',f'ic{i}',(3+14.6*math.cos(a),66,14.2*math.sin(a)),(3+15*math.cos(a),58,14.6*math.sin(a)),1.4,5,.85) for i,a in enumerate((2.2,2.7,-2,-2.6,3.1))]; return m
def d_pumpkeer():
    m=new3.pumpkeer(); add(m,bz=(['#c04808','#ff9018','#ffd050','#fff4a0','#ffffff','#ffffff'],L_),st=(ST,G_),pu=(PU,{})); pat(m,**{'or':('mot',7,.10),'gh':('fur',2.8,.16),'ha':('cloth',7,.14),'dk':('mot',5,.10)}); m.chain('st','lc',[(22,42,-21),(26,34,-24)],[.9,.9],0); m.ell('gl','lt',(27,26,-24),(5,6,5)); ring(m,'st','lr',(27,20.6,-24),4.4,4.4,1.4,10); ring(m,'st','lr2',(27,31.4,-24),3.6,3.6,1.3,10)
    [flames(m,'gl',f'w{i}',scr((0,50,0),*p,-8),3,10,2.6,i,(0,1,0)) for i,p in enumerate(((36,10),(-34,16),(30,-24)))]; m.poly('go','hbk',(11,81,3.6),(-.5,0,.86),(0,1,0),[(-3,-3),(3,-3),(3,3),(-3,3)],1.4,.4); [m.cap('pu',f'pt{i}',(-6+i,88-i*2,9),(-3+i,90-i*2,10),.8,.8,0) for i in range(2)]
    for z in(1,-1): m.blade('ha',f'bt{z}',scr((0,72,0),-40,22,0),tuple(A(*scr((0,72,0),-40,22,0))+A(*sdir(z*10,5))),3,1.2,side=sdir(0,1))
    return m
def d_bunnegg():
    m=new3.bunnegg(); pat(m,fu=('fur',2.3,.10)); add(m,go=(GO,G_)); [m.chain('e2',f'zz{i}',[(19.4*math.cos(a),14,18.6*math.sin(a)),(19.4*math.cos(a+.15),19,18.6*math.sin(a+.15)),(19.4*math.cos(a+.3),14,18.6*math.sin(a+.3))],[.9]*3,0) for i,a in enumerate(np.arange(21)*TAU/21)]; [m.blade('le',f'g{i}',(20*math.cos(a),1,20*math.sin(a)),(25*math.cos(a+.1),9,25*math.sin(a+.1)),2.2,1,side=(-math.sin(a),0,math.cos(a))) for i,a in enumerate(np.linspace(-1.8,2.9,9))]
    for i,(x,z,mt) in enumerate(((26,-17,'e3'),(-6,28,'e2'),(-24,-14,'le'))): m.ell(mt,f'eg{i}',(x,5.4,z),(5,6.4,5)); ring(m,'fu',f'er{i}',(x,5.6,z),5,5,.8,12)
    [star(m,'e3' if i%2 else 'e2',f'fl{i}',scr((0,46,0),*p,0),4.4,u=sdir(1,0),t=1.2,n=5,inn=.6) for i,p in enumerate(((30,22),(-30,18),(26,-8)))]; m.blade('e3','bw1',(17,38,2),(20,42,13),4,2,side=(0,1,0)); m.blade('e3','bw2',(17,38,-2),(20,42,-13),4,2,side=(0,1,0)); m.ell('e2','bwk',(18.6,39,0),(2.4,2.6,2.6)); return m
B4=dict(errorix=(145,d_errorix,.88),amalgon=(146,d_amalgon,.90),hoardrake=(147,d_hoardrake,.88),nebuwhale=(148,d_nebuwhale,.98),thundrum=(149,d_thundrum,.86),milmo=(150,d_milmo,.98))
B5=dict(cubrawl=(94,d_cubrawl,1.0,dict(b=1.35)),grizzlam=(95,d_grizzlam,1.02,dict(b=1.18)),ursamaul=(96,d_ursamaul,.95,dict(b=1.02)),larvini=(97,d_larvini,.98,dict(b=1.35)),cocoluna=(98,d_cocoluna,1.0,dict(b=1.15)),mothessa=(99,d_mothessa,1.12,dict(b=1.0,bk=1)),cindrake=(100,d_cindrake,1.0,dict(b=1.3)),drakindle=(101,d_drakindle,.98,dict(b=1.1,bk=1)),volcadrake=(102,volcadrake5,.775,dict(yaw=44,bk=1)),cactini=(103,d_cactini,1.12,dict(b=1.45)),cactorro=(104,d_cactorro,1.0,dict(b=1.1)),snowmil=(105,d_snowmil,.92,dict(b=1.15)),pumpkeer=(106,d_pumpkeer,.95,dict(b=1.12)),bunnegg=(107,d_bunnegg,.92,dict(b=1.12)))
# ======================================================================= starší modely: srst, šupiny, skála a ozdoby
import wild,storm,geo,owl,shiba as shb,trio
PRL=(['#ffd040','#fff0a0','#ffffff','#ffffff','#ffffff','#ffffff'],L_); BZL=(['#1c5cc0','#40a0f0','#90dcff','#e0f8ff','#ffffff','#ffffff'],L_)
def arc_(m,mat,g,c,R0,a0,a1,r,n=24,d=-26,sq=1.): m.chain(mat,g,[scr(c,R0*math.cos(t),R0*sq*math.sin(t),d) for t in np.linspace(a0,a1,n)],[r]*n if np.isscalar(r) else r,0)
def d_capybo():
    m=wild.capybo(); pat(m,br=('fur',2.6,.18),dk=('fur',2.4,.14),cr=('fur',2.4,.12),**{'or':('mot',4,.12)}); add(m,wh=(WH,{}),bl=(BL,{}),dw=BZL,re=(RD,{})); m.ell('or','m2',(6,66-14,20),(1,1,1)) if 0 else None
    # ručník na zádech, druhá mandarinka u nohy, pára z horkého pramene
    m.poly('wh','tw',(-14,45,2),(1,0,0),(0,.25,1),[(-8,-16),(8,-16),(8,18),(-8,18)],2.2,1); [m.poly('bl',f'tw{i}',(-14,46.4,2+d*.97),(1,0,0),(0,.25,1),[(-8,-1.1),(8,-1.1),(8,1.1),(-8,1.1)],2.6,.3) for i,d in enumerate((-12,-8.6,12,15))]
    m.ell('or','m2',(30,6.4,21),(7,6.2,7)); m.blade('lf','m2l',(30,12,21),(37,15,24),2.6,1.1,side=(0,.3,1)); [m.ell('dw',f'dw{i}',p,(1.5,2,1.5),None,0) for i,p in enumerate(((24,59,9),(28,34,14)))]; return m
def d_plumfinch():
    m=wild.plumfinch(); pat(m,te=('scale',3.4,.15),dt=('fur',2.6,.18),pk=('scale',3.2,.13),**{'or':('fur',2.6,.18)}); add(m,go=(GO,G_),pl=(['#6c1c48','#a83468','#dc5c90','#f890b0','#ffc4d4','#fff0f4'],{}),gr=(GR,{}),br=(WD,{}))
    m.chain('br','tw',bez([(24,2,-20),(4,1,6),(-22,3,30)],8),[2.4]*9,0); [m.crystal('gr',f'lf{i}',p,q,3,5,.5) for i,(p,q) in enumerate((((-16,4,26),(-26,10,30)),((18,3,-14),(26,10,-16))))]; [m.ell('pl',f'pm{i}',p,(4.6,4.8,4.6)) for i,p in enumerate(((-10,-1,24),(16,5,-6)))]; m.chain('go','nk',bez([(6,52,-9),(16,46,0),(6,52,10)],6),[1.1]*7,0)
    [m.blade('or' if i%2 else 'pk',f'fl{i}',scr((0,44,0),*p,0),tuple(A(*scr((0,44,0),*p,0))+A(*sdir(6,-5))),2.4,1,side=sdir(1,1)) for i,p in enumerate(((36,-14),(-34,-4)))]; return m
def d_nebulap(back=False):
    m=wild.nebulap(back); pat(m,**{'in':[('fur',2.6,.18)],'vi':('fur',2.4,.15),'wh':('fur',2.6,.10)}); add(m,pr=PRL,cy=(['#1c8cc0','#58c8f0','#a8ecff','#e8fcff','#ffffff','#ffffff'],L_)); P=[scr((0,40,0),44*math.cos(t),34*math.sin(t),-8) for t in np.linspace(0,TAU,31)]; [m.ell('cy' if i%2 else 'pk',f'pl{i}',P[k],(r,r,r),None,0) for i,(k,r) in enumerate(((2,3.4),(12,2.6),(29,3)))]
    [spark(m,'pr',f's{i}',scr((0,40,0),*p,0),4) for i,p in enumerate(((40,14),(-46,24),(-44,-10),(20,36)))]; m.chain('cy','cs',[scr((0,40,0),*p,-14) for p in((-30,36),(-18,42),(-4,38),(8,44))],[.5]*4,0); [m.ell('pr',f'cs{i}',scr((0,40,0),*p,-13),(1.6,1.6,1.6),None,0) for i,p in enumerate(((-30,36),(-18,42),(-4,38),(8,44)))]; return m
def d_voltasp():
    m=wild.voltasp(); pat(m,pu=('scale',4.4,.19),dp=('scale',4.4,.19),cr=('stripe',4.4,.7,'dp',(0,1,.1)) if 0 else ('scale',5,.10)); add(m,bz=BZL,go=(GO,G_)); [bolt(m,'ye' if i%2 else 'bz',f'b{i}',(0,40,0),L_x,1.8,i,8) for i,L_x in enumerate(([(28,-18),(40,-10),(38,-22),(50,-16)],[(-30,-20),(-42,-10),(-40,-24),(-52,-16)],[(26,34),(36,42),(34,30),(44,36)]))]
    [m.poly('ye',f'zz{i}',(27*math.cos(a),7,24*math.sin(a)),(-math.sin(a),0,math.cos(a)),(0,1,0),[(-3,0),(0,3.4),(3,0),(0,-3.4)],2,.3) for i,a in enumerate((.9,1.5,2.1))]; ring(m,'go','nk',(2,40,0),9,9,1.7,16,ty=2) if 0 else None; return m
def d_thornbeetle(back=False):
    m=wild.thornbeetle(back); pat(m,gr=('plate',6,.13),re=('mot',6,.07),lf=('vein',9,0,'vn',.03)); add(m,dw=BZL,wh=(WH,{}),pr=PRL); [m.ell('dw',f'd{i}',p,(1.8,2.2,1.8),None,0) for i,p in enumerate(((6,46,18),(-18,60,16)))]; [spark(m,'pr',f's{i}',scr((0,34,0),*p,0),3.4) for i,p in enumerate(((36,22),(-36,4)))]
    [m.blade('lf',f'g{i}',(x,1,z),(x+6,9,z*1.1),2.4,1,side=(0,0,1)) for i,(x,z) in enumerate(((24,20),(-14,28),(-30,12)))]; return m
def d_frostelle():
    m=wild.frostelle(); pat(m,wh=('fur',2.8,.12),bl=('fur',2.8,.14)); add(m,pr=(['#a8d8ff','#e0f4ff','#ffffff','#ffffff','#ffffff','#ffffff'],L_),go=(GO,G_)); 
    # korunka z rampouchů na zemi, vločky, svatozář
    for i,a in enumerate(np.linspace(-2.2,2.6,9)): m.crystal('ic',f'gr{i}',(-2+28*math.cos(a),0,20*math.sin(a)),(-2+36*math.cos(a),9+(i%3)*5,27*math.sin(a)),3.6,6,.75)
    [star(m,'pr',f'fl{i}',scr((0,64,0),*p,0),5,u=sdir(1,0),t=1,n=6,inn=.3) for i,p in enumerate(((40,38),(-10,50),(-52,-8),(40,-14),(-46,-36)))]; m.chain('go','nk',bez([(18,74,-8),(27,68,0),(18,74,9)],7),[1.3,.9]*4,0); m.crystal('ic','nkg',(26,69,1),(28,61,1),2.6,6,.35); return m
def d_puffolt():
    m=storm.puffolt(); pat(m,sl=('fur',2.3,.16),cr=('fur',2.2,.11)); add(m,bz=BZL); [bolt(m,'ye',f'b{i}',(0,30,0),L_x,1.5,i,4) for i,L_x in enumerate(([(28,-12),(35,-6),(33,-15),(41,-10)],[(-30,-14),(-38,-8),(-36,-18),(-44,-12)]))]; m.ell('ye','bl',(17,17,0),(2.6,2.8,2.6)); m.ell('no','bl2',(19.4,16.4,0),(.6,1.4,.6),None,0); [m.ell('cl',f'mc{i}',scr((0,40,0),*p,-6),(4,2.4,3.4)) for i,p in enumerate(((26,14),(30,13),(-24,-2)))]; return m
def d_galevolt():
    m=storm.galevolt(); pat(m,sl=('fur',2.6,.17),cr=('fur',2.4,.11),dk=('fur',2.4,.12)); add(m,bz=BZL)
    [bolt(m,'bz' if i%2 else 'ye',f'b{i}',(0,44,0),L_x,2,i+2,6) for i,L_x in enumerate(([(34,-30),(44,-20),(42,-32),(52,-24)],[(-34,-30),(-46,-20),(-42,-34),(-54,-28)],[(18,42),(30,50),(28,38),(40,46)]))]
    [m.chain('cl',f'wi{i}',bez([scr((0,40,0),x,y,-16),scr((0,40,0),x-10,y+3,-16),scr((0,40,0),x-22,y-1,-16)],6),[.5,1.2,1.7,1.8,1.6,1.1,.5],0) for i,(x,y) in enumerate(((-26,2),(-24,-12),(52,8)))]; return m
def d_tempestrion():
    m=storm.tempestrion(); pat(m,sl=('fur',3,.17),cr=('fur',2.6,.11),dk=('fur',2.6,.13),th=('mot',6,.07)); add(m,bz=BZL,go=(GO,G_)); 
    # bouřkový mrak pod nohama, blesky do země, prstenec větru
    rn=np.random.RandomState(2)
    for i in range(18): a=rn.uniform(-2,2.9); R1=rn.uniform(.8,1.06); m.ell('th','cl2',(-4+56*R1*math.cos(a),1.6,36*R1*math.sin(a)),(rn.uniform(8,12),rn.uniform(4,6.4),9),None,2)
    for i,L_x in enumerate(([(54,-16),(66,-26),(58,-34),(74,-50)],[(-52,-10),(-68,-22),(-58,-32),(-74,-48)],[(30,56),(46,62),(42,50),(58,56)],[(-14,46),(-28,56),(-24,44),(-40,52)])): bolt(m,'bz' if i%2 else 'ye',f'b{i}',(0,56,0),L_x,3 if i<2 else 2.4,i,8 if i<2 else -14)
    ring(m,'go','cl',(40,66,0),17,17,2,20,ty=6) if 0 else None; [m.crystal('ye',f'bk{i}',(8-i*13,86-i*2,0),(2-i*15,100-i*3,0),3.6,4,.6) for i in range(0)]; return m
def d_pebblit():
    m=geo.pebblit(); pat(m,sk=('fur',2,.09),rk=('rock',5.4,.24)); add(m,gr=(GR,{}),pr=PRL); [m.crystal(c_,f'gc{i}',(x,0,z),(x*1.12,h,z*1.12),2.6,6,.4) for i,(x,z,h,c_) in enumerate(((22,18,9,'am'),(-24,14,11,'ro'),(-18,-18,9,'am')))]; [spark(m,'pr',f's{i}',scr((0,26,0),*p,0),3.4) for i,p in enumerate(((22,20),(-24,14)))]; m.blade('gr','ms',(-6,33,10),(-2,38,14),2,1) ; return m
def d_geodillo():
    m=geo.geodillo(); pat(m,sk=('fur',2.2,.10),rk=('rock',6.6,.26),be=('plate',4,.12)); add(m,gr=(GR,{}),pr=PRL); [m.crystal(c_,f'gc{i}',(x,0,z),(x*1.12,h,z*1.14),3.2,6,.4) for i,(x,z,h,c_) in enumerate(((38,22,12,'am'),(-34,24,14,'ro'),(-40,-18,11,'am'),(8,32,9,'ro')))]; [spark(m,'pr',f's{i}',scr((0,40,0),*p,0),4) for i,p in enumerate(((24,34),(-30,30),(44,4)))]; return m
def d_amethyrax():
    m=geo.amethyrax(); add(m,pr=PRL,gl2=(['#8020d0','#b050ff','#d49cff','#f0d8ff','#ffffff','#ffffff'],L_),gr=(GR,{})); pat(m,sk2=('scale',6,.17),rk=('rock',9,.26),be=('plate',6,.12))
    for i,(x,y,r,mt) in enumerate(((66,44,4.6,'am'),(-62,42,4.4,'ro'),(42,60,3.6,'ro'),(-40,58,4,'am'),(78,10,3.6,'am'),(-80,16,3.6,'ro'))): p=A(*scr((0,56,0),x,y,-4)); q=A(*sdir(.3*(-1)**i,1)); m.crystal(mt,f'fc{i}a',tuple(p),tuple(p+q*r*2),r*.8,6,.3); m.crystal(mt,f'fc{i}b',tuple(p),tuple(p-q*r*1.6),r*.8,6,.3)
    [m.crystal(c_,f'gc{i}',(x,0,z),(x*1.1,h,z*1.12),5,6,.4) for i,(x,z,h,c_) in enumerate(((60,34,19,'am'),(-58,38,22,'ro'),(8,48,15,'am'),(-30,46,12,'ro'),(66,-28,20,'ro')))]; [spark(m,'pr',f's{i}',scr((0,60,0),*p,8),5) for i,p in enumerate(((14,60),(-30,46),(52,26),(-66,14)))]; return m
def d_lunik():
    m=owl.lunik(); pat(m,wh=('scale',3.2,.11),**{'in':('fur',2.4,.17)}); add(m,pr=PRL,br=(WD,{})); m.chain('br','tw',bez([(22,1,-18),(4,0,4),(-20,2,26)],8),[2.2]*9,0); [spark(m,'pr',f's{i}',scr((0,30,0),*p,0),3.6) for i,p in enumerate(((24,22),(-24,16),(26,-8)))]; m.chain('go','nk',bez([(8,24,-11),(18,19,0),(8,24,12)],6),[1]*7,0); return m
def d_nightalon():
    m=owl.nightalon(); pat(m,wh=('scale',4,.12),i2=('fur',2.6,.16),**{'in':('fur',2.6,.17)}); add(m,pr=PRL); c=(0,60,0); arc_(m,'go','mn',c,44,1.9,4.6,[.6+4.2*math.sin(math.pi*i/23) for i in range(24)],d=-30); [spark(m,'pr',f's{i}',scr(c,*p,-4),4.4) for i,p in enumerate(((34,34),(40,2),(-36,-34),(30,-30)))]; m.chain('te','cs',[scr(c,*p,-20) for p in((22,44),(34,34),(44,40),(50,26))],[.5]*4,0); [m.ell('pr',f'cs{i}',scr(c,*p,-19),(1.6,1.6,1.6),None,0) for i,p in enumerate(((22,44),(44,40),(50,26)))]; return m
def d_selenarch(v='f'):
    m=owl.selenarch(v); pat(m,wh=('scale',4.4,.12),i2=('fur',2.8,.15),**{'in':('fur',2.8,.16)}); add(m,pr=PRL,mo=(['#9098c8','#bcc4e4','#dce2f4','#f2f4fc','#ffffff','#ffffff'],dict(b=.1))); pat(m,mo=('mot',9,.14)); c=(0,86,0); m.poly('mo','moon2',scr(c,0,0,-40),sdir(1,0),sdir(0,1),[(43*math.cos(t),43*math.sin(t)) for t in np.arange(40)*TAU/40],1.4,1)
    [m.poly('mo',f'cr{i}',scr(c,x,y,-38.6),sdir(1,0),sdir(0,1),[(r*math.cos(t),r*.9*math.sin(t)) for t in np.arange(14)*TAU/14],.6,.3) for i,(x,y,r) in enumerate(((24,20,6),(-26,14,5),(28,-12,4)))]; [m.ell('te',f'hb{i}',scr(c,46*math.cos(t),46*math.sin(t),-38),(2.6,2.6,2.6),None,0) for i,t in enumerate(np.arange(8)*TAU/8+.39)]; [spark(m,'pr',f's{i}',scr((0,60,0),*p,0),4.8) for i,p in enumerate(((48,-34),(-48,-36),(30,-46),(-28,-50)))]; m.chain('go','nk',bez([(16,72,-16),(27,62,0),(16,72,17)],8),[1.6,1.1]*4+[1.6],0); return m
# ---- šiby
SF=dict(fu=('fur',2.3,.13),cr=('fur',2.2,.09))
def d_shibble(v='f'):
    m=shb.shibble(v); pat(m,**SF); add(m,go=(GO,G_),pr=PRL,wh=(WH,{})); m.ell('go','bl',(17.6,24.6,-4),(2.4,2.5,2.4)); m.ell('no','bl2',(19.6,24,-4),(.5,1.2,.5),None,0); return m
def d_shibloom(v='f'):
    m=shb.shibloom(v); pat(m,**SF); add(m,go=(GO,G_),pr=PRL); rn=np.random.RandomState(5); [m.blade('pe',f'pt{i}',scr((0,50,0),x,y,rn.uniform(-10,14)),tuple(A(*scr((0,50,0),x,y,0))+A(*sdir(rn.uniform(-4,4),4))),2.2,1,side=sdir(1,.3)) for i,(x,y) in enumerate(((40,20),(-40,30),(-46,2),(38,-14),(48,4),(-34,-28),(10,48)))]; m.chain('br','tw',bez([(34,1,22),(10,1,30),(-24,2,28)],6),[1.8]*7,0); [shb.flower(m,f'gf{i}',p,N(A(.4,1,.5)),r) for i,(p,r) in enumerate((((-6,5,31),5),((22,4,27),4.4),((-30,4,22),4)))]; return m
def d_shiblaze(v='f'):
    m=shb.shiblaze(v); pat(m,**SF); add(m,go=(GO,G_),pr=PRL,su=(['#d86008','#ff9820','#ffd050','#fff4b0','#ffffff','#ffffff'],L_)); c=(0,58,0); arc_(m,'su','ha',c,41,0,TAU,1.7,36,-32)
    for i,t in enumerate(np.arange(16)*TAU/16): m.crystal('su',f'ry{i}',scr(c,44*math.cos(t),44*math.sin(t),-32),scr(c,(56 if i%2 else 50)*math.cos(t+.05),(56 if i%2 else 50)*math.sin(t+.05),-32),3.2,5,.85)
    [m.ell('su',f'em{i}',scr(c,*p,6),(1.8,2.6,1.8),None,0) for i,p in enumerate(((34,-30),(-34,-26),(26,34),(-20,40)))]; return m
def d_shiboulder(v='f'):
    m=shb.shiboulder(v); pat(m,**SF); pat(m,rk=('rock',6.4,.26),r2=('rock',6.4,.24)); add(m,go=(GO,G_),pr=PRL); c=(0,52,0); [m.rock('rk' if i%2 else 'r2',f'fr{i}',scr(c,*p,-6),(r,r*.8,r),i+2) for i,(p,r) in enumerate((((46,18),5.4),((-46,24),6),((-54,-4),4.4),((38,40),4),((52,-16),4.4)))]; [shb.maple(m,f'lv{i}',scr(c,*p,6),sdir(.2,.3,1),r,a0=i) for i,(p,r) in enumerate((((40,4),4.6),((-40,42),4.6),((-42,-22),5),((14,50),4)))]; [m.rock('r2',f'gr{i}',(x,2.4,z),(6,4,6),i+9) for i,(x,z) in enumerate(((34,24),(-34,24),(-8,30)))]; return m
def d_shiblizzard(v='f'):
    m=shb.shiblizzard(v); pat(m,**SF); pat(m,a1=('mot',5,.1),a2=('mot',5,.1)); add(m,pr=(['#a8d8ff','#e0f4ff','#ffffff','#ffffff','#ffffff','#ffffff'],L_),au=(['#18a088','#40e0b0','#90fcd8','#d0fff0','#ffffff','#ffffff'],L_),av=(['#7038d0','#a870ff','#d0a8ff','#ecd8ff','#ffffff','#ffffff'],L_)); c=(0,56,0)
    for k,(mt,R0) in enumerate((('au',52),('av',47))): m.chain(mt,f'ar{k}',[scr(c,R0*math.cos(a),(R0-4)*math.sin(a)+3*math.sin(a*5+k),-30) for a in np.linspace(-.1,3.3,24)],[2.2-k*.5+1*math.sin(i*1.1) for i in range(24)],1)
    [star(m,'pr',f'fl{i}',scr(c,*p,4),4.6,u=sdir(1,0),t=1,n=6,inn=.3) for i,p in enumerate(((46,-8),(-46,-16),(36,-36),(-40,8)))]; [m.crystal('ic',f'gr{i}',(-2+32*math.cos(a),0,24*math.sin(a)),(-2+40*math.cos(a),8+(i%3)*4,30*math.sin(a)),3.4,6,.75) for i,a in enumerate(np.linspace(-1.9,2.5,8))]; return m
# ---- trojka po svém
def d_scytheon(v='f'):
    m=trio.scytheon(v); [pat(m,**{k:('plate',7,.13)}) for k in m.mats if k not in('ey','no','bk') and not m.mats[k].get('glow')]; add(m,pr=PRL,gl9=(['#189848','#50e070','#a8ffb0','#e4ffe8','#ffffff','#ffffff'],L_)); c=(0,56,0); [arc_(m,'gl9',f'sl{i}',c,R0,a0,a1,[.4+1.9*math.sin(math.pi*k/15) for k in range(16)],16,8) for i,(R0,a0,a1) in enumerate(((50,2.5,3.5),(56,2.6,3.4),(52,-.5,.35)))]; [spark(m,'pr',f's{i}',scr(c,*p,8),4) for i,p in enumerate(((-44,24),(46,30)))]; return m
B6=dict(capybo=(9,d_capybo,1.18,dict(b=1.16,yb=54)),plumfinch=(10,d_plumfinch,1.05,dict(b=1.24)),nebulap=(11,d_nebulap,1.12,dict(b=1.16,bk=1)),voltasp=(12,d_voltasp,1.02,dict(b=1.1,yb=56)),thornbeetle=(13,d_thornbeetle,1.2,dict(b=1.12,bk=1)),frostelle=(14,d_frostelle,.87,dict(b=1.1)),
 puffolt=(24,d_puffolt,1.0,dict(b=1.36,yb=56)),galevolt=(25,d_galevolt,1.0,dict(b=1.2,yb=52)),tempestrion=(26,d_tempestrion,.905,dict(b=1.2)),pebblit=(27,d_pebblit,1.0,dict(b=1.4,yb=56)),geodillo=(28,d_geodillo,1.0,dict(b=1.35)),amethyrax=(29,d_amethyrax,.93,dict(b=1.04,yb=50)),lunik=(30,d_lunik,1.0,dict(b=1.36,yb=66)),nightalon=(31,d_nightalon,1.0,dict(b=1.2,yb=60)),selenarch=(32,d_selenarch,.86,dict(b=1.12,vw=1)),
 scytheon=(73,d_scytheon,.88,dict(vw=1,b=1.1)),shibble=(81,d_shibble,1.08,dict(vw=1,b=1.39)),shibloom=(82,d_shibloom,1.12,dict(vw=1,b=1.16)),shiblaze=(83,d_shiblaze,1.12,dict(vw=1,b=1.16)),shiboulder=(84,d_shiboulder,1.12,dict(vw=1,b=1.16)),shiblizzard=(85,d_shiblizzard,1.12,dict(vw=1,b=1.16)))
ALL={}; ALL.update(B1); ALL.update(B2); ALL.update(B3); ALL.update(B4); ALL.update(B5); ALL.update(B6)
for k_,b_ in dict(cuppin=1.25,teapotle=1.15,snaplet=1.25,snapvine=1.12,rollin=1.2,daggit=1.25,pagelet=1.2,tomelin=1.12,cratlet=1.25,toastik=1.2,gramolin=1.2,pantofel=1.25,pantoflon=1.2,truhlin=1.25,beamlet=1.2,balloonie=1.2,muffink=1.2,flurriball=1.2,sheetle=1.3,foldle=1.25).items(): ALL[k_]=(*ALL[k_][:3],dict(ALL[k_][3] if len(ALL[k_])>3 else {},b=b_))
YB=dict(bunnegg=78,milmo=82,ursamaul=78,thundrum=82,fogling=80,nordlit=82,fjordrake=82,borealisk=82,puffolt=82,pebblit=64,masquerath=78,personarch=82,cubrawl=72,grizzlam=78,cactorro=78,pumpkeer=78,makironin=78,shishimmer=78,shishultan=78,pantoflon=78,hazardon=78,excalibrand=80,phantasheet=78,operaphon=80,mimicrown=74,toastron=64,lunik=80,hoardrake=64,amalgon=64,gateaugre=64,samovarn=64,nightalon=64,snowmil=66,scytheon=54)   # úhel zezadu: víc zpříma, aby ruce, hlava a záda seděly
def go6(k,v):
    q=ALL[k]; i,f,a=q[:3]; o=q[3] if len(q)>3 else {}; yw=o.get('yb',o.get('yaw',36)) if v=='b' else o.get('yaw',36); yw=YB.get(k,yw) if v=='b' else yw; VW[:]=[v,yw]; storm.BACK[0]=v=='b'; mo=f(v) if o.get('vw') else f(True) if o.get('bk') and v=='b' else f(); r=render(mo,v,scale=a*(o.get('b',1) if v=='b' else 1),yaw=yw,W=440,H=300,lines=1.8); return r
def run6(argv,names=None,out='/home/claude/m3/t/det.png',cols=5):
    from multiprocessing import Pool; sv='save' in argv; ks=[k for k in argv if k in ALL] or names or list(ALL); vs='fb' if sv or 'back' in argv else 'f'
    with Pool(2) as p: r=p.starmap(go6,[(k,v) for k in ks for v in vs],chunksize=1)
    L=[(k,v) for k in ks for v in vs]; bad=[(k,v,i.shape[:2]) for (k,v),i in zip(L,r) if i.shape[0]>136 or i.shape[1]>232]; print('velké',bad)
    if sv:
        o=dict(np.load('/home/claude/m3/src/over.npz'))
        for (k,v),i in zip(L,r):
            if v=='b': i=i[:min(round(i.shape[0]*.86),134)]
            c=np.zeros((136,232,4),np.uint8); i=i[-136:]; i=i[:,max(0,(i.shape[1]-232)//2):][:,:232]; x=(232-i.shape[1])//2; c[136-i.shape[0]:,x:x+i.shape[1]]=i; o[f"{ALL[k][0]}_{'fb'.index(v)}"]=c
        np.savez('/home/claude/m3/src/over.npz',**o)
    print(grid(r,out,cols,3,cw=214,ch=138,lab=[k+('' if v=='f' else ' b') for k,v in L]))
if __name__=='__main__': run6(sys.argv[1:])
