"""Verze 4.3: mlžný vlk (Fogling, Howlmist, Cerbermist) a mýtický Eluni."""
from det import *
MI=['#323c60','#54668e','#8498be','#b4c6e0','#dfe9f6','#ffffff']; DP=['#15152e','#262a50','#404878','#6270a2','#92a2ca','#c8d4ea']; CL=['#6474a0','#98aacc','#c2d0e8','#e4ecf8','#ffffff','#ffffff']
GH=(['#2468c0','#50aef2','#92e0ff','#d0f6ff','#ffffff','#ffffff'],dict(w=1.6,b=.15,glow=1)); IC=(['#3c70b4','#6cace0','#a4dcf8','#d8f4ff','#ffffff','#ffffff'],G_); VG=(['#5828b0','#8c54e8','#bc94ff','#e4d0ff','#ffffff','#ffffff'],dict(w=1.6,b=.15,glow=1))
def wm(m): mats(m,mi=(MI,dict(fur=.05)),dp=(DP,dict(fur=.04)),cl=(CL,dict(w=1.2)),gh=GH,ic=IC,vg=VG,no=(['#0a0a1a','#1a1a34','#2e3054','#4c5080','#7c82b0','#b4bce0'],dict(w=1.3)),wh=(WH,{}),mo_=(['#5c1c44','#94305c','#d05c80','#f498a8','#ffc8cc','#ffe8e8'],{}),st=(ST,G_),go=(GO,G_)); pat(m,mi=('fur',3.1,.10),dp=('fur',3,.12),cl=('mot',7,.08)); return m
def fog(m,g,L,k=3,mat='cl'): [m.ell(mat,g,(x,y,z),(r,r*.86,r),None,k) for x,y,z,r in L]
def wisp(m,mat,g,P,r,k=2): Q=bez(P,9); m.chain(mat,g,Q,[r*(.62+.38*math.sin(math.pi*min(1,i/7)))*(1-(i/(len(Q)-1))**2.4*.93) for i in range(len(Q))],k)
EY=dict(B='#0c1030',C='#6ce0ff',W='#ffffff',V='#b088ff')
def whead(m,g,p,rot,s=1.,op=0,eye='gh',ears=1,mat='mi',big_=0):
    """vlčí hlava: p = týl, čenich míří po +x"""
    m.at(p,rot); f=lambda x,y,z:(p[0]+x*s,p[1]+y*s,p[2]+z*s); e=lambda mt,x,y,z,a,b,c,r=None,k=3,mode=0:m.ell(mt,g,f(x,y,z),(a*s,b*s,c*s),r,k*s,mode=mode)
    e(mat,0,0,0,13,11.6,11.6); m.cap(mat,g,f(6,-1,0),f(21,-3,0),7.6*s,4.6*s,5*s); e('dp',8,6.4,0,13,4.4,5.6,None,3,1); e('cl',7,-8,0,12,5,9.4,None,3,1)
    if op: m.cap(mat,g+'j',f(3,-8,0),f(17,-9-op,0),5.4*s,3*s,3*s); m.cap('mo_',g+'m',f(6,-6.4,0),f(17,-6-op*.55,0),3.8*s,2.2*s,0); m.cap('mo_',g+'t',f(8,-7.6-op*.3,0),f(19,-7.4-op*.75,0),2.2*s,1.8*s,1)
    for z in(1,-1):
        for x,h in((18.6,5.2),(14.4,3.6),(10.6,3)): m.crystal('wh',f'{g}T{z}{x}',f(x,-5.6,z*3.3),f(x+.5,-5.6-h,z*3.5),1.35*s,5,.85)
        if op: [m.crystal('wh',f'{g}B{z}{x}',f(x,-7.4-op*(x/20.),z*2.4),f(x,-3.6-op*(x/20.),z*2.7),1.15*s,5,.85) for x in(16.4,12.6)]
        if ears: m.cap(mat,g,f(-5,7,z*7),f(-15,24,z*12.4),6*s,1.1*s,3*s); m.blade('dp',f'{g}e{z}',f(-2.4,8.6,z*7.6),f(-12.6,22.4,z*12.6),3.6*s,1*s,side=(0,0,1))
        for i,(a,b) in enumerate(((-3,-5),(2,0),(7,5))): m.blade(mat,g,f(-3,-3+a,z*9),f(-16,-7+b*1.5,z*(16+i)),3.8*s,2.4*s,side=(0,1,0),k=1.5)
        m.ell(eye,f'{g}y{z}',f(8.6,3.2,z*7.8),(4.5*s,2.9*s,2.6*s),(0,0,-22),0); m.cap('dp',g,f(4.6,6.6,z*8),f(12.6,4,z*6.4),1.9*s,1.3*s,1*s)
    m.ell('no',g+'n',f(25,-1.4,0),(2.8*s,2.2*s,2.8*s),None,0); m.home()
