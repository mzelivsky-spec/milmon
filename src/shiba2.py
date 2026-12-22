"""Taya (světlo, hvězdy) a Kimi (stín, drak): dvě řady po třech podobách"""
from shiba import *
from owl import feather
F_=lambda v,y=36,p=13: camera(v,y,p)[2]
def star(R,r,n=5,a=math.pi/2): return [((R if i%2==0 else r)*math.cos(math.pi*i/n+a),(R if i%2==0 else r)*math.sin(math.pi*i/n+a)) for i in range(2*n)]
def starp(m,g,p,F,R,mat='gs',n=4,t=.9,q=.36): R_=N(np.cross((0,1,0),F)); m.poly(mat,g,p,R_,np.cross(F,R_),star(R,R*q,n),t,1.2)
def crescent(m,g,p,n,r,mat='go',a0=0,open_=.42,t=1.2):
    n,u,w=basis(n); c,s=math.cos(a0),math.sin(a0); uu=u*c+w*s; ww=w*c-u*s; th=2.25; d=open_*r; tx,ty=r*math.cos(th),r*math.sin(th); q=math.hypot(tx+d,ty); ph=math.atan2(ty,tx+d)
    P=[(r*math.cos(a),r*math.sin(a)) for a in np.linspace(-th,th,17)]+[(-d+q*math.cos(a),q*math.sin(a)) for a in np.linspace(ph,-ph,15)[1:-1]]; m.poly(mat,g,p,uu,ww,P,t,1.2)
def orbs(m,L,mat='gs',g='or'):
    for i,(p,r) in enumerate(L): m.ell(mat,f'{g}{i}',p,(r,r,r))
def plume(m,mat,g,a,d,L,w,nn,tip=None,t=1.,**k):
    a=np.asarray(a,float); d=N(d); s=np.cross(nn,d); P=[(-.30*w,0),(-.62*w,.22*L),(-.86*w,.55*L),(-.84*w,.80*L),(-.50*w,.95*L),(0,L),(.42*w,.93*L),(.68*w,.76*L),(.70*w,.50*L),(.52*w,.2*L),(.28*w,0)]; m.poly(mat,g,tuple(a),s,d,P,t,w*.7)
    if tip: m.ell(tip,g,tuple(a+d*L),(w*1.1,L*.15,w*1.1),None,0,mode=1)
def awing(m,z,S,E,W,D,F,L,mats=('wa','wb'),w=4.6,n=(8,7),tips='go',tag='w',cov=('wa','wa'),arm=(4.4,3.6,2.8),fan=1.45,dw=0):
    """opeřené křídlo: letky z ruky ve vějíři, letky z předloktí, dvě řady krovek"""
    S,E,W=[A(p[0],p[1],p[2]*z) for p in(S,E,W)]; D=A(D[0],D[1],D[2]*z); O=N(W-E); D=N(D-O*(O@N(D))*.98); nn=N(np.cross(O,D)); nn=nn if nn@F>0 else -nn; g=f'{tag}{z}'
    for i in range(n[0]):
        q=i/(n[0]-1); a_=q*fan-.06; d=O*math.cos(a_)+D*math.sin(a_); a=W+(E-W)*q*.4; plume(m,mats[i%2],f'{g}p{i}',a+nn*(-1.4+.24*i),d,L[0]*(1-.03*abs(i-1.4)**1.3),w,nn,tips,1.1)
    k=W+(E-W)*.4
    for i in range(n[1]):
        q=i/(n[1]-1); a=k+(E-k)*min(1,q*1.9) if q<.53 else E+(S-E)*(q-.53)/.47; d=O*(.12-.12*q)+D; plume(m,mats[(i+1)%2],f'{g}s{i}',a+nn*(.5-.12*i),d,L[1]*(1-.12*q),w,nn,tips,1.1)
    m.chain(cov[1],f'{g}arm',[S,E,W],arm,2); pts=[W,W*.5+E*.5,E,E*.5+S*.5,S]
    for ly,(L_,off,wd) in enumerate(((L[2],1.6,w*.9),(L[2]*.58,2.8,w*.8))):
        for i in range(9):
            q=i/8*4; j=min(3,int(q)); a=pts[j]+(pts[j+1]-pts[j])*(q-j); th=1.1*(1-min(1,i/3.4)); d=O*math.sin(th)+D*math.cos(th); plume(m,cov[(i+ly)%2] if ly else cov[0],f'{g}c{ly}{i}',a+nn*off,d,L_*(1-.03*i),wd,nn,None,1)
    return W,O,D,nn
def dwing(m,z,S,E,W,T,F,q=1.,g='d',mats=('sb','me','m2','gl'),claw='ho'):
    """dračí křídlo: prsty, prohnutá blána se žilkami, drápy"""
    f=lambda p:A(p[0],p[1],p[2]*z); S,E,W=f(S),f(E),f(W); T=[f(p) for p in T]; g=f'{g}{z}'; nn=N(np.cross(T[0]-W,T[-1]-W)); nn=nn if nn@F>0 else -nn; u=N(T[0]-W); v=np.cross(nn,u); pr=lambda p:((p-W)@u,(p-W)@v)
    m.chain(mats[0],g+'a',[S,E,W],[5*q,3.9*q,3.1*q],2)
    for i,t in enumerate(T): m.chain(mats[0],g+f'f{i}',[W,(W+t)/2+nn*1.3*q,t],[2.1*q,1.6*q,.6],1); m.crystal(claw,g+f'k{i}',t-N(t-W),t+N(t-W)*4.6*q,1.3*q,5,.8,.3,1)
    for i in range(len(T)-1):
        a,b=T[i],T[i+1]; Q=[W]+bez([a,(a+b)/2*.70+W*.30,b],7); m.poly(mats[1],g+f'm{i}',tuple(W-nn*.4),u,v,[pr(p) for p in Q],.8,1.3); m.ell(mats[2],g+f'm{i}',tuple(W),(np.linalg.norm(a-W)*.46,)*3,None,0,mode=1)
        c=(a+b)/2; m.cap(mats[3],g+f'm{i}',tuple(W+(c-W)*.34),tuple(W+(c-W)*.66),.55*q,.9*q,0,mode=1)
    m.crystal(claw,g+'cl',W,W+N(W-E)*8*q+A(1.4,3.4,0)*q,2.1*q,5,.8,.3,1)
    Q=[E,W]+bez([T[-1],(T[-1]+S)/2*.72+E*.28,S],7); n2=N(np.cross(W-E,T[-1]-E)); u2=N(W-E); v2=np.cross(n2,u2); m.poly(mats[1],g+'mb',tuple(E),u2,v2,[((p-E)@u2,(p-E)@v2) for p in Q],.8,1.3); m.ell(mats[2],g+'mb',tuple(E),(np.linalg.norm(W-E)*.62,)*3,None,0,mode=1)
