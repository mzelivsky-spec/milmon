"""Verze 4.0: Milmoni z věcí a divností, část A (108–127)"""
from new3 import *
from new3 import ring,eye,tuft,star
TAU=math.tau
def cyl(m,mat,g,a,b,r1,r2=None,n=14,k=0): n=min(n,20); r2=r1 if r2 is None else r2; big=max(r1,r2); (m.crystal(mat,g,a,b,r2,n,.03,.2,r1/r2) if r2>=r1 else m.crystal(mat,g,b,a,r1,n,.03,.2,r2/r1))
def box(m,mat,g,c,r,u=(1,0,0),v=(0,1,0),e=1.2,mode=0): x,y,z=r; m.poly(mat,g,c,u,v,[(-x,-y),(x,-y),(x,y),(-x,y)],z,e,mode=mode)
def lathe(m,mat,g,P,ax='y',o=(0,0,0)):
    for (r1,a),(r2,b) in zip(P,P[1:]): A1=(o[0],o[1]+a,o[2]) if ax=='y' else (o[0]+a,o[1],o[2]); B1=(o[0],o[1]+b,o[2]) if ax=='y' else (o[0]+b,o[1],o[2]); cyl(m,mat,g,A1,B1,r1,r2,20)
def disc(m,mat,g,c,n,r,t=1): 
    n=N(n); u=N(np.cross(n,(0,1,0) if abs(n[1])<.9 else (1,0,0))); v=np.cross(n,u); m.poly(mat,g,c,u,v,[(r*math.cos(a),r*math.sin(a)) for a in np.arange(24)*TAU/24],t,.6)
def feet(m,mat,x=4,z=9,r=(7.4,3.8,5),y=3.6): [m.ell(mat,f'ft{s}',(x,y,s*z),r,None,1) for s in(1,-1)]
def hand(m,mat,g,P,r0,r1,h=None,hm=None): m.chain(mat,g,P,list(np.linspace(r0,r1,len(P))),2); h and m.ell(hm or mat,g,P[-1],(h,h,h),None,1)
WD=['#2c1810','#5a3420','#8a5832','#b8844c','#dcb478','#f6e0b0']; GO=['#5a3408','#a06814','#d89c28','#f4c848','#ffe890','#fffbd8']; ST=['#1c2034','#3c4660','#66748e','#98a6ba','#ccd6e2','#ffffff']; WH=['#6c7494','#a8b0c8','#d2d8e6','#eceff6','#fbfcff','#ffffff']; DK=['#0c0a14','#1c1828','#322c44','#504864','#7c7490','#b4acc4']; SK_=['#4a2030','#8a4448','#c87868','#eca888','#ffd4b0','#fff0dc']; RD=['#4a0c1c','#8c1a2e','#c8323e','#ea5a50','#fb9478','#ffd0b4']; PU=['#1c1038','#3c2468','#644098','#9068c4','#bc9ce4','#e8d8fc']; TE=['#08302c','#10584c','#1c8872','#3cb894','#84e0bc','#d4fbe8']; BL=['#101c48','#203c84','#3468bc','#5c9ce4','#9cccf8','#e0f4ff']; PK=['#5c1c44','#9c3868','#d8648c','#f498b0','#fcc8d0','#fff0f0']; GR=['#10281c','#1c4c2c','#34783c','#5ca84c','#98d46c','#dcf8a8']; YE=['#6a3c08','#b07410','#e8ac20','#fcd448','#fff08c','#fffcd8']
FI=['#a02808','#e85c10','#ff9a20','#ffd040','#fff090','#ffffff']
def mats(m,**k):
    for n,v in k.items():
        kw={}
        if isinstance(v,tuple): v,kw=v
        m.mat(n,v,**kw)
G_=dict(gloss=.93); L_=dict(w=2,b=.25,glow=1)
def steam(m,mat,g,p,h,s=1):
    x,y,z=p; P=bez([(x,y,z),(x-5*s,y+h*.35,z+2),(x+6*s,y+h*.6,z-3),(x-3*s,y+h,z)],7); m.chain(mat,g,P,[3.6*s,4.6*s,4.2*s,3.6*s,3*s,2.4*s,1.6*s,.8*s],2)
# ---- čajová souprava
def cuppin():
    m=Mon(); mats(m,po=(WH,G_),bl=(BL,G_),te=(['#4a1c08','#8a4010','#c06c1c','#e0983c','#f4c06c','#ffe8b0'],G_),st=(WH,dict(w=.7)),go=GO)
    m.ell('po','pl',(0,3.2,0),(26,3,25)); ring(m,'bl','pl',(0,4.4,0),23,22,1.3,22); P=[(8,7),(12,10),(17,16),(20,24),(21.4,33)]
    lathe(m,'po','c',[(8,4),(9,7),(14,12),(19,20),(21.4,29),(22.6,37)]); ring(m,'go','rm',(0,37,0),21.6,21.6,1.5,26); m.ell('te','te',(0,37.4,0),(20,1.5,20)); m.ell('st','fo',(3,38.6,4),(7,1.4,5)); m.ell('st','fo',(-5,38.6,-6),(5,1.2,4)); ring(m,'bl','c',(0,12.6,0),15.4,15,1.2,20)
    m.chain('po','ha',bez([(-19,31,0),(-37,34,0),(-36,12,0),(-14,14,0)],8),[3.2]*9,1); feet(m,'bl',12,9,(7,3.4,4.6),5.4)
    for z in(1,-1): hand(m,'po',f'a{z}',[(10,24,z*19),(17,20 if z>0 else 30,z*24)],2.6,2.6,3.4,'bl')
    steam(m,'st','s1',(4,38,5),24); steam(m,'st','s2',(-6,38,-5),17,.8); eye(m,(18.6,25.4,10),(20.8,25.4,-7.4),('#2858a8','#80c0f8'),s=2); m.stamp((21.6,17.6,2),["B...B",".BBB."],dict(B='#284070')); m.stamp((14,18.6,17),["ppp"],dict(p='#f8a0b0')); m.stamp((21,18.6,-8),["pp"],dict(p='#f8a0b0')); return m
def teapotle():
    m=Mon(); mats(m,po=(WH,G_),bl=(BL,G_),st=(WH,dict(w=.7)),go=(GO,G_),pk=PK)
    feet(m,'bl',6,12,(9.4,4.6,6.6),4.4); lathe(m,'po','c',[(17,7),(25,14),(29,24),(29.4,33),(26,43),(19,51),(17,54)])
    ring(m,'bl','c',(0,17,0),24.4,24,1.6,26); ring(m,'go','c',(0,52.6,0),18.8,18.4,1.7,24); m.ell('bl','li',(0,54,0),(16.6,8.4,16.4)); ring(m,'go','li',(0,55,0),16.4,16.2,1.2,22); m.ell('go','kn',(0,65,0),(4.6,4.6,4.6))
    m.chain('po','sp',bez([(20,26,0),(38,26,0),(33,44,0),(45,55,0)],8),[8.6,8,7.2,6.4,5.6,5,4.4,4.2,4.4],2); ring(m,'go','sp',(45.4,56,0),4,4,1.2,12); m.chain('po','ha',bez([(-23,46,0),(-46,52,0),(-46,18,0),(-24,20,0)],9),[3.8]*10,1); m.chain('go','ha2',bez([(-38,46,0),(-43,38,0),(-39,27,0)],4),[4.4]*5,0)
    for i,(a,y) in enumerate(((.5,30),(-.62,32),(1.15,26),(-1.2,30))): star(m,'pk' if i%2 else 'bl',f'fl{i}',(28*math.cos(a),y+(-9 if i<2 else 8),28*math.sin(a)),5.4,u=(-math.sin(a),0,math.cos(a)),t=1.6,n=5,inn=.62); m.ell('go',f'fc{i}',(29.4*math.cos(a),y+(-9 if i<2 else 8),29.4*math.sin(a)),(1.7,1.7,1.7),None,0)
    for z in(1,-1): hand(m,'po',f'a{z}',[(8,40,z*24),(16,34 if z>0 else 47,z*31),(24,30 if z>0 else 56,z*30)],3.8,3.4,4.6,'bl')
    steam(m,'st','s1',(47,58,0),24,1.1); eye(m,(22.4,40,14),(25.6,40,-10.6),('#2858a8','#80c0f8'),s=2); m.stamp((27.4,31.4,5.4),["B...B",".BrB."],dict(B='#284070',r='#e07088')); return m