def crescent(m,mat,g,c,R,w,a0,a1,d=-30,n=26): m.chain(mat,g,[scr(c,R*math.cos(t),R*math.sin(t),d) for t in np.linspace(a0,a1,n)],[max(.5,w*math.sin(math.pi*i/(n-1))) for i in range(n)],0)
def soul(m,g,p,s=1,mat='gh'): p=A(*p); m.ell(mat,g,tuple(p),(3.4*s,3.6*s,3.4*s),None,1); m.chain(mat,g,[tuple(p+A(0,2*s,0)),tuple(p+A(*sdir(2.4*s,6*s))),tuple(p+A(*sdir(.6*s,10.5*s)))],[2.4*s,1.4*s,.4],1.5)
# ---------------------------------------------------------------- 1: chomáč mlhy s očima
def fogling():
    m=wm(Mon()); c=(0,34,0)
    # baculatá hlava z mlhy, tělíčko schované za ní, jasný obličej dopředu
    fog(m,'b',[(-10,17,0,14),(-18,19,0,11),(0,14,8,9),(0,14,-8,9)],4,'mi'); fog(m,'hd',[(6,37,0,19),(8,31,11,11),(8,31,-11,11),(2,45,0,13)],5,'mi')
    for z in(1,-1):
        m.cap('mi','hd',(2,48,z*11),(-3,68,z*19),7.6,1.3,3); m.blade('vg',f'e{z}',(6.4,50,z*11.6),(-.6,65.4,z*18.4),4.4,1,side=(0,0,1))
        m.ell('no',f'y{z}o',(22.4,37,z*8.8),(3.4,7.2,5.6),(0,z*-22,0),0); m.ell('gh',f'y{z}g',(24.4,36.2,z*9.2),(2.4,5.6,4.4),(0,z*-22,0),0); m.ell('no',f'y{z}p',(26,36,z*9.0),(1.2,3.6,2.3),(0,z*-22,0),0); m.ell('wh',f'y{z}w',(27,38.8,z*8.2),(.9,1.6,1.4),None,0)
        m.cap('mi',f'p{z}',(8,10,z*8),(16,4.6,z*10),5.4,4.2,2); [m.ell('mi',f'p{z}t{q}',(19.6,3.6,z*10+q*2.6),(2.2,2.4,1.8),None,1) for q in(-1,0,1)]; m.ell('vg',f'ch{z}',(21.6,29.4,z*13.4),(1.8,1.8,2.8),None,0)
        [m.blade('cl','hd',(4,34-i*5,z*17),(-1,30-i*6,z*(25-i)),4.4,2.4,side=(0,1,0),k=2) for i in range(3)]
    m.ell('mi','hd',(20,29.4,0),(7.4,5.4,7.4),None,3); m.ell('no','n',(27.4,31.6,0),(1.9,1.7,2.4),None,0); m.ell('mo_','mo',(25.2,25.8,0),(2,2.5,3.4),None,0); [m.crystal('wh',f't{z}',(27,28,z*2.4),(27.2,25.2,z*2.4),1,5,.85) for z in(1,-1)]
    wisp(m,'mi','tl',[(-24,24,0),(-38,22,6),(-38,42,10),(-48,50,12)],7); wisp(m,'cl','tl2',[(-28,24,3),(-42,30,9),(-40,46,12)],3.2); m.crystal('ic','cr',(17,50,0),(21,62,0),3.2,6,.6)
    for i,(z,h) in enumerate(((-3,9),(3,12))): wisp(m,'cl',f'h{i}',[(-2,53,z),(-9,58,z*1.3),(-14,60+h,z*1.6)],4)
    for i,a in enumerate(np.linspace(.1,TAU+.1,10)[:-1]): m.ell('cl',f'f{i%2}',(-2+27*math.cos(a),3.4,25*math.sin(a)),(8,2.8,7),None,1)
    [soul(m,f's{i}',scr(c,*p,0),.62) for i,p in enumerate(((31,16),(-34,-6)))]; return m
