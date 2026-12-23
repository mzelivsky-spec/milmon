"""Míčky (14 druhů × 8 natočení) a předměty 24×24 ve stejném stylu jako Milmoni"""
import sys,json,numpy as np
from kit import *
Go=['#5a3408','#a06814','#d89c28','#f4c848','#ffe890','#fffbd8']; Cr=['#6a4c38','#b08c64','#dcc090','#f4e4b8','#fff8dc','#ffffff']
def ram(h,s=1.,l=1.):
    """rampa jednoho odstínu: stíny do fialova, světla do žluta"""
    import colorsys; o=[]
    for v,sa,dh in((.20,.72,.045),(.36,.70,.025),(.54,.68,.0),(.72,.66,-.01),(.87,.50,-.02),(.97,.25,-.025)): 
        hh=(h+dh*(1 if .15<h<.75 else -1 if h<.15 else 1))%1; o.append('#%02x%02x%02x'%tuple(int(max(0,min(1,c))*255) for c in colorsys.hsv_to_rgb(hh,min(1,sa*s*1.15),min(1,v*l))))
    return o
WH=['#4a4c70','#8c90b4','#bcc0dc','#dee2f2','#f6f8ff','#ffffff']; GR=['#23242e','#444856','#6c7284','#98a0b2','#c4ccd8','#f0f4fa']; BK=['#0c0a18','#1a1830','#2c2a4c','#46446c','#6a6890','#a4a4c4']
def star(n,R0,q=.42,a0=math.pi/2): return [((R0 if i%2==0 else R0*q)*math.cos(a0+i*math.pi/n),(R0 if i%2==0 else R0*q)*math.sin(a0+i*math.pi/n)) for i in range(n*2)]
U,V=(-1,0,0),(0,1,0); HEART=[(0,-4.6),(4.6,0),(4.8,2.4),(3,4.2),(1.2,3.8),(0,2.4),(-1.2,3.8),(-3,4.2),(-4.8,2.4),(-4.6,0)]; BOLT=[(1.6,5.4),(-3.6,-.6),(-.4,-.6),(-1.8,-5.6),(3.8,1),(.6,1),(3.2,5.4)]
def ball(k,a):
    m=Mon(); T,B,M=BALLS[k]; m.mat('t',T); m.mat('b',B); m.mat('g',Go if k not in('noc','mist','tez') else (WH if k!='tez' else Go),w=1.5); m.mat('w',Cr,w=2.4,b=.2)
    for i,c in enumerate(M.get('c',[])): m.mat(f'c{i}',c,w=1.6)
    m.at((0,0,0),(0,0,a)); m.ell('t','b',(0,0,0),(10.4,)*3); m.ell('b','b',(0,-10.4,0),(16,9.2,16),None,0,mode=1)
    P=lambda mt,pts,o=(0,0): m.poly(mt,'b',(o[0],o[1],10),U,V,pts,30,.5,mode=1)
    M['f'](P)
    # znak hry: zlatá vlnka a kosočtverec s drahokamem
    for s in(1,-1): P('g',[(s*3,-1.4),(s*7,.4),(s*11.5,-.6),(s*11.5,1.8),(s*7,2.8),(s*3,1.2)][::s])
    m.poly('g','gm',(0,0,9.6),U,V,[(0,5.2),(5.2,0),(0,-5.2),(-5.2,0)],1.6,.6); m.poly('w','gw',(0,0,11.2),U,V,[(0,2.7),(2.7,0),(0,-2.7),(-2.7,0)],1,.6); return m
def nic(P): pass
def f_super(P):
    for s in(1,-1): P('c0',[(s*3,9),(s*9,5.4),(s*9,8.6),(s*4,12)][::s]); P('c0',[(s*3.4,-9),(s*9,-5.4),(s*9,-8.6),(s*4,-12)][::s])
def f_ultra(P):
    for x in(-5.6,0,5.6): P('c0',[(x-2.4,3.4),(x+2.4,3.4),(x,10.6-abs(x)*.34)])