# ------------------------------------------------------------------ TAYA
def tbase(m,fur=('#5c2c1c','#a85c30','#dc9048','#f6b970','#fedc9e','#fff4d6')):
    base(m,list(fur),['#6a5058','#b09a9c','#dccccc','#f4eae6','#fffaf4','#ffffff'])
    m.mat('go',['#6c3c08','#ac7010','#e4a820','#fcd848','#fff494','#fffde0'],w=1.6,t=(.14,.28,.46,.66,.86)); m.mat('gs',['#f0a820','#fcd050','#ffec90','#fffac8','#ffffff','#ffffff'],w=2.4,t=(.02,.06,.14,.3,.5),glow=1)
    m.mat('ni',['#120e38','#282068','#4438a0','#6a5cd0','#9c90f4','#d8d0ff'],t=(.14,.28,.45,.63,.82)); m.mat('ne',['#4c1c78','#8434ac','#c05cd4','#ee94ec','#ffc8f8','#ffffff'],t=(.12,.26,.42,.60,.80)); m.mat('wa',['#7c6a9c','#b4a4cc','#dcd0ea','#f6f0fc','#ffffff','#ffffff'],t=(.10,.20,.33,.48,.66)); m.mat('wb',['#584c94','#8c80cc','#b8aef0','#dcd6ff','#f6f4ff','#ffffff'],t=(.12,.24,.38,.54,.72)); m.mat('gm',['#1c2c8c','#3860d8','#68a0fc','#a8d4ff','#e0f4ff','#ffffff'],gloss=.92,w=1.7)
TE=dict(B='#1c1238',b='#4030a0',o='#9c84f8',y='#ffe890',I='#ffffff')
def taya(v='f'):
    m=Mon(); tbase(m); F=F_(v)
    # sedící štěně
    m.ell('fu','body',(-7,11.5,0),(11.6,10.4,11.4)); m.cap('fu','body',(-3,17,0),(5,27,0),10,8,5); m.ell('cr','body',(7.4,18,0),(6.4,10.4,7.4),None,4); m.ell('cr','body',(2,5,0),(12,5,9),None,0,mode=1)
    for z in(5.4,-5.4):
        dx=0 if z>0 else 2.4; g=f'pf{z}'; m.cap('fu',g,(8+dx,20,z),(9.6+dx,8,z),4.5,3.7,3); m.cap('ni' if 0 else 'cr',g,(9.7+dx,7,z),(10+dx,3.6,z),3.8,3.6,1); paws(m,g,11.6+dx,2.7,z,(4.7,2.8,4.1))
        g=f'pb{z}'; m.ell('fu',g,(-6+dx,9.4,z*1.75),(9.4,8.6,5.2),(0,0,-12)); paws(m,g,3.4+dx,2.6,z*2.05,(6.2,2.7,4))
    pts,r=curl(m,-18,20.5,1,8.8,[4.4,5.8,6.6,6.6,5.6,3.8],-95,-430,n=12,dz=3); m.ell('cr','tail',(-18.4,20.4,2),(6.6,6.6,9),None,0,mode=1); 0
    for z in(1,-1): awing(m,z,(-2,27,7.4),(-6,34,11),(-11,40,14),(-1,-.3,.25),F,(12,10,6.4),w=3.6,n=(4,3),arm=(3,2.4,1.8),tips=None,cov=('wa','wa'))
    m.ell('ni','co',(6.4,28.4,0),(9.8,2.6,10.4),(0,0,-16)); starp(m,'cs',(16.4,23.6,3),N(F+A(.6,0,0)),5.4,'go',5,1.4,.5); m.ell('gm','cg',(17.6,23.6,3.4),(1.5,1.5,1.5))
    m.at((6,34,0),(0,-10 if v=='b' else -31,7 if v=='f' else 0)); P,L=head(m,(9,41.6,0),1.06,.52,ear=.96,tip='ni')
    crescent(m,'cr0',P(14.2,9,0),(.93,.36,0),5.6,'go',2.5,.40,1.4)
    m.stamp(P(12.4,.4,8.2),[".BBBB.","BBBBBB","BIIBBB","BIIBoB","BBBooB","BByooB",".BBBB."],TE); m.stamp(P(14.6,.4,-6.4),[".BBB.","BBBBB","BIIBB","BIIoB","BBooB","ByooB",".BBB."],TE); m.stamp(P(L+3.4,-9.2,.2),["B...B...B",".BBB.BBB."],dict(B='#5c3a34')); m.home()
    for i,(p,R) in enumerate((((-27,44,6),4.2),((-34,33,4),2.8),((-22,52,2),2.6))): starp(m,f'st{i}',p,F,R)
    return m
