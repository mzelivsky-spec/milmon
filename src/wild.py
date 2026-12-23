"""Šest divokých Milmonů (9–14) znovu vymodelovaných ve společném stylu"""
import sys,kit
from kit import *
from scipy import ndimage as ndi
_pix=kit.pix; AMP=[.0]
def pix(m,view,mat,grp,prm,dep,sh,nr,SS,W,H,cam,lines,tiny=False):
    """jemná srst: šum tónů protažený po směru chlupů"""
    f=np.array([q.get('fur',0) for q in m.mats.values()]+[0.])
    if f.any():
        n=np.random.RandomState(5).randn(H,W); k=np.zeros((5,5)); 
        for i in range(5): k[i,4-i]=1; k[i,min(4,5-i)]+=.5
        n=ndi.convolve(n,k/k.sum()); n/=n.std(); sh=sh+(np.kron(n,np.ones((SS,SS)))*f[np.where(mat<0,-1,mat)]).astype(np.float32)
    return _pix(m,view,mat,grp,prm,dep,sh,nr,SS,W,H,cam,lines,tiny)
kit.pix=pix
def tuft(m,mat,g,c,r,n,L,w,a0,a1,z=0,k=1.2,dr=0,curl=.35,tz=0):
    """chomáče srsti po oblouku v rovině xy: c střed, r poloměr"""
    for i in range(n):
        a=math.radians(a0+(a1-a0)*(i+.5)/n); d=A(math.cos(a),math.sin(a)); e=A(-d[1],d[0])*(1 if a1>a0 else -1); p=(c[0]+d[0]*r[0],c[1]+d[1]*r[1],z); l=L*(1.15 if i%2 else .85)
        m.blade(mat,g,p,(p[0]+(d[0]*(1-dr)+e[0]*curl)*l,p[1]+(d[1]*(1-dr)+e[1]*curl)*l,z+tz),w,1.6,side=(e[0],e[1],0),k=k)
def leg(m,mat,g,pts,rs,paw,pc,pr,pm=None,claws=None,k=3):
    m.chain(mat,g,pts,rs,k); m.ell(pm or mat,g,pc,pr,None,2)
    if claws:
        for q in(-pr[2]*.5,0,pr[2]*.5): m.cap(claws,f'{g}c{q:.1f}',(pc[0]+pr[0]*.7,pc[1]-.6,pc[2]+q),(pc[0]+pr[0]*1.15,pc[1]-1.8,pc[2]+q),1.2,.5)