def f_season(P): P('c0',[(0,0),(0,12),(12,12),(12,0)]); P('c1',[(0,0),(12,0),(12,-12),(0,-12)]); P('c2',[(0,0),(0,-12),(-12,-12),(-12,0)])
def f_vlny(P):
    for y in(6.6,-6.2): 
        for x in(-6,0,6): P('c0',[(x-3,y-1),(x-1.4,y+1.4),(x+1.4,y+1.4),(x+3,y-1),(x+1.2,y+.1),(x-1.2,y+.1)][::-1])
def f_kral(P): P('c0',star(6,2.6,.5),(0,7.4)); P('c0',star(6,2,.5),(6.4,-5)); P('c0',star(6,2,.5),(-6.4,-5))
def f_blesk(P): P('c0',[(x*.8,y*.8) for x,y in BOLT],(5.4,6)); P('c0',[(x*.8,y*.8) for x,y in BOLT],(-5.4,-6))
def f_noc(P): P('c0',[(0,3),(2.4,1.8),(3,-.6),(1.8,-2.6),(-.8,-3),(.8,-1.2),(.9,1)],(-4.6,6.2)); P('c0',star(4,2,.4),(4.6,6.4)); P('c0',star(4,1.8,.4),(6,-5.4)); P('c0',star(4,1.6,.4),(-4,-7))
def f_sit(P):
    for i in range(-3,4):
        for s in(1,-1): x=i*4.6; P('c0',[(x-s*12-.55,-12),(x-s*12+.55,-12),(x+s*12+.55,12),(x+s*12-.55,12)])
def f_lek(P): P('c0',[(-1.2,3),(-1.2,1.2),(-3,1.2),(-3,-1.2),(-1.2,-1.2),(-1.2,-3),(1.2,-3),(1.2,-1.2),(3,-1.2),(3,1.2),(1.2,1.2),(1.2,3)],(0,7)); P('c1',[(0,2.6),(2,0),(0,-2.6),(-2,0)],(5.6,-6)); P('c1',[(0,2.6),(2,0),(0,-2.6),(-2,0)],(-5.6,-6))
def f_srd(P): P('c0',[(x*.78,y*.78) for x,y in HEART],(0,7.2)); P('c1',[(x*.5,y*.5) for x,y in HEART],(6,-5.6)); P('c1',[(x*.5,y*.5) for x,y in HEART],(-6,-5.6))
def f_cas(P):
    for i in range(12):
        a=i*math.pi/6
        if abs(math.sin(a))>.3: P('c0',[(-.8,1.4),(.8,1.4),(.8,-1.4),(-.8,-1.4)],(8*math.cos(a),8*math.sin(a)))
def f_tez(P):
    for x,y in((-6,6),(6,6),(-6,-6),(6,-6),(0,8.4),(0,-8.4)): P('c0',star(4,1.7,.75),(x,y))
    P('c1',[(-12,4),(12,4),(12,5),(-12,5)][::-1]); P('c1',[(-12,-5),(12,-5),(12,-4),(-12,-4)][::-1])
def f_mist(P):
    for i,c in enumerate(('c0','c1','c2')): P(c,[(-12,11-i*2.6),(0,12.4-i*2.6),(12,11-i*2.6),(12,8.6-i*2.6),(0,10-i*2.6),(-12,8.6-i*2.6)][::-1])
    P('c3',star(5,3,.45),(0,-7))