# ---------------------------------------------------------------- 2: mlžný vlk, vyje na měsíc
def howlmist():
    m=wm(Mon()); m.ell('mi','body',(14,45,0),(15,16.4,11.6)); m.ell('mi','body',(-6,46,0),(18,11.4,10)); m.ell('mi','body',(-24,45,0),(13.4,13.6,11)); m.ell('cl','body',(14,32,0),(20,10,8.4),None,3,mode=1); m.ell('dp','body',(-8,58,0),(27,7,7.6),None,3,mode=1)
    for z,dx in((7.6,0),(-7.6,9)):
        g=f'l{z}'; m.cap('mi',g,(15,43,z),(14+dx*.6,27,z),8.2,5,4); m.cap('mi',g,(14+dx*.6,27,z),(17+dx,12,z),4.8,3.4,3); m.cap('cl',g,(17+dx,13,z),(18+dx,4,z),4.2,5,2); m.ell('cl',g,(20+dx,3.2,z),(8,3,6),None,2)
        g=f'h{z}'; d=-dx*.9; m.ell('mi',g,(-24+d*.3,41,z),(10.4,13,6.6),None,4); m.cap('mi',g,(-19+d*.5,32,z),(-17+d*.6,26,z),7,4.8,4); m.cap('mi',g,(-17+d*.6,26,z),(-31+d,15,z),4.8,3.3,3); m.cap('cl',g,(-31+d,15,z),(-29+d,4,z),4,5,2); m.ell('cl',g,(-27+d,3.2,z),(8,3,6),None,2)
    m.cap('mi','body',(18,51,0),(28,66,0),11.4,9,5)
    for i,(x,y,z,l,w) in enumerate(((20,62,7,17,5),(14,60,-8,16,5),(12,60,8,18,5.4),(6,58,-5,16,5),(4,58,5,17,5),(-4,57,0,15,4.6),(24,54,10,13,4.4),(-13,56,2,12,4),(24,54,-10,12,4.4),(-21,55,-1,10,3.6))): m.blade('dp' if i%2 else 'mi','mane',(x,y,z),(x-l,y+l*.62,z*1.6),w,3,side=(0,0,1),k=2,curve=3)
    # srpek měsíce na lopatce a svítící runy
    for z in(1,-1): m.poly('gh','body',(8,47,0),(1,0,0),(0,1,0),[(6*math.cos(t),6*math.sin(t)) for t in np.linspace(.9,5.4,12)]+[(2.2+4.4*math.cos(t),4.6*math.sin(t)) for t in np.linspace(5.2,1.1,10)],60,.3,mode=1) if z>0 else None
    [m.poly('gh','body',(-14-i*8,46-i*.8,0),(1,0,0),(0,1,0),[(-2,-3.4),(0,-5),(1.6,0),(0,5),(-2,3.4),(-.6,0)],60,.3,mode=1) for i in range(2)]
    wisp(m,'mi','tl',[(-35,48,0),(-58,40,2),(-54,72,5),(-74,88,8)],9.4); wisp(m,'cl','tl2',[(-42,48,3),(-66,54,4),(-60,86,7)],5); wisp(m,'dp','tl3',[(-38,52,-3),(-54,60,-4),(-46,92,-2)],5)
    whead(m,'head',(27,72,0),(0,-4,30),1.12,8)
    # vytí: měsíční dech stoupá, mlha u nohou, duše
    c=(0,46,0); mats(m,mn=(['#7c94c8','#a4bce4','#cce0f8','#ecf6ff','#ffffff','#ffffff'],dict(b=.12))); pat(m,mn=('mot',8,.14)); q0=(-4,84,0); m.poly('mn','moon',scr(q0,0,0,-34),sdir(1,0),sdir(0,1),[(34*math.cos(t),34*math.sin(t)) for t in np.arange(40)*TAU/40],1.4,1); [m.poly('mn',f'cr{i}',scr(q0,x,y,-32.6),sdir(1,0),sdir(0,1),[(r*math.cos(t),r*.86*math.sin(t)) for t in np.arange(14)*TAU/14],.6,.3) for i,(x,y,r) in enumerate(((20,14,5.4),(23,-4,3.8),(6,24,4.2),(-14,20,3.4),(10,10,2.6)))]; wisp(m,'gh','br',[(46,96,4),(52,104,6),(46,111,5),(54,119,6)],1.9); 
    for i,(x,z,r) in enumerate(((-38,12,8),(-20,18,9),(0,20,8),(24,18,8),(38,6,8),(34,-14,7),(8,-20,7),(-16,-18,7),(-42,-6,7))): m.ell('cl','fg',(x,3.4,z),(r*1.5,r*.44,r),None,2)
    [soul(m,f's{i}',scr(c,*p,0),.8) for i,p in enumerate(((-50,2),(54,-20),(-22,56)))]; [m.crystal('ic',f'ic{i}',(-2-i*9,57-i*.6,0),(-6-i*10,68-i*1.6,0),2.8-i*.2,6,.8) for i in range(3)]; return m
