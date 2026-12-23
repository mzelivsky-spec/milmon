"""Pokus 24. 12.: Cryofernus, ledový lev s ohněm uvnitř (vlastní návrh)"""
from new6 import *
IB=['#123a78','#2c6cb8','#5ca6e4','#98d4f8','#d2f0ff','#ffffff']; DB=['#0c1a48','#1a3480','#2c58b8','#4c8ae0','#86bcf8','#c8e6ff']; PL=['#2c5c9c','#6ea8dc','#aed8f6','#e0f4ff','#ffffff','#ffffff']
LA=(['#c03408','#f0640c','#ff9a1c','#ffcc48','#fff0a0','#ffffff'],dict(w=1.5,b=.14,glow=1)); MB=['#143c80','#2468bc','#4a9ae6','#84c8fa','#c4ecff','#f0fcff']; SM=['#101c3c','#1c2f60','#2e4a88','#4a70b4','#7ca4dc','#b4d4f4']
def cm(m):
    mats(m,zn=(['#123a78','#1e58a8','#3478cc','#5096e0','#74b4f0','#a4d4fa'],{}),ib=(IB,dict(fur=.02)),db=(DB,{}),mb=(MB,{}),pl=(PL,G_),la=LA,sm=(SM,{}),ic=(['#1c4c94','#3c84cc','#74bcf0','#b0e4ff','#ecfaff','#ffffff'],G_),mz=(['#5c84b4','#94b8dc','#c4dcf0','#e8f4fc','#ffffff','#ffffff'],{}),no=(['#0a1028','#18244c','#2c3c70','#48609c','#7c98cc','#b8d0f0'],{}),wh=(WH,{}),mo_=(['#6c1408','#b03410','#e8641c','#ffa040','#ffd080','#fff0c0'],{}),go=(GO,G_))
    pat(m,ib=[('crack',12.5,.07,'la',.085)],db=('fur',3,.12),mb=('fur',3,.10),sm=('fur',3,.12)); return m
def cd(): return A(.57,.24,.79) if BK[0]==0 else A(-.57,.24,.79)
def plam(m,g,a,b,w,mt='db',core='la',cv=3,cs=.5,cw=.42):
    """zamrzlý plamen: modrý list, uvnitř užší žhavé jádro blíž ke kameře"""
    a=A(*a); b=A(*b); s=N(np.cross(b-a,cd())); m.blade(mt,g,tuple(a),tuple(b),w,3,side=s,k=1.5,curve=cv)
    if core: d=cd(); q=a+(b-a)*.16+d*3.2; m.blade(core,g+'c',tuple(q),tuple(a+(b-a)*(.16+cs)+d*3.0),w*cw,1.4,side=s,curve=cv*cs*cs)
