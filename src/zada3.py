"""Záda čelních zvířat a rodinných psů: skutečné 3D modely zezadu v barvách předlohy"""
import sys
from backs import *
YW,PT=52,15
V=camera('b',YW,PT); R_,U_v,F_v=V
def mt(m,**k):
    for n,c in k.items():
        o=c[1] if isinstance(c,tuple) else {}; c=c[0] if isinstance(c,tuple) else c; m.mat(n,c,**o)
        if n=='be' and 'cr' not in m.mats: m.mat('cr',c,**o)
def P3(o,a,b,d=0): return tuple(A(*o)+R_*a+U_v*b+F_v*d)
def krk(m,fur,c,r,n=16,L=8,w=4,mats=None,tilt=(.35,.94,0),drop=-.55,g='rf',out=.8):
    for i,(p,k) in enumerate(ringpts(n,c,tilt,r,r)):
        if k[0]>.42: continue   # vpředu pod bradou by trčely jako fousy
        m.blade((mats or (fur,))[i%len(mats or (1,))],f'{g}{i%3}',tuple(p-k*1.5),tuple(p+N(k*out+A(0,drop,0))*L),w,1.8,side=tuple(np.cross(k,(0,1,0))),k=1,sharp=1.2)
def telo(m,fur='fu',sock='so',belly='be',r=1.,leg=1.,toes='so',foot=1.):
    """baculaté čtyřnohé tělíčko; hlava patří na (14,43,0)"""
    m.ell(fur,'body',(-9,17*leg,0),(14.4*r,12.4*r,12.6*r)); m.ell(fur,'body',(4,19.4*leg,0),(11*r,11.4*r,11*r)); m.cap(fur,'body',(4,22*leg,0),(11,32*leg,0),9.6*r,8.6*r,5); m.ell(belly,'body',(-2,5*leg,0),(18,5,9),None,0,mode=1)
    for z,dx in((7,0),(-7,3)):
        m.cap(fur,f'pf{z}',(7+dx,16*leg,z),(9+dx,8*leg,z),5*r,4.3*r,3); m.cap(sock,f'pf{z}',(9+dx,7*leg,z),(9.6+dx,3.6,z),4.4*r,4.1*r,1); paws(m,f'pf{z}',11+dx,2.8,z,(5,3,4.5),toes)
        m.ell(fur,f'pb{z}',(-13+dx,13*leg,z*1.12),(8.6*r,9.6*r,5.8*r),None,2); m.cap(sock,f'pb{z}',(-14.6+dx,7*leg,z*1.12),(-14+dx,3.6,z*1.12),4.6*r,4.2*r,2); paws(m,f'pb{z}',-12+dx,2.8,z*1.12,(5.4*foot,3,4.7*foot),toes)
def hlava(m,c,r,fur='fu',ch=None,muz=None,grp='head',sq=1.):
    m.ell(fur,grp,c,(r,r*.92*sq,r*1.06)); 
    for z in(1,-1): m.ell(ch or fur,grp,(c[0]+r*.2,c[1]-r*.36,c[2]+z*r*.56),(r*.76,r*.60,r*.62),None,5)
    m.ell(muz or fur,grp,(c[0]+r*.8,c[1]-r*.40,c[2]),(r*.5,r*.36,r*.46),None,4)
def ucho(m,g,c,r,z,h,w,fur='fu',tip=None,back=.08,out=.5,ins=None):
    """velké trojúhelníkové ucho zezadu"""
    b=A(c[0]-r*.1,c[1]+r*.62,c[2]+z*r*.62); d=N(A(-back,1,z*out)); e=b+d*h
    for q,rr in((-1,w*.5),(0,w*.62),(1,w*.5)): m.cap(fur,g,tuple(b+A(q*w*.42,-1,q*z*w*.25)),tuple(e),rr,1.0,w*.4)
    if tip: m.ell(tip,g,tuple(e),(w*1.0,h*.62,w*1.0),None,0,mode=1)
def list_(m,mat,g,a,b,w,vein=None,side=None,t=1.4):
    m.blade(mat,g,a,b,w,t,side=side if side is not None else tuple(R_))
    if vein: q=A(*a)*.88+A(*b)*.12; e=A(*a)*.2+A(*b)*.8; m.cap(vein,g+'v',tuple(q+F_v*1.2),tuple(e+F_v*1.2),.75,.4,0)
def skvrny(m,mat,c,rad,L,s=2.4,g='body'):
    for a,b,q in L: a,b=math.radians(a),math.radians(b); d=-A(math.cos(a)*math.cos(b),0,0)+A(0,math.sin(b),math.sin(a)*math.cos(b)); m.ell(mat,g,tuple(A(*c)+d*A(*rad)),(s*q,s*q*.9,s*q),None,0,mode=1)
def plamen(m,g,p,d,L,w,F=None,mats=('f1','f2','f3'),n=5,sp=.5,sd=1):
    """plamen z vrstvených jazyků: tmavší vzadu, žlutý střed vepředu"""
    F=F_v if F is None else F; d=N(A(*d)); s=N(np.cross(d,F)); rn=np.random.RandomState(sd)
    for ly,(mat,q) in enumerate(zip(mats,(1,.76,.46))):
        for i in range(n-ly): k=(i-(n-ly-1)/2)/max(1,(n-ly-1)/2); e=N(d+s*k*sp*(1-.2*ly)); l=L*q*(1-.34*abs(k))*rn.uniform(.86,1.08); a=A(*p)+s*k*w*.7*q+F*(ly*1.8); m.blade(mat,f'{g}{ly}{i%2}',tuple(a-d*1.5),tuple(a+e*l+d*0),w*q*.8,1.7,side=tuple(s),sharp=1.15,curve=(-1 if (i+ly)%2 else 1)*w*.22)
