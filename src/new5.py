"""Verze 4.2: nejslabší poslední podoby a legendy znovu, s detaily, povrchem a pořádnou pózou"""
from new4b import *
import new3
BA=['#0e0a14','#20161e','#38282e','#544044','#7a605c','#ac9082']; LC=['#7a1804','#b83808','#e86010','#fc8c1c','#ffb838','#ffe078']; NAVY=['#0a1030','#182458','#2c4088','#4c68b8','#80a0e0','#c4dcfc']
def face(P,o,u,v): return tuple(A(*o)+N(u)*P[0]+N(v)*P[1])
def wing(m,g,o,d,s=1,up=(0,1,0),bone='rk',M=('w1','w2','w3'),claw='cw',T=None,k=1,pan=None):
    """netopýří křídlo: kost, čtyři prsty, blána se třemi pásy barvy; pan = barvy jednotlivých polí"""
    d=N(d); v=N(A(*up)-d*(A(*up)@d)); f=lambda a,b,q=0:tuple(A(*o)+d*a*s+v*b*s+np.cross(d,v)*q)
    E,Wr=(24,30),(44,62); T=T or [(66,90),(100,66),(112,30),(94,-4),(62,-22)]; B=(4,-24)
    pull=lambda p,c,t:(p[0]+(c[0]-p[0])*t,p[1]+(c[1]-p[1])*t); mid=lambda a,b:((a[0]+b[0])/2,(a[1]+b[1])/2)
    def outline(t):
        L=[(2,2),E,Wr,pull(T[1],Wr,t*.4)]
        for i in range(1,len(T)-1): L+=[pull(mid(T[i],T[i+1]),Wr,.20+t),pull(T[i+1],Wr,t*.55)]
        L+=[pull(mid(T[-1],B),Wr,.20+t),pull(B,(2,2),t)]; return [(a*s,b*s) for a,b in L]
    if pan:
        for i in range(1,len(T)): 
            a=T[i]; b=T[i+1] if i+1<len(T) else B; q=pull(mid(a,b),Wr,.18); L=[Wr,a,q,b]+([(2,2),E] if i+1==len(T) else []); m.poly(pan[(i-1)%len(pan)],g+f'p{i}',o,d,v,[(x*s,y*s) for x,y in L],1.4,.6)
    else:
        m.poly(M[0],g,o,d,v,outline(0),1.5,.7); m.poly(M[1],g,o,d,v,outline(.10),40,.3,mode=1); m.poly(M[2],g,o,d,v,outline(.34),40,.3,mode=1)
    m.chain(bone,g+'a',[f(0,0),f(*E),f(*Wr)],[5.4*k,4.2*k,3.2*k],2)
    for i,t in enumerate(T): m.chain(bone,g+f'f{i}',[f(*Wr),f(*pull(mid(Wr,t),(Wr[0]+(4 if i<2 else 2),Wr[1]+8),.12)),f(*t)],[2.6*k,2*k,.7*k],1)
    m.crystal(claw,g+'c',f(*Wr),f(Wr[0]-6,Wr[1]+15),2.8*k,6,.85); m.ell(bone,g+'a',f(*Wr),(4.2*k,)*3,None,2); return f
def horns(m,mat,L,r=4.4):
    for i,P in enumerate(L): n=9; Q=bez(P,n); m.chain(mat,f'hn{i}',Q,list(np.linspace(r,.7,len(Q))),1)
def flames(m,mat,g,p,n,h,r,sd=0,lean=(-.2,1,0),sp=1.):
    rn=np.random.RandomState(sd)
    for i in range(n): a=i/n*TAU+rn.uniform(-.3,.3); q=A(*p)+A(math.cos(a),0,math.sin(a))*r*.7*sp; e=q+N(A(*lean)+A(math.cos(a),0,math.sin(a))*.5*sp)*h*rn.uniform(.55,1.); m.chain(mat,g,[tuple(q),tuple((q*.45+e*.55)+A(rn.uniform(-2,2),0,rn.uniform(-2,2))),tuple(e)],[r*.62,r*.42,.5],2)
# ---------------------------------------------------------------- lávový drak
def vdmats(m):
    mats(m,rk=(BA,dict(pat=('scale',5.4,.17))),be=(['#6c1c08','#b04410','#e87c1c','#fcb03c','#ffdc78','#fff8c8'],dict(pat=('scale',7,.08))),fi=(['#b02c04','#ec5c0c','#ff961c','#ffcc3c','#fff090','#ffffff'],dict(w=1.6,b=.10,glow=1)),w1=(['#8c2408','#c84410','#f07420','#ffa83c','#ffd070','#fff0b0'],{}),w2=(['#4c0c18','#7c1c20','#ac3428','#cc5034','#e87c50','#f8ac80'],{}),w3=(['#200814','#3c1020','#5c1c2c','#7c2c38','#a04848','#c87468'],{}),cw=(['#54484c','#948480','#ccc0b0','#f0e8d4','#fffcf0','#ffffff'],dict(w=1.6)),ho=(['#2c1c1c','#5c4038','#947058','#c8a47c','#ecd4ac','#fff6dc'],{}),mo=['#200408','#481018','#781c20','#a83430','#d05848','#f08c70'])