# ---------------------------------------------------------------- 3: tříhlavý přízrak
def cerbermist():
    m=wm(Mon()); m.ell('mi','body',(12,52,0),(20,23,19)); m.ell('mi','body',(-12,52,0),(22,16,15)); m.ell('mi','body',(-32,49,0),(16,17,15)); m.ell('cl','body',(22,40,0),(13,20,13),None,3,mode=1); m.ell('dp','body',(-10,68,0),(34,9,11),None,3,mode=1)
    for z,dx in((15,2),(-15,11)):
        g=f'l{z}'; m.ell('mi',g,(14,50,z),(12,15,8.6),None,4); m.cap('mi',g,(14,44,z),(16+dx*.6,28,z*1.06),10,7,4); m.cap('mi',g,(16+dx*.6,28,z*1.06),(19+dx,12,z*1.06),6.8,5.2,3); m.cap('cl',g,(19+dx,14,z*1.06),(21+dx,5,z*1.06),6.2,7.4,2); m.ell('cl',g,(24+dx,4,z*1.06),(11,4,8.4),None,2); [m.crystal('ic',f'{g}c{q}',(32+dx,4,z*1.06+q),(38+dx,1.4,z*1.06+q*1.2),1.9,5,.85) for q in(-4.4,0,4.4)]
        ring(m,'st',g+'r',(18+dx*.8,19,z*1.06),7.6,7.6,2.2,14); [m.crystal('st',f'{g}s{i}',(18+dx*.8+7*math.cos(a),19,z*1.06+7*math.sin(a)),(18+dx*.8+12.5*math.cos(a),19.6,z*1.06+12.5*math.sin(a)),1.8,5,.85) for i,a in enumerate((.1,1.3 if z>0 else -1.3))]
        g=f'h{z}'; d=-dx*.8; m.ell('mi',g,(-31+d*.3,45,z*.94),(14,17,9),None,4); m.cap('mi',g,(-25+d*.5,34,z),(-22+d*.6,27,z),9.4,6.4,4); m.cap('mi',g,(-22+d*.6,27,z),(-39+d,15,z),6.4,4.8,3); m.cap('cl',g,(-39+d,15,z),(-36+d,5,z),5.6,7,2); m.ell('cl',g,(-33+d,4,z),(10,4,8),None,2)
    # tři krky, hřívy a hlavy
    for i,(z,x,y,yw,pt) in enumerate(((0,34,90,-20,6),(20,33,68,-62,-8),(-6,-10,98,0,0))):
        g=f'n{i}'; m.cap('mi',g,((12,58,z*.5) if i<2 else (2,60,-4)),(x-(4 if i<2 else -4),y-5,z*1.0),14 if i==0 else 11,9.6 if i==0 else 8,5)
        for j,(a,b,q,l) in enumerate(((-6,4,6,20),(-8,2,-6,20),(-2,8,0,21),(-10,-6,8,17),(-10,-6,-8,17),(-13,-1,0,18))): m.blade('dp' if j%2 else 'mi',g+'m',(x+a*(1 if i<2 else -1),y+b-6,z+q),(x+(a-l*.94)*(1 if i<2 else -1),y+b+l*.50-4,z*1.24+q*1.6),6,3.4,side=(0,0,1),k=2,curve=4)
    whead(m,'ha',(34,92,0),(0,-20,4),1.18,8); whead(m,'hb',(34,69,21),(0,-60,-6),1.02,6,'vg'); whead(m,'hc',(-10,100,-6),(0,-148,6),1.0,5,'vg')
    # hřbet: ledové krystaly a mlha, která se odpařuje
    [m.crystal('ic',f'bk{i}',(-2-i*10,69-i*1.5,(-1)**i*2),(-8-i*12,89-i*4.6,(-1)**i*3),4.6-i*.4,6,.8) for i in range(4)]
    wisp(m,'mi','t1',[(-46,54,0),(-76,44,4),(-68,84,8),(-92,104,12)],12); wisp(m,'dp','t2',[(-46,57,-4),(-74,64,-6),(-60,100,-4),(-72,122,-2)],9); wisp(m,'cl','t3',[(-46,50,6),(-82,58,10),(-78,88,12)],6)
    # řetěz a srdce z ledového ohně
    m.chain('st','ch',bez([(24,66,-19),(37,44,-2),(24,60,21)],12),[2.3,1.5]*6+[2.3],0); m.ell('gh','co',(33,49.6,0),(4,5.4,4.6),None,0); ring(m,'st','cr',(33,49.6,0),5.4,6.4,1.5,14,ty=0) if 0 else None
    c=(0,62,0); [wisp(m,'cl' if i%2 else 'gh',f'va{i}',[p,(p[0]-10,p[1]+12,p[2]),(p[0]-4,p[1]+22,p[2]),(p[0]-14,p[1]+32,p[2])],2.6 if i%2 else 1.8) for i,p in enumerate(((-24,72,8),(-32,68,-8),(-42,62,6)))]
    for i,(x,z,r) in enumerate(((-46,18,11),(-26,24,12),(-4,27,11),(20,28,11),(42,22,10),(50,4,10),(46,-18,9),(18,-28,9),(-12,-26,9),(-44,-16,10),(-60,2,10))): m.ell('cl','fg',(x,4,z),(r*1.5,r*.5,r),None,2)
    [soul(m,f's{i}',scr(c,*p,0),1.05,'gh' if i%2 else 'vg') for i,p in enumerate(((-66,-22),(66,-30),(-50,46),(62,34)))]; return m
