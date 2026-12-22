"""Pohledy zezadu k šesti podobám z Milanovy předlohy (předky převádí mons5.py)"""
from shiba2 import *
from khead import khead,kmats
import shiba4 as S4
GOLD=['#5c2c10','#a4601c','#d08c34','#eeb458','#fcd084','#ffe8b4']; ORA=['#4c1c08','#8c3c10','#c0641c','#e48a30','#f8b050','#ffd484']
def gbase(m,fur=GOLD):
    base(m,fur); m.mat('pk',['#8c3c58','#c8687c','#f0a0a8','#fcc4c0','#ffdcd4','#fff0ea'],t=(.13,.27,.42,.60,.82)); m.mat('go',['#7a4410','#b87a1c','#ecb434','#ffd95c','#fff094','#fffde0'],w=1.4); m.mat('ho',['#140c10','#2a1c20','#443034','#64484c','#8c6c6c','#c0a49c'])
    m.mat('rc',['#2c0808','#541410','#84241c','#ac3c2c','#d06048','#f09878']); m.mat('ir',['#50505c','#84848c','#b0b0b4','#d4d4d4','#f0f0ec','#ffffff'],w=1.6); m.mat('sm',['#4c4444','#5c5452','#706660','#847a72','#988e84','#aca298'],t=(.1,.3,.5,.7,.9),glow=2)
    m.mat('pu',['#b88088','#dcacac','#f4d0c8','#fcece0','#fffaf4','#ffffff'],t=(.12,.24,.36,.52,.74)); m.mat('an',['#9c5860','#d08c8c','#f4bcb4','#fcdcd0','#fff2e6','#ffffff'],t=(.12,.26,.40,.56,.78),w=1.3); m.mat('fl',['#a03c5c','#dc6880','#f890a0','#ffb4bc','#ffd4d4','#fff0ec'],t=(.10,.24,.4,.58,.8),w=1.3); m.mat('sp',['#f8e8a0','#fff0b8','#fff6cc','#fffadc','#ffffff','#ffffff'],t=(.02,.1,.2,.3,.5))
    m.mat('dk',['#180c0c','#2c1a18','#402a26','#583c34','#745448','#98786a']); m.mat('fi',['#8c1c10','#d84018','#f87820','#ffac30','#ffdc64','#fff8c0'],t=(.02,.14,.30,.50,.74),glow=2); m.mat('fo',['#7a1c10','#b83818','#e46c20','#fc9c34','#ffc85c','#ffeca0'],t=(.10,.24,.42,.62,.84))
def collar(m,c,ax,r,mat='rc',spikes=True,n=26):
    for i,(p,k) in enumerate(ringpts(n,c,ax,r,r+.8)): m.ell(mat,'co',p,(2.3,2.6,2.3))
    if spikes:
        for i,(p,k) in enumerate(ringpts(10,c,ax,r+1,r+1.8,.3)): m.crystal('ir',f'cs{i}',p,p+k*5.6,2.1,5,.85,.3,1)
def wisp(m,p,h,F,mat='sm',r=1.5,g='w',ph=0):
    R=N(np.cross((0,1,0),F)); m.chain(mat,g,[tuple(A(*p)+R*(2.6*math.sin(ph+i*1.15))+A(0,h*i/6,0)) for i in range(7)],[r*.8,r*1.1,r*1.2,r*1.05,r*.9,r*.7,r*.4],1)
def flower2(m,g,p,F,r=3.0):
    R=N(np.cross((0,1,0),F)); U=np.cross(F,R)
    for i in range(5): a=i*1.2566+.3; m.ell('fl',f'{g}{i}',tuple(A(*p)+R*r*math.cos(a)+U*r*math.sin(a)),(r*.74,)*3)
    m.ell('go',f'{g}c',tuple(A(*p)+F*r*.7),(r*.5,)*3)
