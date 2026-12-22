"""Čtvrté podoby na dvou nohách: Tayanova (nebeská víla) a Kimigeddon (démon s ohnivou aurou)"""
import kit
from kit import *
from khead import khead,kmats
YAW=58
F_=lambda v,y=58,p=13: camera(v,y,p)
def lerp(a,b,t): return A(*a)*(1-t)+A(*b)*t
def hand(m,mat,g,p,d,up,r,claw,cl=7,n=3,spread=.55):
    """tlapa: dlaň a prsty s drápy ve směru d"""
    p=A(*p); d=N(A(*d)); up=N(A(*up)); s=np.cross(d,up); m.ell(mat,g,tuple(p),(r,r*.92,r),None,2)
    for i in range(n):
        q=(i-(n-1)/2)*spread; e=N(d+s*q*1.25-up*.18*abs(q)); a=p+e*r*.55+s*q*r*.5; b=a+e*r*1.05; m.cap(mat,f'{g}f{i}',tuple(a),tuple(b),r*.46,r*.38,1)
        if claw: m.crystal(claw,f'{g}c{i}',tuple(b),tuple(b+N(e-up*.35)*cl),r*.30,5,.85,.3,1)
    if claw: e=N(d*.3+s*1.0*spread*1.6+up*.3); m.cap(mat,f'{g}th',tuple(p),tuple(p+e*r*1.1),r*.42,r*.34,1); m.crystal(claw,f'{g}tc',tuple(p+e*r*1.1),tuple(p+e*r*1.1+N(e+d*.5)*cl*.8),r*.28,5,.85,.3,1)
def ribbon(m,mat,g,pts,w,F,t=.7,tw=.0):
    """stuha z proužků; natočení se mění podél délky, takže se láme světlo"""
    P=[A(*p) for p in pts]; n=len(P)-1
    for i in range(n):
        a,b=P[i],P[i+1]; v=b-a; L=np.linalg.norm(v); wv=w(i/n) if callable(w) else w; nn=N(F+N(np.cross(v,F))*math.sin(i*.55+tw)*.55); u=N(np.cross(nn,v)); w2=w((i+1)/n) if callable(w) else w
        m.poly(mat,g,tuple(a),u,v,[(-wv,-.9),(wv,-.9),(w2,L+.9),(-w2,L+.9)],t,wv*.8)