def samovarn():
    m=Mon(); mats(m,go=(GO,G_),re=(RD,G_),cr=(['#5c2c10','#94501c','#c8802c','#ecb44c','#fcdc84','#fff8d0'],G_),st=(WH,dict(w=.7)),fi=(FI,L_),bl=(BL,G_),dk=DK)
    for s in(1,-1): m.ell('go',f'ft{s}',(8,5,s*17),(12,5.4,8)); m.chain('go',f'lg{s}',[(2,18,s*13),(5,10,s*16)],[7,6],2)
    m.ell('dk','bs',(0,18,0),(22,6,21)); m.ell('fi','fr',(12,24,0),(10,6,13)); [m.crystal('fi',f'fl{i}',(18*math.cos(a),19,18*math.sin(a)),(21*math.cos(a),33+4*(i%2),21*math.sin(a)),3.4,6,.8) for i,a in enumerate((.1,.7,-.55,1.4,-1.25))]
    lathe(m,'go','c',[(14,26),(20,33),(28,42),(33,55),(34,68),(31,80),(25,90)])
    for y,r in((42,28),(87,27)): ring(m,'re','c',(0,y,0),r,r-.6,2.2,28)
    m.ell('re','li',(0,92,0),(23,8,22.4)); m.ell('go','li2',(0,99,0),(13,6,12.6)); m.chain('go','ch',[(0,102,0),(0,112,0)],[6,7.4],0); [m.crystal('go',f'cw{i}',(9*math.cos(a),112,9*math.sin(a)),(13*math.cos(a),123,13*math.sin(a)),3.2,6,.7) for i,a in enumerate(np.arange(6)*TAU/6+.3)]; m.ell('re','cg',(9,113,2),(2.6,3,2.8)); m.ell('st','sm',(0,122,0),(7,5,7)); steam(m,'st','s1',(-1,122,0),15,1.2)
    m.chain('go','tp',[(30,50,0),(42,49,0),(43,42,0)],[4.8,4.2,3.8],1); m.chain('re','tk',[(38,54,-5),(38,54,5)],[2,2],0); m.ell('bl','dr',(43.4,35,0),(2.6,3.8,2.6),None,0)
    for s in(1,-1):
        m.chain('go',f'h{s}',bez([(0,78,s*28),(2,84,s*44),(4,66,s*48),(6,60,s*42)],6),[5.4,5.6,5.6,5.2,5,4.8,4.8],1); y=58 if s>0 else 74; m.chain('go',f'h{s}',[(6,60,s*42),(20,y,s*42)],[4.8,5.6],1); m.ell('re',f'h{s}',(22,y,s*42),(7.6,7.4,7.4)); 
        m.chain('re',f'ep{s}',[(0,82,s*26),(0,83,s*31)],[7,4],1); m.chain('go',f'mu{s}',bez([(31,58,s*3),(33,55,s*10),(27,54,s*19),(23,62,s*24)],5),[3.4,3.8,3.4,2.6,1.8,.9],1)
    m.chain('bl','cp',[(24,82,42*-1),(24,88,-42)],[3.4,6.6],0); ring(m,'go','cp',(24,89,-42),6.4,6.4,1,12); eye(m,(27.6,70.6,14),(31,70.6,-11.4),('#a02818','#ffb040'),s=2); 
    m.chain('dk','eb',[(27,79,9),(24,80.6,19)],[1.7,1.2],0); m.chain('dk','eb2',[(31.6,79,-7),(29.6,80.6,-15.6)],[1.5,1],0); return m
# ---- masožravka
def pmats(m): mats(m,gr=(GR,{}),gd=(TE,{}),re=(['#4c0828','#90143c','#cc2c50','#f05c6c','#fc9c94','#ffe0d0'],{}),wh=(['#8a7c6c','#ccc0a0','#f0e8c8','#fcf8e4','#ffffff','#ffffff'],{}),pu=(PU,{}),br=(WD,{}))
def trap(m,g,c,r,op,n,up='gr',tz=0):
    """past: dvě misky s trny"""
    for s,a in((1,op),(-1,-op*.7)):
        m.at(c,(0,0,a)); m.ell(up,g+f'{s}',(c[0]+r*.75,c[1]+s*r*.16,c[2]),(r,r*.5,r*.92),None,0); m.ell('re',g+f'{s}',(c[0]+r*.8,c[1]-s*r*.1,c[2]),(r*.86,r*.36,r*.78),None,0,mode=1)
        for i in range(n): b=(i/(n-1)-.5)*2.7; q=(c[0]+r*.75+r*.93*math.cos(b),c[1]+s*r*.05,c[2]+r*.86*math.sin(b)); m.crystal('wh',g+f't{s}{i}',q,(q[0]+r*.12*math.cos(b),q[1]-s*r*.34,q[2]+r*.12*math.sin(b)),r*.085,5,.8)
    m.home()
def snaplet():
    m=Mon(); pmats(m); lathe(m,'br','pt',[(11,1),(16,18)]); cyl(m,'br','pt2',(0,17,0),(0,22,0),18.4,18.4,20); m.ell('gd','ea',(0,22.4,0),(15.6,2.6,15.4)); feet(m,'br',9,8,(6.4,3.4,4.4),3.2)
    m.chain('gr','sm',bez([(0,20,0),(-8,30,0),(-6,40,0),(-2,46,0)],5),[4.4,4,3.8,3.8,4,4.4],2)
    for z,y in((1,24),(-1,30)): m.blade('gd',f'lf{z}',(0,y-2,z*4),(8,y+8,z*24),6,1.6,side=(1,0,.3)); 
    trap(m,'h',(-7,50,0),17,26,7); m.ell('gr','bk',(-6,51,0),(8,9,9)); 
    for z in(1,-1): m.blade('gd',f'tp{z}',(-6,58,z*2),(-12,74,z*9),4,1.3,side=(1,0,0))
    eye(m,(2,64.6,10),(6,65,-7.4),('#a07818','#fce060'),s=1); m.chain('re','tg',bez([(8,50,0),(20,49,2),(28,42,4)],4),[3,3,2.8,2.4,1.8],1); return m