def loc(m,p): return np.linalg.solve(m.R,A(*p)-m.T)
def tp1(v='b'):
    m=Mon(); gbase(m); F=F_(v)
    m.ell('fu','body',(-7,11.5,0),(11.6,10.4,11.4)); m.cap('fu','body',(-3,17,0),(5,27,0),10,8,5); m.ell('cr','body',(7.4,18,0),(6.4,10.4,7.4),None,4); m.ell('cr','body',(2,5,0),(12,5,9),None,0,mode=1)
    for z in(5.4,-5.4):
        dx=0 if z>0 else 2.4; g=f'pf{z}'; m.cap('fu',g,(8+dx,20,z),(9.6+dx,8,z),4.5,3.7,3); m.cap('cr',g,(9.7+dx,7,z),(10+dx,3.6,z),3.8,3.6,1); paws(m,g,11.6+dx,2.7,z,(4.7,2.8,4.1))
        g=f'pb{z}'; m.ell('fu',g,(-6+dx,9.4,z*1.75),(9.4,8.6,5.2),(0,0,-12)); paws(m,g,3.4+dx,2.6,z*2.05,(6.2,2.7,4))
    pts,r=curl(m,-18,17.5,1,8.2,[4.4,5.6,6.4,6.4,5.4,3.8],-95,-430,n=12,dz=3); m.ell('cr','tail',(-18.4,17.4,2),(6.6,6.6,9),None,0,mode=1)
    for i,(p,k) in enumerate(ringpts(22,(3.4,29.4,0),(.30,.95,0),9.4,10)): m.ell('pk','co',p,(1.9,2.0,1.9))
    m.at((6,34,0),(0,-10,0)); P,L=head(m,(8,42,0),1.12,.52,ear=.86); m.home(); return m
def kp1(v='b'):
    m=Mon(); gbase(m); F=F_(v)
    m.ell('fu','body',(-7,17,0),(13.4,10.6,10.2)); m.ell('fu','body',(4,18.5,0),(9.6,10.4,9.6)); m.ell('cr','body',(9,16,0),(6.6,9.4,7.8),None,4); m.ell('cr','body',(-4,6.4,0),(16,5.6,8),None,0,mode=1)
    for z,dx in((6,0),(-6,2.6)):
        m.cap('fu',f'pf{z}',(5+dx,13,z),(6.4+dx,7,z),4.7,3.9,3); m.cap('cr',f'pf{z}',(6.4+dx,6,z),(6.8+dx,3.4,z),3.9,3.6,1); paws(m,f'pf{z}',8.4+dx,2.6,z,(4.7,2.8,4.2))
        m.ell('fu',f'pb{z}',(-14+dx,13,z*.98),(7.8,8.6,5.4)); m.cap('fu',f'pb{z}',(-15+dx,8,z),(-15+dx,5,z),4.2,3.8,2); m.cap('cr',f'pb{z}',(-14.6+dx,5.0,z),(-13.8+dx,3.4,z),3.9,3.6,2); paws(m,f'pb{z}',-12.2+dx,2.6,z,(4.9,2.8,4.2))
    pts,r=curl(m,-16.5,32,1,8.6,[4.6,5.8,6.6,6.4,5.4,3.6],-112,-420,n=12,dz=3); m.ell('cr','tail',(-16.8,32,2),(6.6,6.6,9),None,0,mode=1); m.ell('cr','tail',pts[-1],(4.8,4.8,5),None,0,mode=1)
    collar(m,(7.4,28,0),(.34,.94,0),9.6); wisp(m,(-28,4,14),17,F,g='w1'); wisp(m,(24,4,8),15,F,g='w2',ph=2)
    m.at((8,34,0),(0,-10,0)); P,L=head(m,(12,40.4,0),1.10,.55,ear=.88); m.home(); return m