def tail_star(m,F,c,R0,rs,mats=('fu','ni','ne'),n=15,dz=4,a0=-110,a1=-430,core=5):
    pts,r=curl(m,*c,R0,rs,a0,a1,n=n,dz=dz,mat=mats[0]); C=A(c[0],c[1],c[2]+dz*.5)
    for i in range(int(n*.45),n+1): m.ell(mats[1],'tail',pts[i],(r[i]*1.25,)*3,None,0,mode=1)
    for i in range(int(n*.45),n,2): d=N(A(*pts[i])-C); m.ell(mats[2],'tail',tuple(A(*pts[i])+d*r[i]*.55+A(0,0,2)),(r[i]*.62,r[i]*.42,r[i]*.9),None,0,mode=1)
    rn=np.random.RandomState(4)
    for i in range(int(n*.4),n+1):
        for q in range(2): d=N(rn.normal(size=3)+F*1.6); m.ell('gs','tail',tuple(A(*pts[i])+d*r[i]*.96),(.85,)*3,None,0,mode=1)
    return pts,r
def tayari(v='f'):
    m=Mon(); tbase(m); F=F_(v); adult(m,v,lift=1,sock='ni',paw='cr')
    pts,r=tail_star(m,F,(-31,56,1),13,[6,7.8,9,8.8,7.4,4.8])
    for i,(p,R) in enumerate((((-46,66,8),4.6),((-38,80,4),3.4),((-49,50,4),3),((-20,84,3),4))): starp(m,f'st{i}',p,F,R)
    # souhvězdí na stehně
    C=[(-27,44),(-22,40),(-17,42),(-15,35),(-21,32)]
    for a,b in zip(C,C[1:]): m.cap('gs','h7',(*a,13),(*b,13),.42,.42,0,mode=1)
    for x,y in C: m.ell('gs','h7',(x,y,13),(1.25,1.25,4),None,0,mode=1)
    for z in(1,-1): awing(m,z,(5,50,9),(5,65,15),(1,79,19) if z>0 else (11,80,19),(-1,.02,.16),F,(27,21,11),w=5.2,n=(6,5),arm=(4.2,3.4,2.6))
    # hřívka z hvězdné noci
    for i in range(9):
        q=i/8; p=A(15-q*5,66-q*19,0); d=A(-1,.25-.55*q,.32*(1 if i%2 else -1)); m.blade('ni' if i%3 else 'ne',f'mn{i%2}',p,p+N(d)*(13-abs(q-.4)*6),4.4,2.2,side=np.cross(d,F))
    for i,(p,n) in enumerate(ringpts(18,(22,50.5,0),(.55,.83,0),11.6,12.6)): m.ell('go','co',p,(1.9,1.9,1.9))
    starp(m,'cs',(33.4,43.6,2),N(F+A(.7,0,0)),6,'go',5,1.5,.5); m.ell('gm','cg',(35,43.6,2.6),(1.9,1.9,1.9))
    turn(m,v,-26,2); P,L=head(m,(29,69.6,0),1.02,.76,ear=1.12,tip='ni')
    # srpek měsíce jako čelenka
    crescent(m,'cr0',P(1,20,0),(.86,.2,.3),9.4,'go',-1.571,.42,1.6); m.crystal('gm','fg',P(12.6,8.4,0),P(15.4,13.6,0),2.4,4,.5,.78,.6)
    for z in(1,-1): m.chain('ni',f'lk{z}',[P(-3,1,z*14.6),P(-6,-5,z*17),P(-6,-13,z*16.8),P(-2,-20,z*16)],[1.9,2.6,2,.6],1); m.ell('go',f'lk{z}',P(-5,-12.6,z*16.6),(2.4,1.2,2.4))
    m.stamp(P(12.6,.4,7.9),[".BBBBB.","BBBBBBB","BIIBooB","BIByooB",".ByooB.","..BBB.."],TE); m.stamp(P(14.4,.4,-6.2),[".BBBB.","BBBBBB","BIIooB","BIyooB",".BooB.","..BB.."],TE); mouth(m,P,L,'#7a4a40'); m.home(); return m