def lava(m,g,pts,r=.9,mat='la'): m.chain(mat,g,pts,[r*.6]+[r]*(len(pts)-2)+[r*.4],0,mode=1)
# ------------------------------------------------------------------ KIMIGEDDON
def kimigeddon(v='f'):
    m=Mon(); R,U,F=F_(v); kmats(m); fr=v=='f'
    CH=['#120a14','#221826','#382c3e','#524459','#746480','#a292a8']
    m.mat('kf',CH,t=(.18,.34,.54,.76,.95)); m.mat('kr',['#160a10','#30141c','#54202a','#7c3034','#a84c40','#d07858'],t=(.16,.32,.54,.80,.98)); m.mat('kt',['#4c2410','#8a4c20','#c07c38','#e0a458','#f4c884','#ffe6b4'],t=(.14,.28,.45,.64,.84)); m.mat('kw',['#5c3018','#a0642c','#d49a50','#eec07c','#fcdca4','#fff0cc'],t=(.10,.24,.40,.58,.8),b=.08)
    m.mat('ke',['#3c0c10','#701c18','#a83420','#d85c30','#f48c50','#ffc088'],w=1.2)
    m.mat('ch',CH,t=(.18,.34,.54,.76,.95)); m.mat('rh',['#3a0a0c','#741a14','#b4361c','#e06426','#f89a3c','#ffd070'],t=(.12,.28,.46,.66,.86)); m.mat('mr',['#24080e','#4c1016','#84201e','#b83a26','#e06a38','#f8a860'],t=(.16,.32,.5,.68,.88))
    m.mat('la',['#c02c10','#e84818','#ff7820','#ff9c30','#ffc048','#ffe480'],t=(.02,.10,.30,.56,.80),glow=2,w=1.5); m.mat('cl',['#8c3810','#d47420','#f4a834','#ffd058','#fff094','#fffce4'],t=(.10,.22,.38,.55,.75),w=1.5)
    m.mat('ho',['#241812','#443226','#6a5440','#907860','#b89e80','#e0cca8'],t=(.17,.32,.5,.7,.88)); m.mat('hd',['#1a100c','#30221a','#4c3a2c','#6c5642','#8c745a','#b09878']); m.mat('hh',['#7a2c0c','#b85018','#e88028','#ffac44','#ffd880','#fff4c8'],w=1.2)
    m.mat('be',['#040308','#0a0810','#14101c','#241e30','#4c4460','#e8e4f4'],t=(.30,.55,.74,.88,.97),gloss=.988); m.mat('rg',['#a02410','#e05020','#ff8a34','#ffb850','#ffe08c','#fffadc'],t=(.02,.12,.3,.5,.75),glow=2,w=1.4)
    m.mat('cy',['#140818','#24102e','#3a1a48','#542864','#784088','#a868b4'],t=(.2,.4,.6,.8,.95)); m.mat('rp',['#4c2c14','#8a5c2c','#c09450','#e4c07c','#f8e0a8','#fff6d4']); m.mat('r2',['#3a1e0e','#64401c','#94683a','#bc9458','#dcc084','#f4e4b4']); m.mat('fi',['#8c1c10','#d84018','#f87820','#ffac30','#ffdc64','#fff8c0'],t=(.02,.12,.28,.48,.72),glow=2)
    # nohy: rozkročené, na zadních, tlapy s drápy
    for z in(1,-1):
        dx=0 if z>0 else 4; g=f'lg{z}'; H_=(-5,47,z*11); K=(9+dx,31,z*23); AN=(-6+dx,13,z*25); FT=(2+dx,3.4,z*27)
        m.ell('ch',g,tuple(lerp(H_,K,.45)),(11.5,13,10.5),(0,0,38),3); m.cap('ch',g,H_,K,11,7.6,3); m.cap('ch',g,K,AN,7,4.8,3); m.cap('ch',g,AN,FT,4.8,4.6,2); m.ell('rh',g,tuple(A(*AN)+A(1,-6,0)),(13,11,10),None,0,mode=1)
        for i,(q,l) in enumerate(((.15,8),(.5,9),(.85,7))): p=lerp(K,AN,q); m.blade('ch' if i<1 else 'rh',f'{g}h{i}',tuple(p),tuple(p+N(A(-1,.35,z*.25))*(l+5)),3.4,1.6,side=(0,1,0))
        hand(m,'rh',f'ft{z}',FT,(1,-.06,z*.40),(0,1,0),5.6,'cl',7)
        lava(m,g,[tuple(lerp(H_,K,.25)+A(4,7,z*8)),tuple(lerp(H_,K,.45)+A(6,2,z*9)),tuple(lerp(H_,K,.6)+A(4,-4,z*9)),tuple(lerp(H_,K,.85)+A(5,-4,z*7))],1.2); lava(m,g,[tuple(lerp(H_,K,.5)+A(-3,6,z*10)),tuple(lerp(H_,K,.62)+A(-1,-1,z*10))],1.0)
    # trup: úzký pas, obří hruď
    m.ell('ch','bd',(-5,48,0),(11,11,13)); m.ell('ch','bd',(-2,62,0),(11.5,13,13.5),None,5); m.ell('ch','bd',(2,78,0),(16,15,22),(0,0,-14),6); 
    for z in(1,-1): m.ell('ch','bd',(11,79,z*8.6),(8,9,10.6),(0,0,-10),2.4); m.ell('ch','bd',(0,88,z*18),(11,10,11),None,4)
    m.ell('kt','bd',(15,72,0),(11,20,11),(0,0,-10),0,mode=1); m.ell('kt','bd',(8,54,0),(7,10,8),None,0,mode=1)
    for i,(y,z,l) in enumerate(((86,7,12),(86,-7,12),(80,0,14),(78,10,11),(78,-9,11),(71,4,12),(70,-5,11),(62,0,10))): x=17.5-abs(z)*.35-max(0,72-y)*.42; m.blade('kt','bd' if i%2 else 'bf',(x,y,z),(x+2.4,y-l,z*.86),4.2,1.8,side=(0,0,1),sharp=1.2)
    for P in ([(13,88,14),(15,82,17),(12,76,17),(13,70,14)],[(14,87,-15),(16,81,-17),(13,75,-16)],[(6,66,11.5),(8,61,12),(5,56,11.6)],[(-8,84,18),(-10,76,18),(-7,68,15),(-9,60,13)],[(-14,82,8),(-15,74,10),(-13,66,9),(-15,58,9)],[(-14,80,-7),(-15.6,72,-8),(-13,63,-8)]): lava(m,'bd',P,1.25)
    # bederní rouška a provaz
    for i,(z,l,x,w) in enumerate(((0,34,10.4,5.4),(6.6,29,9,4.8),(-6.6,29,9,4.8),(13,23,5,4.4),(-13,23,5,4.4))):
        m.blade('cy',f'cy{i}',(x-1,50,z),(x+5,50-l,z*1.18),w,1.8,side=(0,0,1),sharp=2.4); m.ell('mr',f'cy{i}',(x+5,50-l,z*1.18),(9,8.4,8),None,0,mode=1); m.ell('la',f'cy{i}',(x+5.6,49-l,z*1.18),(9,4.4,8),None,0,mode=1)
    for i in range(3): m.blade('cy',f'cb{i}',(-14,49,(i-1)*8),(-19,25+abs(i-1)*5,(i-1)*10),7,1.4,side=(0,0,1),sharp=2.4); m.ell('la',f'cb{i}',(-19,25+abs(i-1)*5,(i-1)*10),(8,6,8),None,0,mode=1)
    n=18
    for i in range(n): a=i*2*math.pi/n; m.ell('rp' if i%2 else 'r2',f'rp{i%2}',(-3+13*math.cos(a),50.5,14.5*math.sin(a)),(3.2,3.6,3.2),(0,math.degrees(-a),34),1)
    # paže: blízká drží ohnivou kouli, vzdálená seká drápy
    AR=[(1,(-1,87,24),(-7,66,41),(8,80,50),(.25,1,.30),(1,-.2,.1)),(-1,(1,87,-24),(6,65,-41),(24,52,-45),(1,-.45,-.25),(.3,1,-.2))]
    for z,S,E,H_,d,up in AR:
        g=f'ar{z}'; m.ell('ch',g,S,(11.5,11,11)); m.cap('ch',g,S,E,8.6,6.8,3); m.cap('ch',g,E,H_,7.4,5.6,3); m.ell('rh',g,tuple(lerp(E,H_,.95)),(15,13,13),None,0,mode=1)
        hand(m,'rh',f'hd{z}',H_,d,up,6.8,'cl',9.5,4,.5)
        for i,q in enumerate((.05,.35,.65)): p=lerp(E,H_,q); m.blade('ch' if i<1 else 'rh',f'{g}h{i}',tuple(p),tuple(p+N(A(-.75,-.45+.2*i,z*.35))*(13-i*2)),3.8,1.7,side=(0,1,0))
        lava(m,g,[tuple(lerp(S,E,.1)+A(5,2,z*7)),tuple(lerp(S,E,.4)+A(6,0,z*5)),tuple(lerp(S,E,.7)+A(4,0,z*5))],1.2); lava(m,g,[tuple(lerp(E,H_,.2)+A(0,5,z*4.4)),tuple(lerp(E,H_,.55)+A(0,5,z*3.6))],1.1)
        # ramenní ostny
        for i in range(3): p=A(*S)+A(-3-i*3.4,6.5-i*1.2,z*(2+i*2.6)); m.crystal('hd',f'sp{z}{i}',tuple(p),tuple(p+N(A(-.5,1,z*.55))*(12-i*1.6)),3,5,.85,.4,1)
    fb=A(11,98,54); m.ell('fi','fb',tuple(fb),(8.6,8.6,8.6)); m.ell('cl','fb',tuple(fb+F*6),(5.4,5.4,5.4),None,0,mode=1)
    for i in range(7): a=-.5+i*.70; d=N(R*math.cos(a)+U*(math.sin(a)+.55)); m.blade(('fi','rg')[i%2],f'fb{i}',tuple(fb+d*5-F),tuple(fb+d*(13+5*max(0,math.sin(a)))-F),4,1.4,side=tuple(np.cross(F,d)))
    # hříva z ohně a srsti
    for z in(1,-1):
        for i,(x,y,q,l,mt) in enumerate(((-3,99,8,19,'mr'),(-6,94,13,18,'ch'),(-7,88,16,16,'mr'),(-2,104,5,18,'mr'),(-9,97,5,20,'ch'),(4,88,16,13,'mr'))): d=N(A(-.8,.62-i*.12,z*.55)); m.blade(mt,f'mn{z}{i}',(x,y,z*q),tuple(A(x,y,z*q)+d*l),4.6,1.9,side=(0,1,0),sharp=1.2)
    # hlava
    m.at((8,92,0),(0,14 if not fr else -2,3)); s=1.18; P,J=khead(m,(15,102,0),s,2,.80,ear=1.62,flare=.12,v=v)
    for z in(1,-1):
        m.cap('kt','head',P(14.4,4.4,z*3.4),P(10.4,10.4,z*9.4),1.7*s,.6*s,0,mode=1)
        Q=bez([P(-2,6,z*11.5),P(-6,20,z*19),P(-20,20,z*29),P(-16,-6,z*32),P(0,-12,z*29),P(8,-2,z*25)],15); n=len(Q)
        for i in range(n-1):
            t=i/(n-1); rr=5.6*(1-t*.78); m.cap('hh' if t>.80 else ('ho' if i%2 else 'hd'),f'hn{z}{i}',tuple(Q[i]),tuple(Q[i+1]),rr+(.5 if i%2 else 0),rr*.95,0)
        m.crystal('ho',f'hj{z}',P(1,-7,z*15),P(5,1,z*21),2.2*s,5,.85,.4,1)
    for i,(z,l,x) in enumerate(((0,13,4),(3.4,10,3),(-3.4,10,3),(1.4,8,8),(-1.8,8,8))): m.blade(('mr','mr','mr','rh','rh')[i],f'cr{i}',P(x,9.6-abs(x-5)*.2,z),P(x-6,9.6+l,z*1.7),2.7*s,1.5*s,side=(0,0,1) if i else (0,0,1),sharp=1.2)
    KB=dict(B='#ff4a18',K='#0a060a',R='#d01c14',o='#ff6a20',y='#ffd850',W='#fffbe0',r='#7a0c14')
    m.stamp(P(12.6,.8,7.4),["...........r","........r.Rr",".......rRRR.","....KKKKooR.",".KKKKyWWyR..","KKRoyWWyoRK.",".KKRRooRRK..","...KKKKKK..."],KB); m.stamp(P(14.2,1.0,-6.2),["r.......","rR.r....",".RRr....",".KooKKK.",".KyWWoKK",".KoyyRKK","..KRRKK."],KB)
    T=["KKKKKKKKKKKKKKKKKKK","KWWKWWKWWWKWWKWKWKK","KWWMWWMWWWMWWMWMWMK","KWWMMWMWWWMMWMMMRK.","KWwMMMMMWWMMMMMRRK.","KWMMMRRMWwMMRRRMK..","KMMRRRRRWMRRRRMWK..","KMRRooooRRRooRMWK..","KMRooyyooooooMWK...","KWMoyFFyyyooRMWK...","KWWMoyyyyooMWWK....","KWWMWooooMWMWK.....",".KWWWMWWMWWWK......","..KKKKKKKKKK......."]
    TC=dict(K='#0e060a',W='#fffaf0',w='#d8c8b8',M='#2a060c',R='#8a1c14',o='#f05818',y='#ffb030',F='#fff4c0'); m.stamp(P(12.6,-16.0,3),T,TC); m.stamp(P(23.6,-4.0,.4),[".KKKK..","KKHhKK.","KKhKKKK",".KKKnKK","..KKKK."],dict(K='#08060c',H='#d8d4e4',h='#6c6478',n='#2c2634'))
    m.stamp(P(9.2,1.8,9),["..KRr","KKoyR",".KRRK"],KB,view='b'); m.stamp(P(12.4,-14.0,4.6),["KKKKKKKKK.","KWKWKWWKWK",".KMMMWWMWK",".KRRMMWMMK","..KRoRMMWK","..KKWRWMWK"],TC,view='b')
    m.home(); LC=dict(r='#a82410',o='#f86820',y='#ffc850'); CR=[["..r...","..o...",".oy...",".yo...","..oy..","...yo.","...oy.","..yo..","..or..","..r..."],["...r","..o.",".oy.",".yo.","oy..","yo..",".oy.","..or"],["r.....","oo....",".yy.r.","..oyo.","...yo.","...or."],["..r",".yo","oy.","yo.",".or"]]
    L_=[((14,82,19),0),((10,68,-14),3),((7,62,15),1),((10,44,27),0),((14,38,-22),1),((4,24,28),3),((7,26,-24),3),((2,90,29),2),((-1,76,37),1),((5,80,-34),0),((14,58,-44),3)] if fr else [((-17,86,13),0),((-17,82,-11),1),((-15,68,8),2),((-14,64,-9),0),((-12,38,22),1),((-10,38,-20),0),((-10,88,29),2),((-10,76,38),1),((-9,84,-31),0)]
    for p,q in L_: m.stamp(p,CR[q],LC,view=v)
    # korále na krku
    B=bez([(-4,95,22),(13,80,26),(27,56,9),(27,56,-9),(13,80,-26),(-4,95,-22)],8)
    for i,p in enumerate(B): m.ell('rg',f'bg{i}',tuple(p-F*1.0),(5.1,5.1,5.1)); m.ell('be',f'bd{i}',tuple(p+F*1.6),(4.4,4.4,4.4))
    # bubny blesků: kruh hořících koulí za zády
    C=A(-26,78,0) if fr else A(-26,76,0); R0=47
    for i in range(9):
        a=math.radians(-28+i*29.5); c=C+R*R0*math.cos(a)*1.10+U*R0*math.sin(a)*.98-F*(16 if fr else -4); m.ell('rg',f'og{i}',tuple(c-F*1.2),(7.6,7.6,7.6)); m.ell('be',f'ob{i}',tuple(c+F*1.6),(6.5,6.5,6.5)); m.stamp(tuple(c+F*3),[".o.","oyo",".o."] if i%2 else ["o.o",".y.","o.o"],dict(o='#ff7a20',y='#ffe070'),view=v)
        if i<8:
            for q in(.30,.44,.58,.72): b=math.radians(-28+(i+q)*29.5); m.ell('rg',f'oc{i}',tuple(C+R*R0*math.cos(b)*1.10+U*R0*math.sin(b)*.98-F*(17 if fr else -3)),(1.5,1.5,1.5))
    # ohnivý ocas
    TL=[A(-14,46,0)+R*a+U*b-F*(4 if fr else -8) for a,b in ((0,0),(12,-6),(26,-6),(38,4),(44,20),(38,36))] if fr else [A(-14,46,0)+R*a+U*b+F*8 for a,b in ((0,0),(-10,-6),(-24,-6),(-35,4),(-40,20),(-34,34))]
    TP=bez([tuple(q) for q in TL],10); m.chain('ch','tl',TP,[4,5.4,6.8,7.8,8.4,8.4,7.8,6.6,5.2,3.6,2],2)
    for i,q in((7,'mr'),(8,'rh'),(9,'fi')): m.ell(q,'tl',tuple(TP[i]),(11,11,11),None,0,mode=1)
    for i,p in enumerate(TP[1:],1):
        t=N(TP[min(i+1,10)]-TP[i-1]); nn=N(np.cross(t,F)); hot=i>=6
        for q in(1,-1): d=N(t*1.15+nn*q*.7); m.blade((('fi','rh') if hot else ('ch','mr') if i>3 else ('ch','ch'))[(i+(q>0))%2],f'tf{i}{q}',tuple(p+nn*q*2.5),tuple(p+nn*q*4+d*((15 if hot else 10)+i*.5)),4.6,1.8,side=tuple(nn),sharp=1.2)
    for q in(-.5,0,.5): d=N(N(TP[10]-TP[8])+N(np.cross(N(TP[10]-TP[8]),F))*q+U*.5); m.blade(('fi','rg','rh')[int(q*2+1)],f'tt{q}',tuple(TP[9]),tuple(TP[9]+d*22),5,1.6,side=tuple(np.cross(F,d)),sharp=1.2)
    return m