def tp2(v='b'):
    m=Mon(); gbase(m); F=F_(v); adult(m,v,far=7,sock='cr')
    pts,r=curl(m,-27,57,1,12,[6,7.6,8.8,8.6,7,4.4],-110,-430,n=14,dz=4)
    for i in range(3,15): m.ell('cr','tail',tuple(A(*pts[i])+N(A(*pts[i])-A(-27,57,2))*3.4),(r[i]*.9,r[i]*.9,r[i]*1.1),None,0,mode=1)
    for i in range(4,13): q=N(A(*pts[i])-A(-27,57,2)); t=N(A(*pts[i])-A(*pts[i-1])); m.blade('cr','tail',tuple(A(*pts[i])+q*r[i]*.4),tuple(A(*pts[i])+q*(r[i]+3.6)+t*6),3.4,2,side=tuple(q),k=1,sharp=1.2)
    # srpek a hvězdný prach na boku
    crescent(m,'cr7',(-22,40,11.2),(-.15,.05,1),5.4,'sp',1.2,.42,1.3)
    rn=np.random.RandomState(3)
    for i in range(22): x=rn.uniform(-16,14); y=43+3*math.sin(x*.3)+rn.normal()*2.4; m.ell('sp','body' if x>-12 else 'h7',(x,y,11),(.7+rn.rand()*.6,)*2+(5,),None,0,mode=1)
    # obláčky kolem kotníků
    for i,(x,z,far) in enumerate(((16,6.8,0),(23,-6.8,0),(-25.4,6.8,0),(-30,-6.8,0))):
        for q in range(7): a=q*.9; m.ell('pu',f'pu{i}',(x+5.4*math.cos(a),11+1.2*math.sin(a*2),z+5.2*math.sin(a)),(3.2,3,3.2),None,2)
        m.blade('pu',f'pu{i}',(x-3,12,z+2),(x-13,20,z+4),3.2,1.6,side=(0,1,0),k=1,sharp=1.2)
    # stuha
    S4.ribbon(m,'pk','rb1',bez([(16,60,13),(2,72,18),(-10,58,19),(4,44,17),(12,36,17),(-2,30,20),(-12,26,20)],16),lambda t:1.4+2.2*math.sin(math.pi*min(1,t*.9+.06)),F); S4.ribbon(m,'pk','rb2',bez([(20,60,-10),(38,66,-14),(46,52,-10),(36,40,-8),(42,28,-8),(50,20,-8)],14),lambda t:1.3+2.0*math.sin(math.pi*min(1,t*.9+.06)),F)
    turn(m,v); P,L=head(m,(28,68,0),1.08,.74,ear=.86)
    for z in(1,-1):
        Q=bez([P(1,12,z*6),P(-2,20,z*11),P(0,24,z*17),P(-2,32,z*15)],6); m.chain('an',f'an{z}',Q,[2.3,2.2,2,1.8,1.6,1.4,1.1],1)
        for q,(k,dy,dz,l) in enumerate(((2,1,-.5,8),(3,.3,1,8),(4,1,-.6,7),(5,.5,.9,6))): a=A(*Q[k]); b=a+N(A(0,dy,z*dz))*l; m.cap('an',f'an{z}',tuple(a),tuple(b),1.6,1.0,1); m.ell('fl',f'ab{z}{q}',tuple(b),(2.1,2.1,2.1))
        m.ell('fl',f'at{z}',tuple(Q[-1]),(2.2,2.2,2.2)); flower2(m,f'fw{z}',P(0,9,z*14),F,3.4)
    m.home(); return m