# ---------------------------------------------------------------- Eluni
def eluni():
    m=Mon(); PR=['#34348c','#5058bc','#7c88e4','#a8b8fa','#d0deff','#f4f8ff']; IN=['#14103c','#2c2470','#4c40a8','#7c70dc','#b0a8ff','#e4e0ff']; PK=['#8c3c88','#c868b8','#f09cd8','#ffc8ec','#ffe8f8','#ffffff']
    mats(m,pr=(PR,dict(fur=.02)),in_=(IN,{}),pk=(PK,{}),gh=GH,vg=VG,go=(GO,G_),no=(['#1c1440','#302060','#4c3888','#7460b8','#a898e0','#dcd4ff'],{}),wh=(WH,{}),mo=(['#b08c30','#e4c458','#fff0a0','#fffbdc','#ffffff','#ffffff'],dict(b=.12,glow=1))); pat(m,pr=('fur',2.6,.06),in_=('star',7,1.4,'gh'))
    # tělíčko stočené do vznášivého oblouku
    m.chain('pr','body',bez([(6,44,0),(1,34,0),(-7,26,0),(-18,24,0)],7),[9.4,10.4,10.6,10.2,9.2,7.8,6.2,4.8],4); m.ell('wh','body',(9,34,0),(8,11,7.4),None,3,mode=1)
    # ocas: dvě stuhy, které se rozdělí a stočí
    a=bez([(-18,24,0),(-36,18,3),(-52,34,8),(-40,54,10),(-28,46,9)],16); m.chain('pr','t1',a,list(np.linspace(4.8,1.6,len(a))),2); b=bez([(-18,24,0),(-34,10,-3),(-60,12,-6),(-66,34,-8),(-54,42,-8)],16); m.chain('pk','t2',b,list(np.linspace(4.4,1.4,len(b))),2); star(m,'mo','s1',(-27,46,10),5.6,u=sdir(1,0),t=2,n=4,inn=.42); star(m,'mo','s2',(-53,43,-7),4.8,u=sdir(1,0),t=2,n=4,inn=.42)
    # nožky a tlapky, v nich světlo
    for z in(1,-1): m.cap('pr',f'a{z}',(9,38,z*7),(18,34,z*5),3.4,2.6,2); m.ell('pr',f'a{z}',(19.6,34,z*4.2),(3,2.8,2.8),None,1); m.cap('pr',f'f{z}',(-4,22,z*6),(3,15,z*8),5,3,3); m.ell('pk',f'f{z}',(5,14,z*8.4),(3.6,2.4,3),None,1)
    m.ell('mo','li',(24,36,0),(5,5,5),None,0); [spark(m,'gh',f'l{i}',tuple(A(24,36,0)+A(*sdir(*p,4))),2.8) for i,p in enumerate(((-9,7),(-10,-4),(1,-10)))]
    # plášť z okvětních lístků
    for i,t in enumerate(np.linspace(-1.9,1.9,7)): m.blade('pk' if i%2 else 'in_','cp',(4-3*abs(t)*.6,45,7*math.sin(t)),(-7-6*math.cos(t),33-2*math.cos(t),19*math.sin(t)),5.4,1.4,side=(-math.sin(t),0,math.cos(t)) if abs(t)<1 else (1,0,0),k=0)
    ring(m,'go','nk',(6.4,46,0),8.4,8.4,1.5,18)
    # hlava
    m.at((6,54,0),(0,-26,4)); m.ell('pr','head',(9,60,0),(15.6,14,14.6)); m.ell('pr','head',(15,55.4,0),(11,8.4,11.4)); m.ell('wh','head',(20,56,0),(10,11,12.4),None,3,mode=1)
    for z in(1,-1):
        P=bez([(4,70,z*9),(-2,92,z*20),(-20,108,z*30),(-38,96,z*36),(-30,82,z*35)],14); m.chain('pr',f'e{z}',P,[4.4,5.4,6.4,7,7.2,7,6.6,6,5.4,4.6,3.8,3,2.2,1.6,1][:len(P)],2); m.chain('in_',f'i{z}',[tuple(A(*p)+A(2.4,.6,z*2.6)) for p in P[1:10]],[2,3,3.8,4.4,4.6,4.4,3.8,3,1.8],1); m.ell('mo',f'et{z}',tuple(P[-1]),(2.8,2.8,2.8),None,0)
        m.ell('no',f'y{z}',(21,60,z*7.6),(2.8,5.8,4.4),(0,z*-22,0),0); m.ell('gh',f'y{z}b',(22.6,58.4,z*7.9),(1.9,3.6,3.2),(0,z*-22,0),0); m.ell('wh',f'y{z}w',(23.8,63,z*8.4),(1,1.9,1.5),None,0); m.ell('pk',f'ch{z}',(19.4,53.4,z*11),(2.4,1.7,2.4),None,0,1); m.blade('pr','head',(7,57,z*13),(1,50,z*20),4,2,side=(0,1,0),k=2)
    m.ell('pk','no2',(25.4,56.4,0),(1.2,1,1.4),None,0); m.chain('no','mo2',[(24.6,53.8,-2.6),(25.2,52.8,-1.2),(25,53.6,0),(25.2,52.8,1.2),(24.6,53.8,2.6)],[.5]*5,0)
    m.poly('mo','cg',(22,69.4,0),(0,.25,1),(-.4,1,0),[(5*math.cos(t),5*math.sin(t)) for t in np.linspace(math.pi*.12,math.pi*.88+math.pi,1)] or [(5.4*math.cos(t),5.4*math.sin(t)) for t in np.linspace(3.5,5.92,10)]+[(4.6*math.cos(t),-1.2+3.2*math.sin(t)) for t in np.linspace(5.8,3.62,8)],1.8,.5); m.crystal('gh','cg2',(20,71,0),(24,77,0),2.2,6,.5)
    [m.blade('pk','tf',(2+i*3,73-i*.6,(-1)**i*2),(-6+i*3.6,85-i*3.4,(-1)**i*4),3.4,1.6,side=(0,0,1),k=1) for i in range(3)]; m.home()
    # velký srpek a měsíční fáze kolem
    c=(-4,52,0); crescent(m,'mo','big',c,47,5.4,.45,3.55,-34); 
    for i,t in enumerate(np.linspace(-1.05,.12,5)): q=scr(c,50*math.cos(t),50*math.sin(t),-28); m.ell('in_',f'ph{i}',q,(4.2,4.2,4.2),None,0); m.ell('mo',f'ph{i}m',tuple(A(*q)+A(*sdir(1.5-i*.75,0,1.4))),(max(.8,4-abs(i-2)*1.1),3.8,3.6),None,0)
    [spark(m,'mo' if i%2 else 'gh',f'sp{i}',scr(c,*p,2),4.4 if i%2 else 3.4) for i,p in enumerate(((-54,-12),(38,34),(-44,-40),(26,-42),(-8,56)))]; return m
B7=dict(fogling=(151,fogling,1.04,dict(b=1.16,yaw=60,yb=52)),howlmist=(152,howlmist,.98,dict(b=1.08)),cerbermist=(153,cerbermist,.93,dict(yaw=40)),eluni=(154,eluni,1.0,dict(b=1.12)))
import det; det.ALL.update(B7)
if __name__=='__main__': det.run6(sys.argv[1:],list(B7),'/home/claude/m3/t/new6.png',4)