def tayastra(v='f'):
    m=Mon(); tbase(m,('#5c2c1c','#a85c34','#de9650','#f8bf78','#ffdc9c','#ffedc4')); F=F_(v); adult(m,v,lift=1,sock='ni',paw='go')
    R_,U_=N(np.cross((0,1,0),F)),None; U_=np.cross(F,R_)
    # galaxie: nakloněný prstenec hvězd kolem ocasu
    c=A(-35,51,1); n1=N(A(.10,.90,.50) if v=='f' else A(-.05,.90,.50)); _,e1,e2=basis(n1)
    pts,r=tail_star(m,F,tuple(c),14.4,[6,8.6,10.4,10.4,9,6],n=17,dz=5); m.ell('gs','gc',tuple(c+A(0,0,7)),(3.4,3.4,2.6)); starp(m,'gcs',tuple(c+F*13),F,8,'gs',4,1,.22)
    rn=np.random.RandomState(9)
    for k in range(2):
        for i in range(34):
            a=i/34*4.6+k*math.pi; R0=17+i*.40; p=c+(e1*math.cos(a)+e2*math.sin(a))*R0; q=1-i/40; m.ell(('ne','ni','gs')[(i*7+k)%3 if i%3==0 else (i%2)],f'gx{k}{i%3}',tuple(p),(3.5*q+.9,2.1*q+.7,3.5*q+.9))
    for i,(x,y,R0) in enumerate(((22,10,4.6),(-25,8,4),(6,30,3.6),(-20,26,5.4),(27,-13,3.4))): p=c+R_*x+U_*y+F*2; starp(m,f'st{i}',tuple(p),F,R0)
    m.chain('fu','tb',[(-24,42,0),(-28,41,0),(-33,39,1)],[8,7.4,6.6],3)
    C=[(-27,45),(-22.6,41),(-17.6,43),(-14,38),(-17,32.6),(-22,31)]
    for a,b in zip(C,C[1:]): m.cap('gs','h7',(*a,13),(*b,13),.45,.45,0,mode=1)
    for x,y in C: m.ell('gs','h7',(x,y,13),(1.35,1.35,4),None,0,mode=1)
    m.ell('ni','h7',(-24,30,13),(9,8,5),None,0,mode=1) if 0 else None
    for z in(1,-1): awing(m,z,(2,50,9),(1,69,17),(-6,88,22) if z>0 else (8,90,22),(-1,.06,.18) if z>0 else (-1,.25,.1),F,(38,29,15),w=5.4,n=(9,8),arm=(5.6,4.6,3.6),fan=1.5); 
    for z in(1,-1): E_=A(1,69,17*z); m.ell('go',f'wj{z}',tuple(E_+F*3.6),(3.6,3.6,3.6)); m.ell('gm',f'wk{z}',tuple(E_+F*6.4),(1.8,1.8,1.8))
    # zlaté okovy s křidélky
    for z,x,y in((6.8,16,13),(-6.8,23,13),(6.8,-25.6,13),(-6.8,-31,13),(8.8,31,21)):
        if z==6.8 and x==16: continue
        for k in range(10): a=k*.628; m.ell('go',f'an{x}',(x+4.9*math.cos(a),y+.5,z+4.9*math.sin(a)),(1.5,1.9,1.5))
        for k in range(3): d=N(A(-1,.75-k*.42,.25*np.sign(z))); plume(m,'wa',f'aw{x}{k}',A(x-4,y+1,z+1.4*np.sign(z)),d,9.4-k*1.8,2.3,F,None,.9)
    # vlající hříva z noční oblohy
    for i in range(15):
        q=i/14; p=A(19-q*9,76-q*31,0); zz=(1 if i%2 else -1)*(.2+.25*q); d1=N(A(-1,.55-.6*q,zz)); Q=bez([p,p+d1*12+A(0,4,0),p+d1*21+A(0,-1,0),p+d1*(29-abs(q-.35)*14)+A(-2,5,0)],6); m.chain(('ni','ne','ni','wb')[i%4],f'mn{i%3}',Q,[3.9,4.3,4,3.3,2.4,1.5,.6],1.2); 
        if i%2==0: m.ell('gs',f'mn{i%3}',tuple(Q[3]+F*3),(.95,.95,2.6),None,0,mode=1)
    for i,(p,n) in enumerate(ringpts(20,(21.6,50,0),(.55,.83,0),12,13)): m.ell('go','co',p,(2.3,2.2,2.3))
    for i,(p,n) in enumerate(ringpts(9,(24,46.4,0),(.62,.78,0),12.4,13.4,.35)): 
        if n[0]>-.2: m.crystal('go' if i%2 else 'gm',f'cp{i}',p,p+A(1.4*n[0],-8.4,1.2*n[2]),2.6,4,.6,.78,.8)
    starp(m,'cs',(35.6,44.6,2),N(F+A(.7,0,0)),7.4,'go',5,1.6,.5); m.ell('gm','cg',(37.4,44.6,2.6),(2.4,2.4,2.4))
    turn(m,v,-26,2); P,L=head(m,(29,70,0),1.05,.82,ear=1.16,tip='ni')
    # svatozář s paprsky za hlavou a spirálový roh
    H=P(-9,9,0) if v=='f' else P(-4,9,0); nh=N(m.R.T@(F+A(0,.12,0))); 
    for i,(p,n) in enumerate(ringpts(40,H,nh,22)): m.ell('go','ha',p,(1.55,1.55,1.55))
    for i,(p,n) in enumerate(ringpts(12,H,nh,22,None,.26)): m.crystal('gs' if i%2 else 'go',f'hr{i}',p-n*1,p+n*(8.5 if i%2==0 else 5),1.9,4,.7,.78,.8)
    a,b=A(*P(8.6,10.6,0)),A(*P(15,42,0)); ax=N(b-a); _,x1,x2=basis(ax); m.cap('go','un',a,b,3.5,.6,0)
    for i in range(30): q=i/29; t=q*17; rr=3.3*(1-q)+.6; m.ell('wa','un',tuple(a+(b-a)*q+(x1*math.cos(t)+x2*math.sin(t))*rr*.82),(max(.5,1.15*(1-q*.6)),)*3)
    m.crystal('gm','fg',P(12.4,7.4,0),P(15.8,11.2,0),2.8,4,.5,.78,.6)
    for z in(1,-1): m.chain('ni',f'lk{z}',[P(2,7,z*14.6),P(-1,-4,z*18.6),P(-3,-15,z*18),P(1,-25,z*18)],[2.8,3.4,2.8,.7],1); m.ell('ne',f'lk{z}',P(1,-24,z*18),(3,4,3),None,0,mode=1); m.ell('go',f'lk{z}',P(-3,-14,z*18),(3.3,1.5,3.3)); m.ell('ne','head',P(9,-1.6,z*13),(5,1.4,4),(0,0,20),0,mode=1)
    m.stamp(P(12.6,.4,7.9),[".BBBBB.","BBBBBBB","BIIBooB","BIByooB","BByyooB",".BByoB.","..BBB.."],TE); m.stamp(P(14.4,.4,-6.2),[".BBBB.","BBBBBB","BIIooB","BIyooB","BByyoB",".BBB.."],TE); mouth(m,P,L,'#7a5450'); m.home(); return m
