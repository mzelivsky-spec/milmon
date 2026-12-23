from kit import *
SO=dict(B='#0a0a26',I='#ffffff',g='#f8c828',o='#c88010',l='#fff2a8',t='#48d0bc',w='#ffffff')
def base(m):
    m.mat('wh',['#343c64','#7484b0','#a8bcdc','#d4e4f4','#eef6fc','#ffffff'],t=(.18,.33,.49,.65,.82))
    m.mat('in',['#0a0a26','#1a1a4c','#2a2c76','#4246a2','#6a72cc','#a0acf0'],t=(.17,.31,.47,.64,.83))
    m.mat('i2',['#0a0a26','#141440','#22245e','#363890','#5458b4','#8890e0'],t=(.17,.31,.47,.64,.83))
    m.mat('te',['#06343c','#0c646c','#189894','#48ccb8','#94eed6','#e0fff6'],w=1.2)
    m.mat('go',['#6b3a08','#a86c10','#dc9c1c','#f8c828','#ffe870','#fffcd0'],w=1.6,b=.12)
    m.mat('fc',['#48507c','#94a4cc','#c4d4ec','#e4eefa','#f8fcff','#ffffff'],b=.08)
    m.mat('bk',['#2c1c10','#5c4020','#987038','#d0a050','#f0d088','#fff4c8'],w=1.8)
    m.mat('cw',['#14142c','#2c3050','#505878','#8088a4','#b0b8d0','#e4e8f4'],w=1.4)
def crescent(R,k=.62,off=.42,n=12,a0=.62):
    P=[]; 
    for i in range(n+1): a=-math.pi/2-a0*0+ (math.pi*2-2*a0)*(i/n)+a0; P.append((R*math.cos(a),R*math.sin(a)))
    p0,p1=np.array(P[-1]),np.array(P[0]); c=np.array((0,-R*off)); r=np.linalg.norm(p0-c); a1=math.atan2(*(p0-c)[::-1]); a2=math.atan2(*(p1-c)[::-1])
    while a2>a1: a2-=2*math.pi
    for i in range(1,n): a=a1+(a2-a1)*i/n; P.append((c[0]+r*math.cos(a),c[1]+r*math.sin(a)))
    return P
def scal(m,g,cs,mat,r=2.2):
    for p in cs: m.ell(mat,g,p,(r*1.5,r*.62,r*1.1),None,0,mode=1)
def feather(m,mat,g,a,d,L,w,nrml,tip=None,t=1.3,curve=0):
    d=N(d); b=np.asarray(a,float)+d*L; m.blade(mat,g,a,b,w,t,side=np.cross(nrml,d),curve=curve,sharp=1.9)
    if tip: m.ell(tip,g,tuple(np.asarray(a,float)+d*L*.96),(L*.2,)*3,None,0,mode=1)
def eye(m,p,far=False,sc=0):
    if sc==0: m.stamp(p,[".BBBBB.","BBBBBBB","BIIBBgB","BIIBBgB","BBBBggB","BgBBggB","BggglIB","BoggIIB",".BBBBB."] if not far else [".BBBB.","BBBBBB","BIIBgB","BIIBgB","BBBggB","BgBggB","BgglIB","BogIIB",".BBBB."],SO)