def snapvine():
    m=Mon(); pmats(m); 
    for i,a in enumerate(np.arange(6)*TAU/6+.3): m.chain('gd',f'rt{i}',bez([(4*math.cos(a),9,4*math.sin(a)),(16*math.cos(a),12,16*math.sin(a)),(24*math.cos(a+.3),2,24*math.sin(a+.3))],4),[5,4.4,3.6,2.6,1.4],1)
    m.ell('gr','bd',(0,20,0),(14,14,14)); m.ell('re','bd',(9,19,0),(7,8,9),None,0,mode=1); m.chain('gr','sm',bez([(0,30,0),(-14,42,0),(-12,58,0),(-4,68,0)],6),[7,6.4,5.8,5.4,5.4,5.6,6],2)
    for z,y,x in((1,26,4),(-1,30,4)): m.chain('gr',f'ar{z}',bez([(0,y,z*11),(4,y+12,z*26),(16,y+(2 if z>0 else 16),z*30)],5),[4,3.6,3.4,3.2,3.2,3.4],2); trap(m,f'q{z}',(15,y+(2 if z>0 else 16),z*30),9,24,5)
    trap(m,'h',(-9,72,0),23,28,9); m.ell('gr','bk',(-8,73,0),(11,12,12)); [m.blade('pu',f'cr{i}',(-10,80,z),(-20-abs(z)*.3,98-abs(z)*.7,z*2.4),5,1.5,side=(1,0,0)) for i,z in enumerate((-9,0,9))]
    for z in(1,-1): m.blade('gd',f'lf{z}',(-4,40,z*4),(-16,46,z*24),7,1.6,side=(1,0,.3))
    eye(m,(4.6,91.6,13),(10,92,-9.6),('#a07818','#fce060'),s=1,mad=1); m.chain('re','tg',bez([(12,72,0),(28,72,4),(36,60,8)],5),[4,4,3.8,3.4,2.8,2],1); return m
def carnivorex():
    m=Mon(); pmats(m)
    for i,a in enumerate(np.arange(8)*TAU/8+.2): m.chain('gd',f'rt{i}',bez([(8*math.cos(a),14,8*math.sin(a)),(28*math.cos(a),20,28*math.sin(a)),(40*math.cos(a+.3),2,40*math.sin(a+.3))],5),[8,7.4,6.4,5.2,3.6,1.8],1)
    m.ell('gr','bd',(-2,30,0),(23,20,22)); m.ell('pu','bd',(13,29,0),(11,13,15),None,0,mode=1); [m.crystal('wh',f'sp{i}',(-14-i*2,38+i*7,0),(-30-i,46+i*9,0),4,6,.85) for i in range(3)]
    m.chain('gr','sm',bez([(-2,44,0),(-24,58,0),(-20,80,0),(-6,90,0)],7),[13,11.6,10.4,9.4,9,9,9.4,10],3)
    for z,y in((1,40),(-1,48)): m.chain('gr',f'ar{z}',bez([(0,y,z*17),(-2,y+26,z*40),(18,y+(12 if z>0 else 26),z*46)],7),[7,6.6,6.2,5.8,5.4,5.2,5.4,5.8],2); trap(m,f'q{z}',(17,y+(12 if z>0 else 26),z*46),14,26,7)
    trap(m,'h',(-14,96,0),33,30,11,'gr'); m.ell('gr','bk',(-12,98,0),(16,17,18)); [m.blade('pu',f'cr{i}',(-14,108,z),(-30-abs(z)*.3,130-abs(z)*.8,z*2),8,2,side=(1,0,0)) for i,z in enumerate((-15,-7,0,7,15))]
    for z in(1,-1): m.blade('gd',f'lf{z}',(-10,58,z*8),(-34,68,z*34),11,2,side=(1,0,.3)); m.blade('gd',f'lg{z}',(-6,46,z*10),(-24,40,z*40),10,2,side=(1,0,.3))
    eye(m,(7,124,17),(14,124.6,-13),('#c03818','#ffc048'),s=2,mad=1); m.chain('re','tg',bez([(16,95,0),(40,98,6),(44,76,14),(36,68,18)],7),[6,6,5.8,5.4,5,4.4,3.4,2],1); return m
# ---- kostka
def pips(m,c,r,h,n,ax,mat,s=1):
    L={1:[(0,0)],2:[(-.5,.5),(.5,-.5)],3:[(-.55,.55),(0,0),(.55,-.55)],4:[(-.5,.5),(.5,.5),(-.5,-.5),(.5,-.5)],5:[(-.55,.55),(.55,.55),(0,0),(-.55,-.55),(.55,-.55)],6:[(-.5,.6),(.5,.6),(-.5,0),(.5,0),(-.5,-.6),(.5,-.6)]}[n]
    for a,b in L: p=[c[0],c[1],c[2]]; i,j={'x':(2,1),'y':(0,2),'z':(0,1)}[ax]; k='xyz'.index(ax); p[k]+=r+.3; p[i]+=a*r; p[j]+=b*r; q=[h*s]*3; q[k]=1.1; m.ell(mat,'pp',tuple(p),tuple(q),None,0)
def rollin():
    m=Mon(); mats(m,wh=(['#7c5c50','#c0a890','#ece0c8','#fbf5e4','#ffffff','#ffffff'],{}),re=(RD,{}),dk=(DK,G_),go=(GO,G_)); c=(0,30,0); m.at(c,(0,0,-6)); box(m,'wh','bx',c,(19,19,19),e=3.4); pips(m,c,19,3.4,6,'z','re'); pips(m,c,19,4.6,1,'y','re',1.2); m.home()
    feet(m,'re',6,10,(8,4,5.6),4); 
    for z in(1,-1): hand(m,'dk',f'a{z}',[(4,26,z*19),(10,22 if z>0 else 36,z*26),(16,28 if z>0 else 45,z*27)],2.4,2.4,4.4,'wh')
    m.ell('dk','ht',(-2,51,0),(17,2.4,17)); cyl(m,'dk','ht',(-2,51,0),(-3,66,0),10.6,12,16); ring(m,'re','ht',(-2.2,54.4,0),11,11,1.9,18)
    eye(m,(19.6,35,8.6),(20,36.4,-9),('#a02030','#f87068'),s=2); m.stamp((20,24.6,0),["B.....B","BBBBBBB",".BWWWB."],dict(B='#5a1824',W='#ffffff')); return m
def hazardon():
    m=Mon(); mats(m,wh=(['#7c5c50','#c0a890','#ece0c8','#fbf5e4','#ffffff','#ffffff'],{}),re=(RD,{}),dk=(DK,G_),go=(GO,G_),pu=(PU,{}),gl=(YE,L_))
    m.ell('pu','cl',(-9,40,0),(17,34,27),None,0); [m.blade('pu',f'cp{i}',(-14,54,z),(-26,4,z*1.5),11,1.8,side=(0,0,1)) for i,z in enumerate((-19,-7,7,19))]
    c=(2,34,0); box(m,'dk','b1',c,(17,17,17),e=3); pips(m,c,17,3.2,5,'z','go'); pips(m,c,17,3.2,3,'x','go'); 
    for z in(1,-1): m.chain('dk',f'lg{z}',[(2,18,z*9),(5,8,z*11)],[4.4,4],1); m.ell('re',f'ft{z}',(9,4.6,z*11),(11,5,7))
    c=(6,72,0); m.at(c,(0,14,-8)); box(m,'wh','b2',c,(22,22,22),e=4); pips(m,c,22,4,6,'z','re'); pips(m,c,22,4,2,'y','re'); m.home()
    for z in(1,-1):
        y=36 if z>0 else 66; m.chain('dk',f'a{z}',[(2,46,z*17),(6,38 if z>0 else 50,z*30),(17,y,z*33)],[4.4,4,3.8],2); m.ell('wh',f'a{z}',(19,y,z*33),(6.4,6.2,6.2)); [m.cap('wh',f'a{z}',(21,y+2,z*33+q),(27,y+4,z*33+q*1.6),2,1.4,1) for q in(-3.6,0,3.6)]
        d=(25,y+17,z*34); m.at(d,(20*z,30,25)); box(m,'re' if z>0 else 'go',f'd{z}',d,(6.4,6.4,6.4),e=1.8); pips(m,d,6.4,1.7,3,'x','wh'); pips(m,d,6.4,1.7,4 if z>0 else 5,'z','wh'); pips(m,d,6.4,1.9,1,'y','wh'); m.home()
    m.ell('dk','ht',(2,98,0),(25,3,25)); cyl(m,'dk','ht',(2,98,0),(-1,122,0),15,18,18); ring(m,'re','ht',(1.6,102.6,0),16,16,2.6,22); star(m,'go','hs',(16.6,103,5),5.4,u=(-.3,0,1),t=1.4,n=4,inn=.4); m.blade('re','fe',(-6,104,-14),(-26,126,-16),5,1.4,side=(0,.3,1))
    eye(m,(28,78,11),(29.6,79,-9.6),('#c07810','#ffd848'),s=2,mad=1); m.stamp((29,63.6,1),["B.........B","BBBBBBBBBBB","BWWBWWBWWBB",".BWWBWWBWB.","..BBBBBBB.."],dict(B='#5a1824',W='#ffffff')); return m