PAL=dict(t1=['#a87840','#dcb068','#fcdc98','#fff0c4','#fffae4','#ffffff'],t2=['#94486c','#cc7c9c','#f4a8c0','#fccad8','#ffe4ec','#fffafc'],t3=['#584484','#8470b4','#b09cd8','#d2c4ee','#ebe2fa','#ffffff'],t4=['#5c6c9c','#8ca4cc','#b8d0ec','#d8e8f8','#f0faff','#ffffff'])
def tp3(v='b'):
    m=Mon(); gbase(m,['#8a5428','#c08848','#e4b878','#f6d8a0','#ffecc4','#fff8e4']); F=F_(v); R,U,_=camera(v,36,13)
    for k,c in PAL.items(): m.mat(k,c,t=(.12,.26,.42,.6,.82))
    m.mat('wa',['#a8705c','#dca480','#fcd8a4','#fff0c8','#fffbe8','#ffffff'],t=(.10,.24,.38,.55,.78)); m.mat('wb',['#947098','#c4a4c4','#e8cce0','#f8e8f0','#ffffff','#ffffff'],t=(.10,.24,.38,.55,.78)); m.mat('cu',['#a06c94','#cc9cc0','#eccce0','#fbeaf0','#ffffff','#ffffff'],t=(.14,.28,.42,.58,.78))
    m.at(move=(0,7,0)); adult(m,v,far=8,sock='cr'); m.home()
    # čtyři pastelové ocasy se zatočenými konci
    B0=A(-28,50,0)
    for i,(x1,y1,cx_,cy_,Rc,mt) in enumerate(((-14,14,-24,34,8.6,'t1'),(-20,2,-38,14,8.4,'t2'),(-16,-10,-34,-8,8,'t3'),(-6,20,-6,42,7.6,'t4'))):
        P2=bez([(0,0),(x1*.5,y1*.4),(x1,y1),(cx_,cy_-Rc)],7)[:-1]
        for k in range(12): t=k/11; a=math.radians(-90-t*390); q=Rc*(1-.55*t); P2.append(A(cx_+q*math.cos(a),cy_+q*math.sin(a)))
        n=len(P2); rs=[np.interp(k/(n-1),(0,.25,.5,.8,1),(3.6,6.4,6.8,4.8,2.4)) for k in range(n)]; P3=[tuple(B0+R*x+U*y+F*(4+i*3+3*k/n)) for k,(x,y) in enumerate(P2)]; m.chain(mt,f'tl{i}',P3,rs,2)
        for k in range(n-7,n): m.ell('pu',f'tl{i}',P3[k],(rs[k]*.9,)*3,None,0,mode=1)
    for z in(1,-1): awing(m,z,(5,58,9),(5,73,15),(1,88,19) if z>0 else (11,88,19),(-1,.02,.16),F,(29,22,12),w=5.4,n=(6,5),arm=(4.4,3.6,2.8),tips=None)
    # znaky na boku
    for p,q in (((-20,50,12),["..www..",".w...w.","w..w..w","w.w...w","w..www.",".w....."]),((-22,38,11),["w..","ww.",".w.",".ww","..w"]),((4,50,12),["ww...w",".ww.ww","..www."])): m.stamp(p,q,dict(w='#fffdf0'),view='b')
    for i,(u_,f_,r) in enumerate(((0,3,11),(16,5,10),(-16,5,10),(31,2,8.6),(-31,2,8.6),(8,-7,10),(-10,-7,10),(24,-6,8),(-25,-6,8),(44,0,5.6),(-44,0,5.6),(53,0,3),(-53,0,3),(4,12,7.4),(-12,12,7))): q=R*u_+F*f_; m.ell('cu',f'cu{i%4}',(q[0]-2,3.6,q[2]),(r*1.08,r*.62,r*1.08))
    for i,(p,n) in enumerate(ringpts(18,(22,57,0),(.55,.83,0),11.6,12.6)): m.ell('go','co',p,(1.9,1.9,1.9))
    m.at((24,67,0),(0,-6,0)); P,L=head(m,(29,76,0),1.06,.80,ear=1.0); m.home()
    c=A(27,108,0)
    for i in range(22): a=i*2*math.pi/22; m.ell('go','ha',tuple(c+R*8*math.cos(a)+U*8*math.sin(a)),(1.9,1.9,1.9))
    for i in range(8): a=i*math.pi/4; d=R*math.cos(a)+U*math.sin(a); m.crystal('go',f'hr{i}',tuple(c+d*11.4),tuple(c+d*(18 if i%2==0 else 15)),1.2,4,.8,.3,1)
    return m