def lunik():
    m=Mon(); base(m)
    m.ell('wh','body',(0,21,0),(16.5,19,17)); 
    import storm
    if storm.BACK[0]: m.ell('in','body',(-4,23,0),(14.6,18.6,17.4),None,1.4)
    for z in(1,-1):
        for i in range(5): m.blade('in',f'w{z}{i}',(3-i*3.4,29-i*.8,z*(15.4-i*.35)),(-3-i*5,12+i*1.6,z*(20.5-i*1.3)),4.4,2,side=(1,.2,0))
        for i in range(4): m.blade('te',f'wc{z}{i}',(4-i*3.6,31,z*(15.2-i*.2)),(1-i*4.6,22+i*.6,z*(19.4-i*.8)),3.6,2,side=(1,.2,0))
        for q in(-2.6,0,2.6): m.cap('go',f'f{z}{q}',(6,2.4,z*7+q*.5),(12,1.2,z*7+q),1.9,1.0)
        m.cap('go',f'fb{z}',(6,2.4,z*7),(4,8,z*7),2.2,2.6)
    for i,z in enumerate((-5,0,5)): m.blade('in',f't{i}',(-11,13,z),(-23,5-abs(z)*-.2,z*1.5),4.2,1.8,side=(0,0,1))
    scal(m,'body',[(15.4,18,0),(14.4,18,7),(14.4,18,-7),(15.6,12.6,3.6),(15.6,12.6,-3.6),(12.6,12.6,10)],'te',2)
    m.at((4,28,0),(0,-20,0))
    m.ell('wh','head',(4,38,0),(17.4,15.6,18)); m.ell('in','head',(-3,46,0),(17,13.4,17.4),None,2)
    for z in(1,-1): m.ell('fc','head',(14.6,36.4,z*7.6),(6.4,9.4,8.6),None,2)
    for z in(1,-1):
        for i in range(3): m.blade('in',f'e{z}{i}',(5-i*3,50-i,z*(10+i)),(-3-i*4.4,66-i*5.4,z*(17+i*2.6)),3.8,2,side=(1,0,0))
        m.ell('go',f'e{z}0',(-3,66,z*17),(4.4,4.4,4.4),None,0,mode=1)
    m.poly('go','moon',(18,49.4,0),(0,.0,1),(-.42,1,0),[(-y,x) for x,y in [( -y,x) for x,y in crescent(5.8)]],1.4,1)
    m.crystal('bk','beak',(20,34.4,0),(25.4,29.6,0),3.2,5,.8,.3,1)
    eye(m,(20.4,37,8.8)); eye(m,(21.6,37,-7.2),True)
    m.home(); return m
def nightalon():
    m=Mon(); base(m)
    m.ell('wh','body',(5,45,0),(15,19,15.4)); m.ell('wh','body',(-2,33,0),(14.6,16,14)); m.ell('in','body',(-9,44,0),(12,20,14),(0,0,-10),3)
    for z in(1,-1):
        m.ell('wh',f'l{z}',(2,20,z*8.6),(8,11,7),None,3); m.cap('wh',f'l{z}',(3,14,z*9),(5,6,z*9),4.4,3.2)
        for q in(-3,0,3): m.cap('go',f'f{z}{q}',(6,3,z*9+q*.5),(12.6,2.4,z*9+q),2.2,1.8); m.cap('cw',f'g{z}{q}',(12.6,2.8,z*9+q),(16.6,.6,z*9+q*1.1),1.5,.4)
        m.cap('go',f'fb{z}',(5,3,z*9),(-1,2,z*9),2,1.4)
        nm=N(A(.35,.15,z))
        for i in range(7): feather(m,'in',f'p{z}{i}',(-4-i*1.6,58-i*3.4,z*(15.6+i*.3)),(-.52-i*.055,-1+i*.05,z*(.34-i*.03)),43-i*3,4.4,nm,'te')
        for i in range(6): feather(m,'in',f's{z}{i}',(1-i*2.2,61-i*2.4,z*(16.8+i*.2)),(-.42-i*.06,-1,z*.26),23-i*.8,4.2,nm)
        for i in range(5): feather(m,'te',f'c{z}{i}',(4-i*2.6,63-i*1.7,z*(17.4+i*.1)),(-.30-i*.08,-1,z*.2),13.6,3.8,nm)
        for i in range(4): feather(m,'wh',f'cc{z}{i}',(5-i*2.6,64.6-i*1.2,z*(17.6)),(-.2-i*.1,-1,z*.16),8,3.6,nm)
        for (a,b_) in((-8,44),(-14,36),(-4,52),(-19,30),(-11,50)): m.ell('go',f's{z}0',(a,b_,z*20),(1.3,1.3,9),None,0,mode=1)
    tn=N(A(-.30,.62,.72)); td=N(A(-1,-.55,.05)); tp=N(np.cross(tn,td))
    for i,q in enumerate((-.5,.5,-.25,.25,0)): feather(m,'in' if i%2 else 'i2',f't{i}',A(-12,28,0)+tp*q*8+tn*i*.5,td+tp*q,35-abs(q)*10,5,tn,'te',1.6)
    scal(m,'body',[(19,38,0),(18,38,6.6),(18,38,-6.6),(16.4,31,3.4),(16.4,31,-3.4),(14.4,31,10),(13,25,0),(12.6,25,7)],'te',2.3)
    m.poly('go','moon',(19.6,49.6,0),(0,0,1),(-.12,1,0),crescent(7.4),1.7,1.2)
    m.at((6,62,0),(0,-20,0))
    for i in range(12): a=i/12*6.28; m.blade('wh',f'rf{i}',(6+4*math.cos(a),66,12*math.sin(a)),(8+9*math.cos(a),55,17.6*math.sin(a)),5,2.4,side=(-math.sin(a),0,math.cos(a)))
    m.ell('in','head',(6,75,0),(15.4,13.4,15.6)); 
    for z in(1,-1): m.ell('fc','head',(14.4,73,z*6.8),(6.6,9.6,8.4),(0,0,0),2); m.ell('in',f'bw{z}',(15.6,81.4,z*7.6),(7.4,2.6,8),(z*-16,0,-12),1)
    for z in(1,-1):
        for i in range(3): m.blade('in' if i else 'wh',f'e{z}{i}',(10-i*4,83-i*.6,z*(9+i)),(-5-i*6,103-i*8,z*(19+i*3)),4,2,side=(1,0,0))
        m.ell('go',f'e{z}0',(-5,103,z*19),(6,6,6),None,0,mode=1)
    m.crystal('bk','beak',(20,71,0),(26.6,64,0),3.4,5,.8,.3,1)
    m.crystal('te','gem',(17,84,0),(21,91,0),2.8,6,.5,.3,.8)
    m.stamp((21,74.4,8),["BBBB...","BBBBBB.","BoggBBB","BIgBggB",".BBggB.","..BBB.."],SO); m.stamp((22.4,74.4,-6.4),["..BBB","BBBBB","BgBgB","BIBgB",".BBB."],SO)
    m.home(); return m