BO=['ball','super','season','uball','royal','cball','rychl','noc','sit','leci','srdce','cas','tez','mist']
BALLS=dict(ball=(ram(.475),Cr,dict(f=nic)),super=(ram(.60,1.1),Cr,dict(f=f_super,c=[ram(.02,1.1)])),season=(ram(.93,.8),Cr,dict(f=f_season,c=[ram(.13,1.1),ram(.56,.7,1.05),ram(.07,1.15,.95)])),uball=(BK,ram(.75,.9),dict(f=f_ultra,c=[Go])),royal=(Go,ram(.985,1.1,.95),dict(f=f_kral,c=[ram(.98,1.2)])),cball=(ram(.54,1.15,.8),ram(.50,.8,1.05),dict(f=f_vlny,c=[WH])),
 rychl=(ram(.14,1.15,1.05),ram(.60,1.1,.75),dict(f=f_blesk,c=[WH])),noc=(ram(.67,1.1,.55),BK,dict(f=f_noc,c=[Go])),sit=(ram(.50,1.),ram(.42,1.1,.62),dict(f=f_sit,c=[BK])),leci=(WH,ram(.93,.62,1.1),dict(f=f_lek,c=[ram(.95,1.05),WH])),srdce=(ram(.94,1.05),WH,dict(f=f_srd,c=[WH,ram(.95,1.)])),cas=(WH,ram(.08,.85,.8),dict(f=f_cas,c=[ram(.08,.9,.6)])),tez=(GR,['#1c1a24','#34323e','#504e5e','#747284','#a09eae','#d0ced8'],dict(f=f_tez,c=[Go,BK])),mist=(ram(.77,.95),WH,dict(f=f_mist,c=[ram(.95,.9),Go,ram(.5,1.)]+[Go])))
R0=lambda mo,y=22,p=14,s=1.: render(mo,'f',yaw=y,pitch=p,scale=s,W=44,H=44,lines=1.2)
def cell(i,c=24):
    o=np.zeros((c,c,4),np.uint8); h,w=i.shape[:2]; assert h<=c and w<=c,(h,w); y,x=(c-h)//2,(c-w)//2; o[y:y+h,x:x+w]=i; return o
# ------------------------------------------------------------------ předměty
def base(**k):
    m=Mon(); m.mat('go',Go,w=1.4); m.mat('cr',Cr); m.mat('wh',WH); m.mat('gr',GR); m.mat('bk',BK); m.mat('gl',['#34506c','#6c94b0','#a4c8dc','#d0ecf4','#f0fcff','#ffffff'],gloss=.93); m.mat('br',['#2e1a10','#5a3820','#885830','#b48048','#d8ac70','#f4d8a4']); m.mat('le',ram(.29,1.1,.95),w=1.3); m.mat('re',ram(.99,1.1)); m.mat('pk',ram(.93,.8))
    for q,v in k.items(): m.mat(q,v)
    return m
def flask(c,big=0,ring=0):
    m=base(li=c); r=8.6 if big else 7.6
    m.ell('li','b',(0,8,0),(r,r,r)); m.ell('gl','b',(0,8+r+.6,0),(r+4,3.2,r+4),None,0,mode=1); m.cap('gl','n',(0,15,0),(0,19,0),2.9,2.6); m.ell('br','c',(0,21,0),(2.9,1.9,2.9)); 
    if ring: m.ell('go','r',(0,16.4,0),(4,1.3,4))
    if big: 
        for x,y in((2.6,6),(-2,10),(-3.4,4.6)): m.ell('wh','b',(x,y,8),(1,1,3),None,0,mode=1)
    return m
def tonic(c,sym):
    m=base(li=c); m.cap('li','b',(0,3,0),(0,13,0),6.4,6.4); m.ell('gr','t',(0,18.4,0),(5,1.8,5)); m.ell('gr','t2',(0,19.6,0),(2.4,1.2,2.4)); m.ell('gr','bt',(0,-1.8,0),(5.4,1.6,5.4)); m.poly('wh','b',(0,8.4,6),(-1,0,0),V,sym,30,.4,mode=1); return m
def berry(c,n,rr=5.4,leaf=1):
    m=base(be=c); 
    for i,(x,y,z) in enumerate(n): m.ell('be',f'b{i}',(x,y,z),(rr,rr,rr)); m.ell('wh',f'b{i}',(x+rr*.45,y+rr*.5,z+rr*.75),(rr*.2,)*3,None,0,mode=1)
    if leaf: m.cap('br','s',(0,15,0),(1,20,0),1.1,.8); m.blade('le','l1',(0,16,0),(9,20,2),3,1.3,side=(0,.4,1)); m.blade('le','l2',(0,16,0),(-8,19,3),2.8,1.3,side=(0,.4,1))
    return m