# ------------------------------------------------------------------ aura: plameny táhnou od siluety vzhůru
def noise1(n,seed,per):
    r=np.random.RandomState(seed).rand(n//per+4); x=np.arange(n)/per; i=x.astype(int); f=x-i; f=f*f*(3-2*f); return r[i]*(1-f)+r[i+1]*f
def flame_aura(o,cols,K=26,pad=(16,26,4),seed=2,dil=2,lean=1.7):
    """vrátí (obraz s aurou, posun x, posun y); cols od okraje dovnitř"""
    from scipy import ndimage as ndi
    px,pt,pb=pad; h,w=o.shape[:2]; S=np.zeros((h+pt+pb,w+2*px),bool); S[pt:pt+h,px:px+w]=o[...,3]>0; S=ndi.binary_closing(S,np.ones((5,5))); D=ndi.binary_dilation(S,iterations=dil); H,W=S.shape
    T=5+K*(noise1(W,seed,7)*.62+noise1(W,seed+9,15)*.38)**1.9*1.25; f=np.zeros((H,W)); Y,X=np.mgrid[0:H,0:W]
    for k in range(0,K+6):
        yy=Y+k; xx=X+np.round(lean*np.sin((Y+k*.4)*.27+X*.06+seed)*min(1,k/6)).astype(int); ok=(yy<H)&(xx>=0)&(xx<W); q=np.zeros((H,W)); q[ok]=D[yy[ok],xx[ok]]; t=T[np.clip(xx,0,W-1)]; f=np.maximum(f,q*np.clip(1-k/np.maximum(t,1),0,1))
    f=np.where(D,1,f); e=ndi.distance_transform_edt(D|(f>0)); n=len(cols); out=np.zeros((H,W,4),np.uint8); v=np.minimum(f,np.clip(e/6.5,0,1)); th=[0.0,.22,.48,.74,.93][:n]
    for i,c in enumerate(cols): out[(v>th[i])]=(*hx(c),255)
    out[pt:pt+h,px:px+w][o[...,3]>0]=o[o[...,3]>0]; return out,px,pt
def kimig(v='f',scale=.82,W=300,H=230,yaw=YAW,aura=True):
    o=render(kimigeddon(v),v,scale=scale,W=W,H=H,SS=4,yaw=yaw)
    if not aura: return o
    o,_,_=flame_aura(o,['#38144c','#6c2478','#b02c3c','#ec5a1c','#ffa030'],K=24); ys,xs=np.where(o[...,3]>0); return o[ys.min():ys.max()+1,xs.min():xs.max()+1]
# ------------------------------------------------------------------ TAYANOVA
def star(Ro,Ri,n=5,a=math.pi/2): return [((Ro if i%2==0 else Ri)*math.cos(math.pi*i/n+a),(Ro if i%2==0 else Ri)*math.sin(math.pi*i/n+a)) for i in range(2*n)]
def tayanova(v='f'):
    m=Mon(); R,U,F=F_(v); kmats(m); fr=v=='f'
    CR=['#8a5428','#c48a48','#e8b878','#f8d8a0','#ffecc4','#fff8e4']
    m.mat('kf',CR,t=(.18,.34,.52,.76,.97)); m.mat('kr',CR,t=(.16,.30,.46,.68,.92)); m.mat('wt',['#a08cb4','#cdbcd8','#ece2f0','#fffafc','#ffffff','#ffffff'],t=(.10,.22,.36,.52,.72)); m.mat('kn',['#2c1420','#3a1c2c','#4a2438','#5c3048','#8c6078','#c8a8bc'],w=1.6); m.mat('kl',['#8c5040','#a4644c','#b8785c','#cc9070','#dca888','#ecc4a4']); m.mat('kg',['#a07868','#d0a890','#f0d4bc','#fcefdc','#fffaf0','#ffffff']); m.mat('kt',['#b07c48','#dcaa70','#f8d49c','#ffe8c0','#fff2d8','#ffffff'],t=(.10,.20,.34,.58,.86)); m.mat('kw',['#a07868','#d4ac94','#f2d8c0','#fdf2e2','#fffcf4','#ffffff'],t=(.08,.18,.30,.48,.74)); m.mat('ke',['#94485c','#c87888','#eca4ac','#fcc8c8','#ffe0dc','#fff4f0'],w=1.2)
    m.mat('wh',['#6c5c90','#9c8cbc','#ccbfdc','#eee6f4','#ffffff','#ffffff'],t=(.12,.25,.40,.56,.78)); m.mat('pk',['#8c3c60','#c8648a','#f094b0','#fcbccc','#ffdce4','#fff4f6'],t=(.13,.27,.42,.60,.82)); m.mat('go',['#7a4410','#b87a1c','#ecb434','#ffd95c','#fff094','#fffde0'],t=(.12,.26,.42,.6,.8),w=1.5)
    m.mat('t1',['#a87840','#dcb068','#fcdc98','#fff0c4','#fffae4','#ffffff'],t=(.12,.26,.42,.6,.82)); m.mat('t2',['#94486c','#cc7c9c','#f4a8c0','#fccad8','#ffe4ec','#fffafc'],t=(.12,.26,.42,.6,.82)); m.mat('t3',['#584484','#8470b4','#b09cd8','#d2c4ee','#ebe2fa','#ffffff'],t=(.12,.26,.42,.6,.82)); m.mat('t4',['#3c5c94','#6c94c8','#9cc4ea','#c4e2f8','#e4f6ff','#ffffff'],t=(.12,.26,.42,.6,.82))
    m.mat('an',['#9c5870','#d08c9c','#f4bcc0','#fcdcd8','#fff2ea','#ffffff'],t=(.12,.26,.40,.56,.78),w=1.3); m.mat('fl',['#a03c64','#dc6890','#f890b0','#ffb4c8','#ffd4e0','#fff0f4'],t=(.10,.24,.4,.58,.8),w=1.3)
    m.mat('or',['#a04c88','#d478b4','#f4a4d0','#fccce4','#ffe8f4','#ffffff'],gloss=.97); m.mat('cu',['#a880b8','#ccaad4','#ead0e8','#fbeaf4','#ffffff','#ffffff'],t=(.14,.28,.42,.58,.78)); m.mat('rb',['#b05c80','#e08ca8','#fcb8c8','#ffd6de','#fff0f0','#ffffff'],t=(.14,.3,.46,.62,.82))
    # věnec ocasů: šest pastelových, konce stočené do spirály
    B0=A(-9,50,0)
    for i,(sd,cx_,cy_,Rc,mt) in enumerate(((1,45,-6,10.5,'t2'),(1,52,21,11.5,'t1'),(-1,45,-6,10.5,'t3'),(-1,52,21,11.5,'t4'))):
        P2=bez([(0,0),(cx_*.45,-16 if cy_<0 else -10),(cx_*.72,cy_-Rc*1.25),(cx_,cy_-Rc)],7)[:-1]; n=len(P2)
        for k in range(13): t=k/12; a=math.radians(-90+t*395); q=Rc*(1-.52*t); P2.append(A(cx_+q*math.cos(a),cy_+q*math.sin(a)))
        N_=len(P2); rs=[np.interp(k/(N_-1),(0,.2,.45,.75,1),(3.4,6.0,7.2,5.6,2.6)) for k in range(N_)]; dz=lambda k:(10+i%2*4-(8 if k>=N_-7 else 4)*k/N_)
        P3=[tuple(B0+R*x*sd+U*y-F*(dz(k) if fr else -dz(k)+4)) for k,(x,y) in enumerate(P2)]; m.chain(mt,f'tl{i}',P3[:N_-6],rs[:N_-6],2); m.chain(mt,f'tm{i}',P3[N_-7:],rs[N_-7:],2)
        for k in range(N_-6,N_): m.ell('wt',f'tm{i}',P3[k],(rs[k]+1.6,)*3,None,0,mode=1)
        for k in range(2,N_-5,2):
            p=A(*P3[k]); d=N(A(*P3[k+1])-A(*P3[k-1])); nn=N(np.cross(d,F))*(1 if fr else 1); out_=nn if nn@(R*sd-U*.6)>0 else -nn; m.blade(mt,f'tl{i}',tuple(p+out_*rs[k]*.5),tuple(p+out_*(rs[k]+2.6)+d*8),3.4,2,side=tuple(out_),k=1,sharp=1.2)
    # obláček
    for i,(u_,f_,r) in enumerate(((0,3,10),(14,5,9),(-14,5,9),(28,2,7.6),(-28,2,7.6),(7,-7,9),(-9,-7,9),(21,-6,7),(-22,-6,7),(40,0,5),(-40,0,5),(49,0,2.6),(-49,0,2.6),(3,11,6.6),(-10,11,6))): q=R*u_+F*f_; m.ell('cu',f'cu{i%4}',(q[0],4.6,q[2]),(r*1.08,r*.64,r*1.08))
    # nohy: jedna natažená, druhá pokrčená, jako by se vznášela
    for z,H_,K,AN,FT in((1,(1,46,5),(10,33,8),(2,20,9),(5,14.5,9.4)),(-1,(-1,46,-5),(3,29,-6),(-2,15,-6.4),(1.6,9.6,-6.6))):
        g=f'lg{z}'; m.cap('kt',g,H_,K,6.6,4.8,2); m.cap('kt',g,K,AN,4.6,3.2,2); m.cap('kw',g,AN,FT,3.4,3.4,1); m.ell('kw',g,tuple(A(*FT)+A(2.4,-1.6,0)),(4.6,2.7,3.7),(0,0,-24),1)
        for q in(-1,0,1): m.ell('kw',f'{g}t{q}',tuple(A(*FT)+A(5.0,-3.0,q*2.0)),(2,2,1.5))
        m.ell('go',f'ank{z}',tuple(lerp(AN,FT,.1)+A(0,1.6,0)),(4.0,1.5,4.0)); 
        for q,(l,a) in enumerate(((10,.9),(8,.35))): m.blade('wh',f'aw{z}',tuple(A(*AN)+A(-1,2,z*2)),tuple(A(*AN)+A(-1,2,z*2)+N(A(-.8,a,z*.6))*l),2.4,1,side=(0,1,0))
    # sukně z okvětních plátků, vpředu kratší
    for lay,(mt,y1,rad,w,n,ph) in enumerate((('pk',18,23,9.4,7,.45),('wh',25,19,8.6,7,0))):
        for i in range(n):
            a=ph+i*2*math.pi/n; c,s_=math.cos(a),math.sin(a); short=max(0,c)*12; a0=A(-2+7*c,55,8*s_); b0=A(-3+rad*c*.9,y1+short,rad*s_*1.12); m.blade(mt,f'sk{lay}{i}',tuple(a0),tuple(b0),w,1.6,side=(-s_,0,c),sharp=2.6); m.ell('go' if lay else 't1',f'sk{lay}{i}',tuple(b0),(5.4,3.0,5.4),None,0,mode=1)
    # trup: živůtek, pás s mašlí, límec
    m.ell('kf','bd',(1,74,0),(9.2,9.4,11)); m.cap('kf','bd',(1,78,0),(5,91,0),6.2,5.6,3); m.ell('kw','bd',(9,76,0),(7,10,7),None,0,mode=1); m.ell('wh','dr',(-.5,66,0),(9.8,9.6,11.2)); m.ell('wh','dr',(-1.5,57,0),(8.4,6,9.4),None,3)
    for z in(1,-1): m.blade('go',f'co{z}',(8.6,60,z*1.0),(4.5,78,z*9.6),1.9,1.6,side=(0,.4,-z)); m.blade('wh',f'cw{z}',(9,63,z*4.6),(1,80,z*12),4.4,2.0,side=(0,.4,-z))
    m.ell('pk','ob',(-1.6,56.4,0),(9.8,4.4,10.8)); m.ell('go','oc',(-1.6,56.4,0),(10.4,1.1,11.4)); m.ell('go','om',(8.6,56.6,0),(2.6,3.6,3.6)); m.ell('or','oo',(10.4,56.6,0),(1.8,2.2,2.2))
    for z in(1,-1): m.blade('pk',f'bw{z}',(-11,57,z*1),(-17,66,z*17),6.4,2,side=(0,1,-z*.4),sharp=2.4); m.blade('pk',f'bx{z}',(-11,56,z*1.4),(-18,34,z*9),4.4,1.4,side=(0,.2,1),sharp=2.4)
    for z,l in((0,17),(4.4,13),(-4.4,13)): m.blade('kw',f'ct{abs(z)}',(8.4,84,z),(12.6,84-l,z*.7),4.0,2.2,side=(0,0,1),sharp=1.3)
    # paže v širokých rukávech
    AR=[(1,(0,79,11),(0,65,25),(12,73,38),(.25,1,.35),(1,-.3,0)),(-1,(0,79,-11),(2,64,-26),(16,72,-41),(.3,1,-.3),(1,-.3,0))]
    for z,S,E,H_,d,up in AR:
        g=f'ar{z}'; m.ell('wh',g,S,(5.6,5.6,5.4)); m.cap('wh',g,S,E,5.4,6.4,3); m.cap('wh',g,E,tuple(lerp(E,H_,.72)),6.4,7.6,3); q=lerp(E,H_,.74); m.ell('pk',f'{g}l',tuple(q+N(A(*H_)-A(*E))*1.2),(6.2,6.2,6.2)); m.cap('kf',f'{g}h',tuple(lerp(E,H_,.7)),H_,3.4,2.9,1)
        b=lerp(E,H_,.45); m.blade('wh',f'{g}d',tuple(b+A(-1,2,0)),tuple(b+A(-8,-27,z*3)),9,1.6,side=tuple(N(A(*H_)-A(*E))),sharp=2.8); m.ell('pk',f'{g}d',tuple(b+A(-8,-27,z*3)),(12,8.5,12),None,0,mode=1); m.ell('go',f'{g}d',tuple(b+A(-8.6,-29.5,z*3)),(12,4.6,12),None,0,mode=1)
        hand(m,'kw',f'hd{z}',H_,d,up,3.7,None,0,3,.6)
    # hvězda v blízké tlapě, měsíční koule nad vzdálenou
    c=A(13,86,42); m.poly('go','sr',tuple(c),tuple(R),tuple(U),star(9.5,4.0),2.2,2.2); m.ell('or','os',(17,86,-44),(6,6,6))
    if not fr:
        for i,z in enumerate((-11,11,-6,6,0)): m.blade('t1' if i%2 else 'kf',f'mz{i}',(-3,99,z),(-10,71+abs(z)*.5,z*1.25),6,2.4,side=(0,0,1),sharp=1.3)
    # hlava
    m.at((5,92,0),(0,16 if not fr else -1,4)); s=1.18; P=lambda x,y,z:(11+x*s,102+y*s,z*s)
    if not fr: khead(m,(11,102,0),s,0,.0,ear=1.3,flare=.05,v=v)
    for z in(1,-1):
        if not fr: m.ell('kw','head',P(12.6,6.2,z*5.4),(2.4*s,1.5*s,2.0*s),(z*-16,0,0),0,mode=1); m.ell('ke','head',P(8.6,-5.0,z*11.6),(3.4*s,1.7*s,3*s),None,0,mode=1)
        # parohy z rozkvetlých větví
        Q=bez([P(-6,7,z*12),P(-9,12,z*20),P(-9,20,z*25),P(-8,31,z*22)],6); m.chain('an',f'an{z}',Q,[2.2,2.1,1.9,1.7,1.5,1.3,1.0],1)
        for q,(k,dx,dy,dz,l) in enumerate(((2,.2,.95,-.15,8),(3,.1,.25,1,8),(4,.1,1,-.6,7),(5,0,.5,.9,6))): a=A(*Q[k]); b=a+N(A(dx,dy,z*dz))*l*s; m.cap('an',f'an{z}',tuple(a),tuple(b),1.5,1.0,1); m.ell('fl',f'ab{z}{q}',tuple(b),(2.1,2.1,2.1))
        m.ell('fl',f'at{z}',tuple(Q[-1]),(2.2,2.2,2.2))
    VC=dict(B='#6a3cb0',K='#3a1c40',v='#7440b4',V='#b48cf4',W='#ffffff')
    m.ell('kf','hx',(9,97,0),(6,6,8)) if fr else None
    m.stamp(P(9.2,1.8,9),["KKKK",".KVvK"],VC,view='b')
    m.home()
    # zlatý náhrdelník se sluncem
    for i,p in enumerate(bez([(-1,88,8),(10,80,12),(16,76,0),(10,80,-12),(-1,88,-8)],10)): m.ell('go',f'nk{i%2}',tuple(p+F*1.2),(1.7,1.7,1.7))
    m.ell('go','nm',(14.6,75,0),(3.4,3.8,3.8)); m.ell('or','no',(16.8,75,0),(1.9,2.1,2.1))
    # hagoromo – nebeský závoj obtáčí celou postavu
    for q,sd in enumerate((1,-1)):
        pts=[tuple(R*(x*sd)+U*y+F*f_*(1 if fr else -1)) for x,y,f_ in ((6,52,-26),(26,44,-26),(44,58,-4),(56,82,8),(72,84,0),(74,64,-4),(62,46,-4),(66,26,0),(82,14,4),(84,-2,4))]; P_=[]
        pp=[A(*pts[0])]+[A(*x) for x in pts]+[A(*pts[-1])]
        for k in range(1,len(pp)-2):
            for t in np.linspace(0,1,5)[:-1]: a_,b_,c_,d_=pp[k-1:k+3]; P_.append(.5*((2*b_)+(-a_+c_)*t+(2*a_-5*b_+4*c_-d_)*t*t+(-a_+3*b_-3*c_+d_)*t**3))
        ribbon(m,'rb',f'rb{q}',P_,lambda t:.7+3.6*abs(math.cos(math.pi*(t*3.1-.2)))**.7*(1 if t<.93 else 1.15)*min(1,t*6+.3),F,tw=q*1.5)
    return m
# ------------------------------------------------------------------ hvězdná brána za zády (kreslená po pixelech)
def gate(img,cx,cy,Ro=43):
    rn=np.random.RandomState(8); H,W=img.shape[:2]; Y,X=np.mgrid[0:H,0:W]; dx,dy=X-cx,Y-cy; r=np.hypot(dx,dy); a=np.arctan2(dy,dx); put=lambda q,c: img.__setitem__(q,(*hx(c),255))
    # paprsky
    for i in range(16):
        t=i*math.pi/8+math.pi/16*0; L=(15 if i%4==0 else 10 if i%2==0 else 6); w0=2.6 if i%2==0 else 1.8; u=dx*math.cos(t)+dy*math.sin(t); w=np.abs(-dx*math.sin(t)+dy*math.cos(t)); q=(u>Ro-1)&(u<Ro+L)&(w<w0*(1-(u-Ro)/L)+.55); put(q,'#c07c1c'); put(q&(w<w0*(1-(u-Ro)/L)-.35),'#ffe680')
    # galaxie: spirální mlhovina
    n=noise1(4096,5,60); g=.5+.5*np.sin(2*a+r*.17+1.1*np.sin(a*3+r*.05)); g=g*(1-.45*(r/Ro)**2)+.22*np.clip(1-r/18,0,1); B=((X+Y)%2==0)*.07
    q=r<Ro; put(q,'#1a1244'); put(q&(g+B>.30),'#2c1c68'); put(q&(g+B>.50),'#4a2c94'); put(q&(g+B>.70),'#7842b8'); put(q&(g+B>.88),'#b468d4')
    for _ in range(64):
        t,d=rn.uniform(0,6.283),Ro*math.sqrt(rn.uniform(0,.86)); x,y=int(cx+d*math.cos(t)),int(cy+d*math.sin(t)); c=('#ffffff','#ffe6a8','#b8d8ff','#ffc0e4')[rn.randint(4)]; img[y,x]=(*hx(c),255)
        if rn.rand()<.20:
            for j,i in((1,0),(-1,0),(0,1),(0,-1)): img[y+j,x+i]=(*hx('#c8b0f4'),255)
    # zlatý dvojitý kruh
    for r0,r1,c in((Ro-1.4,Ro+3.4,'#8a5210'),(Ro-.5,Ro+2.5,'#f4be3c')): put((r>=r0)&(r<r1),c)
    put((r>=Ro-.5)&(r<Ro+2.5)&(dy+dx*.5<-Ro*.35),'#fff2a4'); put((r>=Ro-5.6)&(r<Ro-4.4),'#e8b440')
    # fáze měsíce na kruhu
    for i in range(8):
        t=i*math.pi/4-math.pi/2; x,y=cx+(Ro+1)*math.cos(t),cy+(Ro+1)*math.sin(t); rr=np.hypot(X-x,Y-y); put(rr<5.0,'#8a5210'); put(rr<4.1,'#3a2070'); f=(i%8)/8; sh=-8.2+f*16.4 if i else 99
        lit=(rr<4.1)&(np.hypot(X-x-(sh if i<4 else sh-16.4+8.2),Y-y)>4.3) if i else rr<4.1; put(lit,'#fff4c0')
HP=[(222,128),(210,165),(210,232),(218,262),(194,288),(208,302),(192,330),(204,342),(202,356),(232,378),(262,390),(300,390),(330,384),(352,394),(372,380),(392,394),(408,378),(428,386),(436,368),(452,374),(462,354),(480,368),(496,354),(514,350),(500,338),(508,326),(488,312),(494,300),(472,290),(452,262),(448,200),(434,134),(400,148),(380,186),(296,186),(262,150)]
def tay_head(Fs=3.25):
    """hlava z Milanovy předlohy (Tayastella), v měřítku čtvrté podoby"""
    import sys,cv2; sys.path.insert(0,'/home/claude/m3'); import mons3,mons4,mons5 as M5
    m=dict(M5.M['ta3']); x0,y0,x1,y1=m['b']; q=np.zeros((y1-y0,x1-x0),np.uint8); cv2.fillPoly(q,[np.array([[round((1860+x/2-x0)*16),round((300+y/2-y0)*16)] for x,y in HP],np.int32)],1,shift=4); fg=(q>0)&(M5.mask('ta3')|(np.mgrid[y0:y1,x0:x1][0]>345)); mons3.lab=M5.lab2; mons3.RGB=M5.RGB2; mons3.M['th']=m; mons3.mask=lambda a,b:fg; mons4.M['th']=dict(m,g=1); o=mons3.extract('th',Fs,64); o[38:]=0
    # oloupat zbytky záře, přetáhnout obrys a dokreslit oči s úsměvem
    for _ in range(2):
        a=o[...,3]>0; l=mons3.L_(o); b=mons3.border(a); o[b&(l[...,0]>50)&(l[...,0]<82)&(l[...,1]<11)&(l[...,2]>14)&(np.mgrid[0:o.shape[0],0:o.shape[1]][0]<33)]=0
    a=o[...,3]>0; l=mons3.L_(o); b=mons3.border(a)&(l[...,0]>34); o[b,:3]=(o[b,:3]*np.array([.50,.40,.38])).astype(np.uint8); ys,xs=np.where(a); 
    C=dict(K='#3a1834',v='#6c38b0',V='#a878f0',W='#ffffff',m='#6c3440')
    for x,y,R_ in((18,21,["...KKKKKK",".KKKKKKK.","KKvVWWvK.","KvvVWVvK.",".KvvVVK..","..KKKK..."]),(5,21,["KKKK..",".KKKKK",".KvWVK",".KvVvK","..vVvK","...KK."]),(8,32,["..........m",".........m.",".mmmmmmmm.."])):
        for j,r in enumerate(R_):
            for i,c in enumerate(r):
                if c!='.': o[y+j,x+i]=(*hx(C[c]),255)
    return o[ys.min():ys.max()+1,xs.min():xs.max()+1]
PET=["..K.",".KpK","KpPK","KPK.",".K.."]
def tayan(v='f',scale=.88,W=300,H=230,yaw=YAW,deco=True,head_=True):
    o=render(tayanova(v),v,scale=scale,W=W,H=H,SS=4,yaw=yaw); R,U,ox,oy=kit.LAST; pad=40; h,w=o.shape[:2]; I=np.zeros((h+2*pad,w+2*pad,4),np.uint8)
    p=A(-10,84,0); cx,cy=pad+p@R*scale+ox,pad+oy-p@U*scale
    if deco: gate(I,round(cx),round(cy),round(46*scale/.84))
    a=o[...,3]>0; I[pad:pad+h,pad:pad+w][a]=o[a]
    if v=='f' and head_:
        hd=tay_head(3.45*.88/scale); p=A(7,87,0); hx_,hy=round(pad+p@R*scale+ox-hd.shape[1]*.46),round(pad+oy-p@U*scale-hd.shape[0]*.93); a=hd[...,3]>0; I[hy:hy+hd.shape[0],hx_:hx_+hd.shape[1]][a]=hd[a]
    if deco:
        for (x,y,k) in((-60,-20,0),(-50,34,1),(60,26,0),(57,-28,1),(-63,8,2),(64,2,2),(-40,-50,2),(44,-52,2)):
            x,y=round(cx+x),round(cy+y); rows=PET if k==0 else [r_[::-1] for r_ in PET] if k==1 else ["..w..","..w..","wwWww","..w..","..w.."]
            for j,r_ in enumerate(rows):
                for i,c in enumerate(r_):
                    if c!='.' and 0<=y+j<I.shape[0] and 0<=x+i<I.shape[1] and I[y+j,x+i,3]==0: I[y+j,x+i]=(*hx(dict(K='#a84870',p='#ffc4d4',P='#f890ac',w='#fff0b0',W='#ffffff')[c]),255)
    ys,xs=np.where(I[...,3]>0); return I[ys.min():ys.max()+1,xs.min():xs.max()+1]
if __name__=='__main__':
    import sys; w=sys.argv[1]; f=dict(k=kimig,t=tayan)[w]
    o=[f('f')]+([f('b')] if len(sys.argv)>2 else []); print([q.shape for q in o]); sheet(o,'c1.png' if w=='k' else 'c2.png',7 if len(o)<2 else 5)