FL=dict(f1=(['#9c2408','#d8481c','#f06c20','#fc8c2c','#ffa844','#ffc868'],dict(t=(.02,.1,.3,.55,.8),glow=1)),f2=(['#e86c14','#f89424','#fcb434','#ffcc48','#ffe070','#fff0a0'],dict(t=(.02,.1,.3,.55,.8),glow=2,w=1.2)),f3=(['#fcc030','#ffd84c','#ffe870','#fff4a0','#fffcd0','#ffffff'],dict(t=(.02,.1,.3,.5,.8),glow=2,w=1.3)))
def liska(m,c,s,ear,tip,mz=.55,**k):
    """hlava se stejnou stavbou jako u šib: kulatý týl, dvě stejné uši, krátký čenich odvrácený od nás"""
    for n in('ea','no','to'): n in m.mats or m.mat(n,dict(ea=['#5a2c28','#8a4a40','#b87460','#dca084','#f0c4a4','#fae0c8'],no=['#0e0a10','#1a141c','#2c2430','#443a48','#7c7080','#c8c0cc'],to=['#7a2434','#b84458','#e8707e','#f8949c','#ffb8b8','#ffd8d4'])[n])
    k.pop('cr',0); m.at(c,(0,-6,0)); P=lambda x,y,q:(c[0]+x*s,c[1]+y*s,c[2]+q*s); r=lambda *a:tuple(q*s for q in a)
    m.ell('fu','head',P(0,0,0),r(14.6,13.4,15.2)); m.ell('fu','head',P(3,4,0),r(12,9.4,13),None,4*s)
    for q in(1,-1): m.ell('fu','head',P(1.5,-5.2,q*8.4),r(10.6,8.6,8.4),None,5*s)
    m.cap('fu','head',P(8,-5.6,0),P(8+10*mz,-6.6,0),7.4*s,4.9*s,5*s); m.ell('no','nose',P(12+10*mz,-4,0),r(2.6,2.1,3.1))
    for q in(1,-1):
        g=f'er{q}'; e=ear
        for dz,w in((3.0,3.5),(12.6,3.5),(7.8,4.1)): m.cap('fu',g,P(-1.5,6.6,q*dz),P(2.6,8+13*e,q*(9.8+1.4*e)),w*s,.9*s,1.5*s)
        m.ell(tip,g,P(1.2,8+14.4*e,q*(10.4+.6*e)),r(4,3.4*e,3.4),None,0,mode=1)
        for dy,l in((-3,3.4),(-8,4.4)): m.blade('fu','head',P(-1,dy+1,q*13.6),P(-4,dy-2.6,q*(15+l*.6)),3.8*s,2.4*s,side=(0,1,0),k=2*s)
    m.home(); return P
# ---------------------------------------------------------------- startéři
def sproutlet():
    m=Mon(); mt(m,fu=(['#203c10','#487428','#78a044','#a0c85c','#b8dc70','#dcf4a0'],dict(pat=('mot',9,.06),t=(.20,.34,.48,.64,.84))),so=['#244814','#507c34','#74a048','#8cb854','#a8cc68','#c8e48c'],be=['#345c20','#6c9840','#94c058','#b4d878','#d0ec9c','#ecfcc8'],sp=['#1c4418','#2c6c28','#489438','#64b048','#84c860','#b0e488'],lf=['#1c4814','#347c20','#58a82c','#80cc40','#a8e064','#d8f8a0'],ve=['#c8f088','#d8f8a0','#e4fcb8','#f0ffcc','#ffffff','#ffffff'],ac=(['#2c1408','#4c2818','#6c3c22','#87552f','#a5723f','#c4945c'],dict(pat=('plate',5.4,.24))),ri=['#2c1408','#54301a','#7c4c28','#a06c3c','#bc8c54','#dcb480'],st=['#1c4814','#30701c','#4c9428','#6cb43c','#94d05c','#c0ec8c'])
    telo(m); skvrny(m,'sp',(-9,17,0),(15,12.6,13),((40,40,1.8),(75,30,1.5),(10,48,1.6),(55,8,1.2),(-20,34,1.5),(95,52,1.4)),2.6)
    c=(13,43,0); hlava(m,c,17.4)
    # žaludová čepička
    m.at(c,(0,0,8)); m.ell('ac','cap',(c[0]-1.4,c[1]+5.4,0),(19.4,15.4,20)); m.ell('fu','cap',(c[0],c[1]-14,0),(26,17,26),None,0,mode=1); 
    for i,(p,k) in enumerate(ringpts(30,(c[0]-1.2,c[1]+2.6,0),(0,1,0),18.6,19.2)): m.ell('ri','rim',tuple(p),(2.5,2.3,2.5),None,1)
    m.home(); t=(c[0]-3.4,c[1]+20,0); m.chain('st','stm',[t,(t[0]-.6,t[1]+7,0),(t[0]+.6,t[1]+12,0)],[2.2,1.7,1.5],1)
    e=(t[0]+.6,t[1]+11,0); list_(m,'lf','l1',e,P3(e,-20,9,2),6.4,'ve',side=tuple(U_v)); list_(m,'lf','l2',e,P3(e,15,15,-1),6,'ve',side=tuple(N(U_v-R_)))
    # ocásek: úponek s lístky
    T=bez([(-21,19,2),(-34,18,4),(-33,36,5),(-28,46,5)],9); m.chain('st','tl',[tuple(q) for q in T],[2.4,2.3,2.2,2.1,2,1.9,1.8,1.7,1.5,1.3],1)
    for s,(a,b) in((1,(-6,-2)),(-1,(9,0))): o=A(*P3(T[5],a,b,3)); m.chain('st',f'cu{s}',[tuple(T[4])]+[tuple(o+R_*s*-1*(4.4*(1-t*.75))*math.cos(t*7.5)+U_v*(4.4*(1-t*.75))*math.sin(t*7.5)) for t in np.linspace(0,1,12)],[1.3]*12+[.8],0)
    list_(m,'lf','l3',tuple(T[9]),P3(T[9],-11,15,1),5.6,'ve',side=tuple(N(U_v+R_*.8))); list_(m,'lf','l4',tuple(T[9]),P3(T[9],11,9,0),4.4,'ve',side=tuple(N(U_v-R_*.8))); return m