def volcadrake5(back=False):
    m=Mon(); vdmats(m); s=-1 if back else 1
    # tělo
    m.ell('rk','b',(-6,42,0),(21,23,19)); m.ell('rk','b',(4,64,0),(19,18,21)); m.cap('rk','b',(-2,48,0),(4,62,0),19,18,6)
    P=[(17,30,13),(20,40,14.4),(22.4,50,15),(23,60,14.4),(22,70,12.4),(21,79,9.6)]
    for i,(x,y,w) in enumerate(P): m.ell('be',f'be{i}',(x-10,y,0),(10+i*.2,6.6,w),(0,0,10-i*4),0)
    # nohy
    for z in(1,-1):
        m.ell('rk',f'l{z}',(-6,34,z*17),(15,17,11)); m.cap('rk',f'l{z}',(2,24,z*20),(-6,11,z*21),9,6.6,4); m.cap('rk',f'l{z}',(-6,11,z*21),(6,5.4,z*21),6.6,5.6,3); m.ell('rk',f'l{z}',(9,4.6,z*21),(10,4.6,8.4),None,2)
        for q in(-4.6,0,4.6): m.crystal('cw',f'c{z}{q}',(15,4.4,z*21+q),(23.4,1.2,z*21+q*1.3),2.4,6,.8)
        m.crystal('fi',f'kn{z}',(6,34,z*25),(14,42,z*30),3.6,6,.8); m.crystal('fi',f'hl{z}',(-10,16,z*23),(-20,22,z*27),2.8,6,.8)
    # ruce
    for z in(1,-1):
        y=52 if z>0 else 66; m.ell('rk',f'a{z}',(6,72,z*20),(10,9,8)); m.cap('rk',f'a{z}',(6,72,z*22),(14,58 if z>0 else 62,z*30),7,5.8,4); m.cap('rk',f'a{z}',(14,58 if z>0 else 62,z*30),(27,y,z*25),5.8,5.2,3); m.ell('rk',f'a{z}',(31,y,z*24),(6.4,5.2,6),None,2); [m.crystal('cw',f'ac{z}{q}',(34,y+1-abs(q)*.4,z*24+q),(43,y-4,z*23+q*1.5),2.1,6,.85) for q in(-4,0,4)]; m.crystal('fi',f'el{z}',(12,58 if z>0 else 62,z*33),(4,56 if z>0 else 60,z*42),2.8,6,.8); m.rock('rk',f'pd{z}',(2,80,z*20),(11,8,9),7+z,14); m.crystal('fi',f'pa{z}',(0,84,z*22),(-6,97,z*28),4,6,.8)
    # krk a hřeben
    Nk=bez([(4,76,0),(10,96,0),(26,102,0),(36,108,0)],8); m.chain('rk','nk',Nk,[14,12.6,11.4,10.4,9.8,9.2,8.8,8.6,8.6],4)
    for i in range(7): p=Nk[i]; q=A(p[0]+9.4-i*.2,p[1]-7+i*.5,0); m.ell('be',f'nb{i}',tuple(q-A(2,0,0)),(6.6,4.6,7.4-i*.3),(0,0,30),0)
    B=[(-24,40),(-24,52),(-20,64),(-14,76),(-6,88),(4,100),(14,110)]; 
    for i,(x,y) in enumerate(B): m.crystal('fi',f'sp{i}',(x+4,y-2,0),(x-9+i*1.4,y+11-i*.2,0),4.4,6,.8)
    # ocas
    T=bez([(-18,34,0),(-46,22,s*4),(-70,16,s*12),(-88,40,s*16)],11); m.chain('rk','tl',T,[13,12,11,10,9,8,7,6.2,5.4,4.6,3.8,3]); [m.crystal('fi',f'ts{i}',tuple(T[i]+A(0,5-i*.3,0)),tuple(T[i]+A(-5,15-i*.7,0)),3.4-i*.12,6,.8) for i in range(1,10)]; flames(m,'fi','tf',tuple(T[-1]),7,26,7,4,(-.3,1,0))
    # křídla
    wing(m,'wn',(-10,78,14),(-.62*s,.10,.80),.86,k=1.05); wing(m,'wf',(-6,80,-14),(.58*s,.12,-.82),.86,k=1.0)
    # hlava
    m.at((36,108,0),(0,-10,-4)); m.ell('rk','h',(42,111,0),(13.6,10.6,12)); m.cap('rk','h',(46,109,0),(64,106,0),8.6,6.4,4); m.ell('rk','h',(66,107.6,0),(5.4,4.6,6.4),None,3); m.cap('rk','jw',(42,99,0),(60,94,0),6.4,4.4,3); m.ell('mo','mt',(54,101,0),(10,4.4,6)); m.ell('fi','mf',(50,100.6,0),(6,3,4.4),None,0); m.ell('be','jw2',(52,93.6,0),(9,3,5),None,1)
    for z in(1,-1):
        for i in range(4): m.crystal('cw',f'u{z}{i}',(50+i*4.6,102.4,z*(6.4-i*.5)),(50.6+i*4.6,97.4+(i==3)*-1.6,z*(6.2-i*.5)),1.5,5,.85)
        for i in range(3): m.crystal('cw',f'd{z}{i}',(48+i*4.6,97.4-i*.8,z*(5.4-i*.5)),(48.4+i*4.6,101.4-i*.8,z*(5.4-i*.5)),1.3,5,.85)
        m.ell('rk',f'br{z}',(48,117,z*8),(9,3.4,4),(0,0,-14),2); m.crystal('fi',f'bk{z}',(44,118,z*9),(34,126,z*13),2.6,6,.8); m.crystal('rk',f'ck{z}',(38,104,z*11),(26,100,z*20),3.8,6,.75); m.crystal('rk',f'cj{z}',(38,98,z*9),(28,91,z*16),3,6,.75); m.ell('fi',f'ns{z}',(69.4,109.6,z*3.4),(1.4,1.4,1.4),None,0)
    horns(m,'ho',[[(36,118,z*8),(20,128,z*13),(10,142,z*17),(22,154,z*20)] for z in(1,-1)],5.4); m.crystal('fi','cr',(44,120,0),(38,136,0),4,6,.75); m.crystal('fi','cr2',(36,120,0),(27,132,0),3.4,6,.75)
    m.home(); m.at((36,108,0),(0,-10,-4)); e=dict(B='#180810',y='#ffd840',W='#ffffff',r='#ff6010'); m.stamp((53,113.4,9.4),["BBB...","ByyBB.","BWyyrB",".BByyB","...BB."],e); m.stamp((55,113.4,-8),["..BB",".ByB","BWyB",".BB."],e); m.home(); return m