def scroll(c):
    m=base(ty=c); m.poly('cr','p',(0,10,0),U,V,[(7,8),(-7,8),(-7,-8),(7,-8)],1.4,.6)
    for y in(18.4,1.6): m.cap('cr',f'r{y}',(-7.4,y,0),(7.4,y,0),2.5,2.5); m.cap('br',f'k{y}',(-9.4,y,0),(-8.2,y,0),1.7,1.7); m.cap('br',f'k2{y}',(9.4,y,0),(8.2,y,0),1.7,1.7)
    m.poly('ty','s',(0,10,1.8),U,V,star(4,5.6,.52),1.2,.5); m.poly('wh','s2',(0,10,3.2),U,V,star(4,2,.6),.6,.4); return m
def vit(c):
    m=base(li=c); m.cap('wh','b',(0,3,0),(0,9.4,0),6.4,6.4); m.ell('li','b',(0,6,0),(12,3.8,12),None,0,mode=1); m.cap('li','c',(0,15.4,0),(0,16.2,0),4,4); m.poly('wh','b',(0,6,6),U,V,[(-1,3),(-1,1),(-3,1),(-3,-1),(-1,-1),(-1,-3),(1,-3),(1,-1),(3,-1),(3,1),(1,1),(1,3)],30,.3,mode=1); return m