def embit():
    m=Mon(); mt(m,**FL,fu=(['#540c00','#943410','#c85018','#e87420','#f49038','#fcbc70'],dict(pat=('fur',2.6,.15),t=(.20,.35,.50,.68,.88))),so=['#2c0c08','#541c10','#843018','#a84424','#c86034','#e48c58'],be=['#a86c3c','#d8a468','#f0cc88','#f8e0a4','#fff0c4','#ffffff'],dk=['#2c0c0c','#501814','#7c2818','#a03c20','#c45830','#e48450'],ti=['#5c1410','#8c2414','#b83c1c','#d85824','#ec7834','#f8a058'])
    telo(m,leg=1.05); c=(13,43,0); liska(m,c,1.24,1.42,'dk',cr='fu')
    for i in range(3): m.blade('fu',f'tu{i}',(c[0]-3,c[1]+12,(i-1)*3),(c[0]-7-i,c[1]+22-abs(i-1)*3,(i-1)*7),3.6,1.8,side=(0,0,1),k=1,sharp=1.2)
    # ohnivý ocas
    T=bez([(-20,20,1),(-33,16,4),(-42,28,8),(-38,44,8)],8); m.chain('ti','tl',[tuple(q) for q in T],[4.6,7,10,12.6,14,14,12.6,9.6,6],3)
    o=T[6]; m.ell('fu','tl',tuple(A(*T[7])+U_v*2),(16,11,16),None,0,mode=1); m.ell('f2','tl',tuple(A(*T[8])+U_v*5),(17,10,17),None,0,mode=1); plamen(m,'tp',tuple(A(*T[7])-U_v*1),tuple(U_v+R_*-.12),24,9.6,mats=('fu','f2','f3'),n=5,sp=.55,sd=3)
    for i,(a,b,q) in enumerate(((-24,40,1),(-14,50,.8),(4,46,.7))): m.blade('f1',f'jk{i}',P3((-38,34,8),a+18,b-6,2),P3((-38,34,8),a+19,b+1,2),1.9*q,1,side=tuple(R_))
    return m
def axo(dark=0):
    m=Mon(); D=dict(fu=(['#143c60','#3c7ca8','#5ca4c8','#78c0d4','#98d8e4','#ccf0f4'],dict(pat=('mot',8,.05))),so=['#143c60','#34709c','#5094bc','#6cb0d0','#8cc8e0','#bce4f0'],be=['#3c84a8','#78b8cc','#9cd8dc','#b8e8e4','#d4f8f0','#ffffff'],fi=['#2c6494','#5c9cc8','#84c0e0','#a8d8f0','#ccecfc','#ffffff'],gi=['#143460','#28588c','#4078a8','#5490b8','#78b4d0','#b0dcf0'],tr=['#3c84b8','#7cbcdc','#a8dcec','#c8ecf4','#e4f8fc','#ffffff'],bb=(['#5ca0d0','#94ccec','#bce4f8','#d8f4ff','#f0ffff','#ffffff'],dict(gloss=.95)))
    if dark: D['fu']=(['#0c3054','#2c74a4','#4c9cc8','#64b8dc','#88cfe8','#c0ecf8'],D['fu'][1]); D['so']=['#0c3054','#28689c','#408cbc','#58a8d4','#7cc4e4','#b0e0f4']
    mt(m,**D); q=1.08 if dark else 1; telo(m,r=q,toes='so'); c=(14,43,0); hlava(m,c,18*q,sq=.96); skvrny(m,'be',(-9,17,0),(15,12.8,13),((60,34,1.2),(30,14,1),(85,12,.9),(10,40,1.1),(-24,30,1)),2.2)
    for x,y,z in((-3.6,52,5),(-2.6,47,10),(-3.8,44,1),(-1,38,9),(0,54,-7)): m.ell('be','head',(x,y,z),(3,1.7,1.9),None,0,mode=1)
    # hřbetní ploutev na hlavě: tři paprsky a blána
    h=30 if dark else 27; b=A(6,56,0); m.poly('fi','fin',tuple(b),tuple(N(R_*.8-F_v*.0)),(0,1,0),[(-10,-3),(-9.4,6),(-7.6,15),(-4,h),(0,h-9),(1.4,h-10),(5.4,h-15),(6.4,h-17),(10.4,2),(10.4,-3)],2.2,1.8)
    for i,(x0,x1,y1) in enumerate(((-6,-4.6,h-3),(0,.6,h-12),(6,5.6,h-18))): m.cap('gi','fin',tuple(b+R_*x0*.8-F_v*1.6),tuple(b+R_*x1*.8+A(0,y1,0)-F_v*1.6),1.5,.6,0)
    # žábry po stranách
    for z in(1,-1):
        for i,(dy,l,up) in enumerate(((5,17,.75),(-1,19,.18),(-8,16,-.42))):
            l*=.80; a=A(c[0]-5,c[1]+dy-1,z*14.6*q); d=N(A(-.62,up,z*1.0)); e=a+d*l*q; m.chain('gi',f'gl{z}{i}',[tuple(a),tuple((a+e)/2+A(0,1.6,0)),tuple(e+A(0,1.4,0))],[4,3.4,1],2)
            for k in range(4): s=a+d*l*(.34+k*.19); [m.cap('fi',f'gl{z}{i}',tuple(s),tuple(s+N(A(0,w_,z*.6))*(5-k*.7)),1.5,.6,1) for w_ in(-1,1)]
    # ocas s průsvitnou ploutví
    T=bez([(-21,17,1),(-34,12,4),(-42,24,7),(-40,42,7)],9); m.chain('fu','tl',[tuple(p) for p in T],[7,6.6,6,5.4,4.8,4.2,3.6,3,2.4,1.6],3)
    for i in range(3,9): t=N(T[i+1]-T[i-1]); s=N(np.cross(t,F_v)); [m.poly('tr' if (i+(k>0))%2 else 'fi',f'tf{k}',tuple(T[i]-F_v*.8),tuple(s*k),tuple(t),[(0,-3.4),(8.6-abs(i-6)*.8,-1.2+i*.4),(9-abs(i-6)*.8,4.6),(0,4)],1.2,1) for k in(1,-1)]
    [m.poly('tr' if i%2 else 'fi',f'vj{i%2}',tuple(T[8]-F_v*(1+.3*i)),tuple(N(R_*math.cos(a)-U_v*math.sin(a))),tuple(N(R_*math.sin(a)+U_v*math.cos(a))),[(-1.6,0),(-3.4,10),(-2.6,17),(0,20),(2.6,17),(3.4,10),(1.6,0)],1.2,1) for i,a in enumerate(np.linspace(-1.1,1.1,7))]
    for i,(a,b_,r) in enumerate(((-34,42,4.4),(-26,52,2.6)) if not dark else ((38,44,4.6),(30,54,2.8),(37,30,2))): m.ell('bb',f'bu{i}',P3((0,24,0),a,b_,0),(r,r,r))
    return m