BK=[0]
def lhead(m,p,rot,s=1.):
    m.at(p,rot); f=lambda x,y,z:(p[0]+x*s,p[1]+y*s,p[2]+z*s); e=lambda mt,g,x,y,z,a,b,c,r=None,k=3,mode=0:m.ell(mt,g,f(x,y,z),(a*s,b*s,c*s),r,k*s,mode=mode)
    e('ib2','hd',0,0,0,14,13.4,13.4); m.cap('ib2','hd',f(7,-2,0),f(18,-4.4,0),9.4*s,7.6*s,5*s); e('mz','hd',18,-7,0,8.4,5.6,8.8,None,3); 
    for z in(1,-1): e('mz','hd',21,-5.4,z*3.8,5.4,4.6,4.8,None,2)
    if BK[0]==0:
        K=dict(K='#0a1028',Y='#ffd24a',O='#f0740c',W='#ffffff',P='#3a0c04',B='#1c3c7c')
        m.stamp(f(13.6,3.4,9.2),['......BB','...BBBKK','.BBKKYYK','KKYYPWYK','.KOYPPYK','..KOOOK.','...KKK..'],K); m.stamp(f(15.4,3.2,-8.2),['BB...','KKBB.','KYPKK','KYPYK','.KOK.'],K)
    for z in(1,-1):
        m.cap('ib2','hd',f(4,9,z*8.4),f(15.4,5.4,z*6.2),2.8*s,2.2*s,1.4*s); m.cap('ib2',f'er{z}',f(-5,8,z*9),f(-9,17,z*15),5*s,3*s,2*s); m.ell('mo_',f'er{z}i',f(-5.4,13.6,z*12.8),(2.6*s,4*s,2.6*s),(z*24,0,0),0)
        m.crystal('wh',f'fg{z}',f(20.4,-8.6,z*4.6),f(21.6,-17.4,z*4.9),2.3*s,6,.8)
        m.ell('la','hd',f(2,-1,z*12.6),(6*s,1.3*s,2.6*s),(0,0,24),0,mode=1); m.ell('la','hd',f(0,-5.4,z*12),(5*s,1.1*s,2.6*s),(0,0,18),0,mode=1)
    m.cap('ib2','jw',f(6,-10.6,0),f(16.4,-12.4,0),6.2*s,4.4*s,2*s); m.cap('mo_','mt',f(8,-9.4,0),f(19,-10.2,0),4.4*s,3.2*s,0)
    m.cap('ib2','hd',f(8,5,0),f(21,-.6,0),4.4*s,3.4*s,3*s); m.ell('no','no',f(25,-1.6,0),(2.8*s,2.6*s,4.2*s),None,0); m.cap('no','hdl',f(26,-3,0),f(26,-7,0),.8*s,.6*s,0)
    [m.blade('zn','hd',f(9-abs(q),12.6-abs(q)*1.2,q*3.6),f(17,1.4+abs(q)*3,q*2.2),1.9*s,30,side=(0,0,1),mode=1) for q in(-1,0,1)]
    # koruna z rampouchů
    for i,(z,h,x) in enumerate(((0,21,6),(5,16,3.6),(-5,16,3.6),(9.4,11,0),(-9.4,11,0))): m.crystal('ic',f'cr{i}',f(x,9.6-abs(z)*.2,z),f(x-6,9.6+h,z*1.55),3.2*s,6,.6); 
    m.crystal('la','crj',f(11.6,8.6,0),f(12.4,14.6,0),2.4*s,6,.5,base=.4); m.home()
