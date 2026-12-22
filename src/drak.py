from kit import *
SN=dict(B='#04081c',I='#ffffff',c='#60fff0',g='#ffd850',r='#ff5040',t='#10a0b0')
def base(m):
    m.mat('bl',['#08102c','#10285c','#184c90','#2478bc','#4cb0e0','#a8e8fc'],t=(.17,.32,.49,.67,.86))
    m.mat('b2',['#060c24','#0c1c48','#123a74','#1c5c9c','#3890c4','#80c8ec'],t=(.17,.32,.49,.67,.86))
    m.mat('be',['#3c3c38','#8c8460','#c4bc88','#ecdca8','#fcf4d0','#ffffff'],t=(.15,.30,.46,.63,.84))
    m.mat('me',['#083050','#0c6088','#149cb4','#38d4cc','#8cf8e0','#e0fff8'],t=(.10,.22,.38,.60,.86))
    m.mat('m2',['#0c2058','#1c3c94','#2c64c4','#4898e8','#88ccfc','#d8f4ff'],t=(.12,.26,.42,.62,.86))
    m.mat('co',['#581020','#a42438','#e04850','#fc7c70','#ffb09c','#ffe4d8'],w=1.5,t=(.15,.30,.47,.66,.86))
    m.mat('go',['#5c3408','#a06c10','#dca420','#fcd848','#fff494','#fffde0'],w=1.5,t=(.16,.32,.50,.70,.90))
    m.mat('gw',['#0c6478','#18b4b8','#4cf0dc','#a0fff0','#e0fffa','#ffffff'],w=1.8,t=(.03,.08,.2,.5,.8),glow=2)
    m.mat('mo',['#380810','#780c1c','#b82030','#e85050','#fc8c80','#ffc8b8'],w=1.2)
    m.mat('cw',['#4c4840','#948c78','#ccc4a8','#f0ead0','#fffcf0','#ffffff'],w=1.6)
    m.mat('wv',['#184c8c','#2c84c8','#58b8ec','#98e0fc','#d8f6ff','#ffffff'],t=(.12,.25,.40,.56,.74),glow=1)
def fin(m,mat,g,o,u,v,pts,t=1.1,bone=None,F=None,e=2.5,by=0):
    m.poly(mat,g,o,u,v,pts,t,e,by=by)
def wingm(m,z,S,E,W,tips,g,F,mats=('me','bl')):
    """blanitá ploutev: prsty z W, mezi nimi prohnutá blána"""
    S,E,W=[np.asarray(p,float) for p in (S,E,W)]; T=[np.asarray(p,float) for p in tips]; nn=N(np.cross(T[0]-W,T[-1]-W)); nn=nn if nn@F>0 else -nn; u=N(T[0]-W); v=np.cross(nn,u)
    pr=lambda p:((p-W)@u,(p-W)@v)
    m.chain(mats[1],g+'a',[S,E,W],[6.6,5.2,4.2],2)
    for i,t in enumerate(T): 
        mid=(W+t)/2+nn*1.6; m.chain(mats[1],g+f'f{i}',[W,mid,t],[2.7,2.0,.7],1); m.crystal('cw',g+f'k{i}',t-N(t-W)*1,t+N(t-W)*6,1.6,5,.8,.3,1)
    for i in range(len(T)-1):
        a,b=T[i],T[i+1]; q=[W]+bez([a,(a+b)/2*.72+W*.28,b],7); m.poly(mats[0],g+f'm{i}',tuple(W-nn*.4),u,v,[pr(p) for p in q],.9,1.4)
        m.ell(mats[2] if len(mats)>2 else 'm2',g+f'm{i}',tuple(W),(np.linalg.norm(a-W)*.40,)*3,None,0,mode=1)
        for k in range(3):
            c=W+((a+b)/2-W)*(.30+.19*k)+ (a-b)*(.10*((k%2)*2-1)); m.ell('gw',g+f'm{i}',tuple(c),(3.4-k*.5,2.0,3.4-k*.5),None,0,mode=1)
    m.crystal('go',g+'cl',W-N(T[0]-W)*0,W+N(W-E)*12+A(0,5,0),2.8,5,.8,.3,1)
    # blána k tělu
    q=[E,W]+bez([T[-1],(T[-1]+S)/2*.7+E*.3,S],7); nn2=N(np.cross(W-E,T[-1]-E)); u2=N(W-E); v2=np.cross(nn2,u2); m.poly(mats[0],g+'mb',tuple(E),u2,v2,[((p-E)@u2,(p-E)@v2) for p in q],.9,1.4)