def wing(m,z,S,E,Wr,D,F,lens=(54,42,20,12)):
    S,E,Wr=[A(p[0],p[1],p[2]*z) for p in (S,E,Wr)]; O=N(Wr-S); D=N(D); D=N(D-O*(O@D)); nn=N(np.cross(O,D)); nn=nn if nn@F>0 else -nn
    m.chain('wh',f'arm{z}',[S,E,Wr],[7,5.4,4],2)
    for i in range(9):
        q=i/8; d=O*math.cos(q*1.5-.22)+D*math.sin(q*1.5-.22); a=Wr+(E-Wr)*q*.34; feather(m,'in' if i%2 else 'i2',f'p{z}{i}',a+nn*(-.9+.22*i),d,lens[0]*(1-.045*abs(i-2)**1.2*.55),5.4,nn,'te',1.3)
    for i in range(8):
        q=i/7; k=Wr+(E-Wr)*.34; a=k+(E-k)*min(1,q*1.9) if q<.53 else E+(S-E)*(q-.53)/.47; d=O*(.10-.12*q)+D; feather(m,'i2' if i%2 else 'in',f's{z}{i}',a+nn*(1.0-.12*i),d,lens[1]*(1-.10*q),5.4,nn,'te' if i%2==0 else 'go',1.3)
    pts=[Wr,Wr*.5+E*.5,E,E*.5+S*.5,S]
    for sg in(1,-1):
        for i in range(11):
            q=i/10*4; k=min(3,int(q)); a=pts[k]+(pts[k+1]-pts[k])*(q-k); th=.95-.95*min(1,i/4); d=O*math.sin(th)+D*math.cos(th)
            feather(m,'te',f'c{z}{i}{sg}',a+nn*sg*2.4,d+nn*sg*.02,lens[2],4.4,nn,None,1.2)
            feather(m,'wh',f'cc{z}{i}{sg}',a+nn*sg*3.6+O*1,d+nn*sg*.05,lens[3],4,nn,None,1.2)
    r=np.random.RandomState(5)
    for i in range(16): 
        a=pts[0]+(pts[4]-pts[0])*r.rand()+D*r.uniform(22,36)+O*r.uniform(0,10); m.ell('go',None,tuple(a),(1.6,1.6,5),None,0,mode=1)