def cryofernus(back=0):
    BK[0]=back; m=cm(Mon()); mats(m,ib2=(IB,dict(b=-.07))); 
    # trup
    m.ell('ib','b',(18,58,0),(21,23,18)); m.ell('ib','b',(-8,57,0),(24,18.4,16)); m.ell('ib','b',(-32,56,0),(18,19.6,16.6)); m.ell('db','b',(-8,43,0),(34,9,11),None,3,mode=1)
    # nohy: vepředu blízká vykročená, vzadu silná stehna
    for z,dx in((14.6,9),(-14.6,-3)):
        g=f'f{z}'; m.ell('ib',g,(19,56,z),(13.6,18,9.6),None,4); m.cap('ib',g,(19,47,z*1.04),(22+dx*.7,28,z*1.1),10.4,7.6,4); m.cap('ib',g,(22+dx*.7,28,z*1.1),(23+dx,11,z*1.12),7.6,6.8,3); m.ell('ib2',g,(27+dx,5.4,z*1.12),(11.6,5.6,9.6),None,3)
        for q in(-5.6,0,5.6): m.ell('ib2',g+'t',(34+dx,4.6,z*1.12+q),(5,4.4,3.3),None,1); m.crystal('la',f'{g}c{q}',(36.5+dx,4.4,z*1.12+q),(43+dx,1.4,z*1.12+q),2.2,6,.8)
        if not(back and z>0): [m.crystal('pl',f'{g}p{i}',(17+dx*(.3+.2*i)-1,58-i*13,z*1.35),(9+dx*(.3+.2*i)-i*1.5,72-i*13.4,z*1.72),6.6-i*1.3,6,.7) for i in range(3)]
        g=f'h{z}'; d=-dx*1.0; m.ell('ib',g,(-32+d*.3,52,z*.98),(16,20,10),None,4); m.cap('ib',g,(-27+d*.5,40,z*1.04),(-22+d*.6,30,z*1.08),11,7.8,4); m.cap('ib',g,(-22+d*.6,30,z*1.08),(-38+d,17,z*1.1),7.6,5.8,3); m.cap('ib',g,(-38+d,17,z*1.1),(-34+d,7,z*1.1),5.8,6.4,3); m.ell('ib2',g,(-30+d,5,z*1.1),(11,5.2,8.8),None,3)
        for q in(-5,0,5): m.ell('ib2',g+'t',(-23.4+d,4.4,z*1.1+q),(4.6,4.2,3.1),None,1); m.crystal('la',f'{g}c{q}',(-21+d,4.2,z*1.1+q),(-15+d,1.4,z*1.1+q),2,6,.8)
        if not(back and z>0): [m.crystal('pl',f'{g}p{i}',(-32+d*.3-i*4,58-i*12,z*1.34),(-42+d*.3-i*4,71-i*13,z*1.66),6-i*1.2,6,.7) for i in range(2)]
    # ledovcový hřbet
    for i,(x,y,h,r) in enumerate(((-6,72,22,7),(-17,72,19,6.4),(-28,71,16,5.8),(-38,67,12,4.8))): m.crystal('ic',f'bk{i}',(x,y-4,0),(x-9,y+h,0),r,6,.62); [m.crystal('pl',f'bs{i}{z}',(x+2,y-5,z*8),(x-6,y+h*.42,z*15),r*.72,5,.62) for z in(1,-1)]
    # žhavé srdce v hrudi
    m.ell('la','b',(36,52,0),(6,8,8),None,0,mode=1)
    # hříva: čtyři věnce zamrzlých plamenů
    rn=np.random.RandomState(7)
    m.ell('sm','mn',(20,78,0),(17,22,19)); m.ell('sm','mn',(26,58,0),(12,17,14))
    for r,(x,R,n,L,w,mt) in enumerate(((-4,17,14,38,7.4,'db' if back else 'sm'),(7,17,14,36,7.2,'mb' if back else 'db'),(17,16,13,30,6.6,'mb'),(27,14.5,13,22,5.8,'db'),(33,13.5,12,15,5,'mb'))):
        for i in range(n):
            a=TAU*(i+.5*(r%2))/n; dn=max(0,-math.cos(a)); y,z=math.cos(a),math.sin(a); o=A(x+dn*4,79-dn*5,0)+A(0,y*R*1.08,z*R); l=L*rn.uniform(.84,1.14)*(1-.10*dn)
            e=o+N(A(-(.95-.12*r)+.75*dn,y*1.0+.34*(1-dn),z*1.02))*l; plam(m,f'm{r}{i%2}',o,e,w,mt,'la' if (r in(1,2) and i%2==0 or r==4 and i%3==0) or (back and r in(0,1) and i%2==0) else None,cv=2.5*(1 if z>0 else -1))
    for i,(z,y,l,w) in enumerate(((0,64,34,8),(9,65,29,7.4),(-9,65,29,7.4),(16,69,25,7),(-16,69,25,7),(5,57,26,7),(-6,57,26,7))): plam(m,f'bb{i%2}',(39+(i<5)*2-abs(z)*.35,y,z),(47-abs(z)*.5,y-l,z*1.1),w,'mb' if i%2 else 'db','la' if i in(0,1,2) else None,cv=0)
    # ocas se zamrzlým plamenem
    T=bez([(-46,60,0),(-66,56,2),(-74,78,6),(-64,92,8)],9); m.chain('ib2','tl',T,[6.4,5.8,5.2,4.8,4.4,4.2,4,3.8,3.6,3.4]); q=T[-1]
    for i,(dx,dy,dz,w) in enumerate(((-4,34,2,7.4),(9,25,4,6),(-17,24,0,6),(1,22,9,5.6),(-7,20,-6,5.4))): plam(m,f'tf{i%2}',tuple(q-A(0,3,0)),tuple(q+A(dx,dy,dz)),w,'db' if i%2 else 'sm','la' if i<3 else None)
    lhead(m,(37,83,0),(0,-28,-5) if not back else (0,34,4),1.12)
    return m