# ---------------------------------------------------------------- Capybo
def capybo():
    m=Mon()
    m.mat('br',['#3c1f12','#6e3d20','#9a5c30','#c0813f','#dda45e','#f0c88a'],fur=.045); m.mat('dk',['#24130e','#43261a','#653c26','#865434','#a87048','#c89068'],fur=.03)
    m.mat('cr',['#5c3a28','#a07850','#cfa878','#ecd0a2','#f8e6c4','#fff6e2'],fur=.03); m.mat('sn',['#2e1a14','#5a3a2a','#805a42','#a27a5c','#c09a78','#dcc0a0'])
    m.mat('no',['#120a0a','#241614','#3a2622','#5a403a','#86706a','#c0b0a8'],w=2); m.mat('ea',['#3a1c18','#6c3c30','#965c48','#b87c64','#d49c84','#ecc0ac'])
    m.mat('or',['#7a3006','#c05a0c','#e8841a','#fba834','#ffcf62','#fff0b0'],w=1.4,b=.05); m.mat('lf',['#143a18','#28682a','#46963a','#74c04c','#a8dc6c','#dcf4a4'],w=1.4)
    m.ell('br','body',(-6,25,0),(25,19.5,17.5)); m.ell('br','body',(-18,24,0),(17,18.5,16.5)); m.ell('br','body',(10,27,0),(15,16,14.5)); m.ell('cr','body',(6,8,0),(24,10,12),None,3,mode=1)
    for z,dx in((8.5,0),(-8.5,5)): 
        leg(m,'br',f'l{z}',[(10+dx,19,z),(12+dx,9,z),(13+dx,5,z)],[7.4,5.4,4.6],1,(16+dx,3.2,z),(6.6,3.2,4.8),'dk','no'); leg(m,'br',f'h{z}',[(-21+dx,20,z),(-23+dx,10,z),(-20+dx,5,z)],[10,6.4,4.8],1,(-16+dx,3.2,z),(7.2,3.2,5),'dk','no')
    tuft(m,'br','body',(-8,26),(26,18.5),9,6,3.4,60,190,z=3,curl=.9,dr=.45); tuft(m,'br','body',(-34,22),(7,10),3,6,3.4,130,200,z=0,curl=.4)
    m.at((16,38,0),(0,-18,2))
    m.ell('br','head',(18,44,0),(15.5,14.5,14.5)); m.ell('br','head',(27,40.5,0),(14,12.4,12.6),None,5); m.ell('sn','head',(35,38.6,0),(8.6,10.6,10.8),None,5); m.ell('cr','head',(30,28.6,0),(12,5,11),None,3,mode=1)
    m.ell('no','head',(43,43.4,3.8),(2,1.7,1.6),None,0,mode=1); m.ell('no','head',(43,43.4,-3.8),(2,1.7,1.6),None,0,mode=1)
    for z in(1,-1): m.ell('br','head',(10,56,z*9.4),(4.8,6,3.6),None,2); m.ell('ea',f'e{z}',(12.4,56.2,z*10.6),(2.9,4,2),None,0)
    tuft(m,'br','head',(14,44),(14,14),5,5,3.2,75,150,z=2,curl=.8,dr=.3); tuft(m,'br','head',(16,38),(10,9),3,5.4,3.2,190,250,z=11,curl=-.2,tz=2)
    # mandarinka na hlavě
    m.ell('or','man',(18,63.4,0),(8.2,6.8,8.2)); m.cap('lf','st',(18,69,0),(17,71.6,0),1.3,1); m.blade('lf','lf1',(17.6,70.6,0),(26,74.6,4),3,1.2,side=(0,.3,1)); m.blade('lf','lf2',(17.4,70.6,0),(9,73,5),2.6,1.2,side=(0,.3,1))
    e=dict(B='#1c0e0c',I='#ffffff',b='#4a2a1c',L='#7a4626')
    m.stamp((26.4,47.6,11.4),["LLLLLLL","BBBBBBB","BIIBbbB","BIIBbbB",".BBbbB.","..BBB.."],e); m.stamp((30.6,47.6,-9.4),["LLLLL","BBBBB","BIBbB","BIBbB",".BBB."],e)
    m.stamp((44,33.6,1),["B....B",".BBBB."],dict(B='#3a201a')); m.stamp((30,37,11.6),["pp.p","pppp"],dict(p='#d88464')); m.home(); return m