# ---- meč
def smats(m): mats(m,st=(ST,G_),go=(GO,G_),le=(['#2c1420','#54283c','#84445a','#b06c78','#d8a09c','#f8dcc8'],{}),ge=(PU,G_),dk=(DK,{}),gl=(['#5020a0','#8848e0','#b888ff','#dcc0ff','#f4e8ff','#ffffff'],L_),sh=(['#181030','#30205c','#503890','#7c5cc0','#ac90e4','#dcccfc'],dict(fur=.03)))
def daggit():
    m=Mon(); smats(m); m.ell('sh','gh',(0,18,0),(14.6,15,15.4)); m.chain('sh','gh',bez([(-4,12,0),(-16,4,-4),(-26,10,-12),(-30,20,-14)],6),[11,9,7,5,3.6,2.2,1],3)
    for z in(1,-1): m.blade('sh','gh',(-2,30,z*8),(-6,41,z*14),4.6,2.6,side=(0,0,1),k=2,sharp=1.2)
    m.at((0,30,0),(0,0,6)); m.poly('st','bl',(-1,32,0),(0,0,1),(0,1,0),[(-7.8,0),(7.8,0),(7.8,34),(0,49),(-7.8,34)],2.6,4.6); m.poly('gl','bl',(-1,34,0),(0,0,1),(0,1,0),[(-1.5,0),(1.5,0),(1.5,30),(0,37),(-1.5,30)],3.1,1); m.chain('go','gd',[(-1,34,-19),(1,31,-9),(1,31,9),(-1,34,19)],[2.8,4,4,2.8],1); [m.ell('go',f'gb{z}',(-1,35,z*20),(3.7,3.7,3.7)) for z in(1,-1)]; m.home()
    m.ell('ge','ge',(5,31.4,0),(3,3.6,4)); ring(m,'go','gr',(4,31.4,0),1.2,5,1.3,14,ty=4.8)
    for z in(1,-1): m.chain('sh',f'a{z}',[(4,20,z*13),(8,25,z*19),(3,32,z*16)],[3.6,3.2,4],2)
    eye(m,(13.4,20,6.6),(13.8,20,-6.6),('#6030c0','#c8a0ff'),s=2); m.stamp((16,11.6,0),["BB.....BB",".BBBBBBB.","..BpppB..","...BBB..."],dict(B='#241440',p='#f088b8')); return m
def excalibrand():
    m=Mon(); smats(m); m.ell('sh','gh',(-4,38,0),(19,24,21)); m.ell('sh','gh',(3,49,0),(16,14,17),None,4); m.chain('sh','gh',bez([(-6,28,0),(-14,12,0),(-34,8,6),(-42,22,12)],8),[17,14.6,12,10,8,6.4,4.6,3,1.4],3)
    for z in(1,-1): m.blade('dk',f'cp{z}',(-10,58,z*16),(-26,10,z*28),13,1.8,side=(0,0,1)); m.ell('go',f'pd{z}',(-3,60,z*27),(10,8,10)); m.ell('ge',f'pg{z}',(5,61,z*29),(3.4,3.6,3.6),None,0)
    m.chain('go','gd',bez([(-4,82,-38),(0,68,-16),(0,68,16),(-4,82,38)],8),[2.8,4,5,5.8,6.2,5.8,5,4,2.8],1); [m.crystal('go',f'gb{z}',(-4,80,z*37),(-4,95,z*42),4,6,.7) for z in(1,-1)]
    m.poly('st','bl',(-3,72,0),(0,0,1),(0,1,0),[(-12,0),(12,0),(10,38),(11,50),(0,69),(-11,50),(-10,38)],3.6,7.4); m.poly('gl','bl',(-3,76,0),(0,0,1),(0,1,0),[(-2.2,0),(2.2,0),(2.2,40),(0,52),(-2.2,40)],4.4,1.4); [m.poly('gl',f'rn{i}',(.6,86+i*12,0),(0,0,1),(0,1,0),[(-5,0),(0,3),(5,0),(0,-3)],1,.6,mode=0) for i in range(3)]
    m.ell('ge','ge',(8,68,0),(5,6.4,6.4)); ring(m,'go','gr',(6.4,68,0),2,7.8,1.9,16,ty=7.6)
    m.chain('sh','a1',[(-2,54,25),(6,38,36),(14,30,38)],[7,5.8,5.2],2); m.ell('go','a1',(15,30,38),(7,6.6,6.6)); m.chain('sh','a-1',[(-2,54,-25),(8,42,-36),(18,40,-36)],[7,5.8,5.2],2); m.ell('go','a-1',(19,40,-36),(7,6.6,6.6))
    m.poly('st','sh1',(23,29,41),(-.3,0,1),(0,1,0),[(-13,14),(0,18),(13,14),(12,-6),(0,-20),(-12,-6)],2.2,4); m.poly('go','sh1',(25,29,41.6),(-.3,0,1),(0,1,0),[(-2.6,12),(2.6,12),(2.6,-14),(-2.6,-14)],2.2,.8); m.poly('go','sh1',(25,32,41.6),(-.3,0,1),(0,1,0),[(-10,2.6),(10,2.6),(10,-2.6),(-10,-2.6)],2.2,.8)
    eye(m,(19,50,8.4),(19.4,50,-8.4),('#6030c0','#d8b8ff'),s=2,mad=1); m.stamp((21,39,0),["BB.......BB",".BBWBBBWBB.","...BBBBB..."],dict(B='#1c1034',W='#ffffff')); return m
# ---- knihomol
def bmats(m,c): mats(m,cv=(c,{}),pg=(['#8a6c4c','#c8ac80','#ecdcb4','#fbf4dc','#ffffff','#ffffff'],dict(t=(.1,.2,.34,.5,.7))),go=(GO,G_),wo=(['#2c4c18','#548424','#88b838','#bce060','#e4f8a0','#fcffe0'],{}),dk=(DK,G_),gl=(YE,L_),pk=(PK,{}))
def book(m,g,c,w,h,op,cv='cv'):
    """otevřená kniha hřbetem dolů, křídla do stran z"""
    for s in(1,-1):
        a=math.radians(op); u=(0,math.sin(a),s*math.cos(a)); n=(0,math.cos(a),-s*math.sin(a)); p=np.array(c)+np.array(u)*w/2
        m.poly(cv,f'{g}{s}',tuple(p),(1,0,0),u,[(-h,-w/2),(h,-w/2),(h,w/2),(-h,w/2)],1.5,.8); q=p+np.array(n)*3.4; m.poly('pg',f'{g}p{s}',tuple(q),(1,0,0),u,[(-h+2,-w/2),(h-2,-w/2),(h-2,w/2-2),(-h+2,w/2-2)],2.6,1)