K0=dict(K='#0a1028',Y='#ffd24a',O='#f0740c',W='#ffffff',P='#3a0c04',B='#1c3c7c')
def nohy(m,L,r,z0,paw,y0,claw=1,mat='ib'):
    """L: (x kyčle, posun tlapy, zadní?) pro obě strany"""
    for i,(x,dx,hind) in enumerate(L):
        z=z0*(1 if i%2==0 else -1); g=f'n{i}'; m.ell(mat,g,(x,y0,z),(r*1.35,r*1.7,r),None,3)
        if hind: P=[(x+3,y0-r*.8,z*1.04),(x+6+dx*.5,y0*.52,z*1.08),(x-5+dx,y0*.27,z*1.1),(x-3+dx,paw,z*1.1)]; R=[r*1.05,r*.78,r*.62,r*.7]
        else: P=[(x+1,y0-r*.6,z*1.03),(x+2+dx*.6,y0*.5,z*1.08),(x+2+dx,paw,z*1.1)]; R=[r*1.0,r*.76,r*.72]
        m.chain(mat,g,P,R,3); q=P[-1]; m.ell('ib2',g,(q[0]+paw*.7,paw*.9,q[2]),(paw*1.9,paw*.95,paw*1.6),None,2)
        for t in(-1,0,1): m.ell('ib2',g+'t',(q[0]+paw*1.9,paw*.8,q[2]+t*paw*.95),(paw*.85,paw*.74,paw*.56),None,1); claw and m.crystal('la',f'{g}c{t}',(q[0]+paw*2.3,paw*.7,q[2]+t*paw*.95),(q[0]+paw*3.2,1.2,q[2]+t*paw*.95),1.6,6,.8)