# ---------------------------------------------------------------- Plumfinch
def plumfinch():
    m=Mon()
    m.mat('te',['#0e2430','#1c4450','#2f6a70','#4c9290','#7abcb0','#b4e4d2'],fur=.03); m.mat('dt',['#0c1a28','#16303f','#23495a','#366a78','#549098','#84bcbc'])
    m.mat('pk',['#5c1a2c','#9c3448','#d05a66','#f08684','#fcb4a4','#ffe0cc'],fur=.04); m.mat('cr',['#6a4020','#b0803c','#e0b460','#f8d888','#fff0b8','#fffce4'],w=1.2)
    m.mat('or',['#6c2c14','#b45422','#e0803a','#f6a858','#fccc88','#ffecc4']); m.mat('bk',['#2a1814','#56342a','#86583e','#b08056','#d4a87c','#f0d0ac'],w=1.6); m.mat('no',['#120a10','#241822','#3c2c38','#5c4858','#8c7888','#c8bcc4'],w=1.5)
    BK=len(BK_)>0
    m.ell('te','body',(-2,34,0),(20,17,15.5)); m.ell('te','body',(-14,30,0),(14,12,11.5)); m.ell('pk','body',(12,24,0),(19,16,12),None,4,mode=1); m.ell('cr','body',(2,14,0),(14,5.6,9),None,3,mode=1)
    for z,dx in((5,0),(-5,3)):
        m.cap('pk',f'l{z}',(0+dx,20,z),(1+dx,12,z),5,3,3); m.cap('bk',f'l{z}',(1+dx,12,z),(2+dx,3,z),1.7,1.5)
        for q,l in((-3,7),(0,9),(3,7)): m.cap('bk',f'f{z}{q}',(2+dx,2.4,z),(2+dx+l,1.3,z+q),1.6,.9)
        m.cap('bk',f'fb{z}',(2+dx,2.4,z),(-3+dx,1.3,z),1.5,.9)
    # vějířový ocas
    for i,a in enumerate((-34,-17,0,17,34)):
        b=math.radians(180-14+a*.55); m.blade(['dt','or','cr','or','dt'][i],f't{i}',(-22,31,a*.10),(-22+math.cos(b)*27,33+math.sin(b)*27,a*.5),5.4,1.5,side=(-math.sin(b),math.cos(b),.5))
    # křídla: zvednutý vějíř
    for z in(1,-1):
        o=(-2,43,z*12); n=8
        for i in range(n):
            t=i/(n-1); a=math.radians(74+t*86); L=43-9*t-5*(1-t)**2; d=(math.cos(a),math.sin(a)); sp=z*(.42 if z>0 else .75)
            m.blade('or' if i%2 else 'cr',f'w{z}{i}',(o[0]+d[0]*6,o[1]+d[1]*6,o[2]+z*2),(o[0]+d[0]*L,o[1]+d[1]*L,o[2]+sp*L),5.4,1.3,side=(-d[1],d[0],0))
        for i in range(6):
            t=i/5; a=math.radians(72+t*88); L=24; d=(math.cos(a),math.sin(a)); m.blade('pk' if i%2 else 'dt',f'x{z}{i}',(o[0]+d[0]*3,o[1]+d[1]*3,o[2]+z*3.4),(o[0]+d[0]*L,o[1]+d[1]*L,o[2]+z*3.4+(.4 if z>0 else .75)*z*L),5.2,1.5,side=(-d[1],d[0],0))
        m.chain('te',f'a{z}',[(o[0]+5,o[1]-5,o[2]),(o[0]+4,o[1]+8,o[2]+z*5),(o[0]+5,o[1]+17,o[2]+z*9)],[7,5.6,3],3)
    m.at((8,46,0),(0,-20,0))
    m.ell('te','head',(12,54,0),(14.6,13.6,13.4)); m.ell('cr','head',(21,49,0),(10,8.4,9.6),None,3,mode=1); m.ell('pk','head',(18,40,0),(12,6,11),None,4,mode=1)
    for z in(1,-1): m.ell('cr','head',(19,59,z*8),(7,2.2,5),(0,0,20),0,mode=1)
    m.cap('bk','beak',(24,52.4,0),(37,49.6,0),4.4,.9,1); m.cap('no','beak2',(24,49.6,0),(33,48,0),3,.8)
    for i in range(5):
        a=math.radians(78+i*17); m.blade('dt' if i%2==0 else 'pk',f'c{i}',(10-i*1.4,65-i*.8,0),(10+math.cos(a)*21,64+math.sin(a)*(21-i*1.6),(i%2-.5)*4),3.7,1.4,side=(-math.sin(a),math.cos(a),0))
    e=dict(B='#120a14',I='#ffffff',b='#8a3a1c',o='#d8782c')
    m.stamp((21.4,55.4,10.6),[".BBBB.","BIIBBB","BIIBBB","BBBBoB","BBoooB",".BBBB."],e); m.stamp((23.8,55.4,-9),[".BBB","BIIB","BIBB","BBoB",".BBB"],e); m.home()
    return m
BK_=[]
# ---------------------------------------------------------------- Nebulap
def star(m,mat,g,o,s,u=(-.81,0,.59),v=(0,1,0),t=1.6,mode=0,n=4,inn=.3):
    P=[]; 
    for i in range(n*2): a=math.pi/2+i*math.pi/n; r=s*(1 if i%2==0 else inn); P.append((r*math.cos(a),r*math.sin(a)))
    m.poly(mat,g,o,u,v,P,t,1,mode=mode)