def finlet(): return axo(0)
def milfin(): return axo(1)
LV=dict(fu=(['#1c3c14','#40702c','#6c9c44','#94c454','#b0d86c','#dcf4a8'],dict(pat=('fur',2.8,.17),t=(.20,.35,.50,.68,.88))),so=['#1c4018','#3c6c30','#5c9040','#7cac50','#9cc868','#c4e494'],be=['#4c7c34','#84ac54','#acd070','#c8e48c','#e0f4b0','#f8ffdc'],dg=(['#143418','#2c5c2c','#44803c','#609c4c','#80b864','#acd890'],dict(pat=('fur',2.6,.10))),lf=['#1c4814','#347c24','#58a834','#7cc444','#a4dc68','#d4f4a0'],ve=['#c0e888','#d4f49c','#e4fcb4','#f0ffcc','#ffffff','#ffffff'],st=['#1c4814','#30701c','#4c9428','#6cb43c','#94d05c','#c0ec8c'])
def milbud():
    m=Mon(); mt(m,**LV); telo(m); m.ell('dg','body',(-8,29,0),(17,6.4,12),None,0,mode=1); c=(13,45,0); hlava(m,c,17)
    for y,n,r,L,mm in((35,18,12.6,9,('dg',)),(31,20,12.4,10.6,('dg','fu'))): krk(m,'dg',(8,y,0),r,n,L,4.6,mm,g=f'k{y}')
    for z in(1,-1):
        for i,(dy,l) in enumerate(((-3,6),(-9,6))): m.blade('fu','head',(c[0]-1,c[1]+dy+2,z*15),(c[0]-3,c[1]+dy-2.6,z*(15.8+l*.6)),4.4,2.6,side=(0,1,0),k=2.4,sharp=1.2)
    for i,(z,h) in enumerate(((0,9),(5,7),(-5,7),(10,5),(-10,5))): m.blade('fu',f'tu{i%2}',(c[0]-2,c[1]+13-abs(z)*.3,z),(c[0]-7,c[1]+14+h-abs(z)*.2,z*1.4),4.4,2.2,side=(0,0,1),k=1.4,sharp=1.3)
    for z_,sg in((1,1),(-1,-1)): a=(c[0]-2,c[1]+13,z_*9.4); m.cap('st',f'st{z_}',tuple(A(*a)-A(0,3,0)),P3(a,sg*2,3,1),2.2,1.8,1); list_(m,'lf',f'l{z_}',P3(a,sg*1.4,1,1),P3(a,sg*17,28,1),8.6,'ve',side=tuple(N(R_-U_v*sg*.6)))
    T=bez([(-21,22,2),(-30,24,4),(-31,34,5)],5); m.chain('st','tl',[tuple(q) for q in T],[2.4,2.2,2,1.8,1.6,1.4],1); list_(m,'lf','l3',tuple(T[5]),P3(T[5],-14,7,1),4.8,'ve',side=tuple(U_v)); list_(m,'lf','l4',tuple(T[5]),P3(T[5],12,9,0),4.4,'ve',side=tuple(N(U_v-R_*.8)))
    skvrny(m,'be',(-9,17,0),(15,12.8,13),((66,22,1.3),(36,8,1.1),(96,16,1),(12,26,1)),2.2); return m
def vir(c,r,n=1.5,ph=0,sq=1): return [(r*t*math.cos(ph+t*n*6.283),r*t*math.sin(ph+t*n*6.283)*sq) for t in np.linspace(.1,1,16)]
def bok(m,mat,p,pts,w,g='body',s=1):
    """kresba na povrchu (promítnutá ve směru pohledu)"""
    Q=[tuple(A(*p)+R_*a*s+U_v*b*s) for a,b in pts]; [m.cap(mat,g,Q[i],tuple(A(*Q[i+1])+F_v*.01),w,w,0,mode=1) for i in range(len(Q)-1)]
def floramil():
    m=Mon(); mt(m,**LV,pe=(['#a86c60','#d8a898','#f0d0c0','#fce8dc','#fffaf4','#ffffff'],dict(w=1.2)),ye=['#8c5410','#c88c20','#ecb83c','#fcd864','#fff09c','#ffffff'])
    m.at(move=(4,0,0)); telo(m,sock='fu',toes='be',leg=1.34,r=.98); m.home()
    for y,n,r,L in((44,12,12.4,14),):
        for i,(p,k) in enumerate(ringpts(n,(15,y-6,0),(.45,.89,0),r-.6,r-.6)): m.blade('pe' if i%2 else 'lf',f'co{i%2}',tuple(p-k*2),tuple(p+N(k+A(-.5,-.65,0))*L),5,1.6,side=tuple(np.cross(k,(.55,.83,0))),k=0,sharp=1.4)
    c=(20,56,0); liska(m,c,1.22,1.5,'dg',cr='fu'); m.ell('dg','head',(c[0]-15,c[1]-2,0),(5,9,2.4),None,0,mode=1)
    o=A(*P3((c[0]-4,c[1]+15,-1),0,0,2)); n_=N(F_v*.7+U_v*.7); flower(m,'fw',tuple(o),n_,10,'pe','ye',.3)
    list_(m,'lf','l1',(c[0]-6,c[1]+13,5),P3((c[0]-6,c[1]+13,5),-9,17,2),4.6,'ve',side=tuple(N(R_+U_v*.3)))
    T=[A(-18,26,2)+R_*a+U_v*b+F_v*3 for a,b in [(q[0],q[1]) for q in bez([(0,0,0),(-26,2,0),(-34,40,0),(-6,44,0),(-10,24,0)],14)]]; m.chain('st','tl',[tuple(q) for q in T],[3.6]+[2.8-.09*i for i in range(14)],1)
    for i,(k,a,b) in enumerate(((3,-10,-3),(6,-10,6),(9,-1,11),(12,9,7))): list_(m,'lf',f'tl{i}',tuple(T[k]),P3(T[k],a,b,1.4),3.8,None,side=tuple(N(np.cross(F_v,N(R_*a+U_v*b)))))
    bok(m,'dg',(-12,24,8),[(x*1.0,y) for x,y in vir(0,7.6,1.6,.4)],1.1); bok(m,'dg',(-2,30,8),[(-7,-3),(-2,2),(4,2),(8,-3)],1.1); bok(m,'dg',(6,32,8),vir(0,5,1.4,2),1.0)
    return m