# ---------------------------------------------------------------- sopečný obr
def mtmats(m):
    mats(m,rk=(BA,dict(pat=('rock',15,.24,'lc',.055))),r2=(BA,dict(pat=('rock',8,.30))),lc=(LC,dict(b=-.08)),la=(['#c03004','#f06408','#ff9c20','#ffd048','#fff49c','#ffffff'],dict(w=1.7,b=.06,glow=1)),sm=(['#241c28','#40343f','#64545c','#8c7a7c','#b8a6a0','#e0d4c8'],dict(b=-.05)),as_=(['#2c2228','#4a3a40','#6c585a','#94807c','#bcaaa0','#e4d8cc'],dict(pat=('rock',6,.24))))
def magmatitan5():
    m=Mon(); mtmats(m)
    # trup nakloněný dopředu
    m.rock('rk','b',(-12,48,0),(30,26,30),3,20,j=.10); m.rock('rk','b2',(10,56,0),(24,24,31),5,20,j=.10); m.rock('rk','b3',(-26,30,0),(20,18,23),8,18,j=.10)
    # sopka na hřbetě
    lathe(m,'r2','v',[(30,66),(26,80),(19,94),(14,106)],o=(-20,0,0)); ring(m,'r2','rm',(-20,106,0),13,13,5,12,j=1.4); m.ell('la','lv',(-20,108,0),(12.4,4.4,12.4),None,0)
    for i,(a,L) in enumerate(((.35,42),(1.05,30),(-.5,34),(2.2,26),(1.7,44))): m.chain('la',f'rv{i}',[(-20+(13+t*L*.42)*math.cos(a+.18*math.sin(t*5)),108-t*L,(13+t*L*.42)*math.sin(a+.18*math.sin(t*5))) for t in np.linspace(0,1,6)],[4.2,3.8,3.4,3.2,2.8,1.8],1)
    P=bez([(-20,106,0),(-20,124,0),(-14,134,2),(-24,146,-2)],6); m.chain('la','er',P,[9,8.4,7,6,4.6,3,1.4],3)
    for i,(p,s) in enumerate((((-2,128,6),3.6),((-40,130,-6),4),((-8,142,-10),3),((-34,144,8),3.2),((4,140,-4),2.4),((-48,118,8),2.8))): m.ell('la',f'dp{i}',p,(s,s*1.4,s),(0,0,(p[0]+20)*-1.4),0)
    for i,(p,s) in enumerate((((-42,120,-10),11),((-54,130,-6),13),((-46,144,-10),12),((-66,142,-8),10),((-8,124,-18),9))): m.ell('sm',f'sm{i}',p,(s*1.2,s,s))
    # nohy vzadu, ruce vpředu opřené o zem
    for z in(1,-1):
        m.rock('rk',f'l{z}',(-26,18,z*25),(15,17,13),11+z,16,j=.1); m.rock('r2',f'f{z}',(-18,6,z*27),(17,7,12),14+z,14); [m.crystal('la',f'ft{z}{q}',(-6,5,z*27+q),(2,2,z*27+q*1.3),3,6,.7) for q in(-6,0,6)]
        fw=(34,12) if z>0 else (44,30); m.rock('rk',f's{z}',(8,72,z*35),(19,17,17),20+z,18,j=.1); m.cap('rk',f'a{z}',(12,66,z*39),(20,40 if z>0 else 48,z*46),13,12,4); m.rock('rk',f'fa{z}',(26,30 if z>0 else 42,z*46),(16,19,15),24+z,18,j=.1); m.rock('r2',f'h{z}',(fw[0],fw[1],z*44),(18,13.4,17),30+z,18,j=.1)
        [m.rock('r2',f'kn{z}{i}',(fw[0]+13,fw[1]-1-(i%2)*2,z*44-12+i*8),(7,8,4.8),40+i,12) for i in range(4)]; [m.ell('la',f'kg{z}{i}',(fw[0]+15,fw[1]+5,z*44-8+i*8),(4,2,1.5),None,0) for i in range(3)]
        for i in range(3): m.crystal('la',f'sc{z}{i}',(2-i*7,84-i,z*(36+i*2)),(-4-i*10,104-i*5,z*(44+i*3)),5-i*.5,6,.8)
        m.ell('la',f'el{z}',(12,46,z*58),(4,8,3),(0,0,20),0) if z>0 else None
    # hlava nízko mezi rameny
    m.at((30,66,0),(0,-8,0)); m.rock('r2','hd',(36,68,0),(17,17,18),50,20,j=.09); m.rock('r2','jw',(42,54,0),(15,9,15),53,16,j=.08); m.rock('r2','bw',(45,75,0),(10,6,17),56,14,j=.1); m.ell('la','mo',(51,58.6,0),(7,4.6,10.6)); [m.rock('r2',f'th{i}',(56.4,55.6 if i%2 else 61.4,-8.4+i*4.2),(2.6,3.4,2.2),60+i,10) for i in range(5)]
    for z in(1,-1): m.crystal('r2',f'hn{z}',(30,80,z*13),(38,100,z*23),6.4,6,.75); m.crystal('la',f'ht{z}',(36.4,95,z*20.6),(38.4,101,z*23.4),2.4,6,.7); m.ell('la',f'ey{z}',(53,69.4,z*8),(3,2.6,4.6),(z*-14,0,0),0)
    m.crystal('la','cr',(38,82,0),(36,96,0),5,6,.7); m.home()
    m.stamp((56,70,10),["W."],dict(W='#ffffff')); return m
