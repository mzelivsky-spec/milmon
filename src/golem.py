from kit import *
SN=dict(B='#06140c',I='#ffffff',g='#50f0a0',l='#c0ffe0',d='#18a060')
def base(m):
    m.mat('st',['#1e1a18','#453e38','#6c6458','#948a78','#bcb29a','#e2dcc6'],t=(.17,.32,.49,.67,.86))
    m.mat('s2',['#1a1716','#38322e','#58514a','#7c7466','#a09784','#c8c0aa'],t=(.17,.32,.49,.67,.86))
    m.mat('dk',['#0e0e10','#201e20','#343032','#4c4646','#686060','#8c8480'],t=(.17,.32,.49,.67,.86))
    m.mat('gl',['#0c5030','#14985c','#28cc80','#48f0a0','#8cffc8','#dcfff0'],w=1.9,t=(.02,.05,.14,.42,.80),glow=2)
    m.mat('cr',['#063c38','#0c7864','#18b88c','#50ecb4','#a8ffdc','#f0fff8'],w=1.4,t=(.13,.27,.43,.60,.80),glow=1)
    m.mat('gr',['#10300c','#245c18','#3f8c24','#68b838','#98dc58','#d0f890'],t=(.17,.31,.47,.64,.83))
    m.mat('g2',['#0c2810','#184c1c','#2c7428','#4ca03c','#7cc858','#b8ec8c'],t=(.17,.31,.47,.64,.83))
    m.mat('go',['#4c3008','#8c6414','#c89c28','#f0cc48','#fcec88','#fffcd8'],w=1.5,t=(.16,.32,.50,.70,.90))
    m.mat('sn',['#5c7090','#98b0cc','#c4d8ea','#e4f0fa','#f8fcff','#ffffff'],t=(.14,.26,.40,.56,.74))
    m.mat('wa',['#1c5c94','#3890cc','#68c0ec','#a0e0fc','#d8f6ff','#ffffff'],t=(.06,.14,.28,.45,.65),glow=2)
    m.mat('wd',['#24140c','#4c2c18','#744828','#9c6c40','#c49464','#e4c094'])
def rune(m,g,o,u,v,s,mat='gl',t=1.2,kind=0):
    u=N(u); v=N(np.asarray(v,float)-u*(N(u)@np.asarray(v,float))); o=np.asarray(o,float)
    def seg(a,b,w=.62):
        a=o+u*a[0]*s+v*a[1]*s; b=o+u*b[0]*s+v*b[1]*s; m.cap(mat,g,a,b,w*s*.62+.75,None,0,mode=1)
    K=[[((0,3),(3,0)),((3,0),(0,-3)),((0,-3),(-3,0)),((-3,0),(0,3)),((0,5.4),(0,3)),((0,-3),(0,-5.4)),((0,0),(0,.1))],[((-2,3),(2,3)),((2,3),(-1,0)),((-1,0),(2,-3))],[((0,4),(0,-4)),((0,1),(2.6,3)),((0,-1),(-2.6,-3))],[((-2,-3),(-2,3)),((-2,3),(2,3)),((2,3),(2,-1)),((2,-1),(0,-1))]][kind%4]
    for a,b in K: seg(a,b)
def crack(m,g,p,d,n,rn,mat='dk',L=5):
    p=np.asarray(p,float); d=N(d)
    for i in range(n):
        q=p+(d+rn.uniform(-.7,.7,3))*L; m.cap(mat,g,p,q,.75,.5,0,mode=1); p=q
def tree(m,g,p,h,sd=0):
    p=np.asarray(p,float); m.cap('wd',g+'t',p,p+A(0,h*.4,0),1.3,1)
    for i in range(3): m.cap('g2' if i%2 else 'gr',g,p+A(0,h*(.26+.24*i),0),p+A(0,h*(.62+.2*i),0),h*(.27-.065*i),.5,0)