def lev(m,**k): mt(m,**FL,fu=(['#54100c','#942414','#c43c1c','#e05828','#f07840','#fca874'],dict(pat=('fur',2.8,.15),t=(.20,.35,.50,.68,.88))),so=['#4c1010','#842018','#b0341c','#cc4c28','#e06c3c','#f49868'],be=['#a86430','#dc9c54','#f4c478','#fcdc98','#fff0c0','#ffffff'],ea=['#3c0c14','#641828','#8c2430','#ac3838','#cc5848','#e88870'],**k)
def milscorch():
    m=Mon(); lev(m); telo(m,toes='be'); c=(13,43,0); hlava(m,c,17,muz='be')
    for z in(1,-1):
        m.ell('fu',f'er{z}',(c[0]-1,c[1]+13,z*14.6),(4.6,8,8),(z*-14,0,0)); m.ell('so',f'er{z}',(c[0]-6.4,c[1]+13,z*14.4),(3,5,5),None,0,mode=1)
        for i,(dy,l) in enumerate(((-3,8),(-8,9),(-12.6,7))): m.blade('fu','head',(c[0],c[1]+dy+2,z*14.4),(c[0]-3,c[1]+dy-3.4,z*(15+l*.8)),4.4,2.6,side=(0,1,0),k=2,sharp=1.2)
    plamen(m,'hr',(c[0]-6,c[1]+12.6,0),(-.35,1,0),20,8,n=5,sp=.6,sd=2)
    for i in range(3): plamen(m,f'zh{i}',(c[0]-12-i*3.2,c[1]+9-i*7.4,0),(-.8,.7,0),9.6-i*1.6,4.4,n=3,sp=.5,sd=5+i,mats=('f1','f2'))
    T=bez([(-21,18,2),(-34,14,4),(-36,28,6),(-33,40,6)],8); m.chain('fu','tl',[tuple(q) for q in T],[3,2.7,2.5,2.4,2.3,2.2,2.1,2,1.8],2); m.ell('f1','fk',tuple(T[8]+U_v*4),(7,7,7),None,0); m.ell('f3','fk2',tuple(T[8]+U_v*3.4+F_v*4),(4.6,4.8,4.6),None,0); plamen(m,'ft',tuple(T[8]+U_v*6),tuple(U_v),21,7.4,n=4,sp=.42,sd=7); return m
def pyromil():
    m=Mon(); lev(m); mt(m,dk=['#200a0c','#3c1414','#5c201c','#7c2c24','#a04434','#c46c54']); m.at(move=(4,0,0)); telo(m,sock='so',toes='so',leg=1.34,r=.98); m.home()
    for x,z in((13,7),(16,-7),(-11,8),(-8,-8)): plamen(m,f'ff{x}',(x-3,5,z+(2 if z>0 else -2)),(-.7,1,.25*(1 if z>0 else -1)),15,5,n=3,sp=.7,sd=x+30)
    c=(20,56,0); liska(m,c,1.2,1.42,'dk',cr='fu')
    plamen(m,'h0',(c[0]-3,c[1]+11,0),(-.55,1,0),26,9,n=6,sp=.6,sd=2); plamen(m,'h1',(c[0]-10,c[1]+4,0),(-.9,.8,0),19,8,n=5,sp=.6,sd=4)
    for i in range(4): plamen(m,f'hz{i}',(8-i*6.4,40-i*3.6,0),(-.75,1,.15),17-i*1.6,6.6,n=4,sp=.6,sd=6+i)
    T=[A(-18,24,2)+R_*q[0]+U_v*q[1]+F_v*3 for q in bez([(0,0,0),(-20,-6,0),(-26,14,0)],6)]; m.chain('fu','tl',[tuple(q) for q in T],[5,6,7,7.4,7.4,6.6,5],3); m.ell('f1','tl',tuple(T[6]),(13,10,13),None,0,mode=1); plamen(m,'ft',tuple(T[5]),tuple(U_v-R_*.10),36,12,n=6,sp=.62,sd=3)
    skvrny(m,'f1',(-5,23,0),(14.6,12.6,13),((60,30,1.3),(36,6,1),(80,2,.9),(14,24,1.1),(-20,10,1)),2.3)
    return m
# ---------------------------------------------------------------- rodinní psi
def pes(m,fur='fu',cr='cr',sock='cr',b=1.,paw=None,ruff=None,far=7,dy=-4):
    """dospělá šiba zezadu: silný krk s límcem srsti, hlava níž a blíž k tělu"""
    m.at(move=(0,dy,0)); adult(m,'b',fur,cr,b=b*1.06,sock=sock,far=far,paw=paw); m.ell(fur,'body',(19,50+0,0),(13*b,14*b,13.4*b),None,5); m.home()
    if ruff: [krk(m,fur,(21-i*2.4,52-i*5.6,0),13.4*b+i*.4,18,9.6,4.8,ruff,(.62,.78,0),-.35,f'rf{i}',.9) for i in(1,0)]
