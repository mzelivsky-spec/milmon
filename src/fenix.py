from kit import *
from owl import feather
SN=dict(B='#12060c',I='#ffffff',y='#ffe068',o='#f08018',r='#d03010',v='#c060ff')
def base(m):
    m.mat('ob',['#0c0812','#1e1626','#32263c','#4c3c58','#746080','#b0a0c0'],t=(.17,.31,.47,.64,.83))   # obsidián
    m.mat('o2',['#0c0812','#181020','#281c32','#3c2c48','#5c486c','#9080a4'],t=(.17,.31,.47,.64,.83))
    m.mat('fl',['#8a1c08','#d8480c','#f88018','#ffb42c','#ffdc58','#fff2a8'],t=(.15,.31,.50,.72,.95),glow=2)
    m.mat('fr',['#5c0c0c','#a81c0c','#e03c10','#f86418','#ff9430','#ffb850'],t=(.15,.32,.52,.74,.95),glow=2)
    m.mat('fw',['#c8580c','#f08c18','#ffb838','#ffd860','#fff0a0','#fffce0'],t=(.13,.28,.46,.70,.95),glow=3)
    m.mat('vi',['#240848','#48108c','#7420c4','#a440ec','#d078ff','#f4c8ff'],t=(.17,.36,.56,.78,.97),glow=2)
    m.mat('v2',['#1c0638','#380c70','#5c18a4','#8830d4','#b860f4','#e4b0ff'],t=(.17,.36,.56,.78,.97),glow=2)
    m.mat('go',['#5c2c08','#a0600f','#dc9c1c','#fcd038','#fff080','#fffde0'],w=1.5,t=(.16,.32,.50,.70,.90))
    m.mat('bk',['#040208','#08040c','#0c0814','#140c1e','#1e142c','#2c2040'],w=1.2)
    m.mat('ru',['#5c0810','#a81420','#e83030','#ff7058','#ffb898','#fff0e0'],w=1.6,b=.1)
def flame(m,mat,g,a,d,L,w,F,cur=0,t=1.8):
    d=N(d); side=np.cross(F,d); m.blade(mat,g,a,np.asarray(a,float)+d*L,w,t,side=side,curve=cur,sharp=1.3)
def fwing(m,z,S,E,Wr,D,F,lens,mats,n=(9,8),w=6.2,tips='fr',tag='w',dark=True,root='fw'):
    S,E,Wr=[A(p[0],p[1],p[2]*z) for p in (S,E,Wr)]; O=N(Wr-S); D=N(D); D=N(D-O*(O@D)); nn=N(np.cross(O,D)); nn=nn if nn@F>0 else -nn; g=f'{tag}{z}'
    for i in range(n[0]):
        q=i/(n[0]-1); d=O*math.cos(q*1.40-.02)+D*math.sin(q*1.40-.02); a=Wr+(E-Wr)*q*.36; L=lens[0]*(1-.045*abs(i-1.6)**1.25*.6)
        feather(m,mats[i%2],f'{g}p{i}',a+nn*(-1.2+.22*i),d,L,w,nn,tips,1.4,curve=2.5*(1 if i<3 else 0)*z*0); (root and m.ell(root,f'{g}p{i}',tuple(a+d*L*.40),(L*(.17 if i%2 else .10),L*.2,L*.2),None,0,mode=1))
    k=Wr+(E-Wr)*.36
    for i in range(n[1]):
        q=i/(n[1]-1); a=k+(E-k)*min(1,q*1.9) if q<.53 else E+(S-E)*(q-.53)/.47; d=O*(.14-.16*q)+D; L=lens[1]*(1-.16*q); feather(m,mats[(i+1)%2],f'{g}s{i}',a+nn*(.6-.12*i),d,L,w,nn,tips,1.4); (root and m.ell(root,f'{g}s{i}',tuple(a+d*L*.52),(L*(.10 if i%2 else .17),L*.2,L*.2),None,0,mode=1))
    if dark:
        m.chain('ob',f'{g}arm',[S,E,Wr],[7.4,6,4.4],2); pts=[Wr,Wr*.5+E*.5,E,E*.5+S*.5,S]
        for ly,(mt,L_,off,wd) in enumerate((('ob',lens[2],2.2,5),('o2',lens[2]*.64,3.6,4.6),('ob',lens[2]*.36,4.8,4))):
            for i in range(11):
                q=i/10*4; k=min(3,int(q)); a=pts[k]+(pts[k+1]-pts[k])*(q-k); th=1.15*(1-min(1,i/4.5)); d=O*math.sin(th)+D*math.cos(th)
                for sg in((1,-1) if ly<2 else (1,)): feather(m,mt if i%2 else ('o2' if mt=='ob' else 'ob'),f'{g}c{ly}{i}{sg}',a+nn*sg*off,d,L_*(1-.03*i),wd,nn,None,1.2)
        # zlaté kloubní kování + dráp
        m.ell('go',f'{g}j',tuple(E+nn*4),(5.4,5.4,5.4)); m.ell('ru',f'{g}j2',tuple(E+nn*8),(2.6,2.6,2.6)); m.crystal('go',f'{g}k',Wr-O*2,Wr+O*11-D*7,3.4,5,.8,.3,1)