def kp2(v='b'):
    m=Mon(); gbase(m,ORA); F=F_(v); adult(m,v,far=8,sock='fu',paw='rc'); 
    m.ell('dk','body',(-2,52,0),(24,7.4,7),None,0,mode=1)
    rn=np.random.RandomState(5)
    for i in range(20): x=rn.uniform(-28,14); y=rn.uniform(37,49); m.ell('dk','body' if x>-13 else 'h7',(x,y,11.4),(1.7+rn.rand()*1.2,1.3+rn.rand(),5),(0,0,rn.uniform(0,90)),0,mode=1)
    for x,z in((16,6.8),(24,-6.8),(-25.4,6.8),(-31,-6.8)):
        for q in range(4): m.blade(('fi','fo')[q%2],f'ff{x}{q}',(x-2+q,5,z+2),(x-12+q*3.4,20-q*2.4+(q%2)*4,z+4),3.6,1.5,side=(1,0,0),sharp=1.2)
    wisp(m,(-38,20,10),22,F,g='w1',r=1.7); wisp(m,(33,16,-6),20,F,g='w2',r=1.7,ph=2)
    # ohnivý preclík
    c=(-27,58,1); pts,r=curl(m,*c,12,[6,7.2,8.4,8.4,7,4.4],-110,-430,n=14,dz=4,mat='dk')
    for i in range(5,15): m.ell('fo','tail',pts[i],(r[i]*1.5,)*3,None,0,mode=1)
    for i in range(2,15):
        q=N(A(*pts[i])-A(*c)-A(0,0,2)); t=N(A(*pts[i])-A(*pts[i-1])); hot=i>=5; m.blade((('fi','fo')[i%2] if hot else 'dk'),f'tt{i%3}',tuple(A(*pts[i])+q*r[i]*.3),tuple(A(*pts[i])+q*(r[i]+(7 if hot else 3))+t*9+U_(v)*(3 if hot else 0)),4,2,side=tuple(q),sharp=1.2)
    hackle(m,F,[((15-i*5.6,58-i*2.0-(3 if i>1 else 0),(1.6 if i%2 else -1.6)),(-.75,1,.1)) for i in range(7)],9,3.4) if 0 else None
    for i in range(7): p=A(15-i*6,56-i*1.5-(3 if i>1 else 0),1.6 if i%2 else -1.6); m.blade('dk',f'hk{i%2}',tuple(p),tuple(p+N(A(-.9,.7,0))*9),3.4,1.8,side=(1,0,0),sharp=1.2)
    for q,(x,l) in enumerate(((10,16),(6,11),(13,10))): m.blade(('fi','fo','rg_')[0 if q!=1 else 1],f'fs{q}',(x,50,12),(x-4,50+l,14),3.4,1.4,side=(1,0,0),sharp=1.2)
    collar(m,(20.4,50,0),(.62,.78,0),12.4)
    turn(m,v); P,L=head(m,(28,68,0),1.08,.78,ear=1.0)
    for z in(1,-1): m.crystal('ho',f'hn{z}',P(4,10,z*4.6),P(2,23,z*5.6),3.2,7,.75,.3,1)
    m.home(); return m