M5=dict(volcadrake=(102,volcadrake5,.80,44,1),magmatitan=(123,magmatitan5,.84,42,0))
def go5(k,v):
    i,f,a,yw,bk=M5[k][:5]; mo=f(True) if bk and v=='b' else f(); return render(mo,v,scale=a,yaw=yw,W=420,H=280,lines=1.7)
def run5(argv):
    from multiprocessing import Pool; sv='save' in argv; ks=[k for k in argv if k in M5] or list(M5)
    with Pool(2) as p: r=p.starmap(go5,[(k,v) for k in ks for v in 'fb'],chunksize=1)
    print([(k,v,i.shape[:2],'VELKÉ' if i.shape[0]>136 or i.shape[1]>232 else '') for (k,v),i in zip([(k,v) for k in ks for v in 'fb'],r)])
    if sv:
        o=dict(np.load('/home/claude/m3/src/over.npz'))
        for (k,v),i in zip([(k,v) for k in ks for v in 'fb'],r):
            if v=='b': i=i[:min(round(i.shape[0]*.86),134)]
            c=np.zeros((136,232,4),np.uint8); i=i[-136:]; x=(232-i.shape[1])//2; c[136-i.shape[0]:,x:x+i.shape[1]]=i; o[f"{M5[k][0]}_{'fb'.index(v)}"]=c
        np.savez('/home/claude/m3/src/over.npz',**o)
    print(sheet(r,'/home/claude/m3/t/new5.png',3))
if __name__=='__main__': run5(sys.argv[1:])
