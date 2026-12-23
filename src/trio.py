from kit import *
from fenix import flame
def fumeling(view='f'):
    """lucernový duch: puklá lucerna, v ní jedovatý plamen s obličejem, kápě a kouř"""
    m=Mon(); R,U,F=camera(view,36,13); fr=view=='f'
    m.mat('ir',['#0c0a18','#201c38','#38325c','#585088','#8880bc','#c8c4ec'],t=(.17,.32,.49,.67,.86)); m.mat('cl',['#140c28','#2c1c50','#4a3080','#6c4cac','#9878d4','#ccb4f4'],t=(.17,.32,.49,.67,.86))
    m.mat('gl',['#0c4c30','#188c48','#40cc58','#90f468','#d4ff98','#ffffe0'],t=(.05,.12,.24,.44,.72),glow=1); m.mat('sm',['#2c1450','#54288c','#8048c0','#ac78e4','#d4b0fc','#f4e8ff'],t=(.14,.28,.44,.62,.82),glow=1,soft=1)
    m.mat('go',['#4c3410','#8c6c20','#c8a438','#f0d868','#fff4b0','#fffef0'],w=1.4,t=(.16,.32,.50,.70,.90))
    # skleněné tělo s plamenem
    m.ell('gl','gs',(0,27,0),(15,14.6,15)); 
    for i in range(6): a=i/6*6.283+(.52 if fr else 0)+.10; m.chain('ir',f'rb{i}',[(9*math.cos(a),14,9*math.sin(a)),(16.4*math.cos(a),27,16.4*math.sin(a)),(9.6*math.cos(a),41,9.6*math.sin(a))],[1.4,1.4,1.4],0) if not fr or (A(math.cos(a),0,math.sin(a))@F)<.72 else None
    m.crystal('ir','bs',(0,16.5,0),(0,9,0),11.6,6,.45,.52,1); m.cap('go','br',(0,17,0),(0,16.4,0),12.6,12.6) if False else m.poly('go','br',(0,16.6,0),(1,0,0),(0,0,1),[(13.4*math.cos(t),13.4*math.sin(t)) for t in np.linspace(0,6.283,13)[:-1]],1.5,1.2)
    m.crystal('cl','rf',(0,38,0),(-4,59,0),16.5,8,.86,.2,1); m.poly('go','rr',(0,39,0),(1,0,0),(0,0,1),[(16.6*math.cos(t),16.6*math.sin(t)) for t in np.linspace(0,6.283,17)[:-1]],1.7,1.3)
    # kápě: špička zahnutá, trhané cípy
    m.chain('cl','rf',bez([(-3,54,0),(-6,64,0),(-14,67,0),(-18,60,0)],6),[4.6,4,3.4,2.8,2.1,1.5,.8],2); m.ell('go','bl',(-18.4,57.4,0),(2.4,2.4,2.4))
    for i in range(10): a=i/10*6.283; m.blade('cl',f'cp{i%5}',(14.4*math.cos(a),40,14.4*math.sin(a)),(19*math.cos(a),(29.5-(i%2)*3) if (A(math.cos(a),0,math.sin(a))@F)<.45 else 35.5,19*math.sin(a)),4.6,1.2,side=(-math.sin(a),0,math.cos(a)))
    # ručky z kouře
    for z in(1,-1):
        D=(R if z>0 else -R)*(1 if fr else 1); o=A(0,0,0); m.chain('sm',f'ar{z}',bez([D*12+A(0,21,0),D*20+A(0,13,0)+F*2,D*25+A(0,22,0)+F*4],5),[2.6,2.8,3,3.3,3.6,3.8],1)
        for q in(-1,0,1): m.cap('sm',f'ar{z}',D*25+A(0,22,0)+F*4,D*(28+(1-abs(q))*2)+A(0,26.5,0)+F*4+D*q*3.4,1.7,.9,1)
    # ocásek dýmu + obláčky
    m.chain('sm','tl',bez([(0,10,0),(-2,0,0),(-14,2,3),(-20,-3,4),(-13,-7,5)],9),[6,6.2,5.8,5.2,4.6,4,3.4,2.7,2,1.2],2)
    for x,y,z,r_ in((-23,34,6,4.4),(-28,41,4,3.2),(-25,48,8,2.4),(19,48,-14,2.8),(23,55,-14,2)): m.ell('sm',f'pf{x}',(x,y,z),(r_,r_,r_)); m.ell('sm',f'pf{x}',(x+2.4,y+2,z),(r_*.7,)*3,None,1)
    S=dict(K='#0c2818',Y='#ffffe0',P='#ff60c8',D='#8c1c78')
    if fr:
        c=F*15+A(0,28,0); e=[".KKKK.","KKKKKK","KPPYPK","KPDDPK",".KKKK."]; m.stamp(c+R*5.6+U*1.6,e,S); m.stamp(c-R*5.8+U*1.6,e,S)
        m.stamp(c-U*6.4,["K..........K","KKKKKKKKKKKK",".KYKKYYKKYK.","..KKKKKKKK..","....KKKK...."],S)
    return m