def U_(v): return camera(v,36,13)[1]
def kp3(v='b'):
    m=Mon(); gbase(m,['#120a14','#221826','#382c3e','#524459','#746480','#a292a8']); kmats(m); F=F_(v); R,U,_=camera(v,36,13)
    CH=['#120a14','#221826','#382c3e','#524459','#746480','#a292a8']; m.mat('kf',CH,t=(.18,.34,.54,.76,.95)); m.mat('kr',['#160a10','#30141c','#54202a','#7c3034','#a84c40','#d07858']); m.mat('kt',['#4c2410','#8a4c20','#c07c38','#e0a458','#f4c884','#ffe6b4']); m.mat('kw',['#5c3018','#a0642c','#d49a50','#eec07c','#fcdca4','#fff0cc'],b=.08)
    m.mat('cr',['#4c2410','#8a4c20','#b87838','#d8a058','#f0c480','#ffe4b0']); m.mat('rh',['#3a0a0c','#741a14','#b4361c','#e06426','#f89a3c','#ffd070']); m.mat('mr',['#24080e','#4c1016','#84201e','#b83a26','#e06a38','#f8a860']); m.mat('cl',['#8c3810','#d47420','#f4a834','#ffd058','#fff094','#fffce4'],w=1.5)
    m.mat('hx',['#241812','#443226','#6a5440','#907860','#b89e80','#e0cca8']); m.mat('hd',['#1a100c','#30221a','#4c3a2c','#6c5642','#8c745a','#b09878']); m.mat('hh',['#7a2c0c','#b85018','#e88028','#ffac44','#ffd880','#fff4c8']); m.mat('be',['#040308','#0a0810','#14101c','#241e30','#4c4460','#e8e4f4'],t=(.30,.55,.74,.88,.97),gloss=.985); m.mat('rg',['#a02410','#e05020','#ff8a34','#ffb850','#ffe08c','#fffadc'],glow=2,w=1.4)
    m.mat('sb',['#120a14','#221826','#382c3e','#524459','#746480','#a292a8']); m.mat('me',['#3c1810','#6c301c','#98502c','#bc7044','#d89468','#f0bc94']); m.mat('m2',['#280e10','#4c1e18','#743420','#985034','#b87050','#d89c78']); m.mat('gl',['#602818','#8c4428','#a85c38','#c4784c','#dca074','#f4c8a0'])
    adult(m,v,far=10,sock='rh',b=1.1,paw='rh')
    for z,dx in((7.4,0),(-7.4,10)):
        for x,g in((22.5+dx,f'l{6.8*1.1*(1 if z>0 else -1):.0f}'),(-19-dx*.75,'h')):
            for q in(-1,0,1): m.crystal('cl',f'cw{x}{q}',(x+4.6,3.2,z+q*3.2),(x+12,1.2,z+q*3.8),1.9,5,.85,.3,1)
        for q in range(4): m.blade('rh' if q%2 else 'mr',f'fk{z}{q}',(-26-dx*.75,12+q*3,z),(-38-dx*.75,20+q*5,z*1.2),3.6,1.6,side=(0,1,0),sharp=1.2); m.blade('rh' if q%2 else 'mr',f'fj{z}{q}',(12+dx,13+q*3,z),(2+dx,22+q*4,z*1.3),3.2,1.6,side=(0,1,0),sharp=1.2)
    for z in(1,-1): dwing(m,z,(0,51,9),(-6,70,17),(-4,88,21) if z>0 else (10,86,20),[(-6,116,30),(-32,110,33),(-46,90,31),(-37,70,25)] if z>0 else [(20,114,28),(-4,116,31),(-24,102,30),(-20,78,25)],F,1.12)
    # hřbetní hříva a žhavé praskliny
    for i in range(9): p=A(16-i*5.4,57-i*1.6-(3 if i>1 else 0),1.8 if i%2 else -1.8); m.blade('mr' if i%2 else 'fu',f'hk{i%2}',tuple(p),tuple(p+N(A(-.9,.75,0))*12),4,1.9,side=(1,0,0),sharp=1.2)
    CR=[["..r...","..o...",".oy...",".yo...","..oy..","...yo.","...oy.","..yo..","..or..","..r..."],["...r","..o.",".oy.",".yo.","oy..","yo..",".oy.","..or"],["r.....","oo....",".yy.r.","..oyo.","...yo.","...or."]]
    # ohnivý ocas: tmavý kořen, konec plápolá nahoru
    T=bez([(-28,46,0),(-40,44,2),(-54,50,3),(-56,70,3),(-46,84,2)],9); m.chain('fu','tail',T,[5,6.4,7.4,8,8,7.4,6.6,5.4,4,2.4],2)
    for i in range(5,10): m.ell('rh' if i<7 else 'fi','tail',tuple(T[i]),(9,9,9),None,0,mode=1)
    for i,p in enumerate(T[1:],1):
        t=N(T[min(i+1,9)]-T[i-1]); nn=N(np.cross(t,F)); hot=i>=4
        for q in(1,-1): d=N(t*1.0+nn*q*.75+U*(.5 if hot else 0)); m.blade((('fi','rh') if hot else ('fu','mr'))[(i+(q>0))%2],f'tf{i}{q}',tuple(p+nn*q*2.5),tuple(p+nn*q*4+d*((17 if hot else 9)+i*.5)),4.8,1.8,side=tuple(nn),sharp=1.2)
    for q in(-.5,0,.6): d=N(N(T[9]-T[7])+N(np.cross(N(T[9]-T[7]),F))*q+U*.8); m.blade(('fi','rh','mr')[int(q*2+1.01)],f'tt{q}',tuple(T[8]),tuple(T[8]+d*26),5.4,1.7,side=tuple(np.cross(F,d)),sharp=1.2)
    # hlava s beraními rohy
    m.at((24,58,0),(0,-6,0)); s=1.26; P,J=khead(m,(31,69.4,0),s,2,.7,ear=1.0,flare=.6,v=v)
    for z in(1,-1):
        Q=bez([P(-2,6,z*11.5),P(-6,20,z*19),P(-20,20,z*29),P(-16,-6,z*32),P(0,-12,z*29),P(8,-2,z*25)],15); n=len(Q)
        for i in range(n-1): t=i/(n-1); rr=5.4*(1-t*.78); m.cap('hh' if t>.80 else ('hx' if i%2 else 'hd'),f'hn{z}{i}',tuple(Q[i]),tuple(Q[i+1]),rr+(.5 if i%2 else 0),rr*.95,0)
        for i,(x,y,q,l,mt) in enumerate(((-7,4,9,16,'mr'),(-9,-3,12,18,'fu'),(-9,-10,12,17,'mr'),(-6,10,5,15,'mr'))): d=N(A(-.9,.45-i*.12,z*.45)); m.blade(mt,f'mn{z}{i}',P(x,y,z*q),tuple(A(*P(x,y,z*q))+d*l),4.6,1.9,side=(0,1,0),sharp=1.2)
    m.stamp(P(9.2,1.8,9),["..KRr","KKoyR",".KRRK"],dict(K='#0a060a',R='#d01c14',o='#ff6a20',y='#ffd850',r='#7a0c14'),view='b'); m.stamp(P(12.4,-13.4,4.6),["KKKKKKKKK.","KWKWKWWKWK",".KMMMWWMWK",".KRRMMWMMK","..KRoRMMWK","..KKWRWMWK"],dict(K='#0e060a',W='#fffaf0',M='#2a060c',R='#8a1c14',o='#f05818'),view='b')
    m.home()
    for p,q in (((-20,42,12),0),((-26,34,11),1),((-12,44,12),2),((0,44,13),0),((8,38,13),1),((12,48,13),2)): m.stamp(p,CR[q],dict(r='#a82410',o='#f86820',y='#ffc850'),view='b')
    for i,p in enumerate(bez([(14,60,13),(24,46,16),(34,40,6),(34,40,-6),(24,46,-16)],5)): m.ell('rg',f'bg{i}',tuple(p-F*1.0),(4.6,4.6,4.6)); m.ell('be',f'bd{i}',tuple(p+F*1.6),(4,4,4))
    return m
BS=dict(tp1=1.36,kp1=1.36,tp2=1.16,kp2=1.16,tp3=1.0,kp3=1.05)
def back(n): return render(globals()[n]('b'),'b',scale=BS[n],W=300,H=260,SS=4)
if __name__=='__main__':
    ns=sys.argv[2:] or list(BS); o=[back(n) for n in ns]; print([q.shape for q in o]); sheet(o,sys.argv[1],3 if len(o)>3 else 5)