HP=(28,63,0)
def tayaluna():
    m=Mon(); gbase(m,['#7c4414','#b87428','#dc9c48','#f0b860','#fcd48c','#ffecc0']); m.mats['fu']['pat']=('fur',2.8,.09); F=F_v; m.mat('br',['#5c3414','#8c5828','#b07c40','#cc9c5c','#e4bc80','#f8dcac']); m.mat('pn',['#a86860','#d09488','#ecbcac','#f8d8cc','#fff0e8','#ffffff'],t=(.16,.32,.50,.68,.86))
    pes(m,ruff=('fu','fu')); pts,r=curl(m,-27,52,1,13,[6.4,8.4,9.8,9.6,8,5],-110,-430,n=14,dz=4); m.ell('br','tail',(-27,52,3),(8.6,8.6,14),None,0,mode=1)
    for i in range(3,15): q=N(A(*pts[i])-A(-27,52,2)); m.ell('cr','tail',tuple(A(*pts[i])+q*4.4),(r[i]*.94,r[i]*.94,r[i]*1.15),None,0,mode=1)
    for i in range(4,14): q=N(A(*pts[i])-A(-27,52,2)); t=N(A(*pts[i])-A(*pts[i-1])); m.blade('cr','tail',tuple(A(*pts[i])+q*r[i]*.5),tuple(A(*pts[i])+q*(r[i]+3)+t*6),3.6,2,side=tuple(q),k=1.4,sharp=1.2)
    bok(m,'sp',(-20,30,8),[(6*math.cos(a),6*math.sin(a)) for a in np.linspace(1.9,-1.9,14)],1.5,'h7'); bok(m,'sp',(-20,30,8),[(2+4.4*math.cos(a),4.4*math.sin(a)) for a in np.linspace(1.5,-1.5,9)],.8,'h7')
    for i,(x,y) in enumerate(((-9,42),(-5,45),(-1,41),(3,45),(7,42),(-3,37),(5,37))): m.ell('sp','body',(x,y,11),(.9,.9,5),None,0,mode=1)
    for i,(x,z) in enumerate(((17,7),(25,-7),(-25.4,7),(-31,-7))):
        for q in range(7): a=q*.9; m.ell('pn',f'pu{i}',(x+5.4*math.cos(a),10+1.2*math.sin(a*2),z+5.2*math.sin(a)),(3.4,3.2,3.4),None,2)
        m.blade('pn',f'pu{i}',(x-3,11,z+2),(x-14,19,z+4),3.6,1.6,side=(0,1,0),k=1,sharp=1.2)
    S4.ribbon(m,'pn','rb1',bez([(4,54,14),(-12,70,18),(-16,44,20),(8,40,20),(14,28,18),(-6,18,20),(-16,16,20)],18),lambda t:1.6+2.6*math.sin(math.pi*min(1,t*.9+.06)),F); S4.ribbon(m,'pn','rb2',bez([(20,52,-13),(40,62,-18),(48,46,-14),(36,34,-12),(44,20,-12),(52,14,-12)],15),lambda t:1.5+2.4*math.sin(math.pi*min(1,t*.9+.06)),F)
    m.at(HP,(0,-4,0)); P,L=head(m,HP,1.12,.6,ear=.80)
    for z in(1,-1):
        Q=bez([P(-1,12,z*7),P(-4,20,z*12),P(-2,24,z*19),P(-5,33,z*18)],6); m.chain('pn',f'an{z}',Q,[2.6,2.5,2.3,2.1,1.9,1.6,1.3],1)
        for q,(k,dy,dz,l) in enumerate(((2,1,-.5,9),(3,.3,1,9),(4,1,-.7,8),(5,.5,1,7))): a=A(*Q[k]); b=a+N(A(0,dy,z*dz))*l; m.cap('pn',f'an{z}',tuple(a),tuple(b),1.8,1.2,1); m.ell('fl',f'ab{z}{q}',tuple(b),(2.0,2.0,2.0))
        flower(m,f'fw{z}',P(-7,7,z*14.4),N(F+A(0,.2,z*.4)),6.6,'fl','go',.4)
    m.home(); return m
def ocas4(m,F):
    """bohaté pastelové ohony s kadeřemi"""
    B0=A(-28,42,1)
    for i,(P_,cc,Rc,mt_,s) in enumerate((([(0,0),(-6,26),(-24,16)],(-31,37),11,'t4',1),([(0,0),(-18,22),(-34,2)],(-47,20),11,'t2',1),([(0,0),(-18,6),(-34,-16)],(-52,-4),11,'t1',1),([(0,0),(-12,-4),(-24,-26)],(-38,-20),9.4,'t2',1))):
        e=P_[-1]; Q=[A(*q) for q in bez([(*q,0) for q in P_]+[(cc[0]+Rc*.5,cc[1]-Rc,0)],7)][:-1]; Q=[(q[0],q[1]) for q in Q]
        for k in range(12): t=k/11; a=math.radians(-80-t*400); q=Rc*(1-.70*t); Q.append((cc[0]+q*math.cos(a),cc[1]+q*math.sin(a)))
        n=len(Q); rs=[np.interp(k/(n-1),(0,.25,.5,.8,1),(3.6,6.2,6.6,3.6,1.2)) for k in range(n)]; P3_=[tuple(B0+R_*x+U_v*y+F*(2+i*3.4+3*k/n)) for k,(x,y) in enumerate(Q)]; m.chain(mt_,f'tl{i}',P3_,rs,2)
        for k in range(1,n-1): m.cap('pu',f'tl{i}',tuple(A(*P3_[k])+U_v*rs[k]*.42),tuple(A(*P3_[k+1])+U_v*rs[k+1]*.42),rs[k]*.34,rs[k+1]*.34,0,mode=1)