def pagelet():
    m=Mon(); bmats(m,BL); m.at((0,22,0),(0,0,0)); book(m,'b',(0,9,0),26,17,24); m.home(); m.chain('cv','sp',[(-17,8,0),(17,8,0)],[2.4,2.4],0)
    P=bez([(-12,14,0),(0,10,0),(6,22,0),(5,36,0)],6); m.chain('wo','w',P,[5.4,6.4,7.4,8,8.4,8.8,9.6],2); [ring(m,'go','w',(p[0],p[1],0),0.8,r,1,12,ty=r) for p,r in((P[2],8),)] if 0 else None
    m.ell('wo','h',(7,42,0),(12.6,11.6,12)); [m.chain('dk',f'an{z}',bez([(6,51,z*4),(4,60,z*7),(8,65,z*10)],3),[1.2]*4,0) or m.ell('gl',f'an{z}',(8.4,66,z*10.2),(2.8,2.8,2.8)) for z in(1,-1)]
    for p,q in(((16.6,43.4,7.4),1),((18.6,43.4,-6),0)): ring(m,'dk',f'gl{q}',p,1.4,5.6 if q else 4.6,1,14,ty=5.6 if q else 5)
    m.chain('dk','gb',[(18.4,43.6,2),(18.8,43.6,-1.6)],[.9,.9],0); [m.ell('wo',f'ha{z}',(13,28,z*7),(3.4,3,3)) for z in(1,-1)]
    m.stamp((18.6,43.4,7.6),[".BB.","BIBB","BBBB",".BB."],dict(B='#1a1020',I='#ffffff')); m.stamp((20,43.4,-6),[".B.","IBB",".B."],dict(B='#1a1020',I='#ffffff')); m.stamp((19.6,35.4,2),["B.B",".B."],dict(B='#2c4c18')); return m
def tomelin():
    m=Mon(); bmats(m,RD); feet(m,'dk',6,10,(8.4,4,5.6),4); [m.chain('dk',f'lg{z}',[(1,14,z*8),(3,7,z*10)],[3,3],1) for z in(1,-1)]
    c=(0,40,0); m.at(c,(0,0,-5)); box(m,'pg','pg',(0,40,0),(20,26,8.6),u=(.0,0,1),e=1); m.home()
    for s,x in((1,11),(-1,-10)): box(m,'cv',f'c{s}',(x,40,0),(23,29,2.2),u=(0,0,1),e=1.2)
    cyl(m,'cv','sp',(0,11,-22),(0,69,-22),11.6,11.6,16); [m.chain('go',f'sr{y}',bez([(9,y,-26),(0,y,-35),(-9,y,-26)],3),[1.6]*4,0) for y in(20,40,60)]
    for y in(16,64):
        for z in(18,-18): m.poly('go',f'co{y}{z}',(13.6,y,z),(0,0,1),(0,1,0),[(-6,-6),(6,-6),(6,6),(-6,6)] ,.9,.5)
    m.poly('go','cl',(4,42,24),(1,0,0),(0,1,0),[(-10,-4),(10,-4),(10,4),(-10,4)],1.6,.8); m.ell('gl','cg',(14,42,24),(2.6,3.4,3),None,0)
    for z in(1,-1): hand(m,'dk',f'a{z}',[(4,38,z*23),(12,28 if z>0 else 46,z*32),(20,26 if z>0 else 56,z*31)],2.6,2.6,4.6,'pg')
    m.chain('pk','bm',bez([(0,68,8),(0,76,10),(10,78,14),(12,66,16)],5),[2.6,2.6,2.6,2.4,2.2,1.6],1); P=bez([(-4,66,-6),(-6,78,-6),(2,84,-8)],4); m.chain('wo','w',P,[4,4.4,4.8,5.2,5.6],2); m.ell('wo','w',(3,86,-8),(7,6.6,6.6)); m.stamp((9,88,-5),["BB","BB"],dict(B='#1a1020')); m.stamp((10,88,-11),["B","B"],dict(B='#1a1020'))
    eye(m,(14,50,8),(14.4,50,-10),('#a02030','#ffb068'),s=2); m.stamp((14,34,-1),["B.......B","BWBWBWBWB",".BWBWBWB."],dict(B='#4a0c1c',W='#fff8e0')); return m
def grimoirex():
    m=Mon(); bmats(m,PU); mats(m,fi=(['#3010a0','#6830f0','#a070ff','#d0b0ff','#f0e4ff','#ffffff'],L_))
    c=(-6,64,0); 
    for s in(1,-1):
        a=.42; u=(-math.sin(a),0,s*math.cos(a)); q=np.array(c)+np.array(u)*27; n=(math.cos(a),0,s*math.sin(a)); m.poly('cv',f'c{s}',tuple(q),u,(0,1,0),[(-27,-37),(29,-37),(29,37),(-27,37)],2.4,1.2); p=q+np.array(n)*5; m.poly('pg',f'p{s}',tuple(p),u,(0,1,0),[(-26,-33),(25,-33),(25,33),(-26,33)],4,1.4)
        for y in(-32,32): e=np.array(c)+np.array(u)*51+np.array((0,y,0)); m.poly('go',f'co{s}{y}',tuple(e),u,(0,1,0),[(-8,-7),(8,-7),(8,7),(-8,7)],3.4,1)
        for i in range(4): e=p+np.array(n)*4.2+np.array(u)*(1+(i%2)*2)+np.array((0,-29+i*4.0,0)); m.poly('dk',f'tx{s}{i}',tuple(e),u,(0,1,0),[(-15,-.8),(15-(i*5)%9,-.8),(15-(i*5)%9,.8),(-15,.8)],.5,.3)
        h=(8,34 if s>0 else 40,s*66); m.chain('cv',f'a{s}',[(-6,52,s*44),(0,40,s*58),h],[5,4.4,4],2); m.ell('go',f'a{s}',h,(5,5,5)); [m.crystal('fi',f'h{s}{i}',(h[0]+2,h[1]+4,h[2]+z),(h[0]+3+abs(z),h[1]+16-abs(z)*1.4,h[2]+z*2),2.8,6,.85) for i,z in enumerate((-4,0,4))]
    m.chain('go','sp',[(-7,26,0),(-7,102,0)],[4,4],0); [m.blade('cv',f'tl{i}',(-8,30,z),(-22-abs(z),2+abs(z)*.4,z*1.8),8,1.6,side=(0,0,1)) for i,z in enumerate((-12,0,12))]; m.chain('pk','bm',bez([(-4,30,2),(6,18,6),(-4,8,10),(6,0,14)],6),[3.4,3.6,3.4,3.2,3,2.4,1.4],1)
    m.chain('go','cr',[(-6,103,-16),(-6,103,16)],[3.6,3.6],0); [m.crystal('go',f'cw{i}',(-6,104,z),(-5,118+(6 if i==2 else 0),z*1.15),4,6,.7) for i,z in enumerate((-14,-7,0,7,14))]; m.ell('fi','cg',(-1,107,0),(2.6,3.4,3.2))
    e=dict(B='#1c1038',v='#8048f0',V='#c8a0ff',W='#ffffff'); m.stamp((8,78,-17),["BBB.........","BvvBBB......","BvVWWVBBB...","BvVWWVVvvBB.",".BvVVVVvvvB.","..BBvvvvvB..","....BBBBB..."],e); m.stamp((8,78,17),[".........BBB","......BBBvvB","...BBBVWWVvB",".BBvvVVWWVvB",".BvvvVVVVvB.","..BvvvvvBB..","...BBBBB...."],e); m.stamp((4,57,0),["BB...................BB","BWBB.BB..BBB..BBB..BB.BBWB".replace("BB.BBWB","BWB"),".BWWBWWBBWWWBBWWBBWWBB.","..BBWWBWWBWWWBWWBWWBB..","....BBBWWBWWWBWWBBB....",".......BBBBBBBBB......."],dict(B='#1c1038',W='#ffffff')); return m