UP=[(0,4.6),(4.2,.4),(1.6,.4),(1.6,-4.2),(-1.6,-4.2),(-1.6,.4),(-4.2,.4)][::-1]; SHD=[(0,-4.8),(4,-1),(4,3.6),(0,4.6),(-4,3.6),(-4,-1)]
def it():
    O={}
    O['potion']=lambda:flask(ram(.93,.9)); O['hyper']=lambda:flask(ram(.60,1.05),1); O['maxp']=lambda:flask(Go,1,1); O['ether']=lambda:flask(ram(.77,.9),0,1)
    O['xatk']=lambda:tonic(ram(.0,1.1),UP); O['xdef']=lambda:tonic(ram(.6,1.05),SHD); O['xspd']=lambda:tonic(ram(.36,1.),[(x*.85,y*.85) for x,y in BOLT]); O['xvse']=lambda:tonic(ram(.78,1.),star(5,5,.45))
    O['bobule']=lambda:berry(ram(.985,1.1),[(-4.6,6,0),(4.8,6.4,-1),(0,11.4,1)]); O['boruvka']=lambda:berry(ram(.66,1.05,.9),[(-5,5.6,0),(5,5.6,0),(0,11.4,2),(0,3.6,4)],4.6)
    def malina():
        m=berry(ram(.05,1.15),[(-3.4,12,3),(3.4,12,3),(0,13,-2),(-4.4,7.4,2),(4.4,7.4,2),(0,8.4,5.6),(-2.2,3.4,2.4),(2.2,3.4,2.4),(0,0,1)],3.5); return m
    O['malina']=malina
    def jahoda():
        m=base(be=ram(.965,1.1)); m.cap('be','b',(0,11.4,0),(0,3.4,0),7.8,3.6,3)
        for x,y in((0,8),(-4.4,11),(4.4,11),(-3,5),(3,5),(0,13),(0,2.4)): m.ell('go','b',(x,y,7),(.8,1.1,6),None,0,mode=1)
        for i in range(6): a=i*math.pi/3; m.blade('le',f'l{i}',(0,18.4,0),(math.cos(a)*8,17,math.sin(a)*8),2.8,1.2,side=(-math.sin(a),0,math.cos(a)))
        m.cap('le','s',(0,18,0),(1.4,22,0),1.1,.9); return m
    O['jahoda']=jahoda
    def cure():
        m=base(); m.cap('le','s',(-1,0,0),(1,15,0),1.2,.9)
        for i,(y,s,l) in enumerate(((3,1,9),(6,-1,10),(9.4,1,8.4),(12,-1,8))): m.blade('le',f'l{i}',(0,y,0),(s*l,y+5,3),3.4,1.3,side=(0,.6,1))
        for i in range(5): a=i*math.tau/5+.3; m.ell('wh',f'p{i}',(1+math.cos(a)*3.4,18+math.sin(a)*3.4,1),(2.5,2.5,1.4))
        m.ell('go','c',(1,18,2.4),(1.8,1.8,1.4)); return m
    O['cure']=cure
    def revive():
        m=base(kr=ram(.13,.9,1.05)); m.crystal('kr','a',(0,-1,0),(0,21,0),6.6,6,.4,.3,.45); m.crystal('kr','b',(5,0,3),(9,11,3),2.6,6,.5); m.crystal('kr','c',(-5,0,3),(-9,9,3),2.4,6,.5); return m
    O['revive']=revive
    def kolac():
        m=base(cr2=['#5a2c10','#96541c','#c8842c','#e8b04c','#f8d484','#fff0c0'],be=ram(.985,1.1)); m.ell('cr2','p',(0,5,0),(10.4,5,10.4)); m.ell('be','p',(0,9.6,0),(8,3.6,8),None,0,mode=1)
        for i in range(-2,3): m.cap('cr2',f'x{i}',(i*3.6,9.4-abs(i)*.4,-7+abs(i)),(i*3.6,9.4-abs(i)*.4,7-abs(i)),1.1); 
        for i in(-1,0,1): m.cap('cr2',f'y{i}',(-7,9.8,i*4.4),(7,9.8,i*4.4),1.1)
        return m
    O['kolac']=kolac
    def kour():
        m=base(); m.ell('bk','b',(0,6.4,0),(8,8,8)); m.ell('re','b',(0,6.4,0),(12,1.7,12),None,0,mode=1); m.cap('gr','n',(0,14.4,0),(0,16,0),2.6,2.6); m.cap('br','f',(0,16,0),(4,20,0),.9); m.ell('go','sp',(5,21,0),(2.2,2.2,2)); m.ell('wh','s2',(-7,17,0),(3,2.6,2.6)); m.ell('wh','s2',(-9.4,19.6,0),(2.2,2,2)); return m
    O['kour']=kour
    def candy(c,st=0):
        m=base(ca=c); m.ell('ca','b',(0,9,0),(7.4,7.2,7.2)); 
        for s in(1,-1): m.poly('ca',f't{s}',(s*7,9,0),(-1,0,0),V,[(0,1.4),(0,-1.4),(-s*5.6,-5.2),(-s*4.4,0),(-s*5.6,5.2)][::s],1.6,.8)
        if st: m.poly('go','s',(0,9,7),U,V,star(5,5,.48),1.4,.6)
        else:
            for i in(-1,0,1): m.poly('wh','b',(0,9,6),U,V,[(i*5-1,-9),(i*5+1,-9),(i*5+4,9),(i*5+2,9)],30,.3,mode=1)
        return m
    O['candy']=lambda:candy(ram(.93,.95)); O['star']=lambda:candy(ram(.68,1.),1)
    def zub(): m=base(); m.chain('cr','t',[(0,17,0),(1,11,0),(0,5,0),(-4,-1,0)],[5.4,4.6,3,.7],2); m.ell('go','c',(0,18.6,0),(6.2,2.6,6.2)); m.cap('br','r',(-4,20,0),(-9,22,0),1); m.cap('br','r',(4,20,0),(9,22,0),1); return m
    O['zub']=zub
    def satek(): m=base(); m.ell('re','k',(0,14,2),(3.6,3.2,3)); m.poly('re','a',(0,14,0),U,V,[(0,1),(-10,5),(-9,-3.6)],1.8,.8,by=.0); m.poly('re','b',(0,14,0),U,V,[(0,1),(10,5),(9,-3.6)][::-1],1.8,.8); m.blade('re','c',(1,13,1),(6,-1,2),3.4,1.6,side=(1,.3,0)); m.blade('re','d',(-1,13,2),(-6,1,3),3.4,1.6,side=(1,-.3,0)); [m.ell('wh',g,(x,y,4),(1.2,1.2,3),None,0,mode=1) for g,x,y in(('a',6,15),('b',-6,15),('c',4,5),('d',-4,6))]; return m
    O['satek']=satek
    def vejce(): m=base(); m.ell('cr','e',(0,8,0),(7.8,9,7.8)); m.ell('cr','e',(0,11.6,0),(6.2,8.6,6.2),None,3); [m.poly('pk' if i%2 else 'go','e',(x,y,6),U,V,star(5,r,.5),30,.3,mode=1) for i,(x,y,r) in enumerate(((3,12,3),(-3.4,7.4,3.2),(3.6,4,2.4),(-2.6,15.6,2.2)))]; return m
    O['vejce']=vejce
    def amulet(): m=base(kr=ram(.45,1.1)); m.chain('go','ch',bez([(-7,21,0),(-8,13,0),(0,12,0),(8,13,0),(7,21,0)],8),[1]*9); m.ell('go','d',(0,6.4,0),(7,7,2.4)); m.poly('kr','g',(0,6.4,2.6),U,V,[(0,4.6),(4,0),(0,-4.6),(-4,0)],1.8,1); return m
    O['amulet']=amulet
    def plast():
        m=base(me=['#6a3404','#b06408','#e4940c','#fcbc30','#ffdc78','#fff4c8'])
        for i,(x,y) in enumerate(((0,10),(6.4,13.7),(-6.4,13.7),(6.4,6.3),(-6.4,6.3),(0,17.4),(0,2.6))): m.poly('go',f'h{i}',(x,y,0),U,V,[(3.9*math.cos(q*math.pi/3),3.9*math.sin(q*math.pi/3)) for q in range(6)],1.8,.5); m.ell('me',f'h{i}',(x,y,2),(2.5,2.5,3),None,0,mode=1)
        m.ell('me','dr',(3,-1,2.4),(1.6,3,1.4)); return m
    O['plast']=plast
    def boty(): m=base(); m.cap('br','b',(-3,13,0),(-3,6,0),4.6,4.4); m.cap('br','b',(-2,3.6,0),(6,2.6,0),4.2,3.6,2); m.ell('cr','cu',(-3,16.6,0),(5.6,2.4,5.6)); m.cap('gr','so',(-5,-.6,0),(8,-.6,0),1.6); [m.blade('wh',f'w{i}',(-5,9+i*1.6,4.6),(-10-i*.4,13+i*3.4,6),2.4,1.2,side=(0,1,.2)) for i in range(3)]; return m
    O['boty']=boty
    def mince(): m=base(); m.at((0,9,0),(0,0,0)); m.ell('go','c',(0,9,0),(9.4,9.4,2.6)); m.ell('br','c',(0,9,3),(7.4,7.4,1.2),None,0,mode=1); m.ell('go','c2',(0,9,1.2),(6.6,6.6,2.4)); m.poly('br','c2',(0,9,3),U,V,star(4,5,.45),20,.3,mode=1); return m
    O['mince']=mince
    def trny(): m=base(st=ram(.33,.8,.8)); m.ell('st','h',(0,5,0),(9.4,9,9)); m.cap('go','rm',(-9,3,3),(9,3,3),1.6); [m.crystal('cr',f't{i}',(x,y,z),(x*1.7,y*1.0+7,z*1.6),1.9,6,.9) for i,(x,y,z) in enumerate(((0,11,2),(6,9.6,2),(-6,9.6,2),(3,7,7),(-3,7,7)))]; return m
    O['trny']=trny
    def lupa(): m=base(); m.at((0,10,0),(0,0,-38)); m.cap('br','h',(0,-2.6,0),(0,4,0),1.9,1.7); m.ell('go','r',(0,12,0),(7.6,7.6,2.2)); m.ell('gl','r',(0,12,1.6),(5.8,5.8,2),None,0,mode=1); return m
    O['lupa']=lupa
    def pero(): m=base(pe=ram(.52,.9)); m.at((0,9,0),(0,0,-28)); m.blade('pe','f',(0,2,0),(0,22,0),4.6,1.4,side=(1,0,0)); m.cap('wh','q',(0,-2,1),(0,19,1),.9,.5); m.ell('go','t',(0,3,1),(1.8,1.2,1.6)); return m
    O['pero']=pero
    for k,h in(('v_hp',.97),('v_atk',.05),('v_def',.6),('v_mag',.77),('v_spd',.4)): O[k]=lambda h=h:vit(ram(h,1.1))
    def vune(): m=base(li=ram(.88,.8)); m.ell('li','b',(0,6,0),(8.4,7,7)); m.cap('go','n',(0,12.6,0),(0,14.6,0),2.4); m.poly('pk','fl',(0,18.4,0),U,V,star(5,5,.6),2,1.2); m.ell('go','fc',(0,18.4,2),(1.6,1.6,1.4)); m.ell('wh','b',(3,8,5),(1.2,2,3),None,0,mode=1); return m
    O['vune']=vune
    def repel(): m=base(gn=ram(.42,1.)); m.cap('gn','b',(0,2,0),(0,12,0),6,6); m.ell('wh','b',(0,7,0),(11,2.6,11),None,0,mode=1); m.ell('gr','t',(0,17.4,0),(4,2,4)); m.cap('re','n',(0,18.6,0),(2,20.4,2),1.9); [m.ell('wh',f'p{i}',(6+i*2.4,20+(i%2)*2.4-1,1),(1.1+.3*i,)*3) for i in range(3)]; return m
    O['repel']=repel
    def rope(): 
        m=base(); 
        for i in range(4): m.chain('br' if i%2 else 'cr',f'r{i}',[(8*math.cos(a),3+i*3.4,8*math.sin(a)) for a in np.linspace(0,math.tau,17)],[1.9]*17,0)
        m.chain('cr','e',bez([(7,15,3),(12,19,3),(5,22,3)],4),[1.6]*5); return m
    O['rope']=rope
    def rod(): m=base(); m.cap('br','p',(8,-1,0),(-7,20,0),1.5,.8); m.cap('go','h',(8.4,-1.6,0),(5,3.2,0),2.3,2); m.ell('gr','rl',(4,6,2),(2.6,2.6,1.8)); m.cap('wh','ln',(-7,20,0),(-8.6,6,0),.55); m.ell('re','fl',(-8.6,5,0),(2.1,2.4,2.1)); m.ell('wh','fl',(-8.6,3.4,0),(3,1.6,3),None,0,mode=1); return m
    O['rod']=rod
    def perla(): m=base(sh=ram(.93,.5,1.),pe=['#5c5c84','#a4a4cc','#d4d0ec','#f0ecfc','#ffffff','#ffffff']); [m.blade('sh',f's{i}',(0,1,-1),(11*math.sin(a),2+13*math.cos(a),-2),3.4,1.6,side=(math.cos(a),-math.sin(a),0)) for i,a in enumerate(np.linspace(-1.15,1.15,6))]; m.ell('sh','lo',(0,2,3),(9.6,3,6.4)); m.ell('pe','p',(0,7,4),(4.6,4.6,4.6)); return m
    O['perla']=perla
    def lepid(): m=base(); m.at((0,9,0),(0,0,-24)); m.cap('re','b',(0,2,0),(0,13,0),5.4,5); m.cap('wh','l',(0,5,0),(0,10,0),5.9,5.7,0); m.cap('go','n',(0,14,0),(0,19,0),2.6,1.2); m.ell('gl' if 'gl' in m.mats else 'wh','d',(0,22,0),(1.8,2.6,1.8)); return m
    O['lepid']=lepid
    def knof(): m=base(bu=ram(.9,1.1)); m.at((0,9,0),(62,0,-10)); m.ell('bu','b',(0,9,0),(10,2.6,10)); m.ell('bu','r',(0,10.4,0),(8,1.6,8)); [m.ell('br','h',(a,12,b),(1.5,.9,1.5),None,0,mode=1) for a,b in((2.6,2.6),(-2.6,2.6),(2.6,-2.6),(-2.6,-2.6))]; return m
    O['knof']=knof
    def strepk(): m=base(cy=ram(.5,1.2)); m.at((0,10,0),(0,0,-30)); m.ell('go','r',(0,17,0),(5.4,5.4,2)); m.ell('cy','j',(0,17,1.4),(3.2,3.2,2)); m.cap('go','k',(0,12,0),(0,-1,0),1.8); m.cap('go','k',(0,1,0),(5,1,0),1.7); m.cap('go','k',(0,5,0),(4,5,0),1.7); return m
    O['strepk']=strepk
    def polst(): m=base(pl=ram(.62,.6)); m.at((0,8,0),(24,0,-12)); m.ell('wh','p',(0,8,0),(12,4.6,9)); m.ell('wh','c1',(10,8,7),(3,2,3)); m.ell('wh','c2',(-10,8,7),(3,2,3)); m.ell('wh','c3',(10,8,-7),(3,2,3)); m.ell('wh','c4',(-10,8,-7),(3,2,3)); m.poly('go','s',(0,12.6,1),(1,0,0),(0,0,-1),star(5,4.6,.5),1,.8); return m
    O['polst']=polst
    T=dict(plamen=.05,priboj=.6,kvet=.3,hrom=.14,vanice=.52,zemetres=.09,vichr=.63,temna=.76,svato=.93,psych=.9,ocel=.58,drak=.68)
    for k,h in T.items(): O['sv_'+k]=lambda h=h,k=k:scroll(ram(h,.35 if k=='ocel' else .7 if k in('vichr','vanice') else 1.1,.8 if k in('zemetres','temna') else 1))
    return O