# ------------------------------------------------------------------ KIMI
RG=(['#780818','#c41828','#f8403c','#ff8c5c','#ffd8a0','#fff8e0'],['#5c0814','#9c1020','#e02c2c','#ff6840','#ffb868','#fff0c0'])
TL=(['#0a8478','#14c4a4','#44f0c8','#94ffe4','#dcfff6','#ffffff'],['#086858','#10a088','#28d8b0','#70ffdc','#c8fff0','#ffffff'])
GLOW=RG
def kbase(m):
    base(m,['#08060c','#15121a','#28222e','#403844','#645a68','#a096a2'],['#5a4c50','#a49294','#d4c6c4','#f0e8e2','#fffaf4','#ffffff']); m.mats['fu'].update(t=(.16,.30,.47,.66,.85))
    m.mat('ta',['#54200c','#96441a','#c8682c','#e4944a','#f8c080','#ffe4b8']); m.mat('ho',['#201820','#483840','#7c6460','#b49c8c','#e0d0b4','#fbf4e2'],w=1.5); m.mat('sb',['#100a18','#221630','#382a4a','#54466a','#80709a','#c0b0d4'],t=(.16,.31,.48,.66,.85)); m.mat('sl',['#140a1c','#30163c','#521e58','#842e74','#b85c94','#f0b4d0'],t=(.14,.28,.44,.62,.82),w=1.2)
    m.mat('me',['#30041c','#640c34','#9c1840','#d03450','#f87468','#ffc8a8'],t=(.10,.22,.38,.58,.80)); m.mat('m2',['#1c0424','#3c0a3c','#64124c','#90204c','#c84858','#fca48c'],t=(.12,.26,.42,.62,.84)); m.mat('gl',GLOW[0],t=(.03,.09,.2,.4,.65),glow=1,w=2,soft=1); m.mat('gd',GLOW[1],t=(.08,.18,.32,.52,.74),glow=1,w=1.3,soft=1); m.mat('fg',['#a8a0a0','#d8d0cc','#f4f0ea','#ffffff','#ffffff','#ffffff'],w=2.6); m.mat('mo',['#18040a','#340810','#5c1018','#8c2028','#b84040','#e08070'],w=1.6); m.mat('ir',['#24242c','#50505c','#8c8c9c','#c4c4d0','#f0f0f8','#ffffff'],w=1.6,t=(.12,.26,.42,.6,.78))
KE=dict(B='#0a0408',b='#5c0c10',o='#f03020',y='#ffd860',I='#ffffff',s='#f0b8a8')
E1=[".....BBB","...BBBBB",".BBBBboB","BBBooyoB",".BBoyyoB","..BBooB."]; E2=["BB.....","BBBB...","BobBBB.","BoyoBBB","BoyyoB.",".BooB.."]
# vyceněná tlama: K pysk, W/w zuby, M/R chřtán, T/t jazyk, S sliny
SN1=["..KK......KKK....",".KWWKKKKKKWWKKK..","KMWWMWMWMKWWKWKK.","KMWwMMMMMMWwMMWKK","KMwMMRRRRMWwMRMWK","KMMMRTTTTRwMRRMK.","KWMRTTttTTRRRMWK.",".KWMRTTTTRRMWWK..",".KWWMWMWMWMWWK...","..KKKKKKKKKKK...."]
SN2=["...KKK......KKKK....","..KWWKKKKKKKWWWKKK..",".KMWWMWWMWWMWWWKWKK.",".KMWWMWMMWMMWWwMWMWK","KMMWwMMMMMMMWWwMMMWK","KMMwMMMRRRMMMWwMRRMK","KMMMMRRTTTRRMwMRRMWK","KMWMRTTttTTRRMRRMWK.",".KWWRTTttTTRRRRMWWK.",".KWWMRTTTTRRRMMWWK..","..KWWMWMWMWMWMWWK...","...KKKKKKKKKKKKK...."]
SK=dict(K='#120a12',W='#ffffff',w='#cfc4c4',M='#2c060e',R='#7c1420',T='#c83c48',t='#f08078'); SF=dict(SK,R='#d83020',T='#ff8c3c',t='#fff0b0',M='#480810')
WR=["..K..K.",".K.KK.K"]
def horn(m,g,Q,r0,mat='ho',rings=True):
    n=len(Q)-1; m.chain(mat,g,Q,[r0*(1-.86*i/n) for i in range(n+1)],.8)
    if rings:
        for i in range(1,n): m.ell(mat,g+'r',tuple(Q[i]),((r0*(1-.86*i/n))*1.16,)*3) if i%2 else None
def spade(m,g,p,d,L,w,F,mat='sl'): p=A(*p); d=N(d); s=np.cross(F,d); m.poly(mat,g,tuple(p),s,d,[(0,-.1*L),(.42*w,.02*L),(1.15*w,.24*L),(.36*w,.60*L),(0,L),(-.36*w,.60*L),(-1.15*w,.24*L),(-.42*w,.02*L)],1.2,2)
def runes(m,g,c,z,s=1.,mat='gl'):
    """tři šrámy po drápech, které svítí zevnitř"""
    x,y=c
    for i in(-1,0,1):
        for q in range(7): t=q/6; w=(.25+.85*math.sin(math.pi*t))*s; m.ell(mat,g,(x+i*4.5*s+(t-.5)*6*s,y+(.5-t)*13*s*(1 if i==0 else .8),z),(w,w*1.7,5),None,0,mode=1)
def hackle(m,F,pts,L,w=2.9,k=0):
    for i,(p,d) in enumerate(pts): d=N(A(*d)); m.blade('fu',f'hk{i%2}{k}',p,A(*p)+d*L*(1.15 if i%2 else .85),w,1.5,side=np.cross(d,F),sharp=1.1,k=.6)