def nebulap(back=False):
    m=Mon()
    m.mat('in',['#10102e','#232152','#373478','#514e9e','#7673c2','#aaa8e4'],fur=.045); m.mat('vi',['#1c1036','#3c2262','#5e3a8c','#8458b4','#ae84d4','#dabcf0'],fur=.03)
    m.mat('wh',['#4a4a78','#8c8cb8','#bcbcdc','#dedef0','#f2f2fc','#ffffff'],fur=.035); m.mat('pk',['#6a2050','#b04480','#e476a8','#fca4c8','#ffcce0','#fff0f6'],w=1.8,b=.15,glow=1)
    m.mat('ye',['#7a5a18','#c89a30','#f4cc58','#ffe890','#fff6c8','#ffffff'],w=2,b=.2,glow=1); m.mat('no',['#0c0a1c','#1c1836','#302a52','#4c4674','#7a749c','#b4b0cc'],w=1.3); m.mat('ea',['#2c1a48','#5a3a78','#8c5ea4','#b886c4','#d8b0dc','#f0d8f0'])
    m.ell('in','body',(9,34,0),(17,15.4,14)); m.ell('in','body',(-7,34,0),(18,15.6,14.4)); m.ell('in','body',(-22,33,0),(15,15.4,14)); m.ell('wh','body',(-14,36,0),(12.5,24,22),None,3,mode=1); m.ell('vi','body',(8,46,0),(14,5,9),None,3,mode=1)
    for z,dx in((7.4,0),(-7.4,6)):
        leg(m,'in',f'l{z}',[(12+dx,28,z),(12+dx,15,z),(13+dx,6,z)],[8,5.4,4.6],1,(14.4+dx,3.4,z),(6,3.4,5),'no'); leg(m,'in',f'h{z}',[(-25+dx,28,z),(-28+dx,16,z),(-25+dx,6,z)],[10,6,4.6],1,(-23+dx,3.4,z),(6,3.4,5),'no')
    m.chain('in','tail',bez([(-36,40,0),(-47,40,0),(-48,56,0)],6),[3.6,3.2,2.8,2.6,2.4,2.2,2]); star(m,'pk','ts',(-48,62,1),10.5,u=(.81,0,.59) if back else (-.81,0,.59),t=2.4,n=5,inn=.45)
    for i,(x,y,s) in enumerate(((14,38,5.6),(4,29,3.2),(21,28,2.8),(-27,30,4.4),(-30,41,2.8))): star(m,'ye' if i%2 else 'pk','body',(x,y,0),s,u=(-1,0,0),t=60,mode=1)
    tuft(m,'in','body',(6,38),(15,12),5,5,3.2,60,140,z=0,curl=.9,dr=.5)
    m.at((16,44,0),(0,-20,2))
    m.cap('in','head',(14,44,0),(26,52,0),12,10,5); m.ell('in','head',(28,51,0),(13,11.4,11.4)); m.chain('wh','head',bez([(33,49,0),(45,47,0),(49,38,0),(50,31,0)],5),[8.6,7.8,6.6,5.2,4.4,4.2],4); m.ell('wh','head',(38,45,0),(12,8.4,10),None,3,mode=1); m.ell('vi','head',(51,29.6,0),(2.6,3,3.6),None,1)
    for z in(1,-1): m.cap('in','head',(19,60,z*7),(14,69,z*11.5),5,3.4,2); m.ell('ea',f'e{z}',(17.6,67,z*11.8),(2.6,4.2,2.2),(0,0,25),0)
    star(m,'ye','head',(36,59,0),4.6,u=(0,0,1),v=(-.5,1,0),t=14,mode=1)
    for i in range(4): m.blade('vi',f'm{i}',(20-i*4,61-i*2.4,0),(14-i*6,70-i*4.4,(-1)**i*2),3.4,1.8,side=(1,1,0))
    e=dict(B='#f4ecff',p='#fca4c8',l='#6a5a9c')
    m.stamp((29.6,56.6,11),["B......B","BB....BB",".BBBBBB.","B.B..B.B"],e); m.stamp((37,52,-8.4),["B...B","BB.BB",".BBB.","B.B.B"],e); m.stamp((37.4,45.4,9.4),["p.p","ppp"],e); m.home(); return m