def neck(m,g,P,rs,fd,spk=True,sp='me'):
    """krk: články, břišní pláty na straně fd, hřebenové ploutve naproti"""
    m.chain('bl',g,P,rs,3); n=len(P)
    for i in range(1,n-1):
        t=N(P[i+1]-P[i-1]); f=fd[i] if isinstance(fd,list) else fd; f=N(np.asarray(f,float)-t*(np.asarray(f,float)@t)); r=rs[i]
        m.ell('be',f'{g}b{i}',tuple(P[i]+f*r*.42),(r*.72,r*.50,r*.72),None,0) if False else m.cap('be',f'{g}b{i}',P[i]+f*r*.44-t*.6,P[i]+f*r*.44+t*.6,r*.70,r*.66,0)
        if spk and i%1==0: m.blade(sp,f'{g}s{i}',P[i]-f*r*.7,P[i]-f*(r*1.0+7.4)-t*-0+t*-4,3.6,1.1,side=t)
        if i%2==0:
            s_=np.cross(t,f)
            for q in(1,-1): m.ell('gw',g,tuple(P[i]+s_*q*r*.92-f*r*.25),(1.5,1.5,1.5),None,0,mode=1)
def head(m,g,o,s,rot,main=False,view='f'):
    """hlava draka v místních souřadnicích: čelist +x; o = týl"""
    o=np.asarray(o,float); m.at((0,0,0),rot,tuple(o)); q=lambda x,y,z:(x*s,y*s,z*s)
    m.ell('bl',g,q(6,2,0),q(12,9.6,9.4)); m.cap('bl',g,q(13,1.4,0),q(31,-2.4,0),7*s,4.7*s,4*s); m.ell('b2',g,q(20,5.4,0),q(12,2.6,4.6),(0,0,-10),2)
    m.cap('b2',g+'j',q(8,-7,0),q(27,-13.6,0),5.2*s,3*s,2); m.ell('mo',g+'j',q(19,-7,0),q(11,3.2,4.4),(0,0,-19),0,mode=1); m.ell('mo',g,q(20,-5.6,0),q(12,3.4,4.6),(0,0,-10),0,mode=1); m.ell('mo',g+'to',q(20,-7.6,0),q(8,1.4,2.4),(0,0,-18))
    m.ell('be',g+'j',q(16,-14.4,0),q(15,3,8),(0,0,-19),0,mode=1)
    for z in(1,-1):
        for x,y,L in((33,-4.4,5),(27,-4.8,3.4),(22,-4.4,3)): m.cap('cw',f'{g}t{z}',q(x,y,z*3.6),q(x+.4,y-L,z*3.7),1.25*s,.35)
        for x,y,L in((27,-11.6,3.4),(22,-9.6,3)): m.cap('cw',f'{g}u{z}',q(x,y,z*2.7),q(x+.4,y+L,z*2.9),1.1*s,.35)
        m.ell('b2',f'{g}w{z}',q(12.6,8,z*5.4),q(7.6,2.2,3),(z*-14,0,-16)); m.ell('b2',f'{g}n{z}',q(33,.6,z*2.6),q(2.6,2,1.8))
        # ušní ploutve (vějíř) + rohy z korálu
        for i,(a,L) in enumerate(((2.55,20),(2.95,22),(3.35,19),(3.75,14))): e=A(math.cos(a),math.sin(a),0); m.blade(['me','m2'][i%2],f'{g}e{z}{i}',q(0,1-i*1.4,z*8),q(L*e[0]*.92,1+L*e[1]*1.0,z*(12+i*.6)),3.9*s,1.0,side=(.5,.7,0))
        H=[q(1,9,z*4.6),q(-7,20,z*8.6),q(-10,33,z*11)]; m.chain('co',f'{g}h{z}',H,[2.7*s,2.2*s,.8],1)
        for a_,b_,r in(((-5,17,7.4),(3,27,10.6),1.7),((-8,24,9.4),(-18,31,14),1.6),((-9,28,10),(-3,37,13),1.3)): m.cap('co',f'{g}h{z}',q(a_[0],a_[1],z*a_[2]),q(b_[0],b_[1],z*b_[2]),r*s,.6,1)
        m.chain('me',f'{g}v{z}',bez([q(31,-3,z*4),q(42,0,z*10),q(36,-16,z*14),q(28,-22,z*20)],7),[1.0*s,.9*s,.85*s,.8*s,.75*s,.7,.6,.5],0)
    for i in range(4): m.blade('me',f'{g}m{i}',q(4-i*4.6,8-i*1.8,0),q(-8-i*6.4,20-i*4.6,0),3.4*s,1,side=(1,.6,0))
    if main:
        m.poly('go',g+'cr',q(12,9.4,0),(0,0,1),(.05,1,0),[(-8,0),(-9.6,9),(-5.6,5),(-3.6,13),(0,6.4),(3.6,13),(5.6,5),(9.6,9),(8,0)],1.6,1.5); m.crystal('gw',g+'gm',q(13,9,0),q(15,20,0),2.8*s,6,.5,.3,.9)
    b='B'; ey=[["....BBB",".BBBBBB","BBBIcBB",".BccBB.","..BBB.."],["BBB..","BBBBB",".BIBB",".BcB."]] if main else [["...BBB",".BBBBB","BBIcB.",".BcB.."],["BB..","BBBB",".IcB",".BB."]]
    m.stamp(q(14.6,4.6,7.4),ey[0],SN); m.stamp(q(16.2,4.6,-6),ey[1],SN); m.home()