def kimi(v='f'):
    m=Mon(); kbase(m); F=F_(v)
    # vrčí a chystá se skočit: předek dole, hřbet naježený
    m.ell('fu','body',(-12,18.5,0),(10.6,10,10)); m.cap('fu','body',(-9,19,0),(8,12.4,0),9.6,8.6,5); m.ell('cr','body',(12,10.4,0),(6.6,7.6,7.6),None,3); m.ell('cr','body',(-2,6,0),(12,4,7),None,0,mode=1)
    for z in(5.8,-5.8):
        dx=0 if z>0 else 3; g=f'pf{z}'; m.cap('fu',g,(7+dx,11,z*1.3),(9+dx,4.6,z*1.5),4.8,3.9,3); m.cap('ta',g,(9+dx,3.8,z*1.5),(14+dx,3,z*1.55),3.7,3.3,2); m.cap('cr',g,(13+dx,3,z*1.55),(15.4+dx,3,z*1.55),3.4,3.3,1); paws(m,g,17.8+dx,2.7,z*1.55,(4.8,2.8,4.4))
        for q in(-2.6,0,2.6): m.crystal('ho',f'cl{z}{q}',(20.6+dx,2.6,z*1.55+q),(25+dx,.6,z*1.55+q*1.2),1.2,5,.7,.3,1)
        g=f'pb{z}'; m.ell('fu',g,(-15+dx,15.5,z),(7.6,9,5.4)); m.chain('fu',g,[(-15+dx,11,z),(-19+dx,8,z),(-17.4+dx,5,z)],[5,3.8,3.6],2); m.ell('ta',g,(-19+dx,7.4,z),(5.4,4.4,6),None,0,mode=1); m.cap('cr',g,(-17.6+dx,5,z),(-17+dx,3.4,z),3.7,3.5,1); paws(m,g,-14.8+dx,2.6,z,(4.8,2.7,4.1))
    pts,r=curl(m,-20,35.5,1,8.4,[4.4,5.4,5.8,5.4,4.4,2.6],-100,-405,n=12,dz=3); m.ell('ta','tail',(-20.4,35.4,2),(6.2,6.2,9),None,0,mode=1); spade(m,'sp',A(*pts[-1])+F*2.4,A(*pts[-1])-A(*pts[-3])+A(4,5,0),11,5.6,F); m.ell('gl','sp',tuple(A(*pts[-1])+N(A(*pts[-1])-A(*pts[-3])+A(4,5,0))*5+F*3),(1.6,2.6,1.6),None,0,mode=1)
    for i in range(3,11): p=A(*pts[i]); q=N(p-A(-20,35.5,2)); m.blade('fu','tail',tuple(p+q*r[i]*.5),tuple(p+q*(r[i]+3.6)+A(-1,1,0)),2.4,1.6,side=np.cross(q,F),k=.8)
    for z in(1,-1): dwing(m,z,(-5,26,6.4),(-8,37,11),(-6,45,14) if z>0 else (-1,45,14),[(-12,56,19),(-24,49,20),(-24,37,17)] if z>0 else [(-2,58,19),(-14,53,20),(-17,41,17)],F,.64)
    hackle(m,F,[((x,y,z_),(-.7,1,.12*z_)) for x,y,z_ in((5,19,2),(1,22,-2),(-3,24.6,2),(-7,26.6,-2),(-11,27.6,2))],9)
    m.at((12,20,0),(0,-10 if v=='b' else -26,15 if v=='f' else 4)); 
    P,L=head(m,(19,25.4,0),1.05,.62,ear=.90,tan='ta',lay=.85,snarl=.8,teeth=v=='b')
    # obojek s hroty
    m.home(); 
    for i,(p,n) in enumerate(ringpts(22,(11.6,17.6,0),(.80,.60,0),9.6,10.4)): m.ell('ro','co',p,(2,1.9,2)); 
    for i,(p,n) in enumerate(ringpts(9,(11.6,17.6,0),(.80,.60,0),10.6,11.4,.3)): m.crystal('ir',f'cs{i}',p,p+n*5,1.7,5,.85,.3,1)
    m.at((12,20,0),(0,-10 if v=='b' else -26,15 if v=='f' else 4))
    for z in(1,-1): Q=bez([P(2,10.6,z*4.6),P(-1,17,z*6),P(3,23,z*7.6)],4); horn(m,f'hn{z}',Q,2.9)
    for i,(x,l) in enumerate(((0,8),(-5,9),(-9,8))): m.blade('fu','head',P(x,11.6-i,0),P(x-6,12+l-i,(1 if i%2 else -1)),3,1.6,side=(.4,.2,1),k=1)
    m.stamp(P(12.8,-.2,8.4),E1,KE); m.stamp(P(14.8,-.2,-6.2),E2,KE); m.stamp(P(L-1,-14.6,1),SN1,SK); m.home()
    return m
def ktan(m,far=7,sock='cr'):
    for z,dx in((6.8,0),(-6.8,far)): m.ell('ta',f'l{z:.0f}',(17+dx,14,z),(8,9,8),None,0,mode=1); m.ell(sock,f'l{z:.0f}',(18+dx,4,z),(9,5.4,8),None,0,mode=1); d2=-dx*.75; m.ell('ta',f'h{z:.0f}',(-26+d2,14,z),(8,9,8),None,0,mode=1); m.ell(sock,f'h{z:.0f}',(-24+d2,4,z),(9,5.4,8),None,0,mode=1)
def claws(m,far,z0,L=7,r=1.8):
    for z in(z0,-z0):
        dx=far if z<0 else 0
        for x in(24+dx,-17.6-dx*.75):
            for q in(-2.6,0,2.6): m.crystal('ho',f'cw{z}{x:.0f}{q}',(x-1,3.4,z+q),(x+L-1.6,.4,z+q*1.3),r,5,.7,.3,1)
def scar(m,P):
    """jizva přes bližší oko"""
    for a,b in(((12.6,8.6,10.6),(11.8,-6.4,12.2)),): m.cap('sk','head',P(*a),P(*b),.75,.75,0,mode=1)