def tayastella():
    m=Mon(); gbase(m,['#7c4c28','#b48050','#d8ac74','#f0d098','#fce4b8','#fff8e4']); m.mats['fu']['pat']=('fur',2.8,.07); F=F_v
    m.mat('t1',['#946038','#cc9864','#eec48c','#fce0ac','#fff2d0','#ffffff'],t=(.16,.32,.50,.68,.86)); m.mat('t2',['#8c4c70','#c07c9c','#e4a4bc','#f8c8d8','#ffe6ee','#ffffff'],t=(.16,.32,.50,.68,.86)); m.mat('t4',['#6c5490','#9c80b8','#c4a4d4','#e0c8ec','#f6e6fa','#ffffff'],t=(.16,.32,.50,.68,.86))
    m.mat('wa',['#8c5c34','#c8925c','#eac088','#f8dca8','#fff0cc','#fffdf4'],t=(.16,.32,.50,.68,.86)); m.mat('wb',['#8c5c78','#bc88a0','#e0b0bc','#f4d0d0','#ffece8','#ffffff'],t=(.16,.32,.50,.68,.86)); m.mat('cu',['#98587c','#bc80a8','#dca8c8','#f4cce0','#ffe8f2','#ffffff'],t=(.18,.34,.52,.70,.88))
    m.at(move=(0,8,0)); pes(m,ruff=('fu','cr'),dy=4); m.home(); m.at(move=(0,8,0)); ocas4(m,F); m.home()
    for z in(1,-1): awing(m,z,(4,56,10),(-2,66,28) if z>0 else (2,76,26),(-2,82,46) if z>0 else (-2,98,38),(-.15,-1,.55) if z>0 else (-.2,-.7,.75),F,(36,28,14),w=6.8,n=(7,6),arm=(5,4.2,3.2),tips=None)
    for p,L in (((-20,40,8),vir(0,6.4,1.5)),((-6,46,8),[(-6,2),(-2,-2),(3,2),(8,-1)]),((8,40,8),vir(0,5,1.4,2))): bok(m,'pu',p,L,1.0,'h7' if p[0]<-12 else 'body')
    for i,(u_,f_,r) in enumerate(((0,3,12),(17,5,11),(-17,5,11),(33,2,9.6),(-33,2,9.6),(8,-7,11),(-10,-7,11),(25,-6,9),(-26,-6,9),(47,0,6.4),(-47,0,6.4),(57,0,3.4),(-57,0,3.4),(4,12,8.4),(-12,12,8),(24,11,6.6),(-28,11,6.6))): q=R_*u_+F*f_*1.2; m.ell('cu',f'cu{i%4}',(q[0]-2,4.6,q[2]),(r*1.08,r*.70,r*1.08))
    for i,(p,n) in enumerate(ringpts(24,(20,58,0),(.62,.78,0),14.6,15)): m.ell('go','co',p,(1.7,1.7,1.7))
    for i,(p,n) in enumerate(ringpts(26,(17.6,53,0),(.62,.78,0),16.4,16.8)): m.ell('go','co2',p,(1.5,1.5,1.5))
    c=(28,73,0); m.at(c,(0,-4,0)); P,L=head(m,c,1.10,.7,ear=.95); m.home()
    h=A(26,104,0)
    for i in range(24): a=i*2*math.pi/24; m.ell('go','ha',tuple(h+R_*8.4*math.cos(a)+U_v*8.4*math.sin(a)),(2,2,2))
    for i in range(8): a=i*math.pi/4; d=R_*math.cos(a)+U_v*math.sin(a); m.crystal('go',f'hr{i}',tuple(h+d*12),tuple(h+d*(18 if i%2==0 else 15)),1.2,4,.8,.3,1)
    return m
def kimirage():
    m=Mon(); gbase(m,['#542010','#94441c','#c4681c','#e08830','#f0a854','#fcd090']); mt(m,**{k:v for k,v in FL.items()}); m.mats['fu']['pat']=('fur',2.8,.12); m.mat('sk',['#1c0c10','#381c1c','#54302a','#704438','#946454','#b88c78']); F=F_v; m.mat('fd',['#3c1410','#6c2414','#9c3c1c','#c05824','#dc7c38','#f0a864'])
    pes(m,sock='fd',paw='fd',ruff=('fu','fd'),far=8); m.ell('sk','body',(-4,50,0),(28,6.4,7),None,0,mode=1)
    rn=np.random.RandomState(5)
    for i in range(24): x=rn.uniform(-30,16); y=rn.uniform(28,46); m.ell('sk','body' if x>-13 else 'h7',(x,y,11.4),(1.9+rn.rand()*1.6,1.2+rn.rand()*.9,5),(0,0,rn.uniform(0,90)),0,mode=1)
    for x,z in((17,7),(26,-7),(-25.4,7),(-32,-7)): plamen(m,f'fo{x}',(x-3,6,z+3),(-.7,1,.1),17,6,n=4,sp=.7,sd=int(x+40))
    wisp(m,(-42,16,10),24,F,g='w1',r=1.7); wisp(m,(40,12,-8),22,F,g='w2',r=1.7,ph=2)
    c=(-27,55,1); pts,r=curl(m,*c,13.4,[6.4,8,9.4,9.4,7.6,4.6],-110,-430,n=14,dz=4,mat='sk')
    for i in range(4,15): q=N(A(*pts[i])-A(*c)-A(0,0,2)); m.ell('f1','tail',tuple(A(*pts[i])+q*2.4),(r[i]*1.02,)*3,None,0,mode=1)
    for i in range(6,14): q=N(A(*pts[i])-A(*c)-A(0,0,2)); m.ell('f2','tail',tuple(A(*pts[i])+q*3.2+F*3),(r[i]*.5,)*3,None,0,mode=1)
    for i in range(3,15): q=N(A(*pts[i])-A(*c)-A(0,0,2)); t=N(A(*pts[i])-A(*pts[i-1])); m.blade(('f1','f2')[i%2],f'tt{i%3}',tuple(A(*pts[i])+q*r[i]*.4),tuple(A(*pts[i])+q*(r[i]+6)+t*9+U_v*2),4.4,2,side=tuple(q),sharp=1.2)
    for i in range(8): p=A(17-i*5.6,56-i*1.4-(4 if i>1 else 0),1.6 if i%2 else -1.6); m.blade('sk',f'hk{i%2}',tuple(p),tuple(p+N(A(-.9,.7,0))*10),3.8,1.9,side=(1,0,0),sharp=1.2)
    collar(m,(19.4,51,0),(.62,.78,0),15.6,spikes=False,n=30); [m.crystal('ir',f'cs{i}',tuple(p),tuple(p+k*7),2.6,5,.85,.3,1) for i,(p,k) in enumerate(ringpts(11,(19.4,51,0),(.62,.78,0),16.4,17,.3)) if k[0]<.1]; m.at(HP,(0,-4,0)); P,L=head(m,HP,1.12,.7,ear=1.05)
    for z in(1,-1):
        m.crystal('ho',f'hn{z}',P(1,11,z*4.4),P(-2,25,z*6),3.4,7,.75,.3,1)
        for i,(dy,l) in enumerate(((-1,8),(-6,11),(-11,10))): m.blade('fd' if i%2 else 'fu','head',P(0,dy+2,z*13),P(-6,dy-3,z*(14+l*.8)),4.4,2.4,side=(0,1,0),k=1.6,sharp=1.2)
    for a,b in((-6,3),(5,5),(-2,-5),(8,-3),(-9,-4),(2,9)): m.ell('sk','head',P3(P(-13,0,0),a,b,0),(6,1.4,2.2),(rn.uniform(-40,40),0,0),0,mode=1)
    m.home(); return m