def rimane(back=0):
    """mladý lev: půl hřívy z jinovatky, půl z kouře s jiskrami"""
    BK[0]=back; m=cm(Mon()); mats(m,ib2=(IB,dict(b=-.10)),ko=(['#1c2036','#343c5c','#565f84','#8088ac','#aeb6d0','#d8def0'],dict(w=1.1,soft=1))); pat(m,ko=('mot',6,.10))
    m.ell('ib','b',(14,40,0),(15,15,12)); m.ell('ib','b',(-5,40,0),(17,11.6,10.6)); m.ell('ib','b',(-22,40,0),(12.6,13,11)); m.ell('db','b',(-4,31,0),(22,6,7),None,3,mode=1)
    nohy(m,[(13,7,0),(13,-3,0),(-22,-6,1),(-22,3,1)],6.8,9.4,4,38)
    for z in(1,-1):
        for i,(x,y) in enumerate(((11,45),(2,46))): m.crystal('ic',f'pl{z}{i}',(x,y,z*8),(x-9,y+13-i*2,z*(14-i)),4.4-i*.6,6,.65)
    m.ell('la','b',(26,38,0),(4.6,6,6),None,0,mode=1)
    m.cap('ib','b',(16,46,0),(24,57,0),10,9,4); rn=np.random.RandomState(3)
    for r,(x,R,n,L) in enumerate(((3,10,11,24),(11,10.5,12,22),(19,10,11,16),(24,9.4,10,11))):
        for i in range(n):
            a=TAU*(i+.5*(r%2))/n; y,z=math.cos(a),math.sin(a); dn=max(0,-y); o=A(x+dn*4,59-dn*3,0)+A(0,y*R*1.08,z*R); l=L*rn.uniform(.86,1.16); e=o+N(A(-(1.0-.12*r)+.7*dn,y+.40*(1-dn),z))*l
            smo=(i+r)%2==0 and r<3
            if smo: Q=[tuple(o),tuple(o*.6+e*.4+A(0,2,0)),tuple(o*.25+e*.75+A(-1,4,0)),tuple(e+A(-1,7,0))]; m.chain('ko','kou',Q,[4.4,5.4,4.6,1.6],2.5); m.ell('ko','kou',tuple(o*.3+e*.7+A(-2,3,0)),(5,4.4,5),None,2.5); (i%4==0 or back) and m.ell('la',f'j{r}{i}',tuple(o*.5+e*.5+cd()*4+A(0,3,0)),(1.5,1.9,1.5),None,0)
            else: plam(m,f'm{r}{i%2}',o,e,4.8-r*.4,'mb' if r%2 else 'db','la' if i%3==0 else None,cv=2)
    T=bez([(-31,43,0),(-48,38,2),(-54,56,5),(-46,66,6)],8); m.chain('ib2','tl',T,[4.4,4,3.7,3.4,3.2,3,2.9,2.8,2.6]); q=T[-1]
    for i,(dx,dy,dz,w) in enumerate(((-2,22,2,5),(7,16,3,4),(-11,16,0,4))): plam(m,f'tf{i%2}',tuple(q-A(0,2,0)),tuple(q+A(dx,dy,dz)),w,'db' if i%2 else 'mb','la' if i==0 else None)
    p,rot=(27,62,0),((0,-31,-3) if not back else (0,34,4)); s=.84; m.at(p,rot); f=lambda x,y,z:(p[0]+x*s,p[1]+y*s,p[2]+z*s); e=lambda mt,g,x,y,z,a,b,c_,r=None,k=3,mode=0:m.ell(mt,g,f(x,y,z),(a*s,b*s,c_*s),r,k*s,mode=mode)
    e('ib2','hd',0,0,0,14,13.6,13.6); m.cap('ib2','hd',f(7,-2,0),f(16,-4.4,0),9*s,7*s,5*s); e('mz','hd',16.4,-7,0,8,5.4,8.4)
    for z in(1,-1): e('mz','hd',19,-5.4,z*3.6,5,4.4,4.6,None,2); m.cap('ib2',f'er{z}',f(-4,9,z*9),f(-9,20,z*15),5*s,2.8*s,2*s); e('mo_',f'er{z}i',-4.6,14.6,z*13,2.4,4,2.4,(z*24,0,0),0); m.crystal('mz',f'fg{z}',f(18.4,-9,z*4),f(19,-14.6,z*4.2),1.8*s,6,.8)
    m.cap('ib2','jw',f(6,-10.6,0),f(15,-12,0),5.8*s,4.2*s,2*s); e('no','no',22.6,-1.8,0,2.6,2.4,4,None,0); m.cap('no','hdl',f(23.6,-3,0),f(23.6,-7,0),.8*s,.6*s,0)
    for i,(z,h) in enumerate(((0,15),(5,11),(-5,11))): m.crystal('ic',f'cr{i}',f(4,10,z),f(-3,10+h,z*1.6),2.9*s,6,.6)
    [m.blade('zn','hd',f(9-abs(q),12.6-abs(q)*1.4,q*4.2),f(15.6,3.4+abs(q)*2.4,q*2.6),1.7,30,side=(0,0,1),mode=1) for q in(-1,0,1)]; [m.blade('zn','hd',f(2,-2-j*4.4,z*13),f(10,-4.4-j*3,z*11),1.5,20,side=(0,1,0),mode=1) for z in(1,-1) for j in(0,1)]
    if not back: m.stamp(f(12.4,3,9.4),['.....BB','..BBBKK','BBKKYYK','KKYPWYK','.KYPPYK','..KOOK.'],K0); m.stamp(f(14,3,-8.4),['BB..','KKB.','KYPK','KYPK','.KK.'],K0)
    m.home(); return m