IT=it()
def one(a):
    k,b=a
    if b is None: i=R0(IT[k](),0 if k=='kolac' or k.startswith(('sv_','amulet','mince','plast','satek','pero','lupa','rod')) else 20,38 if k=='kolac' else 8 if k.startswith(('sv_','amulet','mince','plast','lupa','pero','satek','rod')) else 16,.98)
    else: i=R0(ball(k,b*45),0,0,1.)
    return k,b,i
if __name__=='__main__':
    from multiprocessing import Pool
    with Pool(2) as p: r=p.map(one,[(k,b) for k in BO for b in range(8)]+[(k,None) for k in IT],chunksize=4)
    B=np.zeros((24*len(BO),192,4),np.uint8); ks=list(IT); I=np.zeros((24*((len(ks)+9)//10),240,4),np.uint8)
    for k,b,i in r:
        if b is not None: j=BO.index(k); B[j*24:j*24+24,b*24:b*24+24]=cell(i)
        else:
            if max(i.shape[:2])>24: print('velké',k,i.shape); i=i[:24,:24]
            j=ks.index(k); I[j//10*24:j//10*24+24,j%10*24:j%10*24+24]=cell(i)
    G='/home/claude/m3/game/assets/'; Image.fromarray(B).save(G+'balls.png'); Image.fromarray(I).save(G+'items.png'); json.dump(ks,open('/home/claude/m3/src/items.json','w'))
    S=Image.new('RGB',(1200,760),(236,226,206)); 
    for j in range(len(BO)): q=Image.fromarray(B[j*24:j*24+24,:24]).resize((96,96),0); S.paste(q,(j%7*110+8,j//7*104+4),q)
    q=Image.fromarray(B[:,:].copy()); S.paste(q,(960,4),q); q=Image.fromarray(I).resize((960,I.shape[0]*4),0); S.paste(q,(8,216),q); S.save('/home/claude/m3/t/items.png'); print(len(ks))