def star(R,r,n): return [((R if i%2==0 else r)*math.cos(math.pi*i/n+math.pi/2),(R if i%2==0 else r)*math.sin(math.pi*i/n+math.pi/2)) for i in range(2*n)]
WG={'fn':((-6,66,12),(-28,80,25),(-56,96,38),A(-.30,-1,.30)),'fo':((-2,66,12),(14,82,28),(40,98,46),A(.42,-1,.0)),'bn':((-4,66,12),(14,80,26),(42,96,40),A(.28,-1,.30)),'bo':((-6,66,12),(-22,82,30),(-38,98,50),A(-.4,-1,.0))}
WL={'fn':((-8,46,11),(-26,46,24),(-48,50,36),A(-.1,-1,.2)),'fo':((-2,46,11),(14,46,26),(34,50,44),A(.3,-1,0)),'bn':((-6,46,11),(10,46,26),(32,50,38),A(.2,-1,.2)),'bo':((-8,46,11),(-20,46,28),(-34,50,48),A(-.3,-1,0))}
def noctisol(view='f'):
    m=Mon(); base(m); R,U,F=camera(view,36,13); back=view=='b'
    C=(A(-6,105,0) if not back else A(20,105,0))-F*28
    m.poly('fl','cor',tuple(C-F*2),R,U,star(42,27,12),1.6,6); m.poly('fw','cor2',tuple(C-F*.8),R,U,star(34,27,20),1.6,5); m.ell('bk','ecl',tuple(C+F*2),(22.6,22.6,22.6)); m.poly('go','ring',tuple(C+F*.6),R,U,[(26*math.cos(t),26*math.sin(t)) for t in np.linspace(0,2*math.pi,33)[:-1]],2.4,2.4)
    # tělo + peří na hrudi
    m.ell('ob','body',(4,52,0),(17,20,16.6)); m.ell('ob','body',(-3,38,0),(15,16,14.4)); m.ell('ob','body',(10,64,0),(13,14,13),(0,0,-20),6)
    fw=A(1,0,0)
    for r,(y,x,w,n) in enumerate(((36,12.5,10,4),(43,16,12.5,5),(50,19,14,5),(57,20,14.4,6),(64,20,13.4,5))):
        for i in range(n):
            t=((i+.5*(r%2))/(n-1+.5*(r%2))-.5)*2.3; p=A(x*math.cos(t)*.96+1,y,w*math.sin(t)); m.blade('fl' if abs(t)<.62 else ('ob' if (i+r)%2 else 'o2'),f'ch{r}{i}',p,p+A(math.cos(t)*2.6,-11,math.sin(t)*2.4),4.6,2,side=(-math.sin(t),0,math.cos(t)))
    for z in(1,-1):
        m.ell('ob',f'l{z}',(3,27,z*9.6),(10,13,9),None,3); m.cap('go',f'l{z}',(6,20,z*10.6),(10,10,z*10.8),4.8,3.4)
        for i in range(4): flame(m,['fl','fr'][i%2],f'lf{z}{i}',(-2+i*3.4,24,z*(15.4-i*.4)),(-.45+i*.14,-1,z*.16),14,4,A(0,.1,z))
        for q in(-4.4,0,4.4): m.cap('go',f'f{z}{q}',(10,7,z*10.8+q*.5),(19,4.6,z*10.8+q),3.1,2.6); m.crystal('ob',f'g{z}{q}',(17.6,5.6,z*10.8+q),(27,.6,z*10.8+q*1.15),2.7,5,.8,.3,1)
        m.cap('go',f'fb{z}',(9,6,z*10.8),(0,3.6,z*10.8),2.8,1.6); m.crystal('ob',f'gb{z}',(1,4,z*10.8),(-7,.8,z*10.8),2.4,5,.8,.3,1)
        fwing(m,z,*WL[view+('n' if z>0 else 'o')],F,(50,36,0),('vi','v2'),(8,7),5.8,'fl','x',False,None)
        fwing(m,z,*WG[view+('n' if z>0 else 'o')],F,(70,54,27),('fl','fr'),(10,9),6.6,'fr')
    for i in range(14): a=i/14*6.283; flame(m,['go','fl'][i%2],f'rf{i}',(10+6*math.cos(a),73,12.4*math.sin(a)),(.40*math.cos(a)+.12,-1,.55*math.sin(a)),14,4.6,A(math.cos(a),.2,math.sin(a)))
    m.poly('go','sun',(24.6,61,0),(0,0,1),(-.16,1,0),star(11.5,7,8),2.4,2.4); m.ell('ru','gem',(26.6,61.4,0),(3.4,5,5))
    # ocas zatmění
    tn=N(F*.8+A(0,.5,0)); td=N(A(-1,-.12 if back else -.26,0)); tp=N(np.cross(tn,td))
    for i,q in enumerate((-.52,.52,-.26,.26,0)):
        a=A(-12,34,0)+tp*q*9+tn*i*.6; d=N(td+tp*q*.9); P=bez([a,a+d*30+tp*q*10,a+d*(54 if back else 66)+tp*q*4,a+d*(74 if back else 92)+tp*(q*26)+A(0,8,0)],9); m.chain(['fr','fl','fr','fl','fl'][i],f'tl{i}',P,[5.4,5.8,5.6,5.2,4.6,4,3.2,2.6,1.9,1.1],1)
        for k in range(1,8):
            for sg in(1,-1): m.blade(['fl','fr'][(k+i)%2],f'tb{i}{k}{sg}',P[k],P[k]+N(d*.9+tp*sg*.75)*(11-k*.6),3,1.3,side=np.cross(tn,N(d*.9+tp*sg*.75)))
        e=P[6]+tn*4; m.ell('go',f'te{i}',tuple(e),(5.8,5.8,5.8)); m.ell('bk',f'tf{i}',tuple(e+tn*3.2),(4.3,4.3,4.3)); m.ell('vi',f'tg{i}',tuple(e+tn*6.4),(1.9,1.9,1.9))
    # hlava
    m.at((10,74,0),(0,-24,0))
    m.cap('ob','head',(10,70,0),(14,84,0),12,11,5); m.ell('ob','head',(16,91,0),(15,13,13)); m.ell('ob','head',(23,88.6,0),(11,9.4,10),None,4)
    m.crystal('go','beak',(27,89,0),(47,78.6,0),6.4,6,.82,.5,1); m.crystal('go','jaw',(27,82.6,0),(39,76.6,0),4.2,5,.8,.3,1)
    if not back: m.poly('go','mask',(30.4,97.4,0),(0,0,1),(-.62,1,0),[(-10,1),(-7,9),(-3.4,7),(0,18),(3.4,7),(7,9),(10,1),(5,-1),(0,-7),(-5,-1)],1.9,1.8); m.ell('ru','mg',(29.6,101.6,0),(2.8,4,3))
    for z in(1,-1):
        if not back: m.crystal('go',f'br{z}',(33,93.4,z*4.6),(19,99,z*12.6),2.8,5,.7,.3,1)
        for i,(a_,L,mt) in enumerate(((.02,30,'fl'),(.40,28,'fr'),(.80,25,'fl'),(1.2,21,'fr'),(1.6,17,'fl'))): flame(m,mt,f'cr{z}{i}',(12-i*1.8,100-i*5,z*(5+i*1.6)),(-math.sin(a_+.5),math.cos(a_+.5),z*(.22+i*.05)),L,5,F)
    if back:
        for i,(x,y) in enumerate(((5,98),(2,90),(-.4,82),(-1.6,74))):
            for z in(1,-1): flame(m,'fr',f'nz{z}',(x+2,y+3,z*4),(-.42,-.62,z*.62),17,5,F)
            flame(m,('fw','fl')[i%2],'nk',(x,y+5,0),(-.42,-1,0),16,6.4,F)
    flame(m,'fw','crm',(12,101,0),(-.46,1,0),32,5.4,F)
    m.stamp((31,91,9),["....BBBBB",".BBBBBBBB","BBByIIyB.",".BoyIyB..","..BBBB..."],SN); m.stamp((32.6,91,-7.2),["BBBB...","BBBBBBB",".ByIIBB",".BoyB..","..BB..."],SN)
    m.home(); return m
if __name__=='__main__':
    import time,sys; t=time.time(); ss=int(sys.argv[1]) if len(sys.argv)>1 else 3; f=render(noctisol('f'),W=300,H=200,scale=.86,SS=ss); print(f.shape,time.time()-t); b=render(noctisol('b'),'b',W=300,H=200,scale=.86,SS=ss); print(b.shape,time.time()-t); sheet([f,b],'o4.png',4)
