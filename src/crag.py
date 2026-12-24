"""24. 12.: prostřední podoba kamenné řady, vlastní návrh: dráček bydlící v geodě jako rak poustevník"""
from new6 import *
RK=['#261f22','#545154','#7c7162','#9b9175','#aaaa95','#b4b3a2']; RD=['#160f1e','#342d2a','#545154','#5d5c60','#888795','#aaaa95']
AM=['#734520','#b87a34','#e8a044','#f8cc78','#fdeebc','#ffffff']; PU=['#2b1844','#4c2a84','#7a48b8','#a878e0','#d4b4f8','#f8ecff']; MS=['#2a3324','#46543e','#46543e','#5a775d','#5a775d','#6c8a6c']
BK=[0]
def cm(m):
    mats(m,sk=(RK,{}),hk=(RK,dict(b=.05)),rk=(RK,{}),rd=(RD,{}),rh=(RK[:5]+['#d1c2c6'],dict(b=.12)),am=(AM,dict(gloss=.93,w=1.2)),pu=(PU,dict(gloss=.93,w=1.2)),ms=(MS,{}),ab=(['#5e3a1c','#9c6a34','#d09a54','#eccb8c','#faecc8','#ffffff'],dict(w=1.2)),pb=(['#1a0e30','#2b1844','#44286e','#5e3c94','#7e58b8','#a884d8'],dict(w=1.1)),lb=(['#4a3c54','#7c6c88','#a898b4','#ccc0d4','#e8e0ee','#ffffff'],{}),
        no=(['#0a0810','#160f1e','#261f22','#3a3034','#544a4e','#786c70'],{}),mo_=(['#200c14','#3c1420','#64202c','#90343c','#b85450','#d87c70'],{}),la=(['#c07018','#f09c28','#ffc850','#ffe48c','#fff6cc','#ffffff'],dict(w=1.6,b=.2,glow=1)),wh=(['#6c6458','#a49c88','#d0c8b0','#ece6d2','#fbf8ec','#ffffff'],{}))
    pat(m,sk=('rock',15,.18,None,.075),hk=('rock',9,.08,None,.04),rk=('rock',10,.14,None,.06),rh=('rock',8,.10,None,.05),rd=('rock',8,.10,None,.05)); return m
EK=dict(K='#160f1e',Y='#ffc040',W='#fff6cc')
def balvan(m,g,c,r,seed,mat='rk',n=15,j=.14,rot=(0,0,0)): m.rock(mat,g,c,r,seed,n,j=j,rot=rot)
def trs(m,g,c,d,L,r,mat,n=5,seed=0,sp=.55):
    """trs krystalů kolem směru d"""
    rn=np.random.RandomState(seed); d=N(A(*d)); u=N(np.cross(d,(0,0,1) if abs(d[2])<.8 else (1,0,0))); w=np.cross(d,u)
    for i in range(n):
        a=TAU*i/max(1,n-1)+rn.uniform(-.3,.3); q=0 if i==0 else sp*rn.uniform(.75,1.2); e=N(d+(u*math.cos(a)+w*math.sin(a))*q); l=L*(1 if i==0 else rn.uniform(.5,.78)); m.crystal(mat,f'{g}{i}',tuple(A(*c)-e*3),tuple(A(*c)+e*l),r*(1 if i==0 else rn.uniform(.62,.85)),6,.42,tw=rn.uniform(0,1))
def hlava(m,p,rot,s):
    """dračí hlava z osekaného kamene: roh z jantaru, dva růžky dozadu, zlaté oči"""
    m.at(p,rot); f=lambda x,y,z:(p[0]+x*s,p[1]+y*s,p[2]+z*s); ro=lambda mt,g,x,y,z,a,b,c,sd,n=15:m.rock(mt,g,f(x,y,z),(a*s,b*s,c*s),sd,n,j=.12)
    ro('hk','hd',0,0,0,14.5,13,13.5,3,18); ro('hk','hs',15,-3.2,0,14,7.4,8.8,8,16); ro('hk','hq',25,-3.6,0,7,6,7.4,9,14); ro('rh','hb',7,7.4,0,9,4.6,10.4,5)          # lebka, čenich, čelo
    ro('hk','jw',9,-16,0,15,4.4,7.8,12); m.cap('mo_','mt',f(4,-10.4,0),f(21,-11.4,0),4.8*s,3.6*s,0); m.crystal('hk','bd',f(17,-17,0),f(23,-25,0),3.4*s,5,.8)
    for z in(1,-1):
        ro('hk',f'ck{z}',-1,-6,z*10.4,7,6.4,5,20+z); m.crystal('rh',f'cs{z}',f(-3,-5,z*12),f(-15,-7,z*20),3.6*s,5,.7); m.crystal('rh',f'cu{z}',f(-5,2,z*12),f(-17,6,z*20),3.6*s,5,.7)
        m.crystal('ab',f'ho{z}',f(-5,9,z*8),f(-19,24,z*14),4.2*s,6,.75,base=.95)
        for x,h in((27,6.4),(21,4.6),(16,4)): m.crystal('wh',f't{z}{x}',f(x,-7.4,z*4.8),f(x+.6,-7.4-h,z*5),1.5*s,5,.8)
        m.crystal('wh',f'tb{z}',f(21,-13.6,z*4.4),f(21.6,-7.6,z*4.9),1.6*s,5,.8)
        m.ell('no',f'yo{z}',f(9.4,2.2,z*9.8),(5.6*s,3.8*s,2.4*s),(0,0,-16),0)
        m.crystal('rh',f'br{z}',f(2,8.8,z*9.4),f(17.4,3.4,z*7.6),2.7*s,5,.4); m.ell('no','hs',f(30,.2,z*3.8),(2*s,1.3*s,1.6*s),None,0,mode=1)
    m.crystal('am','hn',f(5,9,0),f(9.4,31,0),5.2*s,6,.8,base=.95)
    if BK[0]==0: m.stamp(f(10,1.6,12),['KKK.....','KYKKKK..','KYYYWKKK','.KYYYKYK','..KYYYK.','...KKK..'],EK); m.stamp(f(12.6,1.8,-10),['..KK','KKYK','KWYK','KKK.'],EK)
    else: m.stamp(f(10,1.6,12),['.....KKK','..KKKKYK','KKKWYYYK','KYKYYYK.','.KYYYK..','..KKK...'],EK)
    m.home()
