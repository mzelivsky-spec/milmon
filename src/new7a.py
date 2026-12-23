"""Verze 4.4: duch s maskami (Maskling, Masquerath, Personarch) a severní drak (Nordlit, Fjordrake, Borealisk)."""
from new6 import *
PO=['#7c6c8c','#bcaac4','#e6dcea','#faf6fc','#ffffff','#ffffff']; SHD=['#0b0920','#1a163a','#2e2760','#4a4090','#7466c0','#b4a6ec']; CUR=['#3c0818','#701428','#a8243c','#d8445a','#f48490','#ffc4c0']
def pmat(m): mats(m,po=(PO,dict(gloss=.95)),sh=(SHD,{}),cu=(CUR,{}),go=(GO,G_),no=(['#06040f','#0e0a1c','#1a142e','#2c2448','#4c4074','#8070ac'],{}),vg=VG,gh=GH,re=(RD,G_),bl=(BL,G_),gr=(TE,G_),pk=(PK,G_),ye=(['#8c5c08','#d09414','#f8c830','#ffe470','#fff6b8','#ffffff'],G_),fe=(['#1c1450','#30289c','#4c5cd8','#58a4f0','#90e4f0','#e0fff8'],{}),wh=(WH,{}),pu=(PU,{})); pat(m,cu=('cloth',9,.10),sh=('star',9,1.1,'vg')); return m
def mask(m,g,p,rot,s=1.,mat='po',f='smile',acc='re',trim='go',gl='vg'):
    """porcelánová maska: tvář míří po +x, f = nálada"""
    m.at(p,rot); q=lambda x,y,z:(p[0]+x*s,p[1]+y*s,p[2]+z*s)
    m.ell(mat,g,q(0,1,0),(4.2*s,11*s,9*s),None,1); m.ell(mat,g,q(.4,-7,0),(3.6*s,6.6*s,5.6*s),None,4*s); m.ell(mat,g,q(3.8,-1.4,0),(2*s,3.6*s,1.7*s),None,2*s)
    m.chain(trim,g+'t',[q(-.8,1+11.4*math.cos(a)-(3.4 if math.cos(a)<-.5 else 0),9.4*math.sin(a)*(1 if math.cos(a)>-.4 else .76)) for a in np.linspace(0,TAU,19)],[1.15*s]*19,0)
    for z in(1,-1):
        if f in('smile','joy'): m.chain('no',g+f'e{z}',[q(3.6,2,z*6.4),q(4.4,4.6,z*4.2),q(4.4,3,z*2)],[1*s,1.5*s,1*s],0)
        elif f=='cry': m.chain('no',g+f'e{z}',[q(3.6,1.6,z*6.6),q(4.4,2.4,z*4.4),q(4.4,4.6,z*2)],[1*s,1.5*s,1*s],0); m.ell('gh',g+f'd{z}',q(4,-3.4,z*5),(1.1*s,2*s,1.1*s),None,0)
        elif f=='rage': m.chain('no',g+f'e{z}',[q(3.6,5.6,z*6.8),q(4.4,2.8,z*4),q(4.4,1.6,z*2)],[1.1*s,2*s,1*s],0); m.ell(gl,g+f'g{z}',q(5.6,2.6,z*4),(1*s,.9*s,1.2*s),None,0)
        else: m.ell('no',g+f'e{z}',q(3.6,2.8,z*4.3),(1.7*s,2.5*s,2.5*s),(0,z*-14,0),0); m.ell(gl,g+f'g{z}',q(5,2.8,z*4.5),(1*s,1.3*s,1.3*s),None,0)
        m.ell(acc,g+f'c{z}',q(3.1,-2.8,z*5.6),(1.2*s,1.7*s,1.7*s),None,0)
    Y={'smile':(-6,-8.6),'joy':(-5,-10),'cry':(-9.4,-7),'rage':(-9,-7.2),'blank':(-7.8,-8.2)}[f]; m.chain('no' if f!='blank' else acc,g+'m',[q(3.2,Y[0],-3.6),q(4.2,Y[1],-1.6),q(4.4,Y[1],1.6),q(3.2,Y[0],3.6)],[.7*s,(1.8 if f=='joy' else 1)*s,(1.8 if f=='joy' else 1)*s,.7*s],0)
    m.ell(acc,g+'j',q(3.8,9,0),(1.4*s,2.2*s,1.5*s),None,0); m.home()
def ghand(m,mat,g,p,d,s=1.,side=(0,0,1),op=.5):
    """hubená přízračná ruka s dlouhými prsty"""
    p=A(*p); d=N(d); w=N(A(*side)-d*(A(*side)@d)); u=np.cross(d,w); m.ell(mat,g,tuple(p),(3.8*s,3.8*s,3.8*s),None,1)
    for i,t in enumerate((-1,-.35,.35,1)): e=p+d*(9-abs(t)*1.4)*s+w*t*(4+op*4)*s; k=(p*.45+e*.55)+u*1.8*s; m.chain(mat,g,[tuple(p+w*t*2.6*s),tuple(k),tuple(e+d*3*s-u*1.4*s)],[1.7*s,1.4*s,.6*s],1)
    m.chain(mat,g,[tuple(p-w*2.6*s),tuple(p-w*6*s+d*2*s+u*2*s),tuple(p-w*6.4*s+d*6*s+u*3*s)],[1.6*s,1.3*s,.6*s],1)