OY=60
def orbitron(view='f'):
    """létající jádro: měděno-ocelová krychle s krystalovým okem, prstenec a dva satelity"""
    m=Mon(); R,U,F=camera(view,OY,13)
    m.mat('st',['#181c28','#363e50','#5c6880','#8c9ab0','#bcc8d8','#eef4fa'],t=(.17,.32,.49,.67,.86)); m.mat('dk',['#0c1018','#1c2230','#303a4c','#4c586c','#748298','#a8b4c4'],t=(.17,.32,.49,.67,.86))
    m.mat('cu',['#3c1810','#7c3820','#b45c34','#e08c54','#f8c08c','#ffe8cc'],w=1.3,t=(.17,.32,.49,.67,.86)); m.mat('bl',['#0c3c7c','#1874c8','#38b0f4','#88e0ff','#d4f8ff','#ffffff'],w=1.4,t=(.08,.20,.38,.60,.86),glow=1)
    c=A(0,34,0); bx=lambda mt,g,p,r_,rt=(0,0,0): m.poly(mt,g,p,(1,0,0),(0,1,0),[(-r_[0],-r_[1]),(r_[0],-r_[1]),(r_[0],r_[1]),(-r_[0],r_[1])],r_[2],2.4)
    m.rock('st','cb',tuple(c),(14.6,14.6,14.6),3,9,.1)
    for x in(1,-1):
        for y in(1,-1):
            for z in(1,-1): m.rock('cu',f'cn{x}{y}{z}',(x*11.6,34+y*11.6,z*11.6),(5,5,5),5,8,.1); m.ell('dk',f'cn{x}{y}{z}',(x*15,34+y*15,z*15),(2.6,2.6,2.6),None,0,mode=1)
    # oko: šestiboký krystal v obroučce
    hx_=[(9.4*math.cos(t),9.4*math.sin(t)) for t in np.linspace(0,6.283,7)[:-1]]
    m.poly('dk','er',(15,34,0),(0,0,1),(0,1,0),[(a*1.12,b*1.12) for a,b in hx_],2.4,2); m.crystal('bl','ey',(12,34,0),(20,34,0),8.2,6,.5,0,.95); m.ell('dk','pu',(20.6,34,0),(1.4,3.6,1.6)); 
    for z in(1,-1): m.poly('dk',f'vt{z}',(0,34,z*14.6),(1,0,0),(0,1,0),[(-6,-6),(6,-6),(6,6),(-6,6)],1.4,1.2); [m.ell('bl',f'vt{z}',(0,30.6+i*3.4,z*16),(4.4,.9,2),None,0,mode=1) for i in range(3)]
    # anténa s jiskrou, tryska
    m.cap('dk','an',(0,48,0),(0,57,0),1.8,1.4); m.poly('st','ao',(0,55,0),(1,0,0),(0,0,1),[(5.4*math.cos(t),5.4*math.sin(t)) for t in np.linspace(0,6.283,13)[:-1]],1.2,1); m.crystal('bl','as',(0,57,0),(0,69,0),3.6,6,.55,.3,.8)
    m.crystal('dk','tr',(0,21,0),(0,12,0),7,8,.3,.2,1); m.crystal('bl','tf',(0,13,0),(0,2,0),4.6,6,.8,.3,1)
    # prstenec a satelity
    n=N(A(0,1,0)+F*.36+R*.16); e1=N(np.cross(n,(0,0,1))); e2=np.cross(n,e1); pt=lambda a,r_: c+e1*math.cos(a)*r_+e2*math.sin(a)*r_
    for i in range(32): a,b=i/32*6.283,(i+1)/32*6.283; m.cap('st' if i%4 else 'cu',f'rg{i}',pt(a,29),pt(b,29),1.7,1.7)
    a0=math.atan2(e2@R,e1@R)
    for a in(a0,a0+math.pi):
        q=pt(a,29); m.rock('cu',f'st{a}',tuple(q),(4.8,4.8,4.8),6,9,.1); m.ell('bl',f'sg{a}',tuple(q+F*4.4),(2.3,2.3,2.3)); m.ell('dk',f'sh{a}',tuple(q+U*4.6),(3,1.4,3))
    # blesky
    B=[(0,0),(3,5),(1,5),(4,11),(-1.6,6),(.6,6),(-2.4,0)]
    for x,y,s,f in((-27,54,1,1),(26,14,.95,-1),(27,56,.7,-1)): p=R*x+U*y+F*8; m.poly('bl',f'bo{x}{y}',tuple(p),R*f,U,[(a*s,b*s) for a,b in B],1.3,1)
    if view=='f': m.stamp((22,37.4,2.6),["II","II"],dict(I='#ffffff'))
    return m