def cragshell(back=0):
    BK[0]=back; m=cm(Mon()); c=A(-17,41,0)
    # skořápka: velká geoda a dva menší závity
    balvan(m,'sh',tuple(c),(36,35,26),41,'sk',n=21,j=.09); balvan(m,'s2',(12,22,-3),(18,19,19),17,'sk',n=16); balvan(m,'s3',(-42,17,-3),(17,17,18),23,'sk',n=16); balvan(m,'s4',(-14,11,14),(21,12,13),24,'sk',n=16); balvan(m,'s5',(-34,58,-4),(17,16,16),25,'sk',n=16); balvan(m,'s6',(8,58,-6),(15,15,15),26,'sk',n=16)
    # vybroušený řez: jantarový kruh, světlý kruh, fialové nitro s krystaly
    q=N(A(.42,.12,.9)); o=c+A(2,1,0); s=N(np.cross((0,1,0),q)); 
    for mt,r,h in(('ab',25.4,20.6),('lb',21.6,21.8),('pu',18.4,22.6),('pb',15.6,23.2)):
        P=[(r*math.cos(t)*(1+.05*math.sin(3*t+1)),r*.94*math.sin(t)*(1+.05*math.cos(4*t))) for t in np.arange(16)*TAU/16]; m.poly(mt,'gd'+mt,tuple(o+q*h),tuple(s),(0,1,0),P,1.6,.8)
    rn=np.random.RandomState(5)
    for i in range(11):
        a=TAU*i/11+rn.uniform(-.1,.1); v=s*math.cos(a)+A(0,1,0)*math.sin(a); b=o+q*21.5+v*16.5; m.crystal('pu' if i%3 else 'am',f'gk{i}',tuple(b),tuple(b+N(q*.75-v*.80)*(13 if i%2 else 10)),4.2,6,.55)
    trs(m,'gc',tuple(o+q*20),tuple(q+A(.10,.25,0)),21,6.2,'pu',1,3,.42)
    # koruna krystalů na hřbetě
    trs(m,'k1',(-14,72,2),(-.12,1,.10),36,8.4,'am',6,1,.50); trs(m,'k2',(-41,66,0),(-.75,.85,.12),20,6,'pu',5,2,.5); trs(m,'k3',(12,69,-4),(.42,.95,-.05),17,5,'pu',4,7,.5); trs(m,'k4',(-55,40,2),(-1,.45,.2),15,4.8,'am',4,9,.5)
    # mech
    for x,y,z,a,b in((-30,72,10,9,4),(2,72,8,8,4),(-44,34,12,6,4),(14,42,12,6,4)): m.ell('ms','sh',(x,y,z),(a,b,9),None,0,mode=1)
    # krk z ven vylézajících kamenů
    balvan(m,'n0',(24,34,2),(15,15,15),31); balvan(m,'n1',(36,50,3),(13.5,14,13.5),32); balvan(m,'n2',(44,61,4),(11.5,11,12),33); 
    # ruce s jantarovými drápy
    for z,dx in((17,7),(-15,-1)):
        g=f'a{z}'; balvan(m,g+'r',(19+dx*.4,29,z*1.06),(13,14,10.6),50+int(z)); balvan(m,g+'l',(29+dx,17,z*1.24),(10,11.6,9.4),60+int(z)); balvan(m,g+'p',(36+dx,7,z*1.28),(12.6,7,11),70+int(z))
        for t in(-1,0,1): m.crystal('ab',f'{g}c{t}',(44+dx,6.4,z*1.28+t*6.4),(56.5+dx,1.6,z*1.28+t*8),3.5,6,.75,base=.95)
        m.crystal('rh',g+'s',(9+dx*.4,34,z*1.2),(0+dx*.4,46,z*1.75),4,5,.7)
    # ocásek s krystalem
    T=[(-56,13,-2,11.6),(-69,10,0,9.4),(-80,11,2,7.8),(-88,18,4,6.6)]
    for i,(x,y,z,r) in enumerate(T): balvan(m,f'o{i}',(x,y,z),(r,r,r),80+i,n=14)
    m.crystal('am','ox',(-89,21,4),(-94,46,5),6,6,.45); m.crystal('am','oy',(-87,21,7),(-82,35,10),3.3,6,.5)
    # kamínky
    for i,(x,z,r) in enumerate(((30,48,4),(4,50,3.4),(-44,42,4.6),(-74,32,3.4))): balvan(m,f'z{i}',(x,r*.6,z),(r*1.3,r*.8,r),90+i,n=12)
    hlava(m,(54,74,6),(0,-27,-5) if not back else (0,16,-4),1.2)
    return m
if __name__=='__main__':
    import sys
    sc=float(sys.argv[2]) if len(sys.argv)>2 else .86; o=[render(cragshell(0),'f',scale=sc,SS=4,W=236,H=190),render(cragshell(1),'b',scale=sc,SS=4,W=236,H=190,light=(-.42,.72,.72))]; print([q.shape for q in o]); np.savez('/home/claude/m3/t/crag.npz',f=o[0],b=o[1]); sheet(o,sys.argv[1],5)
