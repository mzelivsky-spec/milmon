"""Výzdoba eventů 4.7: velké kulisy pro všech pět svátků, stánek, kapr Karel, zlaté prasátko…"""
import sys,json,numpy as np
from deco import *
Wd=['#3c2014','#5c3420','#84502c','#b0743c','#d49c5c','#f0c88c']
def heart(k): return [(x*k,y*k) for x,y in HEART]
def snehul():
    m=base(o=ram(.07,1.2)); m.ell('wh','a',(0,9,0),(12.6,10.4,12)); m.ell('wh','b',(0,24,0),(9,8.4,8.6)); m.ell('wh','c',(0,36,0),(7.4,7,7.2))
    m.cap('o','n',(0,35.6,6.4),(.6,34.8,13),1.7,.5); [m.ell('bk','e',(x,38,6.4),(1.1,1.5,1.2)) for x in(-2.8,2.8)]; [m.ell('bk','e',(-3+i*1.5,32.4-(1.2 if i in(1,2,3) else 0),6.4),(.7,.7,.8)) for i in range(5)]
    [m.ell('bk','e',(0,y,8.2 if y>18 else 11.6),(1.2,1.2,1.2)) for y in(27,22,13)]
    m.chain('re','s',[(8*math.cos(a),30,7.6*math.sin(a)) for a in np.linspace(0,math.tau,17)],[2.2]*17,0); m.cap('re','s2',(5,29,6),(7.4,19,9.4),2.3,2.6); m.cap('wh','s2',(7,21,9),(7.2,20,9.2),2.8,2.8)
    m.ell('bk','h',(0,42,0),(9.6,1.3,9.6)); m.cap('bk','h',(0,43,0),(0,51,0),6,6.4); m.ell('re','h',(0,44,0),(6.7,1.6,6.7),None,0); m.ell('gn' if 'gn' in m.mats else 'le','h2',(4,45,5),(2.2,1.5,1.2),(0,0,30)); m.ell('re','h3',(3,45,6.4),(1.2,1.2,1.2))
    for s in(1,-1): m.cap('br','r',(s*8,25,0),(s*18,32,2),1.1,.7); m.cap('br','r',(s*15,30,1.4),(s*19,28,3),.7,.5); m.cap('br','r',(s*15.6,30.4,1.4),(s*17,35.6,2),.7,.5)
    return m
def kad(full=True):
    m=base(w=Wd,a=ram(.55,1.),f=['#3c4030','#5c6440','#88905c','#b4b47c','#dcd8a8','#f8f4d8'],z=['#a07c30','#c8a040','#ecd070','#fcf0b0']); 
    for i in range(18): a=i*math.tau/18; m.cap('w',f'p{i%2}',(13.6*math.cos(a),0,10*math.sin(a)),(16*math.cos(a),15,12*math.sin(a)),2.9,3)
    for y,r in((4,14.6),(12,16)): m.chain('gr','o',[((r+1.6)*math.cos(a),y,(r*.75+1.6)*math.sin(a)) for a in np.linspace(0,math.tau,25)],[1.]*25,0)
    m.ell('a','v',(0,13.6,0),(14.6,1.4,10.6)); m.ell('wh','v',(-6,14.4,5),(3,.9,1.4),None,0)
    if not full: return m
    m.ell('f','k',(2,19,1),(9.6,8.4,6),(0,0,34)); m.ell('z','k',(4.4,15.6,3),(7,4.6,5),(0,0,34),0,mode=1); m.blade('f','kf',(-3,24,0),(-10,30,-1),5,1.4,side=(1,.4,0)); m.blade('f','kt',(-9,14.6,1),(-17,24,0),6,1.6,side=(1,.6,0)); m.blade('f','kt',(-9,14.6,1),(-19,17,1),5,1.6,side=(.4,1,0))
    m.ell('wh','ko',(6.4,24,5),(3.6,3.8,2)); m.ell('bk','ko',(7.4,24.2,6.6),(1.8,2.2,1)); m.ell('wh','ko',(6.6,25.4,7.4),(.8,.8,.6)); m.ell('pk','ku',(12.4,20.4,3.6),(2.4,1.7,2.4)); m.ell('bk','ku',(13.6,20.4,4.6),(1,.7,1.4)); m.cap('z','kv',(11,18.6,5.6),(12.4,14.8,7),.8,.5)
    return m