# ---- sopka
def vmats(m): mats(m,rk=(['#1c1418','#382830','#5c4248','#846064','#b08c88','#dcc4b8'],{}),la=(FI,L_),dk=(DK,{}),gr=(GR,{}),sm=(['#4c4850','#7c7880','#aca8b0','#d4d0d4','#f0eef0','#ffffff'],dict(w=.7)))
def lava(m,g,c,r,h,seed=0,n=5,k=2.4):
    rn=np.random.RandomState(seed)
    for i in range(n): a=i*TAU/n+rn.uniform(-.3,.3); L=rn.uniform(.45,1); m.chain('la',f'{g}{i}',[(c[0]+r[0]*math.cos(a),c[1],c[2]+r[0]*math.sin(a)),(c[0]+(r[0]+(r[1]-r[0])*L*.6)*math.cos(a+.08),c[1]-h*L*.6,c[2]+(r[0]+(r[1]-r[0])*L*.6)*math.sin(a+.08)),(c[0]+(r[0]+(r[1]-r[0])*L)*math.cos(a),c[1]-h*L,c[2]+(r[0]+(r[1]-r[0])*L)*math.sin(a))],[k*1.2,k,k*1.1],1)
def cratlet():
    m=Mon(); vmats(m); feet(m,'rk',7,9,(8,4,5.6),4); lathe(m,'rk','b',[(17,3),(23,7),(22,12),(16,26),(11.6,38)]); ring(m,'rk','rm',(0,38.6,0),9.6,9.6,3.4,12,j=.8); m.ell('la','la',(0,40,0),(9,3.4,9)); lava(m,'l',(0,39,0),(11.6,19.4),21,3,6,2.2)
    m.ell('la','bb',(0,47,0),(4.4,5,4.4)); m.ell('la','bb2',(4,55,2),(2.4,2.8,2.4),None,0); [m.ell('rk',f'a{z}',(6,18,z*19),(6,5,5)) for z in(1,-1)]; eye(m,(17,24.6,9),(18.8,24.6,-6.8),('#c04808','#ffc040'),s=2); m.stamp((20,15.6,1.6),["B...B","BBBBB",".BrB."],dict(B='#241014',r='#ff9a40')); return m
def calderon():
    m=Mon(); vmats(m); P=[(24,20),(25,30),(22,44),(16,58),(13,66)]
    for z in(1,-1): m.chain('rk',f'l{z}',[(0,20,z*13),(4,8,z*16)],[10,9],2); m.ell('rk',f'l{z}',(8,5,z*16),(12,5.4,8.4)); [m.ell('la',f'l{z}',(18,4.6,z*16+q),(2.4,2.4,2),None,0) for q in(-4,0,4)]
    lathe(m,'rk','b',[(24,13),(29,19),(28,28),(22,46),(15,68)]); [m.rock('rk',f'rk{i}',(22*math.cos(a),26+i*5,22*math.sin(a)),(7,6,7),i) for i,a in enumerate((2.2,-2.4,3.1,1.2,-1.5))]; ring(m,'rk','rm',(0,70,0),12,12,5,12,j=1.2); m.ell('la','la',(0,71.6,0),(12,4,12)); lava(m,'l',(0,70,0),(14,25),44,7,7,3)
    [m.ell('la',f'bb{i}',p,(s,s*1.1,s),None,1) for i,(p,s) in enumerate((((0,79,0),6),((5,89,3),3.6),((-5,92,-3),2.6)))]; m.ell('sm','s1',(-8,96,2),(7,5,7)); m.ell('sm','s1',(-15,102,3),(8.6,6,8)); m.ell('sm','s1',(-25,106,4),(6.6,4.8,6))
    for z in(1,-1): y=26 if z>0 else 44; m.chain('rk',f'a{z}',[(2,46,z*20),(8,38 if z>0 else 44,z*32),(18,y,z*32)],[7,6.6,6.6],2); m.rock('rk',f'a{z}',(21,y,z*32),(9,8.4,8.4),4+z); m.poly('la',f'a{z}',(26,y+2,z*38 if z>0 else -26),(-1,0,0),(0,1,0),[(-1,5),(2,1),(0,-5),(-2,0)],3,.5)
    m.blade('gr','pt',(-14,54,14),(-20,64,22),4,1.3); m.blade('gr','pt2',(-14,54,14),(-10,66,20),4,1.3); eye(m,(19.6,45.6,11),(21.6,45.6,-8.6),('#c04808','#ffc040'),s=2,mad=1); m.stamp((24.4,32.6,1.6),["BBBBBBBBB","BrWrrrWrB",".BrrrrrB.","..BBBBB.."],dict(B='#241014',r='#ff9a40',W='#fff8e0')); return m
def magmatitan():
    m=Mon(); vmats(m); P=[(28,36),(32,50),(31,66),(24,82),(17,94)]
    for z in(1,-1): m.chain('rk',f'l{z}',[(-2,38,z*17),(2,22,z*22),(4,10,z*22)],[14,13,13],3); m.ell('rk',f'l{z}',(9,6.6,z*22),(16,7,11.4)); [m.ell('la',f'l{z}',(23,5.6,z*22+q),(3,3,2.6),None,0) for q in(-6,0,6)]; m.ell('la',f'kn{z}',(14,24,z*23),(3,5,6),None,0)
    lathe(m,'rk','b',[(26,28),(34,37),(34,48),(28,72),(19,96)]); [m.rock('rk',f'rk{i}',(28*math.cos(a),44+(i*13)%34,28*math.sin(a)),(9,8,9),i) for i,a in enumerate((2.0,-2.2,3.1,1.3,-1.5,2.6,-2.8))]; ring(m,'rk','rm',(0,97,0),16,16,6.4,13,j=1.6); m.ell('la','la',(0,99,0),(16,5,16)); lava(m,'l',(0,98,0),(18,33),58,11,9,3.8)
    P=bez([(0,100,0),(2,116,0),(-6,124,2),(-2,134,0)],5); m.chain('la','fo',P,[10,9,7.4,6,4.4,2.6],3); [m.ell('la',f'dp{i}',p,(s,s*1.3,s),None,0) for i,(p,s) in enumerate((((17,116,6),3.4),((-18,118,-8),3.6),((12,126,-12),2.8),((-12,128,12),3)))]
    for z in(1,-1):
        m.rock('rk',f'sh{z}',(-2,82,z*32),(14,13,14),8+z); m.crystal('la',f'sc{z}',(-4,92,z*34),(-8,108,z*40),5,6,.8); m.crystal('la',f'sd{z}',(4,92,z*38),(4,102,z*46),3.8,6,.8); y=32 if z>0 else 66; m.chain('rk',f'a{z}',[(2,74,z*36),(8,54 if z>0 else 66,z*46),(24,y,z*42)],[10,10,11],2); m.rock('rk',f'fs{z}',(30,y,z*42),(15,14,14),5+z,j=.1); [m.chain('la',f'kr{z}{i}',[(41,y+6-i*6,z*42-7),(43.6,y+4-i*6,z*42+1),(40,y+7-i*6,z*42+8)],[1.6,1.8,1.4],0) for i in range(3)]
    e=dict(B='#1c0c10',r='#ff6010',y='#ffd040',W='#fffbd0'); m.stamp((29,68,14),["BB......","ByBB....","ByWyBB..","BryWWyB.",".BryyyB.","..BBBB.."],e); m.stamp((32,68,-10),["....BB",".BBByB","ByWWyB","ByyyrB",".BBBB."],e); m.stamp((33.4,51,2),["BBBBBBBBBBBBB","ByWyyyWyyyWyB","BryyyyyyyyyrB",".BrrWrrrWrrB.","..BBBBBBBBB.."],e); return m