def tiamaris(view='f'):
    m=Mon(); base(m); R,U,F=camera(view,36,13); fr=view=='f'; rn=np.random.RandomState(2)
    # trup
    m.ell('bl','bd',(0,38,0),(22,24,20)); m.ell('bl','bd',(-16,28,0),(20,19,18)); 
    for i in range(5): y=54-i*9.4; m.ell('be',f'by{i}',(12.6-abs(i-1.2)*.9,y-1,0),(9.6,6.6,13.4-abs(i-1)*.7))
    m.poly('go','col',(22,58,0),(0,0,1),(-.3,1,0),[(-15,4),(-9,-2),(0,-7),(9,-2),(15,4),(8,3),(0,-1),(-8,3)],2,1.6); m.crystal('gw','cg',(23,54.6,0),(30,54,0),4.4,6,.5,.52,.8)
    # tři krky
    NK={'c':[(2,56,0),(-9,74,0),(-10,94,0),(2,110,0),(14,118,0)],'n':[(0,52,14),(4,62,34),(-2,78,46),(4,92,50),(16,96,50)],'o':[(0,52,-14),(2,64,-32),(-4,80,-44),(4,94,-50),(16,98,-50)]}
    for k,P in NK.items():
        c=bez(P,10); r0=11.4 if k=='c' else 8.6; rs=[r0*(1-.42*i/10) for i in range(11)]; neck(m,'nk'+k,c,rs,A(1,.15,.0) if k=='c' else A(1,.1,.25 if k=='n' else -.25),True,'me' if k=='c' else 'm2')
    head(m,'hc',(14,121,0),1.12,(0,-24,-4),True); head(m,'hn',(15,98,50),.84,(0,-30 if fr else 14,-10)); head(m,'ho',(15,100,-50),.84,(0,-14 if fr else -30,-2))
    # křídla
    WT={'f':{1:((-10,52,14),(-30,72,18),(-52,94,20),[(-88,132,10),(-112,102,16),(-116,68,22),(-98,40,26)]),-1:((-4,52,-14),(16,76,-30),(34,98,-40),[(66,134,-62),(88,104,-76),(90,70,-76),(72,44,-64)])},
        'b':{1:((-6,52,14),(16,74,24),(36,96,30),[(72,134,40),(94,104,50),(96,70,52),(78,42,46)]),-1:((-10,52,-14),(-28,72,-26),(-46,96,-32),[(-80,134,-42),(-102,104,-50),(-104,70,-50),(-86,42,-44)])}}[view]
    for z in(1,-1): S,E,W,T=WT[z]; wingm(m,z,S,E,W,T,f'w{z}',F)
    # přední ploutve
    for z in(1,-1):
        m.cap('bl',f'fl{z}',(8,34,z*17),(16,20,z*31),7.4,4.4,2)
        for i,(x,y,zz) in enumerate(((40,14,40),(36,5,46),(26,0,50),(14,0,48))): m.blade(['me','m2'][i%2],f'fp{z}{i}',(15,20,z*30),(x,y+2,z*zz),5.4,1.4,side=(0,.5,z)); m.cap('bl',f'fp{z}{i}',(15,20,z*30),A(15,20,z*30)*.25+A(x,y+2,z*zz)*.75,1.5,.6,0)
    # smyčka těla a trojzubá ocasní ploutev
    P=bez([A(-20,24,0),A(-52,8,6),A(-84,6,20),A(-88,44,24),A(-60,48,20)] if fr else [A(-20,24,0),A(-54,8,-4),A(-84,8,4),A(-92,42,10),A(-70,54,14)],16); rs=[16.5-i*.86 for i in range(17)]; m.chain('bl','tl',P,rs,3)
    for i in range(1,16):
        t=N(P[i+1]-P[i-1]); up=N(np.cross(F,t)); up=up if (up@(P[i]-A(-62,28,16)))>0 or i<4 and up[1]>0 else -up
        m.blade('me' if i%2 else 'm2',f'tf{i}',P[i]+up*rs[i]*.7,P[i]+up*(rs[i]+9.5-i*.3)-t*4,3.8,1.1,side=t); m.cap('be',f'tb{i}',P[i]-up*rs[i]*.42-t*.5,P[i]-up*rs[i]*.42+t*.5,rs[i]*.70,rs[i]*.66,0)
        if i%2: m.ell('gw','tl',tuple(P[i]+F*rs[i]*.95),(1.9,1.9,1.9),None,0,mode=1)
    e=P[-1]; t=N(P[-1]-P[-2]); s_=N(np.cross(F,t))
    for i,a in enumerate((-1.0,-.5,0,.5,1.0)): d=t*math.cos(a)+s_*math.sin(a); m.blade(['m2','me'][i%2],f'te{i}',e,e+d*(30-abs(a)*5),5.6,1.3,side=np.cross(F,d)); m.cap('go',f'te{i}',e,e+d*13,1.6,.6,0)
    m.ell('go','teo',tuple(e),(4.4,4.4,4.4))
    return m
if __name__=='__main__':
    import time,sys; t=time.time(); ss=int(sys.argv[1]) if len(sys.argv)>1 else 3; f=render(tiamaris('f'),W=340,H=240,scale=.86,SS=ss); print(f.shape,time.time()-t); b=render(tiamaris('b'),'b',W=340,H=240,scale=.86,SS=ss); print(b.shape,time.time()-t); sheet([f,b],'o6.png',4)