def kimira(v='f'):
    m=Mon(); kbase(m); F=F_(v); m.mat('sk',['#8c4038','#b86458','#e09484','#f4b8a8','#fcd8cc','#ffffff'],w=2.4); adult(m,v,far=9,sock='ta',paw='cr'); ktan(m,9); claws(m,9,6.8)
    pts,r=curl(m,-27,56,1,12.4,[6,7.4,8.2,7.6,6,3.4],-110,-440,n=15,dz=4); m.ell('ta','tail',(-27.4,56,3),(9,9,12),None,0,mode=1); d=A(*pts[-1])-A(*pts[-3])+A(-3,6,0); spade(m,'sp',A(*pts[-1])+F*4,d,18,8.2,F); m.ell('gl','sp',tuple(A(*pts[-1])+N(d)*8+F*4.6),(1.6,4.4,2),None,0,mode=1)
    for i in range(2,13): p=A(*pts[i]); q=N(p-A(-27,56,1+4*i/15)); m.crystal('sl',f'ts{i}',tuple(p+q*r[i]*.8),tuple(p+q*(r[i]+8)+A(-1.4,1,0)),2.3,4,.8,.78,.9)
    for z in(1,-1): dwing(m,z,(1,49,8.6),(-3,66,16),(-1,81,20) if z>0 else (10,82,20),[(-8,106,27),(-30,100,31),(-42,82,30),(-35,65,25)] if z>0 else [(14,107,27),(-6,108,31),(-22,94,30),(-20,72,25)],F,1.05)
    hackle(m,F,[((17-i*5.4,57-i*1.7-(3 if i>1 else 0),(1.6 if i%2 else -1.6)),(-.75,1,.1)) for i in range(8)],14,4.2); 
    for i in range(5): x=13-i*7.4; y=56-i*2.2-(2 if i>1 else 0); m.crystal('sl',f'sk{i}',(x,y-3,0),(x-7,y+12-abs(i-1.4)*1.3,0),3.2,4,.8,.78,.8)
    for z in(1,-1):
        for i,(x,y,r0) in enumerate(((8,48,5),(15,47,4.8),(5,42,4.8),(12,41,5),(18.4,41,4.4),(8,35.4,4.4),(14.6,35,4.4))): m.poly('sl' if i%2 else 'sb',f'sc{z}{i%3}{i}',(x,y+1,z*(12.6-.06*abs(y-42))),(1,0,z*-.18),(-.12,1,z*-.12),[(-r0*.8,r0*.5),(r0*.8,r0*.5),(r0*.62,-r0*.5),(0,-r0*1.4),(-r0*.62,-r0*.5)],1,1.4)
        m.crystal('ho',f'sh{z}',(9,50,z*12),(1,60,z*19),3,5,.8,.3,.9)
    runes(m,'h7',(-21.4,38),13,1.05); runes(m,'h-7',(-21.4,38),-13,1.05)
    for i,(p,n) in enumerate(ringpts(26,(20.4,49,0),(.62,.78,0),11.8,12.6)): m.ell('ro','co',p,(2.3,2.2,2.3))
    for i,(p,n) in enumerate(ringpts(11,(20.4,49,0),(.62,.78,0),12.8,13.6,.3)): m.crystal('ir',f'cs{i}',p,p+n*6.4,2.1,5,.85,.3,1)
    m.at((24,58,0),(0,-6 if v=='b' else -23,5)); P,L=head(m,(30,66.6,0),1.03,.9,ear=.98,tan='ta',lay=1,snarl=1.1,teeth=v=='b')
    for z in(1,-1):
        horn(m,f'hn{z}',bez([P(3,10,z*5),P(-7,19,z*8),P(-13,27,z*12),P(-6,39,z*13)],8),4)
        for i,(y,l) in enumerate(((0,12),(-6,14),(-12,11))): d=N(A(-1,.35-i*.32,z*.5)); m.blade('fu' if i<2 else 'ta',f'fl{z}',P(-1,y,z*13.4),tuple(A(*P(-1,y,z*13.4))+d*l),3.6,1.6,side=(0,1,0))
    m.crystal('gl','rg',P(13,8.4,0),P(15.4,14.4,0),2.3,4,.6,.78,.6); scar(m,P)
    m.stamp(P(12.8,-.4,8.2),E1,KE); m.stamp(P(14.6,-.4,-6),E2,KE); m.stamp(P(L-1,-15.4,1),SN2,SK); m.home(); return m