def ribb(m,mat,g,P,r): Q=bez(P,14); m.chain(mat,g,Q,[r*(.7+.3*math.sin(i*1.1))*(1-(i/14)**3*.8) for i in range(15)],1)
def drape(m,mat,g,top,bot,w,n=5,edge='go',t=2.4):
    """svislý závěs: řada záhybů od top k bot"""
    top,bot=A(*top),A(*bot); u=N(A(*w)); W=np.linalg.norm(A(*w))
    for i in range(n): k=(i/(n-1)-.5) if n>1 else 0; a=top+u*W*k*.62; b=bot+u*W*k; m.chain(mat,g,[tuple(a),tuple((a+b)/2+u*k*W*.12+A(2.4*(-1)**i,0,0)),tuple(b)],[W/n*.62,W/n*.78,W/n*.86],2)
    P=[tuple(bot+u*W*(j/(n*2-2)-.5)+A(0,-1-(j%2)*1.6,0)) for j in range(n*2-1)]; m.chain(edge,g+'e',P,[1.5]*len(P),0)
# ---------------------------------------------------------------- 1
def maskling():
    m=pmat(Mon()); m.ell('sh','b',(-3,22,0),(15,17,14)); m.ell('sh','b',(-8,38,0),(11,15,11),None,6); m.chain('sh','b',bez([(-12,48,0),(-22,62,0),(-10,70,2),(-6,60,2)],8),[8,7,5.6,4.4,3.4,2.6,2,1.4,.8],4)
    for i,a in enumerate(np.arange(7)*TAU/7+.3): m.chain('sh','b',[(-3+10*math.cos(a),14,10*math.sin(a)),(-3+15*math.cos(a),6,14*math.sin(a)),(-3+(18+3*(i%2))*math.cos(a),1.4,(17+3*(i%2))*math.sin(a))],[6,4,1.2],3)
    for k,(y,r,mt) in enumerate(((33,17,'po'),(30.6,19,'cu'))): [m.blade(mt,f'rf{k}{i}',(-5+9*math.cos(a),y,9*math.sin(a)),(-5+r*math.cos(a),y-3-k*3,r*math.sin(a)),5,1.6,side=(-math.sin(a),0,math.cos(a))) for i,a in enumerate(np.arange(11)*TAU/11+k*.28)]
    mask(m,'mk',(11,41,2),(0,-6,-7),1.42,'po','blank','cu'); mask(m,'m2',(-15,30,-16),(0,190,14),.9,'ye','joy','re') 
    for z,q in((1,(13,24,17)),(-1,(16,26,-13))): m.chain('sh',f'a{z}',[(2,29,z*12),(8,23,z*19),q],[4,3,2.6],2); ghand(m,'sh',f'a{z}',q,(.5,.8,-z*.2),.86,side=(0,0,1))
    mask(m,'m3',(21,14,22),(0,-34,-12),.78,'gr','cry','ye'); m.ell('go','bl',(4,28,15),(2.6,2.6,2.6),None,0); m.ell('go','bl2',(-1,28,-17),(2.6,2.6,2.6),None,0); ribb(m,'cu','rb',[(-8,52,-5),(-26,52,-8),(-28,34,-6),(-40,30,-8)],2.2); ribb(m,'ye','rb2',[(-8,51,-3),(-22,60,-4),(-34,48,-4),(-42,50,-6)],1.7)
    c=(0,30,0); [spark(m,'vg',f's{i}',scr(c,*p,2),3.6) for i,p in enumerate(((27,24),(-26,-10),(24,-14)))]; m.ell('go','tb',(-6.4,60,2),(2.6,2.6,2.6),None,0); return m
def storm_back():
    import storm; return storm.BACK[0]
def plast(m,p,r,q,R,mat,mb,trim,n=9):
    """zavřený plášť přes celá záda (jen pohled zezadu): řasy od ramen k zemi a zlatý lem"""
    import storm
    if not storm.BACK[0]: return
    m.mat('plm',['#4c0c1c','#741828','#9c2434','#bc3440','#d44c50','#ec8074'],pat=('cloth',8,.14),t=(.24,.42,.60,.78,.94)); mat='plm'
    T=np.linspace(math.pi*.5,math.pi*1.5,n); P=[]
    for i,t in enumerate(T):
        c,s=math.cos(t),math.sin(t); k=1 if i%2 else .93; a=(p[0]+r*.8*c,p[1],p[2]+r*1.05*s); mid=(p[0]*.6+q[0]*.4+(r*.55+R*.30)*c*k,p[1]*.52+q[1]*.48,(r*.6+R*.40)*s*k); b=(q[0]+R*.72*c*k,q[1]+(3 if i%2 else 0),R*.98*s*k)
        m.chain(mat,'plst',[a,mid,b],[6.4,8.2*R/36,9.6*R/36],4); P.append(b)
    m.ell(mat,'plst',(p[0]-1,p[1]-1,0),(r*.86,7,r*1.16),None,4); Q=[(b[0]*1.0-1.5,b[1]+2.4,b[2]*1.04) for b in P]
    m.ell(trim,'plst',(q[0],q[1]-3.4,0),(R*2,5.6,R*2),None,0,mode=1); m.ell(trim,'plst',(p[0],p[1]+5.6,0),(r*2,3.4,r*2),None,0,mode=1)