# ---- toustovač, gramofon
def tmats(m): mats(m,st=(ST,G_),re=(RD,G_),br=(['#5c2c10','#985420','#cc8438','#ecb468','#fcdca0','#fff4d8'],{}),cu=(['#3c1808','#6c3010','#a05020','#c87838','#e4a868','#f8d8a8'],{}),dk=(DK,G_),ho=(FI,L_),bu=(YE,G_),go=(GO,G_),wd=(WD,{}))
def toast(m,g,c,s,rot=0,face=0):
    m.at(c,(rot,0,0)); P=[(-10,-11),(10,-11),(10,4),(12.4,8),(10,12.4),(4,13),(0,12),(-4,13),(-10,12.4),(-12.4,8),(-10,4)]; P=[(a*s,b*s) for a,b in P]; m.poly('cu',g,c,(0,0,1) if not face else (1,0,0),(0,1,0),P,2.6*s,1.2); m.poly('br',g,c,(0,0,1) if not face else (1,0,0),(0,1,0),[(a*.82,b*.82) for a,b in P],3.2*s,.6); m.home()
def toastik():
    m=Mon(); tmats(m); feet(m,'dk',4,9,(7.6,3.6,5),3.6); toast(m,'t1',(0,46,-6.4),.86,0,1); toast(m,'t2',(0,49,6.4),.86,0,1)
    m.ell('st','b',(0,22,0),(21,16,16)); box(m,'st','b',(0,22,0),(17,14.6,13.6),e=4); ring(m,'re','b',(0,11,0),20.4,15.6,1.8,22); m.poly('dk','sl',(0,36.8,6.4),(1,0,0),(0,0,1),[(-14,-3),(14,-3),(14,3),(-14,3)],.8,.5); m.poly('dk','sl',(0,36.8,-6.4),(1,0,0),(0,0,1),[(-14,-3),(14,-3),(14,3),(-14,3)],.8,.5)
    m.chain('dk','lv',[(20,26,12),(25,27,14)],[1.8,1.8],0); m.ell('re','lv',(26,27,14),(3.4,3,4)); m.chain('dk','cb',bez([(-20,16,0),(-32,10,2),(-26,2,6),(-36,3,12)],6),[1.4]*7,0); m.poly('st','pl',(-37,3,13),(1,0,0),(0,1,0),[(-3,-2.6),(3,-2.6),(3,2.6),(-3,2.6)],2.4,.8)
    for z in(1,-1): hand(m,'dk',f'a{z}',[(6,20,z*15),(13,15 if z>0 else 28,z*22)],2,2,3.8,'st')
    m.poly('bu','bt',(-.6,57,9.6),(1,0,0),(0,1,0),[(-4.6,-3.6),(4.4,-3.2),(4,3.6),(-4.4,3.4)],1.5,.8); eye(m,(18.4,26,8),(20.4,26,-6.8),('#c02c2c','#ffa078'),s=2); m.stamp((21,17.4,1),["BBBBB",".BrB."],dict(B='#241c34',r='#f07068')); return m
def toastron():
    m=Mon(); tmats(m)
    for z in(1,-1):
        m.chain('dk',f'l{z}',[(0,30,z*12),(3,16,z*15)],[5,5],1); box(m,'st',f'l{z}',(3,14,z*15),(8,8,7),e=2.4); m.ell('re',f'l{z}',(7,5,z*15),(12,5.4,8.4)); m.ell('re',f's{z}',(0,74,z*30),(11,9,9.4)); m.ell('ho',f's{z}',(9.6,74,z*32),(2.6,3,3.2),None,0)
        y=42 if z>0 else 72; m.chain('dk',f'a{z}',[(0,70,z*31),(6,54 if z>0 else 66,z*42),(20,y,z*40)],[4.6,4.6,4.6],1); m.ell('st',f'a{z}',(16,y,z*40),(9,8,8)); 
        for i,q in enumerate((-1,1)): c=(33,y,z*40+q*4.6); m.chain('ho',f'h{z}{i}',[(22,y,z*40+q*4.4),(34,y,z*40+q*4.4)],[2.6,2.4],0); 
        ring(m,'st',f'a{z}',(22,y,z*40),1.4,8,1.8,14,ty=8)
    box(m,'st','b',(0,54,0),(21,25,21),e=6); m.ell('st','b',(0,56,0),(25,24,23)); m.poly('dk','gr',(24.6,42,0),(0,0,1),(0,1,0),[(-12,-7),(12,-7),(12,7),(-12,7)],1.4,.8); [m.chain('ho',f'gb{i}',[(26,37+i*3.4,-10),(26,37+i*3.4,10)],[1.1,1.1],0) for i in range(4)]; ring(m,'re','b',(0,33,0),23,22,2,24); ring(m,'re','b',(0,77,0),21,20,2,24)
    toast(m,'t1',(-1,92,-9),1.45,0,1); toast(m,'t2',(-1,98,9),1.45,0,1); m.poly('bu','bt',(-2,110,14.4),(1,0,0),(0,1,0),[(-8,-6),(7,-5),(6.6,5),(-7.4,5.4)],2.4,1.2); m.chain('bu','bd',[(-4,106,16),(-4,96,16.4)],[2.2,1.8],1)
    m.chain('re','sc',bez([(-10,76,0),(-30,74,8),(-38,52,16),(-52,56,22)],7),[4,5,6,6.6,6.6,5.6,4,2],2); m.chain('dk','lv',[(18,62,22),(24,64,26)],[2.4,2.4],0); m.ell('re','lv',(25,64,26),(4.4,4,4.8)); e=dict(B='#241c34',r='#ff7020',y='#ffe060',W='#ffffff'); m.stamp((24.4,62,11),["BB.....","BrBBB..","BryWyBB",".BryyyB","..BBBBB"],e); m.stamp((25.6,62,-9),["....BB",".BBBrB","ByWyrB","ByyrB.","BBBB.."],e); return m