def kimeragon(v='f'):
    m=Mon(); kbase(m); F=F_(v); m.mat('sk',['#8c4038','#b86458','#e09484','#f4b8a8','#fcd8cc','#ffffff'],w=2.4); adult(m,v,far=10,sock='ta',b=1.08,paw='cr'); ktan(m,10); claws(m,10,7.3,8.6,2.2)
    c=A(-36,55,1); pts,r=curl(m,*c,17,[6.6,8.2,8.4,7.4,5.6,3],-105,-395,n=18,dz=6,sq=.16); m.chain('fu','tb',[(-23,42,0),(-28,41,0),(-34,39.6,1)],[8.6,7.8,6.8],3)
    m.ell('gl','pe',tuple(c+A(0,0,7)),(7.4,7.4,7.4)); m.ell('gd','pe',tuple(c+A(2,-3,8)),(6.4,5,7),None,0,mode=1); m.ell('mo','pe',tuple(c+A(-.4,.4,12)),(1.7,6,5),(0,0,12),0,mode=1)
    for i in range(8): a=i*.785; m.blade('gd',f'pf{i}',tuple(c+A(5*math.cos(a),5*math.sin(a),7)),tuple(c+A(11.4*math.cos(a+.5),11.4*math.sin(a+.5)+3,8)),2.4,1,side=np.cross(F,A(math.cos(a),math.sin(a),0)))
    for i in range(3,17): p=A(*pts[i]); q=N(p-c-A(0,0,6*i/18)); m.crystal('sl' if i%2 else 'ho',f'ts{i}',tuple(p+q*r[i]*.8),tuple(p+q*(r[i]+(10 if i%2 else 7))+A(-1.6,1.4,0)),2.7,4,.8,.78,.9)
    e=A(*pts[-1]); [m.blade(('gd','gl')[q%2],f'tf{q}',tuple(e),tuple(e+N(A(-.5+.32*q,1,.1))*(17-abs(q-1.5)*2)),3.2,1.4,side=np.cross(F,A(0,1,0)),sharp=1.2) for q in range(4)]
    for z in(1,-1): dwing(m,z,(2,51,9),(-4,71,19),(2,89,25) if z>0 else (17,91,26),[(-1,119,34),(-26,117,40),(-49,104,42),(-58,85,38),(-40,71,28)] if z>0 else [(33,117,34),(10,122,40),(-11,115,42),(-24,98,38),(-19,77,28)],F,1.35)
    hackle(m,F,[((18-i*5.4,60-i*1.8-(3 if i>1 else 0),(2 if i%2 else -2)),(-.75,1,.1)) for i in range(8)],16,4.6)
    for i in range(6): x=15-i*7; y=59-i*2.1-(2 if i>1 else 0); m.crystal('sl',f'sk{i}',(x,y-3,0),(x-9,y+16-abs(i-1.6)*1.8,0),3.9,4,.8,.78,.8)
    for r_,(y,x0,n) in enumerate(((51,31,3),(45,33,4),(38.4,32.4,3),(32,29.6,2))):
        for i in range(n): t=(i-(n-1)/2)*.62; p=A(16+(x0-16)*math.cos(t),y,13.4*math.sin(t)); m.poly('sl' if (i+r_)%2 else 'sb',f'cp{r_}{i}',tuple(p),(-math.sin(t),0,math.cos(t)),(-.14,1,0),[(-4.4,3),(4.4,3),(3.6,-2.6),(0,-8),(-3.6,-2.6)],1.2,1.6)
    for z in(1,-1):
        for i,(x,y,r0) in enumerate(((6,51,5.4),(13.4,51,5.2),(2,44.4,5.2),(9.4,44,5.4),(16.6,44,5),(5.4,37,5),(12.6,36.6,5),(9.4,30,4.2))): m.poly('sl' if i%2 else 'sb',f'sc{z}{i}',(x,y+1,z*(13.6-.05*abs(y-42))),(1,0,z*-.18),(-.12,1,z*-.12),[(-r0*.8,r0*.5),(r0*.8,r0*.5),(r0*.62,-r0*.5),(0,-r0*1.4),(-r0*.62,-r0*.5)],1.1,1.5)
        for q,(x,y,dx,dy,rr) in enumerate(((10,53,-7,13,4),(15,47,-3,11,3.2),(3,49,-10,9,3.2))): m.crystal('ho',f'sh{z}{q}',(x,y,z*13),(x+dx,y+dy,z*(22-q)),rr,5,.8,.3,.9)
    runes(m,'h7',(-21.8,39),13.6,1.25); runes(m,'h-7',(-21.8,39),-13.6,1.25)
    for z,x,y in((7.2,16.4,17),(-7.2,25,17),(7.2,-26,17),(-7.2,-33,17)):
        for i in range(6): a=i*1.047+.3; m.blade('gd',f'an{x}{i}',(x+4*math.cos(a),y-3,z+4*math.sin(a)),(x+4*math.cos(a)-4,y+(9 if i%2 else 6),z+6*math.sin(a)),2.5,1.1,side=np.cross((0,1,0),F))
    for k,(cx,cy,R0,n,L_,w) in enumerate(((13,55,11,10,18,4.6),(19,59,10,9,16,4.2))):
        for i,(p,q) in enumerate(ringpts(n,(cx,cy,0),(.62,.78,0),R0,R0*1.08,.2+k*.3)):
            if q[0]>.35: continue
            e_=N(q+A(-.9,.6,0)); m.blade('gd',f'mf{k}{i}',p,p+e_*L_*(1.15 if i%2 else .85),w,1.6,side=np.cross(e_,F),curve=2 if i%2 else -2,sharp=1.2)
            if i%2==k: m.blade('gl',f'mg{k}{i}',p+q*1.6,p+q*1.6+e_*L_*.55,w*.5,1.2,side=np.cross(e_,F),sharp=1.2)
    m.at((24,58,0),(0,-6 if v=='b' else -23,6)); P,L=head(m,(31,67.6,0),1.09,1.0,ear=.96,tan='ta',lay=1,snarl=1.35,teeth=v=='b')
    for z in(1,-1):
        horn(m,f'hn{z}',bez([P(4,10,z*5),P(-8,20,z*9),P(-20,28,z*15),P(-10,48,z*15)],9),5); horn(m,f'ho{z}',bez([P(-3,4,z*13),P(-13,6,z*20),P(-16,-6,z*23),P(-2,-14,z*22)],7),3.6)
        for i,(y,l) in enumerate(((-2,13),(-8,15),(-13,12))): d=N(A(-1,.3-i*.34,z*.5)); m.blade('fu' if i<2 else 'ta',f'fl{z}',P(-1,y,z*13.4),tuple(A(*P(-1,y,z*13.4))+d*l),3.8,1.6,side=(0,1,0))
        m.ell('gl','head',P(9.4,-3.4,z*13),(5,1.1,4),(0,0,20),0,mode=1)
    m.crystal('ho','nh',P(L+1,-1.6,0),P(L+3.4,6.6,0),2.2,5,.8,.3,1); m.crystal('gl','rg',P(13.4,8.4,0),P(15.8,15,0),2.5,4,.6,.78,.6); scar(m,P)
    # žár v tlamě
    m.ell('gl','maw',P(L-5,-14.5,0),(3.4,2.6,3.4),None,0); 
    for z in(1,-1):
        for i,(x,l) in enumerate(((L-4,10),(L-7,13))): m.blade(('gl','gd')[i],f'br{z}{i}',P(x,-13,z*(6+i)),tuple(A(*P(x,-13,z*(6+i)))+N(A(-.6,.35+i*.3,z*.5))*l),2.5,1.2,side=(0,1,.2),sharp=1.2)
    m.stamp(P(12.8,-.4,8.2),E1,KE); m.stamp(P(14.6,-.4,-6),E2,KE); m.stamp(P(L-1,-16,1),SN2,SF); m.home()
    for i,(x,y,R0) in enumerate(((-62,70,2.2),(-60,50,1.6),(-56,94,1.8),(50,96,1.8),(56,78,1.4))): m.ell('gl',f'em{i}',(x,y,6),(R0,R0*1.3,R0))
    return m
SC=dict(taya=1.08,kimi=1.08,tayari=1.06,kimira=1.02,tayastra=1.0,kimeragon=.95)
if __name__=='__main__':
    o=[]
    for n in sys.argv[2:]: f=globals()[n]; o+=[render(f('f'),scale=SC[n],W=260,H=210,SS=4),render(f('b'),'b',scale=SC[n],W=260,H=210,SS=4)]
    print([q.shape for q in o]); sheet(o,sys.argv[1],7 if max(q.shape[1] for q in o)<80 else 5)