def scytheon(view='f'):
    """bojová kudlanka: čtyři nohy, dlouhý hrudník, ocelové pláty, sevřené pěsti s ostny a šerpa"""
    m=Mon(); R,U,F=camera(view,36,13); fr=view=='f'
    m.mat('gr',['#10240c','#2c5414','#4c8420','#78b42c','#acdc50','#e4fc9c'],t=(.17,.32,.49,.67,.86)); m.mat('g2',['#0c2018','#1c4834','#2c7450','#48a070','#7ccc98','#c4f0cc'],t=(.17,.32,.49,.67,.86))
    m.mat('st',['#141a24','#303c4c','#52647a','#8094a8','#b4c4d0','#ecf4f8'],w=1.2,t=(.17,.32,.49,.67,.86)); m.mat('be',['#3c3414','#7c7028','#b8a848','#e4d880','#f8f0b8','#fffce8'],t=(.17,.32,.49,.67,.86))
    m.mat('ey',['#240830','#501468','#8c2ca4','#c45cd4','#eca4f4','#ffe8ff'],w=1.6,t=(.10,.24,.42,.62,.84)); m.mat('rd',['#4c0c14','#8c1c20','#cc3428','#f46444','#ffa07c','#ffdccc'],w=1.3,t=(.17,.32,.49,.67,.86))
    m.mat('wi',['#2c5c60','#60a09c','#94ccc4','#c0ecdc','#e4fcf0','#ffffff'],t=(.10,.22,.38,.58,.80)); m.mat('bl',['#1c4470','#3c84b8','#74bce4','#acdcf8','#dcf4ff','#ffffff'],w=1.4,t=(.14,.28,.44,.62,.82))
    # zadeček
    P=bez([(-4,38,0),(-22,40,0),(-40,33,0),(-54,38,0)],7); rs=[8.4,10.4,11.6,11.4,10,7.8,5,2]
    for i,(p,r_) in enumerate(zip(P,rs)): m.ell('gr' if i%2 else 'g2',f'ab{i}',tuple(p),(7.4,r_,r_*.94),(0,0,-8+i*6)); m.ell('be',f'ab{i}',tuple(p-A(0,r_*.95,0)),(8,r_*.5,r_*.7),None,0,mode=1)
    m.crystal('st','stg',tuple(P[-1]),tuple(P[-1]+A(-13,9,0)),2.8,5,.8,.3,1)
    # krovky jako pláště a blanitá křídla
    for z in(1,-1):
        m.blade('wi',f'wi{z}',(0,50,z*5),(-56,60,z*24),9,1,side=(.1,1,z*.5)); m.blade('wi',f'wj{z}',(0,48,z*6),(-50,46,z*28),7.4,1,side=(.1,1,z*.5))
        for k in(.35,.6,.8): m.ell('g2',f'wi{z}',tuple(A(0,50,z*5)*(1-k)+A(-56,60,z*24)*k),(.9,9,9),(0,0,-20),0,mode=1)
        m.blade('gr',f'kr{z}',(3,53,z*6),(-40,50,z*17),8.6,2.4,side=(0,.5,z)); m.blade('st',f'ks{z}',(4,54,z*7.4),(-18,54,z*14.4),6.4,2.6,side=(0,.5,z))
    # hrudník vztyčený, pláty
    C=bez([(-2,40,0),(8,46,0),(12,60,0),(15,74,0)],6); m.chain('gr','th',C,[10,9.6,8.8,7.8,7,6.4,6],3)
    for i in range(1,6): m.ell('st' if i%2 else 'g2',f'pl{i}',tuple(C[i]+A(2.6,.6,0)),(6.8-i*.3,4.4,8.8-i*.55),(0,0,62-i*6))
    # šerpa bojovníka
    m.poly('rd','sa',tuple(C[2]+A(0,1,0)),(1,0,0),(0,0,1),[(10.4*math.cos(t),10.6*math.sin(t)) for t in np.linspace(0,6.283,13)[:-1]],2.4,1.8); 
    for q,(dx,dy) in enumerate(((-26,4),(-23,-8))): m.blade('rd',f'sb{q}',tuple(C[2]+A(-7,0,5)),tuple(C[2]+A(-7+dx,dy,12)),4,1.2,side=(0,1,.3))
    # čtyři kráčivé nohy
    for z in(1,-1):
        for i,(hx0,kx,fx,ky) in enumerate(((2,15,20,38),(-10,-22,-30,40))):
            dx=0 if z>0 else (5 if i==0 else -4); m.chain('gr',f'lg{z}{i}',[(hx0,36,z*8),(kx+dx,ky,z*18),(fx+dx,16,z*22)],[4.4,3.4,2.6],1.5); m.cap('st',f'ls{z}{i}',(fx+dx,17,z*22),(fx+dx+(2 if i==0 else -2),3,z*23),3,1.8); m.crystal('st',f'lk{z}{i}',(kx+dx,ky-2,z*18),(kx+dx,ky+9,z*20),3,5,.8,.3,1)
            for q in(-1.6,1.6): m.cap('g2',f'lf{z}{i}{q}',(fx+dx+(2 if i==0 else -2),2.4,z*23),(fx+dx+(9 if i==0 else 5),1,z*23+q*2),1.8,.6)
    # bojové paže: rameno, předloktí s ostny, sevřená pěst a krátké čepele dozadu
    for z in(1,-1):
        S=A(13,64,z*7); E=A(22,50,z*22) if z>0 else A(27,54,z*18); H=A(37,65,z*17) if z>0 else A(42,72,z*13)
        m.rock('st',f'sp{z}',tuple(S+A(-1,3,z*3)),(7.4,5.6,6.4),12+z,12,.0); m.cap('gr',f'am{z}',S,E,4.6,4.2); m.cap('g2',f'fa{z}',E,H,5.8,4.6); m.cap('st',f'fp{z}',E*.75+H*.25+A(2,1,z*1.8),E*.2+H*.8+A(2,1,z*1.8),5,4)
        for k in(.2,.45,.7): q=E*(1-k)+H*k; m.crystal('be',f'sk{z}{k}',tuple(q+A(3,-1,0)),tuple(q+A(9.4,-6.4,0)),2.2,5,.85,.3,1)
        m.rock('st',f'fi{z}',tuple(H),(6.4,6.4,6),20+z,14,.0)
        for q in(-1,0,1): m.ell('g2',f'kn{z}{q}',tuple(H+A(5,1.6,q*3.6)),(2.4,2.6,1.9))
        d=N(E-H); m.blade('bl',f'bl{z}',tuple(E+d*-3+A(0,1,z*3)),tuple(E+d*19+A(-5,1,z*5)),4.2,1.3,side=N(np.cross(F,d)),curve=2)
    # hlava: trojúhelník, velké oči, tykadla, čelenka
    m.at((15,76,0),(0,-22,0))
    m.ell('gr','hd',(17,82,0),(8.6,8,10.6)); m.cap('gr','hd',(20,79,0),(27,71.6,0),6.4,2.8,3); m.ell('be','hd',(26,71,0),(4,3,4),None,0,mode=1)
    for z in(1,-1):
        m.ell('ey',f'ee{z}',(20.4,85.4,z*10.4),(6.4,7.4,5.6),(z*14,0,-14)); m.blade('gr',f'bw{z}',(25,88,z*5),(13,95.6,z*14),3,1.8,side=(1,.3,0))
        m.chain('g2',f'an{z}',bez([(19,89,z*3.4),(25,104,z*6),(14,112,z*12),(4,110,z*17)],7),[1.5,1.4,1.3,1.2,1.1,1,.9,.8],0); m.cap('st',f'mn{z}',(27,71,z*2),(30.4,67.4,z*.8),1.4,.6)
    if not fr: m.ell('rd','hd',(17,88.4,0),(12,1.5,13),(0,0,-8),0,mode=1)
    else: m.poly('rd','hb',(17,87.4,0),(1,-.12,0),(0,0,1),[(9.4*math.cos(t),11.4*math.sin(t)) for t in np.linspace(0,6.283,13)[:-1]],1.7,1.4); m.crystal('bl','gm',(25,86.4,0),(28.4,87.4,0),2.8,6,.5,.3,.9)
    if fr: m.stamp((26.4,85.6,11.4),["II.","II.","..B"],dict(I='#ffffff',B='#240830')); m.stamp((27,85.4,-11),["II","I."],dict(I='#ffffff'))
    m.home(); return m
if __name__=='__main__':
    o=[]
    for f,s,y in ((fumeling,.95,36),(orbitron,.92,OY),(scytheon,.88,36)): o+=[render(f('f'),W=200,H=170,scale=s,SS=4,yaw=y),render(f('b'),'b',W=200,H=170,scale=s,SS=4,yaw=y)]
    print([q.shape for q in o]); sheet(o,'o7.png',4)