def gramolin():
    m=Mon(); tmats(m); mats(m,vi=(DK,G_),lb=(RD,{})); feet(m,'go',8,11,(6.4,3.4,4.8),3.4); box(m,'wd','b',(0,14,0),(18,8,17),e=2); box(m,'go','b2',(0,21.6,0),(19,1.4,18),e=.8); cyl(m,'vi','v',(0,22.6,0),(0,24.6,0),15.6,15.6,24); ring(m,'vi','v',(0,24.8,0),11,11,.7,22); cyl(m,'lb','v2',(0,24.4,0),(0,25.6,0),5,5,14); m.ell('go','v3',(0,26,0),(1.4,1.6,1.4),None,0)
    m.chain('go','nk',bez([(-14,22,0),(-24,34,0),(-20,48,0),(-8,48,0)],7),[2.6,2.6,2.8,3,3.4,4,4.6,5.4],1); P=[(5.4,-8),(7,-3),(10,3),(15,9),(22,14)]; lathe(m,'go','hn',[(5,-9),(6.4,-3),(9.4,3),(14.4,9),(21,14)],'x',(0,49,0)); m.mat('hf',['#a4524c','#d07c6c','#ec9c84','#fcbca0','#ffd6bc','#ffeedd'],b=.16); disc(m,'hf','hi',(14,49,0),(1,0,0),18.4,1.2); [m.poly('go','hp',(14.6,49+20.6*math.sin(a),20.6*math.cos(a)),(0,-math.sin(a),0) if 0 else (0,math.cos(a),-math.sin(a)),(.4,math.sin(a),math.cos(a)),[(-5.4,-4),(5.4,-4),(4,3),(0,5),(-4,3)],1.3,.8) for a in np.arange(10)*TAU/10]
    m.chain('dk','cr',[(2,14,17),(2,14,24),(2,8,24)],[1.4,1.4,1.4],0); m.ell('go','cr',(2,7,24.6),(2.4,2.4,2.6)); eye(m,(16,53,7.4),(16,53,-8),('#7c1830','#ff9088'),s=2); m.stamp((16,43,-.6),[".BBB.","BrrrB","BrrrB",".BBB."],dict(B='#4a0c1c',r='#fb9478')); return m
def operaphon():
    m=Mon(); tmats(m); mats(m,vi=(DK,G_),lb=(RD,{}),pu=(PU,{}),wh=(WH,{}))
    [m.blade('pu',f'sk{i}',(22*math.cos(a)*.6,40,22*math.sin(a)*.6),(30*math.cos(a),1,30*math.sin(a)),13,2,side=(-math.sin(a),0,math.cos(a))) for i,a in enumerate(np.arange(9)*TAU/9)]; m.chain('pu','bd',[(0,34,0),(0,54,0)],[17,12],3); m.ell('pu','bd',(2,62,0),(15,12,17)); ring(m,'go','bd',(0,47,0),14,14,2,18); cyl(m,'vi','sk',(0,30,0),(0,32.4,0),27,27,30); ring(m,'vi','sk',(0,32.8,0),20,20,.8,26); ring(m,'vi','sk',(0,32.8,0),24,24,.8,28); m.ell('go','bz',(15,61,0),(3,3.6,3.4),None,0)
    for z in(1,-1): y=58 if z>0 else 78; m.chain('wh',f'a{z}',[(2,66,z*17),(8,56 if z>0 else 68,z*31),(20,y,z*36)],[4.6,4,3.8],2); m.ell('wh',f'a{z}',(22,y,z*36),(5,4.8,4.8)); [m.cap('wh',f'a{z}',(23,y,z*36+q),(29,y+5,z*36+q*1.8),1.8,1.2,1) for q in(-3,0,3)]; m.ell('pu',f's{z}',(1,67,z*18),(8,7.4,7)); m.poly('vi',f'dv{z}',(-14,72,z*30),(1,0,-.4*z),(0,1,0),[(17*math.cos(a),17*math.sin(a)) for a in np.arange(16)*TAU/16],1.6,.8); m.poly('lb',f'dl{z}',(-13.4,72,z*30.6),(1,0,-.4*z),(0,1,0),[(6*math.cos(a),6*math.sin(a)) for a in np.arange(12)*TAU/12],2.2,.6)
    m.chain('go','nk',bez([(-2,70,0),(-18,80,0),(-18,100,0),(-6,100,0)],7),[5,5,5,5.4,6,6.8,7.6,8.6],1); P=[(8.6,-6),(11,0),(15,7),(21,14),(29,20)]; lathe(m,'go','hn',[(8.6,-8),(10,-1),(14,6),(20,13),(28.4,19)],'x',(0,102,0)); m.mat('hf',['#a4524c','#d07c6c','#ec9c84','#fcbca0','#ffd6bc','#ffeedd'],b=.16); disc(m,'hf','hi',(19,102,0),(1,0,0),25,1.4); [m.poly('go','hp',(20,102+27.6*math.sin(a),27.6*math.cos(a)),(0,math.cos(a),-math.sin(a)),(.4,math.sin(a),math.cos(a)),[(-7,-5),(7,-5),(5,4),(0,7),(-5,4)],1.7,1) for a in np.arange(11)*TAU/11]
    eye(m,(21,108,10),(21,108,-11),('#7c1830','#ff9088'),s=2); m.stamp((21,93.6,-.8),["..BBBBB..",".BrrrrrB.","BrrttrrrB","BrttttrrB",".BtttttB.","..BBBBB.."],dict(B='#4a0c1c',r='#8c1a2e',t='#fb9478')); [m.stamp((21,101,z),["p.p.",".p.p"],dict(p='#ffb0a0')) for z in(15,-13)]; return m
M4A=[('cuppin',cuppin,1.15),('teapotle',teapotle,1.1),('samovarn',samovarn,.96),('snaplet',snaplet,.95),('snapvine',snapvine,.95),('carnivorex',carnivorex,.92),('rollin',rollin,1.05),('hazardon',hazardon,1.0),('daggit',daggit,1.0),('excalibrand',excalibrand,.95),('pagelet',pagelet,1.05),('tomelin',tomelin,1.05),('grimoirex',grimoirex,1.0),('cratlet',cratlet,1.15),('calderon',calderon,1.02),('magmatitan',magmatitan,.94),('toastik',toastik,1.1),('toastron',toastron,1.02),('gramolin',gramolin,1.05),('operaphon',operaphon,.94)]
def run4(M,first,out,argv):
    from multiprocessing import Pool; global DD; DD={k:(f,a) for k,f,a in M}; sv=argv==['save']; ks=list(DD) if sv or not argv else argv
    with Pool(2) as p: r=p.starmap(go4,[(DD[k][0],DD[k][1],v) for k in ks for v in 'fb'])
    bad=[(k,v,i.shape[:2]) for (k,v),i in zip([(k,v) for k in ks for v in 'fb'],r) if i.shape[0]>136 or i.shape[1]>232]; print('velké',bad); print([(k,)+i.shape[:2] for k,i in zip(ks,r[::2])])
    if sv:
        o=dict(np.load('/home/claude/m3/src/over.npz')); names=list(DD)
        for (k,v),i in zip([(k,v) for k in ks for v in 'fb'],r):
            if v=='b': i=i[:min(round(i.shape[0]*.86),134)]
            c=np.zeros((136,232,4),np.uint8); i=i[-136:]; x=(232-i.shape[1])//2; c[136-i.shape[0]:,x:x+i.shape[1]]=i; o[f"{first+names.index(k)}_{'fb'.index(v)}"]=c
        np.savez('/home/claude/m3/src/over.npz',**o)
    else: print(grid(r[::2]+(r[1::2] if len(ks)<6 else []),out,5,3,lab=ks+(ks if len(ks)<6 else [])))
def go4(f,a,v): return render(f(),v,scale=a,W=380,H=260,lines=1.8)
if __name__=='__main__': run4(M4A,108,'/home/claude/m3/t/new4a.png',sys.argv[1:])