def kimifreak():
    v='b'
    m=Mon(); gbase(m,['#120a14','#221826','#382c3e','#524459','#746480','#a292a8']); kmats(m); R,U,F=V
    CH=['#120a14','#221826','#382c3e','#524459','#746480','#a292a8']; m.mat('kf',CH,t=(.18,.34,.54,.76,.95)); m.mat('kr',['#160a10','#30141c','#54202a','#7c3034','#a84c40','#d07858']); m.mat('kt',['#4c2410','#8a4c20','#c07c38','#e0a458','#f4c884','#ffe6b4']); m.mat('kw',['#5c3018','#a0642c','#d49a50','#eec07c','#fcdca4','#fff0cc'],b=.08)
    m.mat('cr',['#4c2410','#8a4c20','#b87838','#d8a058','#f0c480','#ffe4b0']); m.mat('rh',['#3a0a0c','#741a14','#b4361c','#e06426','#f89a3c','#ffd070']); m.mat('mr',['#24080e','#4c1016','#84201e','#b83a26','#e06a38','#f8a860']); m.mat('cl',['#8c3810','#d47420','#f4a834','#ffd058','#fff094','#fffce4'],w=1.5)
    m.mat('hx',['#241812','#443226','#6a5440','#907860','#b89e80','#e0cca8']); m.mat('hd',['#1a100c','#30221a','#4c3a2c','#6c5642','#8c745a','#b09878']); m.mat('hh',['#7a2c0c','#b85018','#e88028','#ffac44','#ffd880','#fff4c8']); m.mat('be',['#040308','#0a0810','#14101c','#241e30','#4c4460','#e8e4f4'],t=(.30,.55,.74,.88,.97),gloss=.985); m.mat('rg',['#a02410','#e05020','#ff8a34','#ffb850','#ffe08c','#fffadc'],glow=2,w=1.4)
    m.mat('sb',['#120a14','#221826','#382c3e','#524459','#746480','#a292a8']); m.mat('me',['#3c1810','#6c301c','#98502c','#bc7044','#d89468','#f0bc94']); m.mat('m2',['#280e10','#4c1e18','#743420','#985034','#b87050','#d89c78']); m.mat('gl',['#602818','#8c4428','#a85c38','#c4784c','#dca074','#f4c8a0'])
    m.mats['fu']['pat']=('fur',2.8,.12); pes(m,sock='rh',b=1.1,paw='rh',ruff=('fu','mr'),far=9,dy=0)
    for z,dx in((7.4,0),(-7.4,10)):
        for x,g in((22.5+dx,f'l{6.8*1.1*(1 if z>0 else -1):.0f}'),(-19-dx*.75,'h')):
            for q in(-1,0,1): m.crystal('cl',f'cw{x}{q}',(x+4.6,3.2,z+q*3.2),(x+12,1.2,z+q*3.8),1.9,5,.85,.3,1)
        for q in range(4): m.blade('rh' if q%2 else 'mr',f'fk{z}{q}',(-26-dx*.75,12+q*3,z),(-38-dx*.75,20+q*5,z*1.2),3.6,1.6,side=(0,1,0),sharp=1.2); m.blade('rh' if q%2 else 'mr',f'fj{z}{q}',(12+dx,13+q*3,z),(2+dx,22+q*4,z*1.3),3.2,1.6,side=(0,1,0),sharp=1.2)
    for z in(1,-1): dwing(m,z,(0,51,9),(-4,66,27) if z>0 else (2,76,24),(-6,80,46) if z>0 else (0,98,34),[(-10,112,62),(-12,88,80),(-12,64,80),(-10,46,62)] if z>0 else [(0,130,46),(-6,112,72),(-12,88,80),(-12,66,64)],F,1.12)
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

    m.home()
    for p,q in (((-20,42,12),0),((-26,34,11),1),((-12,44,12),2),((0,44,13),0),((8,38,13),1),((12,48,13),2)): m.stamp(p,CR[q],dict(r='#a82410',o='#f86820',y='#ffc850'),view='b')
    for i,p in enumerate(bez([(14,60,13),(24,46,16),(34,40,6),(34,40,-6),(24,46,-16)],5)): m.ell('rg',f'bg{i}',tuple(p-F*1.0),(4.6,4.6,4.6)); m.ell('be',f'bd{i}',tuple(p+F*1.6),(4,4,4))
    return m
SC=dict(sproutlet=(0,1.26),embit=(3,1.28),finlet=(6,1.28),milbud=(15,1.22),floramil=(16,1.14),milscorch=(18,1.32),pyromil=(19,1.18),milfin=(21,1.28),tayaluna=(87,1.14),tayastella=(88,.94),kimirage=(90,1.14),kimifreak=(91,1.0))
def zada(n,SS=4): return render(globals()[n](),'b',YW,PT,scale=SC[n][1],W=300,H=260,SS=SS)
if __name__=='__main__':
    if sys.argv[1]=='save':
        import os; f='../src/over.npz'; o=dict(np.load(f))
        for n in(sys.argv[2:] or SC): im=zada(n); c=np.zeros((136,232,4),np.uint8); h,w=im.shape[:2]; h2=min(h,136); x=(232-min(w,232))//2; w2=min(w,232); c[136-h2:,x:x+w2]=im[h-h2:,(w-w2)//2:(w-w2)//2+w2]; o[f'{SC[n][0]}_1']=c; print(n,im.shape)
        np.savez_compressed(f,**o)
    else: ns=sys.argv[2:] or list(SC); o=[zada(n) for n in ns]; print([q.shape for q in o]); from kit import grid; grid(o,sys.argv[1],4,3,160,140,lab=ns)