WG={'fn':((-6,68,12),(-20,82,24),(-34,103,32),A(-.32,-1,.30)),'fo':((-2,68,12),(8,84,26),(24,104,40),A(.42,-1,.0)),'bn':((-4,68,12),(8,82,24),(24,103,34),A(.28,-1,.30)),'bo':((-6,68,12),(-14,84,28),(-22,104,44),A(-.4,-1,.0))}
def selenarch(view='f'):
    m=Mon(); base(m); F=camera(view,36,13)[2]
    m.ell('wh','body',(6,56,0),(17,20,17)); m.ell('wh','body',(-3,42,0),(15.6,18,15)); m.ell('in','body',(-10,54,0),(13,22,15),(0,0,-10),3)
    for z in(1,-1):
        m.ell('wh',f'l{z}',(3,28,z*9.4),(9.4,13,8.4),None,3); m.cap('wh',f'l{z}',(5,20,z*10),(9,9,z*10),5.4,3.8)
        for i in range(3): feather(m,'wh',f'lf{z}{i}',(-1+i*3,24,z*14),(-.25,-1,z*.1),13,3.6,(0,.1,z))
        for q in(-3.6,0,3.6): m.cap('go',f'f{z}{q}',(10,5,z*10+q*.5),(18,4.4,z*10+q),2.8,2.4); m.cap('cw',f'g{z}{q}',(18,5,z*10+q),(23.6,.8,z*10+q*1.1),2,.4)
        m.cap('go',f'fb{z}',(9,5,z*10),(1,3,z*10),2.6,1.6)
        wing(m,z,*WG[view+('n' if z>0 else 'o')],F)
    tn=N(A(-.30,.62,.72)); td=N(A(-1,-.5,.05)); tp=N(np.cross(tn,td))
    for i,q in enumerate((-.62,.62,-.4,.4,-.2,.2,0)):
        a=A(-14,38,0)+tp*q*9+tn*i*.5; d=N(td+tp*q); L=60-abs(q)*20; feather(m,'in' if i%2 else 'i2',f't{i}',a,d,L,5.6,tn,'te',1.7); m.ell('go',f't{i}',tuple(a+d*L*.80),(2.4,2.4,2.4),None,0,mode=1)
    scal(m,'body',[(22.4,50,0),(21.4,50,7),(21.4,50,-7),(20,43,3.6),(20,43,-3.6),(17.4,43,11),(16,36,0),(15.4,36,7.4)],'te',2.5)
    m.poly('go','moon',(23.8,61,0),(0,0,1),(-.12,1,0),crescent(8.6),1.9,1.2); m.crystal('te','gm',(22,61.4,0),(28.4,62,0),3,6,.5,.3,.9)
    m.at((8,76,0),(0,-20,0))
    for i in range(14): a=i/14*6.28; m.blade('wh',f'rf{i}',(6+5*math.cos(a),82,13*math.sin(a)),(8+12*math.cos(a),67,21*math.sin(a)),5.4,2.6,side=(-math.sin(a),0,math.cos(a)))
    m.ell('in','head',(8,91,0),(16,14,16)); 
    for z in(1,-1): m.ell('fc','head',(16.6,89,z*7),(6.8,10,8.6),None,2); m.ell('in',f'bw{z}',(18,97.6,z*8),(8,2.8,8.6),(z*-20,0,-14),1)
    for z in(1,-1):
        for i in range(4): m.blade(['wh','in','te','in'][i],f'e{z}{i}',(11-i*4,99-i*.6,z*(9+i*1.2)),(-8-i*6,121-i*7,z*(17+i*5)),4,2,side=(1,0,0))
        m.ell('go',f'e{z}0',(-8,121,z*17),(6,6,6),None,0,mode=1)
    m.crystal('bk','beak',(22.4,87,0),(30,79,0),3.8,5,.8,.3,1)
    m.poly('go','crown',(8,116,0),(0,0,1),(0,1,0),crescent(14.5,a0=.72,off=.36),2.4,2.2); m.crystal('te','gem',(17,101,0),(22,111,0),3.4,6,.5,.3,.8); m.ell('te','orb',(8,118.6,0),(4.2,4.2,4.2))
    m.stamp((23.6,90.6,8.4),["BBBB....","BBBBBBB.","BoggBBBB","BIlgBggB",".BBgggB.","...BBB.."],SO); m.stamp((25,90.6,-6.8),["...BBB","BBBBBB","BgBglB","BIBggB",".BBBB."],SO)
    m.home(); return m
if __name__=='__main__':
    o=[render(selenarch('f'),W=260,scale=.86),render(selenarch('b'),'b',W=260,scale=.86),render(nightalon(),'b',W=260)]; print([q.shape for q in o]); sheet(o,'o3.png',4)