def glacub(back=0):
    """sněhové lvíče s uhlíkem v hrudi"""
    BK[0]=back; m=cm(Mon()); SN=['#2c5c9c','#5c94cc','#94c4ea','#c4e2f8','#eef8ff','#ffffff']; mats(m,sn=(SN,dict(b=-.09)),ib2=(SN,dict(b=-.10)),pk=(['#8c4468','#c87090','#f0a0b0','#ffc4c8','#ffe0e0','#ffffff'],{})); pat(m,sn=('fur',2.6,.07))
    m.ell('sn','b',(6,20,0),(12.6,12,11.4)); m.ell('sn','b',(-9,19,0),(13,12,11.6)); nohy(m,[(8,3,0),(8,-1,0),(-12,-2,0),(-12,2,0)],5.6,7.4,4,17,0,'sn')
    m.poly('no','ch',(16.6,20,2.4),(-.55,0,.83),(0,1,0),[(5.4*math.cos(t)*(1+.12*math.cos(3*t)),6*math.sin(t)) for t in np.arange(10)*TAU/10],1.2,.8) if 0 else None
    m.ell('ic','ch',(14.6,19.4,5.4),(5.4,6.6,6.4),None,0); m.ell('la','cj',(18,18.8,7.6),(3.2,4.4,4.2),None,0); [m.ell('ib2','b',(x,y,0),(rr,rr,40),None,0,mode=1) for x,y,rr in((-4,27,2.6),(-12,25,3),(-19,20,2.2),(-9,17,1.8))]; [m.ell('mb','b',(x,y,0),(rr,rr,40),None,0,mode=1) for x,y,rr in((-4,27.4,2),(-12,25.4,2.4),(-19,20.4,1.7))]
    T=bez([(-19,22,0),(-30,20,2),(-33,32,4)],6); m.chain('ib2','tl',T,[3.8,3.4,3.1,2.9,2.7,2.5,2.4]); q=T[-1]
    for i,(dx,dy,dz,w) in enumerate(((-1,17,2,4.6),(6,11,3,3.2),(-8,11,0,3.2))): plam(m,f'tf{i%2}',tuple(q-A(0,2,0)),tuple(q+A(dx,dy,dz)),w,'mb','la' if i==0 else None,cs=.42)
    p,rot=(13,40,0),((0,-33,2) if not back else (0,24,3)); m.at(p,rot); f=lambda x,y,z:(p[0]+x,p[1]+y,p[2]+z)
    m.ell('sn','hd',f(0,0,0),(17,16,17.6)); m.ell('sn','hd',f(12,-6,0),(8,6.4,9.4),None,4); m.ell('mz','hd',f(15.6,-7.6,0),(5.6,4.4,6.8),None,2)
    for z in(1,-1):
        m.ell('sn',f'er{z}',f(-3,14,z*12.4),(4.4,7,6.4),(z*20,0,0),2); m.ell('db',f'er{z}i',f(-.4,14,z*12.6),(3,4.8,4.2),(z*20,0,0),0)
        for i,(a,b) in enumerate(((-3,2),(-8,-3))): m.blade('ib2',f'tv{z}',f(2,a,z*15),f(-3,a+b,z*(25-i*2)),4.4,2.6,side=(0,1,0),k=2)
    [m.ell('pk','hd',f(11,-6.4,z*13.6),(3.4,2,3.4),None,0,mode=1) for z in(1,-1)]; [m.blade('zn','hd',f(9,16-abs(q)*.4,q*4.4),f(15.6,6.6+abs(q)*1.6,q*3.4),1.9,30,side=(0,0,1),mode=1) for q in(-1,0,1)]
    m.ell('no','no',f(21,-4.4,0),(1.9,1.7,2.8),None,0); m.ell('mo_','mu',f(19.4,-10.4,0),(2,1.7,2.6),None,0)
    for i,(z,h,x) in enumerate(((0,15,3),(5,11,1),(-5,11,1),(2,10,-6),(-3,10,-6))): plam(m,f'cu{i%2}',f(x,13,z),f(x-6,14+h,z*1.9),4,'mb' if i%2 else 'db','la' if i==0 else None,cs=.42)
    if not back:
        m.stamp(f(12.6,1,11.4),['.BBBBB.','BKKKKKB','KKWWOOK','KKWWPOK','KOPPPOK','KOOPOYK','KYOOYYK','.KYYYK.'],K0); m.stamp(f(14.6,1,-9.8),['.BBB.','BKKKB','KWWOK','KWWOK','KPPOK','KOPOK','KYYYK','.KKK.'],K0)
    m.home(); return m
if __name__=='__main__':
    import sys
    from concurrent.futures import ProcessPoolExecutor as PE
    O={}
    for n,fn,sc in(('g',glacub,1.0),('r',rimane,1.0),('c',cryofernus,.92)):
        if len(sys.argv)>2 and n not in sys.argv[2]: continue
        O[n+'f']=render(fn(0),'f',scale=sc,SS=4,W=236,H=190); O[n+'b']=render(fn(1),'b',scale=sc,SS=4,W=236,H=190,light=(-.42,.72,.72)); print(n,O[n+'f'].shape,O[n+'b'].shape)
    np.savez('/home/claude/m3/t/cryo.npz',**O); sheet(list(O.values()),sys.argv[1],3)