YAW=60
def genesilith(view='f'):
    m=Mon(); base(m); R,U,F=camera(view,YAW,13); fr=view=='f'; rn=np.random.RandomState(3)
    # hruď
    m.rock('st','ch',(2,86,0),(23,20,34),1,16,.1); m.rock('s2','ch2',(0,70,0),(19,12,25),2,16,.1); m.rock('dk','ab',(0,58,0),(12,9,15),5,14,.1)
    m.crystal('cr','core',(24,86,0),(36,86,0),9.6,6,.5,.52,.8); m.poly('go','cring',(23.6,86,0),(0,0,1),(0,1,0),[(13.4*math.cos(t),13.4*math.sin(t)) for t in np.linspace(0,2*math.pi,9)[:-1]],2.6,2)
    for z in(1,-1):
        m.rock('st',f'pc{z}',(15,95,z*17),(11,10,14),7+z,14,.1,(z*14,0,-10)); m.rock('s2',f'rb{z}',(13,74,z*14),(9,7,11),9+z,14,.1,(z*-10,0,6)); rune(m,f'pc{z}',(26,95,z*19),(0,0,1),(0,1,0),1.15,kind=1 if z>0 else 2); rune(m,f'rb{z}',(22,74,z*15),(0,0,1),(0,1,0),.8,kind=3)
        for y in(64,58,52): m.ell('gl','ab',(11,y,z*6.6),(6,1.2,4),None,0,mode=1)
    for g,p,r in (('ch',(4,107,0),(26,7,36)),('pc1',(12,107,19),(13,5.4,14)),('pc-1',(12,107,-19),(13,5.4,14)),('ch',(-22,96,8),(8,10,14)),('ch',(-22,80,-14),(8,7,9))): m.ell('gr',g,p,r,None,0,mode=1)
    for i in range(5): crack(m,'ch',(25,96-i*6,(-1)**i*rn.uniform(12,26)),(0,-1,(-1)**i*.4),3,rn); crack(m,'ch',(-20,100-i*7,rn.uniform(-26,26)),(0,-1,.3),4,rn)
    for i,(y,z_,L,r_) in enumerate(((104,0,26,6),(96,12,18,4.6),(95,-12,18,4.6),(84,3,20,5),(76,-8,14,4),(74,11,13,3.8))): m.crystal('cr',f'bc{i}',(-15,y,z_),(-20-L*.75,y+L*.62,z_*1.35),r_,6,.45,.3+i,.85)
    rune(m,'ch',(-21,86,0),(0,0,1),(0,1,0),2.2,kind=0)
    # spodek: převrácená hora s krystaly
    for i,(x,y,z,r) in enumerate(((0,44,0,(19,9,23)),(8,37,10,(10,10,10)),(8,36,-11,(10,11,10)),(-9,37,8,(10,10,10)),(-9,37,-9,(10,10,10)),(0,31,0,(12,11,13)))): m.rock(['st','s2','s2','st','s2','dk'][i],f'lo{i}',(x,y,z),r,20+i,15,.0)
    for i,(x,z,L,r_) in enumerate(((0,0,34,8.6),(9,9,22,5.4),(9,-10,20,5),(-9,8,18,5),(-8,-9,20,5),(14,0,16,4.2))): m.crystal('cr',f'lk{i}',(x,32,z),(x*1.2,32-L,z*1.2),r_,6,.55,.3+i*.7,.9)
    rune(m,'lo0',(19,45,0),(0,0,1),(0,1,0),.95,kind=0)
    for z in(1,-1): rune(m,'lo0',(17,45,z*12),(0,0,1),(0,1,0),.7,kind=2)
    # ramena = hory
    for z in(1,-1):
        near=(z>0)
        m.rock('st',f'sh{z}',(-2,104,z*49),(21,16,19),31+z,18,.0); m.rock('s2',f'shb{z}',(2,92,z*52),(17,11,16),33+z,16,.0)
        for i,(x,h,dz,r) in enumerate(((-6,46,2,13.6),(-17,33,-7,9.6),(-13,28,12,8.4))):
            a=A(x,106,z*(49+dz)); b=a+A(-2,h,z*3); m.crystal(['st','s2','s2','st','s2'][i],f'mt{z}{i}',a,b,r,5+i%3,.86,.4+i*.9,1)
            if i<3: k=h*.62; m.ell('sn',f'mt{z}{i}',tuple(b),(k*.55,k*.62,k*.55),None,0,mode=1)
        for i,(tx,tz,th) in enumerate(((12,-11,17),(15,-3,21),(13,6,18),(9,14,20),(2,18,17),(17,2,13),(6,10,23),(8,-14,15),(-4,-17,17),(-12,19,15),(-20,4,16),(-19,-8,14))): tree(m,f'tr{z}{i}',(tx-2,112-.10*(tx*tx+tz*tz)**.5*2,z*(49+tz)),th)
        m.ell('gr',f'sh{z}',(-2,121,z*49),(25,15,23),None,0,mode=1); m.ell('g2',f'sh{z}',(8,112,z*56),(9,8,8),None,0,mode=1)
        rune(m,f'sh{z}',(18,102,z*50),(0,0,1),(0,1,0),1.5,kind=0)
        m.crystal('cr',f'sc{z}',(2,104,z*64),(4,124,z*80),6,6,.5,.4,.85); m.crystal('cr',f'sd{z}',(10,100,z*63),(16,114,z*75),4.2,6,.5,.9,.85)
        # paže: vznášející se bloky a obří pěst
        ex=(8,62) if near else (8,62); m.ell('gl',f'jo{z}',(4,82,z*(ex[1]-3)),(6.4,6.4,6.4)); m.rock('s2',f'ua{z}',(6,74,z*ex[1]),(10,11,10),41+z,15,.1,(0,0,8)); m.ell('gl',f'jp{z}',(9,62,z*(ex[1]+1)),(6,6,6))
        fc=A(17,44,z*(ex[1]+3)); m.rock('st',f'fa{z}',tuple(fc),(15,17,15.6),43+z,18,.1,(0,0,16)); m.rock('s2',f'fb{z}',tuple(fc+A(-6,12,0)),(12,6,16.6),45+z,15,.1,(0,0,16)); m.poly('go',f'fg{z}',tuple(fc+A(3.4,-11.6,0)),(0,0,1),(1,.28,0),[(16*math.cos(t),15*math.sin(t)) for t in np.linspace(0,2*math.pi,9)[:-1]],2.6,1.6); rune(m,f'fa{z}',tuple(fc+A(15,3,0)),(0,0,1),(-.25,1,0),1.35,kind=0 if near else 3)
        crack(m,f'fa{z}',tuple(fc+A(15,12,-6)),(0,-1,.5),4,rn); crack(m,f'fa{z}',tuple(fc+A(4,14,z*15)),(0,-1,0),5,rn); m.ell('gr',f'fb{z}',tuple(fc+A(-6,17,0)),(12,4.6,17),None,0,mode=1); rune(m,f'fa{z}',tuple(fc+A(0,0,z*15.6)),(1,0,0),(0,1,0),1.3,kind=1); m.crystal('cr',f'el{z}',tuple(fc+A(-12,8,z*4)),tuple(fc+A(-27,24,z*9)),6,6,.6,.3,.9)
        H=fc+A(6,-24,0); m.rock('dk',f'hd{z}',tuple(H),(12,10.5,13.6),47+z,16,.1,(0,0,14))
        for q in range(4):
            dz=(q-1.5)*7; m.rock('st',f'fn{z}{q}',tuple(H+A(10,-1,dz)),(6.6,6,3.8),51+q,14,.1,(0,0,-10)); m.rock('s2',f'fo{z}{q}',tuple(H+A(11,-9.6,dz)),(5,6,3.6),56+q,14,.1,(0,0,12)); m.ell('gl',f'fn{z}{q}',tuple(H+A(15,2,dz)),(2.4,1.6,1.6),None,0,mode=1)
        m.rock('st',f'th{z}',tuple(H+A(4,-3,-z*15.6)),(7,5,4.6),60+z,14,.1,(0,0,-24))
        # vodopád z ramene
        W=A(16,96,z*36); m.cap('wa',f'wf{z}',W,W+A(5,-7,0),3.2,3.2); m.chain('wa',f'wf{z}',[W+A(5,-7,0),W+A(7,-30,0),W+A(7,-54,0)],[3.2,2.6,1],1)
    # hlava a koruna z monolitů
    m.at((8,110,0),(0,-6,0))
    m.rock('dk','nk',(8,107,0),(9,8,10),70,14,.1); m.rock('st','hd',(14,118,0),(13,13,12.6),71,17,.1); m.rock('s2','hj',(19,110,0),(9.4,6,9.6),72,15,.1,(0,0,-6)); m.rock('st','hb',(20,125,0),(9.6,4.6,13),73,15,.1,(0,0,-16))
    m.ell('dk','hd',(27,118.4,0),(4,5,12),None,0,mode=1); m.ell('gr','hb',(17,130.4,0),(12,3.4,14),None,0,mode=1)
    for z in(1,-1): m.ell('gl',f'ey{z}',(26.6,118.8,z*5.4),(2.4,2.1,4.4),(z*-26,0,0)); m.cap('gl','hd',(27,112.6,z*3),(27,110.4,z*8),1.1,.8,0,mode=1)
    m.crystal('cr','fg',(27,125,0),(32,139,0),4.6,6,.55,.3,.9)
    for z in(1,-1): m.rock('s2',f'ck{z}',(19,116,z*11),(7.6,8,4),75+z,14,.1,(0,0,10)); m.crystal('go',f'hn{z}',(12,126,z*10),(6,146,z*21),4.2,5,.75,.4,1)
    for i,(x,z,h) in enumerate(((2,0,37),(4,9,28),(4,-9,28))): m.crystal('st',f'kr{i}',(x,122,z),(x-4,122+h,z*1.35),5.6,5,.40,.4+i,.95); rune(m,f'kr{i}',(x+4,122+h*.52,z*1.2),(0,0,1),(-.1,1,0),.72,kind=i)
    m.home()
    # obíhající runové stély na světelném prstenci
    ring=lambda a,k=1: A(0,70,0)+R*math.cos(a)*128*k+F*math.sin(a)*60*k+U*(math.sin(a)*-13)
    for i in range(48):
        a,b_=i/48*6.283,(i+1)/48*6.283
        if math.sin(a)>-.05 and abs(math.cos(a))<.86: continue
        m.cap('gl',f'rg{i}',ring(a),ring(b_),1.0,1.0)
        if i%2: m.cap('go',f'rh{i}',ring(a,.93),ring(b_,.93),.8,.8)
    for i in range(10):
        a=i/10*6.283+.32; c=ring(a)
        if math.sin(a)>.1 and abs(math.cos(a))<.72: continue
        m.rock('st' if i%2 else 's2',f'or{i}',tuple(c),(4.8,10,5.6),80+i,14,.1,(0,-36 if fr else 36,8*math.sin(i*2.1))); rune(m,f'or{i}',tuple(c+F*5),R,U,1.15,kind=i)
    for i,(x,y) in enumerate(((-92,120),(-112,40),(112,34),(98,122),(-66,146))): k=[1.5,.9,1.3,1.1,.8][i]; m.rock('st',f'db{i}',tuple(R*x+U*y),(4*k,5.4*k,3.6*k),100+i,12,.0,(0,20*i,25*i))
    return m
if __name__=='__main__':
    import time,sys; t=time.time(); ss=int(sys.argv[1]) if len(sys.argv)>1 else 3; f=render(genesilith('f'),W=360,H=250,scale=.80,SS=ss,yaw=YAW); print(f.shape,time.time()-t); b=render(genesilith('b'),'b',W=360,H=250,scale=.80,SS=ss,yaw=YAW); print(b.shape,time.time()-t); sheet([f,b],'o5.png',4)