def kapr():
    m=base(f=['#3c4030','#5c6440','#88905c','#b4b47c','#dcd8a8','#f8f4d8'],z=['#a07c30','#c8a040','#ecd070','#fcf0b0']); m.ell('f','k',(0,12,0),(16,9,6)); m.ell('f','k',(9,12.4,0),(8.6,7.2,5.6)); m.ell('z','k',(2,6.4,2),(15,5,5),None,0,mode=1); m.cap('f','k',(-13,12,0),(-19,12.6,0),4,2.6)
    for a,b in(((-18,13,0),(-27,22,0)),((-18,12,0),(-27,3.4,0))): m.blade('f','kt',a,b,6.4,1.4,side=(.6,1,0))
    m.blade('f','kf',(3,19,0),(-6,27,0),9,1.2,side=(1,.2,0)); m.blade('z','kb',(4,5,3),(-1,-1.4,4),4,1.2,side=(1,.2,0)); m.blade('z','kp',(6,9,5),(-1,6,8),4,1.2,side=(0,1,0))
    for i in range(5):
        for j in range(3): m.ell('f',f'sup{(i+j)%2}',(-10+i*3.6+(j%2)*1.8,9+j*3.4,4.8-abs(j-1)*.5),(1.9,1.7,1.2))
    m.ell('wh','ko',(11.4,14.6,4.8),(3,3.2,1.8)); m.ell('bk','ko',(12.2,14.6,6.2),(1.6,1.9,1)); m.ell('wh','ko',(11.6,15.8,7),(.7,.7,.5)); m.ell('pk','ku',(17.4,10.6,2),(2,1.6,2.2)); m.ell('bk','ku',(18.6,10.6,2.8),(.9,.6,1.2)); m.cap('z','kv',(16,8.6,3.4),(17,5.4,4.4),.7,.5); return m
def stanek(c1,c2,kind):
    m=base(w=Wd,p=c1,q=c2,g=['#4a2410','#7c401c','#b0662c','#d48c44','#ecb470','#fcdcac'],y=ram(.14,1.1),o=ram(.08,1.1))
    for s in(1,-1):
        for z in(-9,11): m.cap('w','s',(s*23,0,z),(s*23,49,z),1.9)
    m.poly('w','d',(0,9,10),U,V,[(23,8),(-23,8),(-23,-9),(23,-9)],2,.5); m.poly('w','c',(0,18.4,8),U,V,[(26,1.8),(-26,1.8),(-26,-1.8),(26,-1.8)],7,.6)
    for i in range(6): m.cap('w','dd',(-20+i*8,1,12.2),(-20+i*8,15,12.2),.5)
    m.poly('q','z',(0,33,-6),U,V,[(22,14),(-22,14),(-22,-16),(22,-16)],1,.2)
    n=9
    for i in range(n):
        x0=-28+i*56/n; mt='p' if i%2==0 else 'q'; k=56/n
        for j in range(4): y=61-j*4; z=-9+j*7.4; m.cap(mt,'st'+str(i%2),(x0+k/2,y,z),(x0+k/2,y-4,z+7.4),k/2+.5,k/2+.5)
        m.ell(mt,'sv'+str(i%2),(x0+k/2,43.4,21.4),(k/2+.4,4.4,1.4))
    m.cap('go','sp',(-29,62,-9),(29,62,-9),1.6)
    if kind=='pern':
        for x in(-17,-6): m.poly('g','h',(x,28,14),U,V,heart(.86),1.6,1); m.poly('wh','h',(x,28,15.8),U,V,heart(.42),.6,.4)
        for i,x in enumerate((4,11.6)): m.ell('g','k',(x,24.6,14),(3.6,3.8,1.6)); m.ell('re','k',(x,24.6,15.8),(1.3,1.3,.6))
        m.cap('re','hr',(19,20,11),(19,26,11),2.6); m.ell('wh','hr',(19,26.4,11),(2.6,1,2.6)); m.chain('re','hr2',[(21.6,21.6,11),(24,23.4,11),(21.8,25,11)],[.7]*3,0)
        [m.ell(['y','re','a' if 'a' in m.mats else 'wh'][i%3],'zar',(-24+i*6,45.6-abs(i%2)*1.6,23.4),(1.5,1.8,1.5)) for i in range(9)]
    if kind=='lim':
        m.cap('gl','j',(-14,20,11),(-14,30,11),4.4,4.8); m.cap('y','j',(-14,20.6,12),(-14,27,12),4,4.2); m.ell('y','jl',(-14,31,12),(3,1.2,3)); 
        for i,x in enumerate((-3,4,11)): m.cap('gl','k',(x,20,12),(x,25.6,12),2.2,2.6); m.cap(['y','o','pk'][i],'k',(x,20.4,12.8),(x,24,12.8),2,2.2); m.cap('re','kb',(x+.6,24,12),(x+2.6,30,12),.6)
        for x,y in((18,21),(21.4,21),(19.8,24)): m.ell('y','ci',(x,y,12),(2.2,1.9,2)); 
    return m