# ---------------------------------------------------------------- Voltasp
def voltasp():
    m=Mon()
    m.mat('pu',['#1e1038','#3c2068','#5e3694','#8452bc','#ac80dc','#dab8f6']); m.mat('dp',['#120c2c','#241a50','#382c78','#52449c','#7868bc','#a898d8'])
    m.mat('cr',['#5a4030','#a4845c','#d4b886','#f0dcac','#fcf0cc','#fffcec']); m.mat('ye',['#7a4408','#c07c10','#ecac1c','#fcd440','#ffec84','#fffcd0'],w=1.8,b=.14,glow=1); m.mat('mo',['#2c0a20','#5c1a38','#8c3050','#bc5068','#dc8088','#f4b8b0']); m.mat('te',['#8a8468','#c8c4a0','#eceacc','#fbfae8','#ffffff','#ffffff'],w=2)
    import itertools
    def coil(P,R,n,g0,belly=True,step=4):
        pts=bez(P,n); rs=[np.interp(i/n,[q[0] for q in R],[q[1] for q in R]) for i in range(n+1)]
        for i in range(n): m.cap('dp' if (i//2)%3==0 else 'pu',g0,pts[i],pts[i+1],rs[i],rs[i+1],1.2)
        return pts,rs
    # stočené tělo
    n=30; pts=[]; 
    for i in range(n+1):
        t=i/n; a=math.radians(-60+t*430); r=26-5*t; pts.append((-4+r*math.cos(a),9+t*15,r*.95*math.sin(a)))
    for i in range(n):
        q=(i//2)%3==0; r0,r1=[8.4+1.6*math.sin(math.pi*min(1,.25+j/n*.7)) for j in(i,i+1)]
        m.cap('dp' if q else 'pu',f'k{int(i/n*430-60)//180}',pts[i],pts[i+1],r0,r1,1)
    # krk s kápí
    P=bez([pts[-1],(20,34,8),(-8,48,0),(6,72,0)],12)
    for i in range(12): m.cap('dp' if (i//2)%3==1 else 'pu','neck',P[i],P[i+1],9.4-i*.12,9.3-i*.12,1.4)
    for i in range(3,12): x,y,z=P[i]; w=5+15*math.sin(math.pi*(i-2)/11)**.8; m.ell('pu' if i%3 else 'dp','neck',(x-1,y,z),(6,5.4,8+w),None,2.4)
    for i in range(2,12): x,y,z=P[i]; m.ell('cr','neck',(x+9.4,y-1,z),(5.4,3.3,6.6),None,0,mode=0 if i>3 else 1)
    # ocas s bleskem
    T=bez([pts[0],(20,8,-34),(-22,12,-34),(-34,34,-20),(-38,46,-14)],10); 
    for i in range(10): m.cap('dp' if i%3==0 else 'pu','tail',T[i],T[i+1],8-i*.55,7.5-i*.55,1)
    def bolt(o,u,v,s,g,t=2.4,flip=1): m.poly('ye',g,o,u,v,[(flip*a*s,b*s) for a,b in[(-1.6,0),(-4.6,6.4),(-1.0,6.4),(-3.2,13.5),(5.0,4.2),(1.3,4.2),(4.2,0)]],t,1.4)
    bolt((-39,46,-13),(-.81,0,.59),(-.1,1,0),1.75,'tb')
    m.at((6,76,0),(0,-20,0))
    m.ell('pu','head',(9,80,0),(13,10.6,12)); m.cap('pu','head',(13,80,0),(27,77,0),9.6,6.8,5); m.ell('cr','jaw',(16,69.6,0),(13.5,3.6,8.6),(0,0,12)); m.ell('mo','jm',(17.5,72.4,0),(12,2.6,7.4),(0,0,12)); m.ell('dp','head',(8,90,0),(13,4,6),None,2,mode=1)
    for z in(1,-1):
        m.cap('te',f'fg{z}',(28,73,z*4.4),(29.6,65.4,z*4.6),1.7,.5); m.ell('dp','head',(18,86.4,z*7.6),(8,2.6,4),(0,0,-16),1)
        bolt((4,88,z*8),(-.81,0,.59),(-.45,1,z*.35),1.35,f'h{z}',flip=1)
        m.ell('ye','head',(6,76,z*12),(5,1.8,3),(0,0,14),0,mode=1)
    m.stamp((33,79,2.6),["B"],dict(B='#160c2c')); m.stamp((33,79,-2.6),["B"],dict(B='#160c2c'))
    e=dict(B='#120a24',y='#fcd440',o='#d8901c',I='#ffffff')
    m.stamp((21,82.6,9),["BB....","BBBB..","ByIBBB","BoyByB",".BooB."],e); m.stamp((23.4,82.6,-7.4),["..BB","BBBB","ByBI",".ooB"],e); m.home(); return m
# ---------------------------------------------------------------- Thornbeetle
def thornbeetle(back=False):
    m=Mon()
    m.mat('gr',['#0e2c1c','#1c5230','#337c40','#54a650','#86cc68','#c4ec9c']); m.mat('lf',['#143c1c','#2a6c2c','#4c9a3c','#7cc450','#b0e070','#e4f8ac'],w=1.1); m.mat('vn',['#1c4c20','#35782f','#5aa544','#8ccc5c','#bce47c','#e8f8b4'])
    m.mat('re',['#4a0c1c','#8c1c2c','#c43638','#e85c48','#f89070','#ffccac'],gloss=.955); m.mat('go',['#5a3408','#9c6814','#d49c2c','#f4c850','#ffe88c','#fffad0'],w=1.4); m.mat('bk',['#140c14','#28181e','#40282c','#5e4040','#8a6860','#bc9c8c'])
    m.ell('gr','body',(12,28,0),(14,12.4,14)); m.ell('bk','body',(-10,23,0),(19,11,14)); 
    for z in(1,-1):
        m.ell('re',f'el{z}',(-13,31,z*7.4),(21,14,9.4),(z*-14,z*6,6),1); 
        for i,(x,y,s) in enumerate(((-2,38,3),(-14,42,3.6),(-25,37,3),(-10,32,2.6),(-22,29,2.4))): m.ell('bk',f'el{z}',(x,y,z*(13-abs(x+13)*.18)),(s,s,s+4),None,0,mode=1)
    # nohy
    for z,s in((1,0),(-1,3)):
        for i,(x,d) in enumerate(((14,12),(0,2),(-14,-9))):
            g=f'l{z}{i}'; m.cap('gr',g,(x,21,z*10),(x+d*.7+s,20,z*20),4,3.2,2); m.cap('gr',g,(x+d*.7+s,20,z*20),(x+d+s,5,z*22),3.2,2,2); m.cap('go',g,(x+d+s,5,z*22),(x+d+4+s,1.6,z*22),1.8,1.1,1); m.blade('go',f'{g}t',(x+d*.8+s,17,z*21),(x+d*.8-4+s,20,z*25),1.7,1,side=(0,1,0))
    # listová křídla
    for z in(1,-1):
        for j,(a,L,w,zz) in enumerate(((108,58,16.5,.62),(150,42,12.5,.8))):
            a=math.radians(a if z>0 else a-22); d=A(math.cos(a),math.sin(a),z*zz*(.55 if z>0 else 1.0)); d=N(d); o=A(-3-j*5,39-j*3,z*8); b=o+d*L; sd=N(np.cross(d,(.55,.22,.8) if not back else (-.55,.22,.8)))
            m.blade('lf' if j==0 else 'gr',f'w{z}{j}',o,b,w,1.5,side=sd,sharp=1.35); nr=N(np.cross(sd,d))
            for s_ in(1.5,-1.5):
                m.cap('vn' if j else 'gr',f'w{z}{j}',o+nr*s_*.8,b*.94+o*.06+nr*s_*.8,.9,.5,0,mode=0)
                for q in(.3,.5,.7): 
                    c=o+d*L*q+nr*s_*.8
                    for e_ in(1,-1): m.cap('vn' if j else 'gr',f'w{z}{j}',c,c+(d*.8+sd*e_)*w*.55*(1.25-q*.6),.7,.4,0)
    m.ell('gr','body',(16,36,0),(9,8,11),None,3)
    m.at((22,30,0),(0,-20,0))
    m.ell('gr','head',(27,29,0),(10.6,9.6,10.6)); m.ell('lf','head',(31,23,0),(8,4.6,8),None,2)
    # roh a kusadla
    m.chain('go','horn',bez([(30,36,0),(42,42,0),(56,52,0),(50,70,0)],8),[4.6,4.5,4.2,3.9,3.5,3,2.4,1.7,.8],2)
    m.blade('go','hs',(47,48,0),(43,57,0),2.6,2,side=(1,0,0)); m.blade('go','hs2',(37,41,0),(34,48,0),2.4,2,side=(1,0,0))
    for z in(1,-1): m.chain('go',f'mn{z}',bez([(33,23,z*5),(44,20,z*10),(48,25,z*3)],5),[2.7,2.6,2.3,1.9,1.4,.7],1); m.chain('bk',f'an{z}',bez([(28,37,z*6),(32,49,z*12),(38,51,z*17)],5),[1,.95,.9,.9,.9,1.6])
    e=dict(B='#160c14',r='#f0503c',o='#a02430',I='#ffffff',y='#ffc06c')
    m.stamp((32.4,31.4,8.6),[".BBBB.","BIIrrB","BIrryB","BorryB","BoorrB",".BBBB."],e); m.stamp((35,31.4,-7.6),[".BBB.","BIIrB","BIryB","BorrB",".BBB."],e); m.stamp((37.6,24,1),["B..B",".BB."],dict(B='#123018')); m.home(); return m
# ---------------------------------------------------------------- Frostelle
def frostelle():
    m=Mon()
    m.mat('wh',['#3c4c80','#7c94c4','#aec4e4','#d6e4f6','#f0f7ff','#ffffff'],t=(.17,.31,.46,.62,.80),fur=.03); m.mat('bl',['#1c3468','#3860a4','#5e8cd0','#8cb8ec','#bcdcfa','#ecf8ff'],fur=.03)
    m.mat('ic',['#0e4478','#1c78b4','#3cb0dc','#74dcf0','#b4f4fa','#ffffff'],w=1.3,b=.05); m.mat('hf',['#101c44','#1e3468','#30548c','#4c7cb4','#7cacd8','#b8d8f4'],w=1.2); m.mat('no',['#0c1430','#1c2848','#34446c','#546890','#8498b8','#c0d0e4'],w=1.6)
    m.ell('wh','body',(16,62,0),(13,14,10.4)); m.cap('wh','body',(12,62,0),(-14,61,0),11.4,10,5); m.ell('wh','body',(-20,61,0),(12.4,12.6,10)); m.ell('bl','body',(0,49,0),(24,4.6,7),None,3,mode=1)
    for z,dx,kk in((6,2,1),(-6,10,-2)):
        g=f'l{z}'; m.chain('wh',g,[(17,56,z),(18+dx*.6,38,z),(18+dx*.6,33,z),(17+dx,12,z)],[8.4,4.8,4.4,3.5],3); m.cap('hf',g,(17+dx,11,z),(19+dx,3,z),3.6,4.2,1)
        m.blade('bl',f'{g}q',(16+dx,17,z),(10+dx,11,z*1.3),3,1.6,side=(1,1,0))
        g=f'h{z}'; q=-dx*.5+2; m.ell('wh',g,(-20+q*.3,53,z),(9,12,6),None,3); m.chain('wh',g,[(-18+q*.5,45,z),(-16+q,38,z),(-27+q,25,z),(-25+q,12,z)],[7,5.6,4.4,3.5],3); m.cap('hf',g,(-25+q,11,z),(-23+q,3,z),3.6,4.2,1)
        m.blade('bl',f'{g}q',(-26+q,18,z),(-32+q,12,z*1.3),3,1.6,side=(1,1,0))
    # oháňka
    C=bez([(-30,64,0),(-48,60,0),(-58,82,0),(-44,108,0)],7)
    for i,(c,r) in enumerate(zip(C,(6,9.6,13,15,14.4,11.6,8,3.4))): m.ell('bl' if i<2 else 'wh','tl',c,(r,r*1.1,r*.8),None,4)
    for i,(x,y,a,l) in enumerate(((-46,58,205,13),(-57,66,190,13),(-64,78,170,14),(-64,92,150,14),(-55,102,120,16),(-46,108,95,17),(-40,100,60,13),(-42,88,40,11),(-40,74,20,10))): a=math.radians(a); m.blade('wh' if i%2 else 'bl','tl',(x-math.cos(a)*9,y-math.sin(a)*9,2*(-1)**i),(x+math.cos(a)*l,y+math.sin(a)*l,3*(-1)**i),7.4,3.2,side=(-math.sin(a),math.cos(a),0),k=1.4)
    for i in range(4): m.blade('bl','tl',(-50-i*2.4,68+i*8,9),(-55-i*1+i*i,80+i*8,9),2.6,1.2,side=(1,.3,0),mode=0)
    # ledové krystaly na hřbetě
    for x,h,z,l in((-6,71,2,13),(2,72,-3,10),(-13,70,-2,9)): m.crystal('ic',f'k{x}',(x,h-3,z),(x-4,h+l,z*1.6),3.4)
    m.cap('wh','neck',(17,66,0),(27,92,0),10.4,7,5)
    # hříva na hrudi
    m.ell('wh','ruff',(26,74,0),(10,13,12.6),(0,0,14)); m.ell('wh','ruff',(24,84,0),(9,10,11.4))
    for i in range(16):
        q=i/15; a=math.radians(-128+(i%4)*24); y=90-(i//4)*8; z=((i%4)-1.5)*5.4; x=24+(i//4)*1.2+(3-abs(z)*.35); l=13.5+(i%3)*1.8; m.blade('bl' if i%5==2 else 'wh',f'cf{i//4}{i%2}',(x,y,z),(x+math.cos(a)*l*.7+3,y-l*.85,z*(2.5-(i//4)*.35)),5.4,2.6,side=(.4,0,1),k=.8)
    m.at((27,92,0),(0,-20,2))
    m.ell('wh','head',(30,97,0),(10.4,9,8.4)); m.cap('wh','head',(33,95.6,0),(47,90.4,0),7,4,5); m.ell('no','nose',(50.6,91.4,0),(2,1.8,2.4)); m.ell('bl','head',(40,101,0),(12,3,3.4),(0,0,-18),2,mode=1)
    m.crystal('ic','gem',(36.4,102,0),(39,109,0),2.6)
    for z in(1,-1):
        m.blade('wh',f'e{z}',(25,102,z*6),(15,105,z*20),4.8,2.4,side=(0,1,.2)); m.blade('bl',f'ei{z}',(26,102.4,z*8),(17.4,105,z*18.6),2.4,3.2,side=(0,1,.2))
        # paroží
        B=bez([(28,105,z*4),(27,116,z*13),(8,124,z*27),(17,145,z*27)],8); m.chain('ic',f'a{z}',B,[3.7,3.5,3.3,3.1,2.9,2.5,2.1,1.6,.9],1)
        for i,(k_,dx,dy,dz,l) in enumerate(((2,13,7,1,10),(4,12,8,3,11),(6,-7,7,7,9))): p=B[k_]; m.chain('ic',f'a{z}',bez([tuple(p),(p[0]+dx*.7,p[1]+dy*.3,p[2]+z*dz*.5),(p[0]+dx,p[1]+dy+l*.35,p[2]+z*dz)],3),[2.7,2.4,1.8,.8],1)
    e=dict(B='#101c44',I='#ffffff',b='#2c7cc8',c='#8ce8f8')
    m.stamp((38,98.6,7.4),["BBBB..","BIIBBB","BIbbBB",".BbcB.","..BB.."],e); m.stamp((40.6,98.4,-6),["BBB.","BIBB",".bcB","..B."],e); m.stamp((47,87.6,2),["BB"],dict(B='#6c84b4')); m.home(); return m
M=dict(capybo=(capybo,1.18,1.42),plumfinch=(plumfinch,1.05,1.3),nebulap=(nebulap,1.12,1.3),voltasp=(voltasp,1.02,1.12),thornbeetle=(thornbeetle,1.2,1.35),frostelle=(frostelle,.87,.97)); ID=dict(capybo=9,plumfinch=10,nebulap=11,voltasp=12,thornbeetle=13,frostelle=14)
def go(k,view='f'):
    f,s,b=M[k]
    if k in('thornbeetle','nebulap'): mo=f(view=='b')
    else: mo=f()
    return render(mo,view,scale=s if view=='f' else b,W=300,H=230,lines=1.8)
def save():
    import numpy as np; from multiprocessing import Pool
    ks=list(M)
    with Pool(2) as p: r=p.starmap(go,[(k,v) for k in ks for v in 'fb'])
    o={}
    for (k,v),i in zip([(k,v) for k in ks for v in 'fb'],r):
        if v=='b': i=i[:min(round(i.shape[0]*.86),134)]
        c=np.zeros((136,232,4),np.uint8); x=(232-i.shape[1])//2; c[136-i.shape[0]:,x:x+i.shape[1]]=i; o[f"{ID[k]}_{'fb'.index(v)}"]=c
    np.savez('/home/claude/m3/src/over.npz',**o)
if __name__=='__main__' and sys.argv[1:]==['save']: save(); sys.exit()
if __name__=='__main__':
    ks=sys.argv[1:] or list(M); from multiprocessing import Pool
    with Pool(2) as p: r=p.starmap(go,[(k,v) for k in ks for v in 'fb'])
    print(sheet(r,'/home/claude/m3/t/wild.png',3)); [print(k,v,i.shape) for (k,v),i in zip([(k,v) for k in ks for v in 'fb'],r)]