# ---------------------------------------------------------------- 2
def masquerath():
    m=pmat(Mon()); m.chain('sh','b',[(-2,12,0),(-4,34,0),(-4,56,0),(0,74,0)],[25,19,14,12],5)
    for i,a in enumerate(np.arange(13)*TAU/13): r=33+4*(i%2); m.blade('sh' if i%2 else 'pu','hm',(-3+15*math.cos(a),40,15*math.sin(a)),(-3+r*math.cos(a),1.5,r*math.sin(a)),8,2.4,side=(-math.sin(a),0,math.cos(a)),k=2)
    # plášť přes ramena se zlatým lemem
    for z in(1,-1): drape(m,'cu',f'cp{z}',(-6,72,z*14),(-14,12,z*31),(16,0,-z*8),4); m.ell('cu',f'sd{z}',(-3,73,z*13),(11,8,10),None,3); m.ell('go',f'ep{z}',(-1,78,z*15),(7,3.4,7),None,1); [m.chain('go',f'fr{z}{i}',[(4-i*4,76,z*20),(5-i*4.4,69,z*22.4)],[1.1,.8],0) for i in range(4)]
    for k,(n,y,r,L,mt) in enumerate(((13,76,10,23,'fe'),(11,79,8,15,'pu'))): [m.blade(mt,f'co{k}{i}',(-2+r*math.cos(a),y,r*math.sin(a)),(-5+(r+L*.76)*math.cos(a),y+L*(.62-.3*math.cos(a)),(r+L*.8)*math.sin(a)),4.4,1.4,side=(-math.sin(a),0,math.cos(a))) for i,a in enumerate(np.arange(n)*TAU/n)]
    m.ell('sh','hd',(1,94,0),(12,14,12)); mask(m,'mk',(12.4,92,0),(0,-10,-3),1.34,'po','rage','cu','go')
    # trojrohý klobouk s perem
    for i,(a,b) in enumerate(((0,2.1),(2.1,4.2),(4.2,6.28))): p,q=A(24*math.cos(a+.55),112,21*math.sin(a+.55)),A(24*math.cos(b+.55),112,21*math.sin(b+.55)); m.chain('no','ht',[tuple(p),tuple((p+q)/2*A(.62,1,.62)+A(0,2.4,0)),tuple(q)],[1.6,5,1.6],2); m.chain('go','htg',[tuple(p+A(0,1.6,0)),tuple((p+q)/2*A(.66,1,.66)+A(0,7,0)),tuple(q+A(0,1.6,0))],[1,1.3,1],0)
    m.ell('no','ht',(0,112,0),(15,7,14),None,3); m.ell('no','ht',(-1,117,0),(10,6,10),None,3); ribb(m,'fe','pl',[(-4,116,11),(-16,136,14),(-36,132,16),(-46,112,18)],5.4); ribb(m,'pk','pl2',[(-4,116,12),(-14,128,16),(-30,124,20),(-36,108,22)],3.2); gem(m,'vg','hg',(12,113,9),2.6,n=(.7,.2,.7))
    # ruce s maskami na hůlkách
    for z,p,mt,f,ac,rt in((1,(31,58,29),'ye','joy','re',(0,-26,-8)),(-1,(35,68,-26) if not storm_back() else (26,58,-42),'bl','cry','po',(0,6,8))):
        m.chain('sh',f'a{z}',[(0,70,z*16),(12,56,z*27),(p[0]-3,p[1]-9,p[2])],[6,5,3.8],3); m.ell('go',f'cf{z}',(p[0]-6,p[1]-10,p[2]),(4.6,4.6,4.6),None,1); m.cap('go',f'st{z}',(p[0]+1,p[1]-20,p[2]),(p[0]+4,p[1]+4,p[2]),1.3,1.3,0); ghand(m,'sh',f'a{z}',(p[0],p[1]-9,p[2]),(.7,.7,0),1.0,op=.2); mask(m,f'mm{z}',(p[0]+5,p[1]+15,p[2]),rt,1.2,mt,f,ac)
        [ribb(m,'cu' if i else 'ye',f'rb{z}{i}',[(p[0]+3,p[1]+2,p[2]+z*3),(p[0]+9+i*4,p[1]-8,p[2]+z*7),(p[0]+1+i*3,p[1]-20,p[2]+z*6),(p[0]+9+i*2,p[1]-30-i*4,p[2]+z*8)],1.5) for i in range(2)]
    c=(0,60,0); mask(m,'fl',scr(c,-52,36,-10),(0,150,-16),1.05,'gr','smile','ye'); mask(m,'fl2',scr(c,-54,-6,-8),(0,-20,20),.9,'pk','blank','cu'); [spark(m,'vg' if i%2 else 'ye',f's{i}',scr(c,*p,4),4.6) for i,p in enumerate(((50,44),(-38,58),(-60,16),(52,-46)))]
    m.chain('go','cha',bez([(10,72,-10),(16,60,0),(10,72,11)],8),[1.2]*9,0); gem(m,'vg','cg',(14,64,1),3.2,n=(1,0,.2)); plast(m,(-6,74,0),13,(-10,4,0),33,'cu','re','go'); return m