def lucerna():
    m=base(y=['#e08818','#f8b838','#ffe070','#fff4b8','#ffffff']); m.cap('bk','p',(0,0,0),(0,30,0),1.7,1.3); m.ell('bk','p',(0,1,0),(5,2.4,5)); m.ell('bk','p',(0,31,0),(4.4,1.3,4.4)); m.cap('y','l',(0,33,0),(0,39,0),3.6,3.9)
    for i in range(4): a=i*math.pi/2+.6; m.cap('bk','r',(3.9*math.cos(a),32,3.9*math.sin(a)),(4.4*math.cos(a),40,4.4*math.sin(a)),.7)
    m.cap('bk','s',(0,41,0),(0,45.6,0),5.2,1.2); m.ell('go','s2',(0,47,0),(1.3,1.5,1.3))
    for s in(1,-1): m.ell('re','m',(s*3.8,27,2),(3.6,2.4,1.8),(0,0,s*20)); m.cap('re','m2',(s*1,26,2.4),(s*3.4,20,3),1.3,1.6)
    m.ell('re','mm',(0,27,3),(1.7,1.7,1.7)); return m
def oblouk():
    m=base(r=ram(.96,1.1),k=ram(.92,.7),b=ram(.88,.45)); P=[(16*math.sin(t)**3*1.72,33+(13*math.cos(t)-5*math.cos(2*t)-2*math.cos(3*t)-math.cos(4*t))*1.62) for t in np.linspace(.0,math.tau,45)[:-1]]
    for i,(x,y) in enumerate(P):
        rs=np.random.RandomState(i); m.ell('le',f'l{i%3}',(x+rs.normal(0,1),y+rs.normal(0,1),-1.6),(3.4,2.8,2)); m.ell(['r','k','wh','r','b'][i%5],f'r{i%4}',(x,y,1.6),(3,2.9,2.6)); m.ell(['r','k','wh','r','b'][i%5],f'q{i%4}',(x+.4,y+.5,3.9),(1.3,1.2,.8))
    m.poly('wh','kv',(0,4,1),U,V,[(20,4),(-20,4),(-20,-4),(20,-4)],5,.6); [m.poly('k','kv2',(-14+i*9.4,4,6.2),U,V,heart(.26),.8,.4) for i in range(4)]
    for i in range(17): rs=np.random.RandomState(i+90); x=-18+i*2.3; m.ell('le',f'kl{i%2}',(x,8.4+rs.rand()*1.4,3+rs.rand()*3),(2.4,2,2)); (i%2==0) and m.ell(['r','k','wh','b'][i//2%4],f'kr{i%4}',(x,10.4+rs.rand()*2,5.6),(2.3,2.1,2))
    return m
def balonky():
    m=base(r=ram(.985,1.1),k=ram(.92,.7),v=ram(.80,.8),l=ram(.60,.8)); 
    for i,(x,y,c,k) in enumerate(((-10,37,'r',1.35),(10,39,'k',1.3),(0,51,'v',1.4),(-17,53,'l',1.1),(17,55,'r',1.1))): m.poly(c,f'b{i}',(x,y,i%3-1),U,V,heart(k),3.6,3); m.ell('wh',f'b{i}',(x+3*k,y+4*k,4.6),(1.4,1.8,.8)); None
    g=gift(ram(.92,.7),WH); m.ell('re','g',(0,15,0),(2,2,2)); m.poly('k','bx',(0,6.4,0),U,V,[(8,6.8),(-8,6.8),(-8,-6.8),(8,-6.8)],7,.8); m.poly('k','bl',(0,13.6,0),U,V,[(9,2),(-9,2),(-9,-2),(9,-2)],8,.7); m.poly('wh','bx',(0,6.4,0),U,V,[(1.8,12),(-1.8,12),(-1.8,-9),(1.8,-9)],40,.2,mode=1); return m
def kosik():
    m=base(w=['#5c3818','#8c5c28','#b88440','#dcac60','#f4d090','#fff0c4'],a=ram(.93,.8),b=ram(.55,.9),c=ram(.30,.9),d=ram(.14,1.),e=ram(.75,.7))
    for i in range(20):
        a=i*math.tau/20
        for j in range(3): m.ell('w',f'k{(i+j)%2}',((12+j*1.7)*math.cos(a),2.6+j*4,(8.6+j*1.2)*math.sin(a)),(2.9,2.6,2.6))
    m.chain('w','o',[(17*math.cos(a),14,12*math.sin(a)) for a in np.linspace(0,math.tau,25)],[2]*25,0); m.chain('w','h',[(16*math.cos(a),14+17*math.sin(a),0) for a in np.linspace(0,math.pi,17)],[1.7]*17,0)
    for i in range(14): a=i*2.4; m.blade('le','tr',(10*math.cos(a),13,7*math.sin(a)),(13*math.cos(a),19,9.6*math.sin(a)),1.8,.5)
    for i,(x,y,z,c) in enumerate(((-8,18,4,'a'),(0,19,6,'b'),(8,18,4,'c'),(-4,23,-1,'d'),(5,23.4,-1,'e'))): m.ell(c,f'v{i}',(x,y,z),(4.6,5.8,4.6),(0,0,(i-2)*8)); m.ell('wh',f'v{i}',(x,y,z),(9,1.1,9),(0,0,(i-2)*8),0,mode=1)
    for s in(1,-1): m.ell('a','m',(s*4,32.4,1.6),(3.8,2.5,1.6),(0,0,s*20))
    m.ell('a','mm',(0,31.6,2.4),(1.7,1.7,1.7)); return m
def stromek():
    m=base(a=ram(.93,.8),b=ram(.55,.9),c=ram(.30,.9),d=ram(.14,1.),e=ram(.75,.7),t=ram(.05,.8)); m.cap('t','k',(0,0,0),(0,10,0),6.4,8.6); m.ell('t','k',(0,10.6,0),(9.6,1.8,9.6)); m.ell('br','k2',(0,11.6,0),(8,1.2,8)); m.ell('wh','k',(0,5,0),(12,1.1,12),None,0,mode=1)
    m.cap('br','v',(0,11,0),(0,27,0),1.8,1.4); rs=np.random.RandomState(4); E_=[]
    for i,(x,y) in enumerate(((-17,41),(-11,51),(-3,56),(6,55),(14,48),(18,38),(-19,31),(20,29),(3,46),(-7,42))):
        y0=18+(i*5)%11; m.bezcap('br','v',[(0,y0,0),(x*.4,y0+(y-y0)*.3,rs.normal(0,2)),(x,y,rs.normal(0,3))],1.2,.5) if hasattr(m,'bezcap') else m.chain('br','v',[(0,y0,0),(x*.5,y0+(y-y0)*.42,0),(x,y,0)],[1.3,.95,.5],0)
        for k in(.55,.75,1): m.ell(['gn' if 'gn' in m.mats else 'le','pk'][int(k*4+i)%2],f'p{i%3}',(x*k+rs.normal(0,1),y0+(y-y0)*k+1.4,1.4),(1.5,2.1,1.4),(0,0,-x*2))
    for i,(x,y) in enumerate(((-16,34),(-9,44),(1,49),(10,44),(17,30),(5,38),(-6,34),(13,22),(-14,23))): c='abcde'[i%5]; m.cap('wh','n',(x,y+3,3),(x,y+7,2),.35); m.ell(c,f'v{i}',(x,y,3.4),(3,3.9,3)); m.ell('wh',f'v{i}',(x,y,3.4),(6,.8,6),None,0,mode=1)
    m.chain('pk','ma',[(-3,27,3),(-6,20,4)],[1.2,1.4],0); m.chain('pk','ma',[(1,27,3),(4,20,4)],[1.2,1.4],0); m.ell('pk','ma2',(-1,27,3),(4.4,2.2,1.8)); return m
def beran():
    m=base(k=['#5c3014','#94582c','#c88844','#e8b468','#fcdc9c','#fff4d0'],m=['#e8dcd0','#f8f0e4','#ffffff','#ffffff'],b=ram(.58,.9)); m.ell('gl','t',(0,1,0),(16,1.4,10)); m.ell('k','b',(-1,9,0),(11.6,7.6,7)); rs=np.random.RandomState(2)
    for i in range(26): a=rs.rand()*math.tau; q=rs.rand()*1.1; m.ell('k',f'v{i%3}',(-1+10.4*math.cos(a)*math.cos(q),9.6+6.6*math.sin(q),6.4*math.sin(a)*math.cos(q)),(2.7,2.5,2.5))
    for i in range(16): a=i*.9; m.ell('m','c',(-1+7.6*math.cos(a)*(i/16),16+(1-i/16)*1.2,5*math.sin(a)*(i/16)),(2.2,1,2))
    m.ell('k','h',(9.6,18.4,2),(6,6,5.4)); m.ell('k','h',(13.4,16,4),(4,3.4,3.4)); m.ell('m','c2',(8.4,23.6,2),(4.6,2,4)); [m.ell('k','u',(8.4+s*6.4-1,20.6,3-s*3),(3.6,1.7,1.8),(0,0,-s*28)) for s in(1,-1)]; m.ell('bk','e',(10.8,19.8,7.2),(1.1,1.5,.9)); m.ell('bk','e',(15,19.2,5.6),(1,1.4,.9)); m.ell('bk','n',(16.2,16.6,6.4),(1.1,.8,.8))
    m.chain('b','ma',[(6.6+5.4*math.cos(a)*.7,12.4+1.6*math.sin(a),1+5*math.sin(a)) for a in np.linspace(0,math.tau,13)],[1.2]*13,0); [m.ell('b','m2',(9+s*2.8,10.6,6.4),(2.8,1.9,1.3),(0,0,s*18)) for s in(1,-1)]; [m.cap('w' if 'w' in m.mats else 'br','l',(x,0,z),(x,5,z),2) for x in(-7,6) for z in(3,)]; return m
def slunec():
    m=base(w=Wd,p=ram(.985,1.1),q=['#d8d0c8','#f0e8e0','#ffffff','#ffffff'],b=ram(.55,.95)); m.cap('wh','t',(-4,0,-3),(2,44,-3),1.5,1.3); n=12
    for i in range(n):
        a=i*math.tau/n; b=(i+1)*math.tau/n; c=(a+b)/2
        for j in range(5): r=4+j*5.6; m.cap('p' if i%2 else 'q',f's{i%2}',(3+r*math.cos(c)*.98,45-j*j*.62-j*.9,-3+r*math.sin(c)*.9),(3+(r+4)*math.cos(c),44-(j+1)**2*.62-j*.9,-3+(r+4)*math.sin(c)*.9),1.6+j*1.4,2.4+j*1.5)
    m.ell('go','v',(3,47.6,-3),(1.8,2,1.8))
    m.poly('b','l',(8,5.4,8),(1,0,0),(0,.35,-.94),[(15,6.6),(-15,6.6),(-15,-6.6),(15,-6.6)],1.2,.5); 
    for i in range(5): m.poly('q','l',(-4+i*6,5.4,8),(1,0,0),(0,.35,-.94),[(1,9),(-1,9),(-1,-9),(1,-9)],8,.2,mode=1)
    m.cap('q','po',(-6,8.4,6),(-6,9.4,1),2.6); m.ell('re','mic',(20,4.2,14),(4.2,4.2,4.2)); m.ell('wh','mic',(20,4.2,14),(1.6,9,9),(0,30,20),0,mode=1); return m
def hrad():
    m=base(s=['#a07038','#c89850','#e4bc74','#f4d898','#fcecc0','#fffae0'],b=ram(.55,1.),r=ram(.985,1.1)); m.ell('s','z',(0,1,0),(20,3.4,12)); m.poly('s','h',(0,8,0),U,V,[(13,8),(-13,8),(-13,-8),(13,-8)],7,.8)
    for x,z,h in((-13,3,17),(13,3,17),(0,-3,25)):
        m.cap('s',f'v{x}',(x,1,z),(x,h,z),5.2,4.8); m.ell('s',f'v{x}',(x,h+1,z),(5.8,1.8,5.8)); [m.ell('s',f'c{x}',(x+4.6*math.cos(a),h+3.4,z+4.6*math.sin(a)),(1.5,1.9,1.5)) for a in np.linspace(0,math.tau,7)[:-1]]
        m.cap('br','p',(x,h+3,z),(x,h+13,z),.6); m.poly('r' if x else 'b','pp',(x+3.8,h+10.4,z),U,V,[(3.6,0),(-3.4,2.8),(-3.4,-2.8)],.6,.2)
    for x in(-8,-4,4,8): m.ell('s','cc',(x,17,6),(1.6,1.8,1.6))
    m.poly('bk','d',(0,5,7.4),U,V,[(3,-5),(3,1),(0,4.4),(-3,1),(-3,-5)][::-1],1,.2,mode=1); m.ell('bk','o',(-13,11,8),(1.2,1.9,2),None,0,mode=1); m.ell('bk','o',(13,11,8),(1.2,1.9,2),None,0,mode=1); m.poly('pk','mu',(-6,4,8.6),U,V,star(5,2.6,.5),1,.5); m.ell('wh','mu2',(7,3.4,9),(2.2,1.8,1.2)); m.ell('b','ky',(21,4,8),(3.6,4,3.6)); m.chain('b','ky2',[(17.6,7,8),(21,12,8),(24.4,7,8)],[.7]*3,0); return m
def strasak():
    m=base(o=ram(.075,1.15),y=['#c86008','#f49c14','#ffd038','#ffec78','#fffac8','#ffffff'],s=['#8c6420','#b88c34','#dcb858','#f4dc8c','#fff4c0'],k=ram(.985,.9),v=ram(.74,.75),w=Wd)
    m.cap('w','t',(0,0,-1),(0,34,-1),1.7); m.cap('w','t',(-20,29,-1),(20,29,-1),1.5); m.cap('v','k',(0,14,0),(0,30,0),8,7); [m.cap('v','r',(s*6,29,0),(s*17,28,0),4,3.4) for s in(1,-1)]
    for s in(1,-1): [m.blade('s','sl',(s*17,28,0),(s*(22+i%2*2),24+i*3,1+i%2),1.6,.6) for i in range(5)]
    for i in range(9): x=-8+i*2; m.blade('s','sd',(x*.8,13,2),(x*1.1,5+i%3*1.6,2+i%2),1.8,.6)
    for x,y,c in((-3,22,'o'),(4,17,'re'),(3,26,'go')): m.poly(c,'z',(x,y,7.4),U,V,[(2.6,2.6),(-2.6,2.6),(-2.6,-2.6),(2.6,-2.6)],.6,.2)
    [m.ell('o','h',(4.4*math.cos(i*math.tau/7),41,4.4*math.sin(i*math.tau/7)),(5.6,7.6,5.6),None,.6) for i in range(7)]
    for x in(-3.6,3.6): m.poly('y','h',(x,42.6,8),U,V,[(0,2.4),(2.4,-1.4),(-2.4,-1.4)][::-1],30,.2,mode=1)
    m.poly('y','h',(0,37.6,8),U,V,[(5.4,1.8),(2.6,.4),(0,1.4),(-2.6,.4),(-5.4,1.8),(-2.6,-2.2),(2.6,-2.2)],30,.2,mode=1)
    m.ell('bk','c',(0,48,0),(13,1.6,11)); m.cap('bk','c',(0,49,0),(2,57,0),6.4,3); m.cap('bk','c',(2,57,0),(7,61,0),2.8,.9); m.ell('v','c2',(0,50,0),(6.8,1.4,6.8)); m.chain('re','sa',[(6.6*math.cos(a),33,6*math.sin(a)) for a in np.linspace(0,math.tau,13)],[1.9]*13,0); return m
def kotel():
    m=base(z=['#207018','#38a828','#68dc48','#a8f880','#e4ffc8','#ffffff'],w=Wd,f=['#c83808','#f07818','#ffb830','#ffe878','#fffcd0']); m.ell('bk','k',(0,13,0),(13.6,11.4,12)); m.ell('bk','o',(0,22,0),(12.4,2.4,11)); m.ell('z','v',(0,23,0),(10.6,1.6,9.2))
    for x,y,z,r in((-4,25,3,2.8),(3,26,2,3.6),(6,24.6,5,2),(-1,30,2,1.6),(-7,24.4,-1,2)): m.ell('z',f'b{r}',(x,y,z),(r,r,r)); m.ell('wh',f'b{r}',(x+r*.3,y+r*.4,z+r*.7),(r*.3,r*.3,r*.3))
    for a in(-.4,1.2,2.8,4.4): m.cap('bk','n',(9*math.cos(a),5,8*math.sin(a)),(11*math.cos(a),0,10*math.sin(a)),1.7)
    for i in range(6): a=i*math.tau/6; m.cap('w','d',(12*math.cos(a),1.4,9*math.sin(a)+2),(-3*math.cos(a),2.4,-2*math.sin(a)+4),1.7)
    for x,h in((-6,7),(0,9),(6,7),(-10,5),(10,5)): m.blade('f','pl',(x,1,11),(x*.9,h,11),2.6,1); 
    m.cap('w','le',(5,24,-2),(14,38,-6),1.2,1); m.chain('gr','u',[(-13,20,3),(-17,17,3),(-14,14,3)],[1]*3,0); return m
def dynhrom():
    o=ram(.075,1.15); m=base(o=o,p=ram(.10,1.1),y=['#c86008','#f49c14','#ffd038','#ffec78','#fffac8','#ffffff'],s=['#8c6420','#b88c34','#dcb858','#f4dc8c','#fff4c0'])
    m.poly('s','b',(0,5,-4),U,V,[(18,5),(-18,5),(-18,-5),(18,-5)],8,1); [m.cap('s','b2',(-17+i*2.4,1+(i*7)%9,4.4),(-15+i*2.4,1+(i*5)%8,4.4),.5) for i in range(14)]
    for n,(x,y,z,k,c,f) in enumerate(((-11,10,1,1.0,'o',1),(9,10,2,1.12,'p',1),(-1,21,-3,.86,'o',0),(17,0,8,.7,'o',0),(-2,0,10,.62,'p',0))):
        [m.ell(c,f'd{n}',(x+4.4*k*math.cos(i*math.tau/7),y+7*k,z+4.4*k*math.sin(i*math.tau/7)),(5.6*k,7*k,5.6*k),None,.6) for i in range(7)]; m.cap('le',f's{n}',(x,y+13*k,z),(x-1.4,y+17*k,z),1.6*k,1.1*k)
        if f:
            for q in(-3.6,3.6): m.poly('y',f'd{n}',(x+q*k,y+9*k,z+7),U,V,[(0,2.4*k),(2.4*k,-1.4*k),(-2.4*k,-1.4*k)][::-1],9,.2,mode=1)
            m.poly('y',f'd{n}',(x,y+4.4*k,z+7),U,V,[(5.4*k,1.6*k),(2.6*k,.3),(0,1.3*k),(-2.6*k,.3),(-5.4*k,1.6*k),(-2.6*k,-2*k),(2.6*k,-2*k)],9,.2,mode=1)
    return m
def prasatko():
    G=['#7c4408','#b87414','#e8a828','#ffd050','#ffec98','#fffbe0']; m=base(g=G); m.ell('g','b',(-1,10,0),(11,8.4,8)); m.ell('g','h',(9,12.4,3),(6.4,6.2,5.8)); m.ell('g','r',(14,11.4,6),(2.8,2.7,2.2)); [m.ell('bk','n',(14.4+s*1,11.4,8),(.5,.9,.6)) for s in(1,-1)]; [m.ell('bk','e',(x,14.4,z),(.9,1.3,.9)) for x,z in((8.4,8.4),(13.4,6))]
    for s,z in((1,5),(-1,-1)): m.blade('g','u',(6+s*0,17,z),(3+s*1,22.4,z+1),3.4,1.2,side=(1,0,.3))
    for x,z in((-7,4),(-6,-4),(5,5),(6,-3)): m.cap('g','l',(x,5,z),(x,0,z),2.6,2.2)
    m.chain('g','o',[(-12,12,0),(-15,14,1),(-14,17,1),(-12.4,15,2)],[1.1,1,.8,.6],0); [m.cap('wh','kr',(-6+i*4,17.8,5),(-6+i*4,16,6),.7) for i in range(0)]; m.ell('wh','b',(-4,15.4,5.6),(2.6,1.5,1.4),(0,0,-10)); return m
PR=dict(kadp=(lambda:kad(False),0,22,1.08),kapr=(kapr,0,4,1.),snehul=(snehul,0,12,.98),kad=(kad,0,22,1.08),stanek=(lambda:stanek(ram(.985,1.1),['#d8d0c8','#f0e8e0','#ffffff','#ffffff'],'pern'),14,14,1.),lucerna=(lucerna,20,10,1.),oblouk=(oblouk,0,6,1.),balonky=(balonky,12,8,1.),kosik=(kosik,16,18,1.),stromek=(stromek,0,8,1.),beran=(beran,0,14,1.25),slunec=(slunec,10,20,1.),limo=(lambda:stanek(ram(.135,1.1),['#d8d0c8','#f0e8e0','#ffffff','#ffffff'],'lim'),14,14,1.),hrad=(hrad,14,20,1.),strasak=(strasak,8,8,.98),kotel=(kotel,16,18,1.),dynhrom=(dynhrom,8,12,1.),prasatko=(prasatko,0,12,1.))
if __name__=='__main__':
    ks=[a for a in sys.argv[1:] if a in PR] or list(PR); O={}
    for k in ks:
        f,y,p,s=PR[k]; O[k]=render(f(),'f',yaw=y,pitch=p,scale=s,W=130,H=190,lines=1.3); print(k,O[k].shape[1::-1],flush=True)
    np.savez_compressed('/home/claude/m3/src/deco47.npz',**{**(dict(np.load('/home/claude/m3/src/deco47.npz')) if __import__('os').path.exists('/home/claude/m3/src/deco47.npz') else {}),**O})
    x=y=h=0; P=Image.new('RGB',(1500,900),(150,196,130))
    for k,o in O.items():
        q=Image.fromarray(o); q=q.resize((q.width*3,q.height*3),0)
        if x+q.width>1500: x=0; y+=h+6; h=0
        P.paste(q,(x,y),q); x+=q.width+12; h=max(h,q.height)
    P.crop((0,0,1500,min(900,y+h+6))).save('/home/claude/m3/t/deco47.png')