# ---------------------------------------------------------------- 3
def personarch():
    m=pmat(Mon()); c=(-2,64,0)
    # vějíř per a kruh osmi masek za zády
    for i,t in enumerate(np.linspace(-.42,math.pi+.42,17)): L=66+3*math.sin(i*2); a=scr(c,16*math.cos(t),16*math.sin(t)+10,-26); b=scr(c,L*math.cos(t)*1.02,L*math.sin(t)*.98+6,-30); m.blade('fe' if i%2 else 'pu',f'fn{i}',a,b,8.2,1.6,side=sdir(-math.sin(t),math.cos(t))); e=scr(c,(L-9)*math.cos(t)*1.02,(L-9)*math.sin(t)*.98+6,-27); m.ell('ye',f'fe{i}',e,(4.4,4.4,4.4),None,0); m.ell('gr' if i%2 else 'cu',f'fi{i}',tuple(A(*e)+A(*sdir(0,0,2.6))),(2.8,2.8,2.8),None,0)
    m.chain('go','rg',[scr(c,47*math.cos(t),45*math.sin(t)+6,-19) for t in np.linspace(-.5,math.pi+.5,25)],[1.8]*25,0)
    FC=(('pk','joy','cu'),('bl','cry','po'),('ye','smile','re'),('gr','blank','ye'),('re','rage','ye'),('po','smile','cu'),('pu','rage','vg'),('fe','cry','po'))
    for i,(mt,f,ac) in enumerate(FC): t=-.36+i*(math.pi+.72)/7; mask(m,f'h{i}',scr(c,48*math.cos(t),46*math.sin(t)+6,-11),(0,-40+math.cos(t)*16,-math.degrees(math.cos(t))*.18),1.02,mt,f,ac)
    # závěs jako plášť, uvnitř hvězdná tma
    for z in(1,-1):
        drape(m,'cu',f'cp{z}',(-4,80,z*15),(-8+z*4,5,z*44),(30,0,-z*16),6); m.ell('cu',f'sd{z}',(-2,82,z*14),(13,9,12),None,3); m.ell('go',f'ep{z}',(0,88,z*17),(9,4,9),None,1); [m.chain('go',f'fr{z}{i}',[(7-i*4,86,z*24),(8-i*4.4,76,z*27)],[1.3,.9],0) for i in range(5)]; m.chain('go',f'ta{z}',[(10,70,z*20),(14,50,z*27),(7,40,z*31)],[1.6,1.6,1.6],0); m.ell('go',f'tb{z}',(7,38,z*31),(3,3,3),None,0); m.chain('ye',f'tc{z}',[(7,36,z*31),(8,26,z*32)],[2.6,3.4],0)
    m.chain('sh','b',[(2,10,0),(0,34,0),(-1,58,0),(0,82,0)],[24,18,14,13],5); [m.blade('sh' if i%2 else 'pu','hm',(1+13*math.cos(a),36,13*math.sin(a)),(1+(30+4*(i%2))*math.cos(a),1.5,(30+4*(i%2))*math.sin(a)),8,2.4,side=(-math.sin(a),0,math.cos(a)),k=2) for i,a in enumerate(np.arange(11)*TAU/11)]
    for k,(y,r) in enumerate(((88,25),(91.4,20))): [m.blade('po',f'rf{k}{i}',(1+10*math.cos(a),y+2,10*math.sin(a)),(2+r*math.cos(a),y-1,r*math.sin(a)),5.2,1.8,side=(-math.sin(a),0,math.cos(a))) for i,a in enumerate(np.arange(14)*TAU/14+k*.22)]
    # čtyři ruce, provázky a loutka hvězdy
    for i,(z,p,d) in enumerate(((1,(36,68,31),(.8,-.5,.1)),(-1,(40,74,-25),(.8,-.5,0)),(1,(30,42,41),(.7,.7,.2)),(-1,(35,44,-34),(.7,.7,-.1)))):
        y=78-(i//2)*13; m.chain('sh',f'a{i}',[(0,y,z*15),(14,y-12+(i//2)*-2,z*28),tuple(A(*p)-N(d)*5)],[6,5,3.6],3); m.ell('go',f'cf{i}',tuple(A(*p)-N(d)*7),(4.8,4.8,4.8),None,1); ghand(m,'sh',f'a{i}',p,d,1.16,op=.7)
        if i<2: [m.cap('gh',f'str{i}{j}',(p[0]+6,p[1]-7,p[2]+(j-1)*4),(p[0]+4+j,p[1]-26,p[2]*.7+(j-1)*3),.42,.42,0) for j in range(3)]
    star(m,'ye','lt',(42,41,3),7,u=sdir(1,0),t=2.4,n=5,inn=.5); m.ell('no','lt1',tuple(A(42,42,3)+A(*sdir(-2,0,3))),(1,1.5,1),None,0); m.ell('no','lt2',tuple(A(42,42,3)+A(*sdir(2,0,3))),(1,1.5,1),None,0)
    # hlava: zlatobílá maska a koruna
    m.ell('sh','hd',(2,105,0),(13,15,13)); mask(m,'mk',(14.4,102,0),(0,-12,0),1.62,'po','blank','cu','go','gh'); m.poly('go','hf',(17.5,107,3),(0,0,1),(0,1,0),[(-14,-3),(14,-3),(14,1),(-14,1)],.6,.3) if 0 else None
    for i,t in enumerate(np.linspace(-1.35,1.35,7)): h=24-abs(i-3)*3.6; m.crystal('go',f'cr{i}',(5+8*math.cos(t),116,14*math.sin(t)),(3+13*math.cos(t),116+h,21*math.sin(t)),3.4,6,.6); m.ell('vg' if i%2 else 'cu',f'cj{i}',(3.4+13*math.cos(t),117+h,21*math.sin(t)),(2.5,2.5,2.5),None,0)
    m.chain('go','crb',[(5+9*math.cos(t),116,15*math.sin(t)) for t in np.linspace(-2.2,2.2,13)],[2.8]*13,0); gem(m,'gh','crg',(15.6,117,0),3.4,n=(1,0,0)); gem(m,'vg','bg',(16,80,0),4,n=(1,0,0))
    [m.ell('ye',f'fl{i}',(34*math.cos(a),2.6,34*math.sin(a)),(3.4,2.6,3.4),None,0) for i,a in enumerate(np.linspace(-1.1,1.6,8))]; plast(m,(-4,84,0),15,(-8,4,0),42,'cu','re','go'); return m
# ================================================================ severní drak
NI=['#4a628c','#7f9cc4','#b4cfe8','#dcecf8','#f6fbff','#ffffff']; NB=['#141c4c','#24387c','#3c60b0','#6494d8','#a0c8f4','#dcf0ff']; NC_=['#7c90b8','#b4c8e0','#dce8f4','#f4faff','#ffffff','#ffffff']
AU1=(['#06483c','#0a7c5c','#18b880','#4cecac','#a4ffd8','#f0fff8'],dict(b=-.16,glow=1)); AU2=(['#0a3c70','#1470ac','#20acd8','#5ce4f8','#b4f8ff','#f4ffff'],dict(b=-.16,glow=1)); AU3=(['#34187c','#6030c4','#9058f0','#bc90ff','#dcc8ff','#f8f0ff'],dict(b=-.16,glow=1)); AU4=(['#781468','#bc3498','#f060c4','#ff9ce0','#ffd0f0','#fff4fc'],dict(b=-.16,glow=1))
def nmat(m): mats(m,ni=(NI,{}),nb=(NB,{}),nc=(NC_,dict(w=1.1)),a1=AU1,a2=AU2,a3=AU3,a4=AU4,ey=(['#08785c','#30e09c','#a0ffd0','#e8fff4','#ffffff','#ffffff'],dict(w=2.4,b=.2,glow=1)),ic=IC,gh=GH,go=(GO,G_),no=(['#080c24','#141c40','#243060','#3c4c88','#6c80bc','#b0c0ec'],{}),wh=(WH,{}),mo_=(['#4c1848','#843060','#c45c80','#f090a0','#ffc4c4','#ffe8e4'],{}),bo=(['#5c6c94','#94a8cc','#c8d8ec','#ecf4fc','#ffffff','#ffffff'],{}),an=(['#3c4470','#6478a8','#98b0d8','#ccdff4','#f2faff','#ffffff'],G_)); pat(m,a1=('stripe',13,.62,'a2',(.35,1,.2)),a2=('stripe',13,.66,'a1',(.35,1,.2)),a3=('stripe',13,.66,'a4',(.35,1,.2)),a4=('stripe',13,.62,'a3',(.35,1,.2)),ni=('fur',2.8,.09),nb=('scale',5.2,.15),nc=('fur',2.6,.07)); return m
def antler(m,mat,g,P,r,T): Q=bez(P,10); m.chain(mat,g,Q,list(np.linspace(r,.7,len(Q))),1); [m.chain(mat,g,[tuple(Q[i]),tuple(A(*Q[i])+A(*d)*.55+A(0,1,0)),tuple(A(*Q[i])+A(*d))],[r*(1-i/12)*.8,r*(1-i/12)*.55,.5],1) for i,d in T]
def dhead(m,g,p,rot,s=1.,op=0,mane=1,bl='nb',ant=1):
    """hlava severního draka, čenich po +x"""
    m.at(p,rot); f=lambda x,y,z:(p[0]+x*s,p[1]+y*s,p[2]+z*s); e=lambda mt,x,y,z,a,b,c,r=None,k=3,mode=0,gg=None:m.ell(mt,gg or g,f(x,y,z),(a*s,b*s,c*s),r,k*s,mode=mode)
    e(bl,0,2,0,13,11,11.4); m.cap(bl,g,f(6,1,0),f(25,-2.4,0),8*s,5*s,5*s); e(bl,27,-1,0,5,4.6,5.8,None,3); e('ni',10,8.4,0,13,3.6,6,None,3,1); m.cap('nc',g+'j',f(3,-7,0),f(21,-9.4-op,0),6*s,3.4*s,3*s); m.cap('mo_',g+'m',f(6,-5.4,0),f(21,-5.4-op*.5,0),4.4*s,2.6*s,0)
    for z in(1,-1):
        [m.crystal('wh',f'{g}u{z}{i}',f(12+i*4.4,-4.4,z*(5.6-i*.4)),f(12.4+i*4.4,-8.8-(i==3)*2,z*(5.4-i*.4)),1.4*s,5,.85) for i in range(4)]
        if op: [m.crystal('wh',f'{g}l{z}{i}',f(11+i*4.4,-8.6-op*(.4+i*.16),z*4.4),f(11.4+i*4.4,-4.8-op*(.4+i*.16),z*4.6),1.2*s,5,.85) for i in range(3)]
        m.ell('no',g+f'yo{z}',f(9.6,5,z*8.2),(4.2*s,3*s,2.4*s),(0,0,-16),0); m.ell('ey',g+f'y{z}',f(10.6,5,z*9.4),(3.6*s,2.4*s,2.2*s),(0,0,-16),0); m.ell('no',g+f'yp{z}',f(12,4.8,z*10.9),(.9*s,2*s,1.2*s),None,0); e(bl,8,8.4,z*8,7.4,2.6,3.4,(0,0,-16),2); e('no',30,1,z*3,1.3,1.1,1.2,None,0,0,g+f'ns{z}')
        m.blade('nc',g+f'er{z}',f(-3,6,z*9),f(-20,16,z*21),5.4*s,1.8*s,side=(0,.3,1),k=1); m.blade('a3',g+f'ei{z}',f(-4.6,7.4,z*10.4),f(-16.6,14.4,z*19.6),2.6*s,1*s,side=(0,.3,1),k=0)
        if mane: [m.blade('nc',g+f'c{z}{i}',f(-3-i*1.6,-3-i*2,z*8.6),f(-20-i*2,-12+i*6-7,z*(15+i*2)),5*s,2.2*s,side=(0,1,0),k=1.5) for i in range(3)]
        if ant: antler(m,'an',g+f'an{z}',[f(-2,11,z*6.4),f(-14,24,z*12),f(-8,42,z*20),f(-22,56*ant,z*25)],3.6*s,((3,(9*s,11*s,z*2*s)),(5,(11*s,12*s,z*5*s)),(7,(-11*s,8*s,z*4*s))))
    for i in range(3): m.crystal('ic',g+f'ib{i}',f(8+i*5,-12-op*(.4+i*.2),0),f(7+i*5,-21-op*(.5+i*.2)-(i==1)*4,0),2.2*s,6,.9)
    m.home()
def rune(m,mat,p,s=1,k=0): U=(((0,-6,0,6),(0,6,5,2),(0,1,5,-3)),((-4,-6,0,6),(0,6,4,-6),(-2,-1,2,-1)),((0,-6,0,6),(-4,3,4,-1)),((-4,-6,4,6),(4,-6,-4,6)))[k%4]; [m.cap(mat,f'ru{p[0]:.0f}{p[1]:.0f}{i}',scr(p,a*s,b*s,1),scr(p,c*s,d*s,1),.95*s,.95*s,0) for i,(a,b,c,d) in enumerate(U)]
# ---------------------------------------------------------------- 1
def nordlit():
    m=nmat(Mon()); m.ell('nb','b',(-4,20,0),(15,15,13.4)); m.ell('nb','b',(-1,30,0),(10,11,10),None,5); m.ell('nc','b',(5,19,0),(10,13,10.4),None,3,mode=1)
    for z in(1,-1): m.ell('nb',f'l{z}',(-3,11,z*12),(9.4,9,6),None,3); m.ell('nc',f'l{z}',(7,4,z*13),(8,4,5.6),None,2); m.cap('nb',f'a{z}',(6,27,z*9),(13,14,z*8),4.6,3.8,3); m.ell('nc',f'a{z}',(14,11,z*7.8),(4.6,3.6,4),None,2); [m.crystal('ic',f'c{z}{q}',(13.6,4,z*13+q),(18,2.6,z*13+q*1.2),1.3,5,.85) for q in(-2.6,0,2.6)]
    wing(m,'w1',(-10,31,9),(-.68,.10,.72),.44,bone='bo',M=('a1','a2','a3'),claw='ic',k=.62,pan=('a1','a2','a3','a4')); wing(m,'w2',(-8,31,-9),(.24,.30,-.9),.44,bone='bo',claw='ic',k=.62,pan=('a1','a2','a3','a4'))
    P=bez([(-15,16,0),(-36,8,4),(-44,26,8),(-32,38,8)],10); m.chain('nb','tl',P,[8,7.4,6.6,5.8,5,4.2,3.6,3,2.6,2.2,2],3); [m.blade(('a1','a2','a3')[i%3],f'tf{i}',tuple(P[-1]),tuple(A(*P[-1])+A(*d)),4.6,1.6,side=(0,0,1),k=0) for i,d in enumerate(((10,13,0),(0,17,2),(-11,11,-1),(8,4,3)))]
    # límec z husté srsti
    [m.blade('nc','mn',(-1+8*math.cos(a),35,8*math.sin(a)),(0+18*math.cos(a),26+(-3 if i%2 else 1),17*math.sin(a)),7,3,side=(-math.sin(a),0,math.cos(a)),k=2) for i,a in enumerate(np.arange(12)*TAU/12)]
    m.at((2,44,0),(0,-10,2)); m.ell('nb','h',(3,50,0),(16,14.4,15)); m.ell('nb','h',(13,45,0),(11,8.4,10.4),None,5); m.ell('nc','h',(15,42.6,0),(9.4,6.4,9.4),None,3,mode=1); m.ell('ni','h',(4,61,0),(12,5,10),None,3,1)
    for z in(1,-1):
        m.ell('no',f'yo{z}',(13.6,51.6,z*9.8),(4.2,6.4,4.4),(0,z*-34,0),0); m.ell('a1',f'yg{z}',(15.8,50.4,z*10.8),(2.8,4.6,3.2),(0,z*-34,0),0); m.ell('no',f'yp{z}',(17.6,50.6,z*11.6),(1.3,2.6,1.6),None,0); m.ell('wh',f'yw{z}',(17.4,53.6,z*11.4),(1.2,1.6,1.4),None,0); m.ell('mo_',f'ck{z}',(15.6,43.4,z*9.6),(1.6,1.3,2),None,0); m.ell('no',f'ns{z}',(23.6,46.6,z*2.6),(1,.9,1),None,0)
        m.blade('nc',f'er{z}',(-2,55,z*12),(-18,70,z*28),7.4,2.2,side=(.3,.3,1),k=1); m.blade('a3',f'ei{z}',(-2,56,z*13.6),(-14.6,67.6,z*26),3.8,1,side=(.3,.3,1),k=0); m.chain('an',f'an{z}',bez([(-1,61,z*7),(-7,70,z*10),(-4,77,z*13)],5),[3,2.7,2.3,1.9,1.4,.8],1); m.chain('an',f'an{z}',[(-5,69,z*10),(1,75,z*11)],[1.8,.6],1)
    m.chain('no','mo',[(21.4,41.6,-4),(22.6,40.2,-2),(22.8,41,0),(22.6,40.2,2),(21.4,41.6,4)],[.6]*5,0); m.crystal('wh','t1',(21.6,41,3),(22,38.4,3),1,5,.85); m.blade('nc','h',(6,64,0),(-6,74,0),4.6,2.4,side=(0,0,1),k=1); m.blade('nc','h',(9,63,2),(4,73,4),3.8,2,side=(0,0,1),k=1); m.home()
    c=(0,36,0); [spark(m,'gh',f's{i}',scr(c,*p,2),3.6) for i,p in enumerate(((34,30),(-34,40),(36,-18)))]; return m
# ---------------------------------------------------------------- 2
def fjordrake():
    m=nmat(Mon()); m.ell('nb','b',(14,44,0),(17,17,14)); m.ell('nb','b',(-6,43,0),(20,13,12)); m.ell('nb','b',(-24,42,0),(15,14.6,13)); m.ell('nc','b',(12,34,0),(19,10,10.4),None,3,mode=1); m.ell('ni','b',(-6,56,0),(30,6,7),None,3,mode=1)
    for z,dx in((11,2),(-11,10)):
        g=f'l{z}'; m.ell('nb',g,(16,42,z),(10,13,7.4),None,4); m.cap('nb',g,(16,38,z),(17+dx*.6,24,z),7.4,5.6,3); m.cap('nb',g,(17+dx*.6,24,z),(18+dx,9,z),5.4,4.4,3); m.ell('nc',g,(22+dx,4,z),(9.4,4,7),None,2); [m.crystal('ic',f'{g}{q}',(29+dx,3.6,z+q),(36+dx,1.2,z+q*1.2),1.8,5,.85) for q in(-3.8,0,3.8)]; [m.blade('nc',g,(14+dx*.6,24,z*(1+.12*q)),(5+dx*.6,14,z*(1+.2*q)),4,2,side=(0,0,1),k=1) for q in(-1,1)]; ring(m,'go',g+'r',(17.6+dx*.8,16,z),6,6,1.7,14)
        g=f'h{z}'; d=-dx*.8; m.ell('nb',g,(-24+d*.3,38,z),(12,15,8),None,4); m.cap('nb',g,(-18+d*.5,28,z),(-16+d*.6,22,z),7.6,5.4,4); m.cap('nb',g,(-16+d*.6,22,z),(-29+d,11,z),5.4,4.4,3); m.ell('nc',g,(-24+d,4,z),(9.4,4,7),None,2); [m.crystal('ic',f'{g}{q}',(-17+d,3.6,z+q),(-10+d,1.2,z+q*1.2),1.8,5,.85) for q in(-3.8,0,3.8)]
    # čtyři křídla
    for i,(o,d,s,up) in enumerate((((2,54,10),(-.60,.16,.76),.70,(0,1,0)),((6,54,-10),(.20,.34,-.86),.70,(0,1,0)),((-16,52,10),(-.86,-.12,.50),.50,(0,1,.1)),((-12,52,-10),(-.30,.10,-.94),.46,(0,1,0)))): wing(m,f'w{i}',o,d,s,up=up,bone='bo',claw='ic',k=.8,pan=('a1','a2','a3','a4') if i<2 else ('a2','a3','a4','a1'))
    T=bez([(-36,42,0),(-62,34,4),(-74,58,10),(-92,54,14)],11); m.chain('nb','tl',T,[11,10,9.2,8.4,7.6,6.8,6,5.2,4.6,4,3.4,3],3); [m.crystal('ic',f'ts{i}',tuple(A(*T[i])+A(0,5,0)),tuple(A(*T[i])+A(-5,15-i*.7,0)),3-i*.12,6,.8) for i in range(1,10)]; [m.blade(('a1','a2','a3')[i%3],f'tf{i}',tuple(T[-1]),tuple(A(*T[-1])+A(*q)),6,1.8,side=(0,0,1)) for i,q in enumerate(((-22,10,2),(-14,20,4),(-18,-4,0)))]
    m.chain('nb','nk',bez([(18,50,0),(22,68,0),(34,78,0)],6),[14,12.6,11.6,10.8,10.2,9.8,9.6],4)
    for j in range(3): [m.blade('nc','mn',(17+j*5+9*math.cos(a),54+j*9,9*math.sin(a)),(11+j*5+(19-j)*math.cos(a),42+j*9+(-3 if i%2 else 1),(19-j)*math.sin(a)),7,3,side=(-math.sin(a),0,math.cos(a)),k=2) for i,a in enumerate(np.arange(10)*TAU/10+j*.3)]
    ring(m,'go','tq',(23,72,0),12.6,12.4,2.6,20,ty=-3); gem(m,'a1','tg',(35.4,68.6,0),3.6,n=(1,0,0)); [m.crystal('ic',f'bk{i}',(6-i*9,57-i*.6,(-1)**i*1.6),(0-i*10.4,73-i*2.4,(-1)**i*2.4),4-i*.3,6,.8) for i in range(5)]
    [m.poly('a1','b',(6-i*13,46-i*.4,0),(1,0,0),(0,1,0),P,60,.3,mode=1) for i,P in enumerate(([(-1,-6),(1,-6),(1,1),(5,4),(4,6),(1,3.6),(1,6),(-1,6)],[(-1,-6),(1,-6),(1,6),(-1,6),(-5,1),(-4,-.6),(-1,2.4)],[(-4,-5),(-2,-6),(0,3),(2,-6),(4,-5),(1,6),(-1,6)]))]
    dhead(m,'hd',(38,84,0),(0,-8,4),1.02,5,ant=.86); c=(0,56,0); [spark(m,'gh' if i%2 else 'a1',f's{i}',scr(c,*p,2),4.4) for i,p in enumerate(((56,-20),(-30,62),(40,56)))]; return m
# ---------------------------------------------------------------- 3
def borealisk():
    m=nmat(Mon()); c=(0,64,0)
    # šest křídel z polární záře
    for i,(o,d,s,up,pn) in enumerate((((-8,82,12),(-.88,.20,.44),.94,(.12,1,0),('a1','a1','a2','a3')),((-4,82,-12),(.70,.26,-.66),.86,(-.10,1,0),('a1','a1','a2','a3')),((-12,64,13),(-.90,-.16,.40),.86,(.1,1,.1),('a2','a3','a3','a4')),((-6,64,-13),(.78,-.12,-.62),.76,(0,1,0),('a2','a3','a3','a4')),((-12,48,12),(-.82,-.46,.36),.66,(.2,1,0),('a3','a4','a4','a1')),((-6,48,-12),(.74,-.42,-.55),.58,(0,1,0),('a3','a4','a4','a1')))): wing(m,f'w{i}',o,d,s,up=up,bone='bo',claw='ic',k=1.0-.06*i,pan=pn)
    # tělo jako vztyčený had
    B=bez([(-52,9,-4),(-20,2,14),(26,8,16),(18,30,-2),(-18,36,-4),(-14,62,0),(2,84,0),(10,96,0)],20); m.chain('nb','b',B,[3,4.6,6.4,8,9.6,11,12,13,13.8,14.4,14.8,15,15,15,14.8,14.4,13.8,13,12.2,11.6,11],5)
    for i in range(9,21): p=A(*B[i]); q=A(*B[min(i+1,20)])-A(*B[i-1]); n=N(A(q[1],-q[0],0)); n=n if n[0]>0 else -n; m.ell('nc',f'be{i}',tuple(p+n*8),(8,4.6,10.4-abs(i-14)*.3),(0,0,math.degrees(math.atan2(n[1],n[0]))),0)
    for i in range(3,19): p=A(*B[i]); q=N(A(*B[i+1])-A(*B[i-1])); n=N(A(-q[1],q[0],0)); n=n if n[0]<0 or i<9 else -n; n=A(0,1,0) if i<8 else n; m.crystal('ic',f'bk{i}',tuple(p+n*10),tuple(p+n*(22+3*math.sin(i))+A(-3,3,0)),4.2,6,.8)
    # přední tlapy
    for z in(1,-1): m.ell('nb',f'a{z}',(4,72,z*15),(10,11,8),None,4); m.cap('nb',f'a{z}',(6,68,z*17),(20,54,z*23),7.4,5.8,3); m.cap('nb',f'a{z}',(20,54,z*23),(33,60,z*17),5.6,4.8,3); m.ell('nc',f'a{z}',(37,60,z*15.6),(6.4,5.4,6),None,2); [m.crystal('ic',f'c{z}{q}',(40,60.6,z*15.6+q),(49,57,z*14.6+q*1.5),2,6,.85) for q in(-4,0,4)]; [m.blade('nc',f'a{z}',(16,56,z*23),(5+i*3,44-i*2,z*(29+i*2)),4.4,2,side=(0,0,1),k=1) for i in range(3)]; ring(m,'go',f'br{z}',(26,57,z*20.4),6.8,6.8,1.9,14,ty=4)
    m.ell('gh','or',(46,64,0),(8,8,8),None,0); [m.chain('a1' if k else 'a3',f'orr{k}',[tuple(A(46,64,0)+A(*sdir(13*math.cos(t),5*math.sin(t)*(1 if k else -1)+3*math.cos(t)*(1 if k else -1),9*math.sin(t)))) for t in np.linspace(0,TAU,17)],[.9]*17,0) for k in range(2)]
    # hříva
    for j in range(5): p=A(*bez([(-4,70,0),(4,88,0),(14,98,0)],4)[j]); [m.blade('nc' if (i+j)%4 else 'a2','mn',tuple(p+A(8*math.cos(a),3,9*math.sin(a))),tuple(p+A(-8+(19-j)*math.cos(a),-12+(-4 if i%2 else 0),(21-j)*math.sin(a))),7.4,3,side=(-math.sin(a),0,math.cos(a)),k=2) for i,a in enumerate(np.arange(11)*TAU/11+j*.3)]
    ring(m,'go','tq',(3,83,0),14.6,14.4,2.8,22,ty=-4); gem(m,'a4','tg',(18.6,78,0),4.2,n=(1,-.1,0))
    dhead(m,'hd',(17,103,0),(0,-12,-2),1.2,9,ant=.72)
    T=A(*B[0]); [m.blade(('a1','a2','a3','a4')[i%4],f'tf{i}',tuple(T),tuple(T+A(*q)),7,1.8,side=(0,0,1)) for i,q in enumerate(((-26,8,-2),(-20,22,-3),(-24,-4,0),(-8,28,-4)))]
    # kruh run
    [rune(m,'a1' if i%2 else 'gh',scr(c,*p,6),1.0,i) for i,p in enumerate(((52,-46),(-58,-44),(30,-58),(-30,60)))]; [spark(m,'gh' if i%2 else 'a4',f's{i}',scr(c,*p,2),4.6) for i,p in enumerate(((66,-18),(-70,-38),(70,58),(-52,66)))]; return m
B8=dict(maskling=(155,maskling,1.06,dict(b=1.16,yaw=46)),masquerath=(156,masquerath,.90,dict(b=1.08,yaw=42)),personarch=(157,personarch,.86,dict(b=1.04,yaw=44)),nordlit=(158,nordlit,1.02,dict(b=1.14,yaw=46,yb=62)),fjordrake=(159,fjordrake,.92,dict(b=1.02,yaw=40,yb=58)),borealisk=(160,borealisk,.77,dict(b=1.0,yaw=42,yb=14)))
import det; det.ALL.update(B8)
if __name__=='__main__': det.run6(sys.argv[1:],list(B8),'/home/claude/m3/t/new7a.png',3)
