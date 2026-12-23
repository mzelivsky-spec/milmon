"""Verze 4.0, část B (128–150): pantofle, truhla, maják, balon, dort, sněžítko, prostěradlo, origami, legendy"""
from new4a import *
from new4a import lathe,disc,cyl,box,feet,hand,steam,mats
# ---- pantofle (okousaná Kimi)
def slmats(m): mats(m,re=(['#3c0c20','#7c1c34','#b83048','#dc5058','#f48c80','#ffc8b4'],dict(fur=.03)),cr=(['#7c6450','#b89c7c','#e4cca4','#f8ecd0','#ffffff','#ffffff'],dict(fur=.08)),so=(WD,{}),dk=(DK,{}),pk=(PK,{}),wh=(WH,{}),pu=(PU,dict(fur=.03)),go=(GO,G_),gl=(['#5020a0','#8848e0','#b888ff','#dcc0ff','#f4e8ff','#ffffff'],L_))
def slipper(m,g,s=1,op=1,mat='re'):
    """špička k +x; vrací nic. délka ~46*s"""
    m.chain('so',g+'s',[(-22*s,3*s,0),(20*s,3*s,0)],[8.6*s*1,10*s],0); m.ell('so',g+'s',(0,2.6*s,0),(30*s,3.4*s,14*s),None,1)
    m.ell(mat,g,(8*s,13*s,0),(22*s,12.6*s,14.6*s),None,2); m.ell(mat,g,(-8*s,9*s,0),(21*s,7*s,14*s),None,3); ring(m,'cr',g+'l',(-9*s,17*s,0),14*s,12*s,3.4*s,16,ty=-2*s); m.ell('dk',g+'h',(-9*s,17.6*s,0),(12*s,3*s,10*s),None,0,mode=0)
def pantofel():
    m=Mon(); slmats(m); m.at((0,0,0),(0,0,0),(0,3,0)); slipper(m,'p',1.0)
    m.ell('dk','p',(29,9.6,0),(9,4.6,11.4),None,0,mode=1); [m.crystal('wh',f'tt{i}',(28.6-abs(z)*.24,12.4,z),(29.4-abs(z)*.24,7.8,z),1.9,5,.8) for i,z in enumerate((-7,-2.4,2.4,7))]; m.chain('pk','tg',bez([(26,7,2),(34,5,3),(35,-1,4)],4),[3,3.2,3,2.6,1.8],1)
    m.ell('cr','pp',(14,29,0),(6.4,6.4,6.4)); m.home(); m.poly('wh','bt',(-24,14,12),(-1,.2,.6),(0,1,0),[(-5,4),(-2,1.4),(0,4.6),(2.4,1.2),(5,4),(5,-4),(-5,-4)],.8,.5) if 0 else None
    eye(m,(19.6,25,10.4),(23,25,-9),('#7c2c40','#f8a0a0'),s=2); m.chain('cr','th',bez([(-24,18,8),(-32,24,10),(-30,32,6),(-38,34,8)],5),[1.2]*6,0); return m
def pantoflon():
    m=Mon(); slmats(m)
    for z in(1,-1): m.chain('re',f'l{z}',[(-2,30,z*8),(2,16,z*12)],[6,5],2); m.at((4,8,z*12),(0,0,0),(4,4,z*12),.55); m.home(); m.ell('so',f'f{z}',(7,2.6,z*12.4),(13,2.8,7)); m.ell('re',f'f{z}',(10,7,z*12.4),(10,5.6,6.6)); ring(m,'cr',f'f{z}',(1,9.4,z*12.4),6,5.4,1.9,10)
    m.ell('re','bd',(-1,38,0),(14,15,14)); ring(m,'cr','bd',(-1,25,0),13,13,3.2,14)
    m.at((6,66,0),(0,0,16)); m.T=m.T+np.array((2,46,0)); slipper(m,'p',1.12); m.ell('dk','p',(33,8.4,0),(11,6,13),None,0,mode=1); [m.crystal('wh',f'tt{i}',(33-abs(z)*.26,13.6,z),(34-abs(z)*.26,7.4,z),2.3,5,.8) for i,z in enumerate((-8.4,-3,3,8.4))]; [m.crystal('wh',f'tb{i}',(32-abs(z)*.26,2.4,z),(33-abs(z)*.26,7,z),2,5,.8) for i,z in enumerate((-5.4,0,5.4))]; m.ell('cr','pp',(15,33,0),(8,8,8)); m.home()
    for z in(1,-1): y=26 if z>0 else 48; m.chain('re',f'a{z}',[(2,46,z*13),(10,36 if z>0 else 46,z*24),(20,y,z*25)],[4.6,4.2,4],2); m.ell('cr',f'a{z}',(22,y,z*25),(6.4,6,6))
    m.chain('re','tl',bez([(-14,34,0),(-28,30,4),(-32,42,8)],5),[4.4,4,3.6,3.2,3,3],2); m.ell('cr','tl',(-32,45,8),(5.4,5.4,5.4)); eye(m,(26,83,13),(30,84,-10.4),('#7c2c40','#f8a0a0'),s=2,mad=1); return m
def pantozaur():
    m=Mon(); slmats(m)
    for z in(1,-1): m.chain('pu',f'l{z}',[(-4,40,z*15),(4,26,z*20),(-2,12,z*20)],[15,10.6,8.4],3); m.ell('so',f'f{z}',(8,3.4,z*20),(20,3.6,10.4)); m.ell('re',f'f{z}',(13,10,z*20),(15.6,8.4,9.8)); ring(m,'cr',f'f{z}',(-1,14,z*20),9.6,8.6,2.8,12)
    m.ell('pu','bd',(-4,54,0),(23,24,20)); m.ell('re','bd',(9,50,0),(12,19,15),None,0,mode=1); ring(m,'cr','cl',(2,76,0),16,16,4.4,16,ty=2); m.chain('pu','nk',[(0,66,0),(6,88,0)],[17,13],3)
    P=bez([(-20,46,0),(-44,34,0),(-58,38,8),(-60,60,12)],8); m.chain('pu','tl',P,[13,11.6,10.4,9.2,8,7,6,5.2,4.6],3); q=P[-1]; m.at(tuple(q),(0,0,60)); m.T=m.T; m.ell('re','ts',(q[0],q[1]+6,q[2]),(14,7.4,8)); m.ell('so','ts',(q[0],q[1]+1.6,q[2]),(15,2.4,8.4)); m.ell('cr','ts',(q[0]+4,q[1]+14,q[2]),(4.4,4.4,4.4)); m.home()
    [m.at((-14-i*9,74-i*9,0),(0,0,-18-i*12)) or (m.ell('re',f'sp{i}',(-14-i*9,80-i*9,0),(5,10-i,5)),m.ell('cr',f'sp{i}',(-14-i*9,74-i*9,0),(6,3,6))) for i in range(4)]; m.home()
    m.T=np.array((6,86,0.)); slipper(m,'p',1.28); m.at((6,86,0),(0,0,0)); m.home(); m.T=np.array((6,86,0.)); m.ell('dk','p',(37,9,0),(13,7.6,15),None,0,mode=1); [m.crystal('wh',f'tt{i}',(37-abs(z)*.3,16,z),(38-abs(z)*.3,7,z),2.8,5,.85) for i,z in enumerate((-10.6,-5,0,5,10.6))]; [m.crystal('wh',f'tb{i}',(36-abs(z)*.3,1,z),(37-abs(z)*.3,8,z),2.6,5,.85) for i,z in enumerate((-8,-2.8,2.8,8))]; m.ell('cr','pp',(16,38,0),(9,9,9)); [m.crystal('gl',f'hn{z}',(0,26,z*13),(-12,42,z*20),3.4,6,.85) for z in(1,-1)]; m.home()
    for z in(1,-1): y=48 if z>0 else 62; m.chain('pu',f'a{z}',[(4,68,z*18),(12,58,z*26),(22,y,z*25)],[7,5.6,5],2); [m.crystal('wh',f'c{z}{q}',(24,y,z*25+q),(31,y-4,z*25+q*1.5),2,5,.85) for q in(-3.6,0,3.6)]
    eye(m,(34,115,16),(38,115.4,-12.6),('#a02c30','#ffb060'),s=2,mad=1); return m
# ---- truhla
def chmats(m): mats(m,wd=(WD,{}),go=(GO,G_),dk=(['#1c0828','#34104c','#542078','#7c3ca4','#a868cc','#dcb4f4'],{}),wh=(['#8a7c6c','#ccc0a0','#f0e8c8','#fcf8e4','#ffffff','#ffffff'],{}),pk=(RD,{}),gl=(YE,L_),st=(ST,G_),ge=(TE,G_))
def chest(m,s,op,cx=0,cy=0):
    """truhla čelem k +x; op = otevření víka"""
    B=lambda *a:tuple(np.array(a)*s+np.array((cx,cy,0))); w=26*s; box(m,'wd','bx',B(0,12,0),(16*s,11*s,w),e=1.6); [box(m,'go','bx',B(0,12,z*20),(16.8*s,11.8*s,2.6*s),e=.8) for z in(1,-1)]; box(m,'go','bx',B(0,22,0),(16.8*s,2*s,w+.6),e=.8); box(m,'dk','in',B(0,23.6,0),(14*s,.9*s,w-3*s),e=.6)
    m.at(B(-15,24,0),(0,0,op)); 
    P=[(16*math.cos(a),14*math.sin(a)) for a in np.linspace(0,math.pi,9)]; m.poly('wd','ld',B(0,24,0),(1,0,0),(0,1,0),[(x*s,y*s) for x,y in P],w,1.2); [m.poly('go','ld',B(0,24,z*20),(1,0,0),(0,1,0),[(x*s*1.07,y*s*1.07) for x,y in P],2.6*s,.8) for z in(1,-1)]; box(m,'dk','l2',B(0,24,0),(14*s,1*s,w-3*s),e=.5)
    [m.crystal('wh',f'tu{i}',B(14.4,24,z),B(15,16.6,z),2.2*s,5,.85) for i,z in enumerate(np.linspace(-20,20,7))]; m.home(); [m.crystal('wh',f'td{i}',B(14.4,23,z),B(15,30,z),2.2*s,5,.85) for i,z in enumerate(np.linspace(-17,17,6))]
def truhlin():
    m=Mon(); chmats(m); feet(m,'go',8,17,(7.6,4,5.6),4); chest(m,.86,30,0,4); m.chain('pk','tg',bez([(6,25,3),(20,26,4),(27,16,5)],5),[4.4,4.6,4.4,4,3.4,2.4],1); m.poly('go','lk',(15,13,0),(0,0,1),(0,1,0),[(-5,-6),(5,-6),(5,5),(0,7.4),(-5,5)],1.4,.8); m.ell('dk','lk',(16.6,13.6,0),(1,2.4,1.8),None,0)
    eye(m,(6,33.6,10),(8.6,33.6,-9.4),('#e0a010','#fff080'),s=1); [m.ell('go',f'cn{i}',p,(4.4,1.6,4.4)) for i,p in enumerate(((16,1.8,-15),(24,1.8,6),(-20,1.8,20)))]; return m
def mimicrown():
    m=Mon(); chmats(m)
    for i,a in enumerate((.4,1.3,2.4,-.5,-1.4,-2.5)): m.chain('dk',f't{i}',bez([(10*math.cos(a),22,14*math.sin(a)),(34*math.cos(a),26,34*math.sin(a)),(36*math.cos(a+.2),4,38*math.sin(a+.2)),(46*math.cos(a+.2),6,46*math.sin(a+.2))],6),[8,7.4,6.6,5.8,4.6,3.2,1.8],1)
    chest(m,1.36,46,0,22); m.chain('pk','tg',bez([(6,54,4),(30,58,6),(42,38,8),(34,28,12)],7),[7,7.4,7.2,6.8,6.2,5.4,4.2,2.6],1); m.poly('go','lk',(23,37,0),(0,0,1),(0,1,0),[(-8,-10),(8,-10),(8,8),(0,12),(-8,8)],2,1); m.ell('dk','lk',(25.4,39,0),(1.2,3.6,2.8),None,0); m.poly('dk','lk',(24.6,33,0),(0,0,1),(0,1,0),[(-1.4,3),(1.4,3),(2.4,-4),(-2.4,-4)],1.4,.4)
    m.ell('go','hp',(-4,55,0),(17,8,26)); [m.ell('go',f'cn{i}',(-4+12*math.cos(i*1.9),59+(i%3),21*math.sin(i*2.3)),(4.6,1.8,4.6),(20*(i%3-1),0,25*(i%2))) for i in range(10)]; m.crystal('ge','gm',(-2,60,12),(-3,72,15),4.6,6,.4); m.crystal('pk','gm2',(0,60,-14),(2,70,-17),4,6,.4)
    m.at((-20,86,0),(0,0,46)); m.home(); c=(-26,92,0); [m.crystal('go',f'cw{i}',(c[0]+11*math.cos(a),c[1],c[2]+11*math.sin(a)),(c[0]+15*math.cos(a),c[1]+15,c[2]+15*math.sin(a)),3.6,6,.7) for i,a in enumerate(np.arange(7)*TAU/7)]; ring(m,'go','cw',c,12,12,3.4,16); m.ell('pk','cg',(c[0]+13,c[1],2),(2.6,3,2.8),None,0)
    for z in(1,-1): h=(30,50 if z>0 else 78,z*46); m.chain('dk',f'a{z}',bez([(-4,48,z*28),(4,66,z*46),h],5),[7,6.4,5.8,5.4,5.2,5.4],2); m.ell('go',f'a{z}',h,(6.4,3,6.4)) ; [m.cap('dk',f'a{z}',h,(h[0]+7,h[1]+4,h[2]+q),2.6,1.4,1) for q in(-6,0,6)]
    eye(m,(6,78,19),(11,79,-16),('#e0a010','#fff080'),s=2,mad=1); return m
# ---- maják
def phmats(m): mats(m,wh=(WH,{}),re=(RD,{}),gl=(YE,L_),st=(ST,{}),rk=(['#141c28','#2c3c50','#50687c','#80a0ac','#b4d0d4','#ecf8f4'],{}),wa=(BL,G_),be=(['#e8c040','#f8dc70','#fcecA0','#fff8d0','#ffffff','#ffffff'],dict(w=.5,b=.3)),dk=(DK,G_))
def beamlet():
    m=Mon(); phmats(m); [m.rock('rk',f'r{i}',(14*math.cos(a),5,14*math.sin(a)),(9,6,9),i) for i,a in enumerate(np.arange(6)*TAU/6)]; m.ell('wa','wv',(0,2,0),(26,2,25)); lathe(m,'wh','b',[(14,4),(12.6,16)]); lathe(m,'re','b2',[(12.8,16),(11.6,25)]); lathe(m,'wh','b3',[(11.6,25),(10.4,38)])
    cyl(m,'st','dk',(0,38,0),(0,40.4,0),13.6,13.6,18); ring(m,'dk','rl',(0,44,0),12.6,12.6,.8,18); cyl(m,'gl','lt',(0,40,0),(0,51,0),8,8,12); lathe(m,'re','rf',[(12,51),(2,60)]); m.ell('gl','kn',(0,61.6,0),(2.4,2.4,2.4)); eye(m,(9.6,32,6.4),(11,32,-6),('#b02430','#ff9080'),s=1); m.stamp((12,26.4,0),["B.B",".B."],dict(B='#6a1020'))
    for z in(1,-1): hand(m,'dk',f'a{z}',[(4,22,z*11),(10,18 if z>0 else 28,z*18)],1.8,1.8,3.2,'wh')
    return m
def pharosaur():
    m=Mon(); phmats(m)
    m.ell('rk','sh',(0,18,0),(34,16,31)); [m.rock('rk',f'r{i}',(26*math.cos(a),17+(i%3)*4,24*math.sin(a)),(9,8,9),i) for i,a in enumerate(np.arange(9)*TAU/9)]; m.ell('wa','wv',(0,3,0),(44,3.4,40)); [m.blade('wa',f'w{i}',(38*math.cos(a),3,35*math.sin(a)),(45*math.cos(a),14,41*math.sin(a)),6,1.6,side=(-math.sin(a),0,math.cos(a))) for i,a in enumerate((.3,1.2,-.6,2.6,-1.6))]
    for x in(1,-1):
        for z in(1,-1): m.chain('wa',f'l{x}{z}',[(x*18,14,z*22),(x*26+3,5,z*30)],[8,7],2)
    P=bez([(24,16,0),(42,20,0),(46,38,0),(44,48,0)],6); m.chain('wa','nk',P,[12,11,10,9,9,9.4,10],2); m.ell('wa','hd',(49,54,0),(13.4,10.4,11)); m.ell('wa','hd',(60,50.4,0),(7,5.6,7.4),None,3); m.ell('wh','hd',(50,46,0),(10,5,8),None,0,mode=1); [m.crystal('gl',f'hn{z}',(43,60,z*6),(33,72,z*10),3,6,.8) for z in(1,-1)]
    m.chain('wa','tl',bez([(-30,14,0),(-46,12,0),(-54,26,4)],5),[9,7.6,6.4,5,3.6,2],2)
    lathe(m,'wh','b',[(17,30),(15.4,46)]); lathe(m,'re','b2',[(15.6,46),(14.4,60)]); lathe(m,'wh','b3',[(14.4,60),(13,76)]); lathe(m,'re','b4',[(13.2,76),(12.4,84)]); cyl(m,'st','dk',(0,84,0),(0,87.4,0),18,18,20); ring(m,'dk','rl',(0,93,0),17,17,1,20); [m.chain('dk','rl',[(17*math.cos(a),87,17*math.sin(a)),(17*math.cos(a),93,17*math.sin(a))],[.8,.8],0) for a in np.arange(10)*TAU/10]
    cyl(m,'gl','lt',(0,87,0),(0,103,0),10.6,10.6,14); lathe(m,'re','rf',[(16,103),(2.4,117)]); m.ell('gl','kn',(0,119,0),(3,3,3)); [m.poly('dk',f'dr{i}',(15.6-i*1.1,38+i*28,0),(0,0,1),(0,1,0),[(-3,-5),(3,-5),(3,3),(0,6),(-3,3)],.8,.5) for i in range(2)]
    eye(m,(58.6,56.6,7),(61,56.6,-5.4),('#b06810','#ffd860'),s=1); m.stamp((66,48.4,1.6),["B...B",".BBB."],dict(B='#101c48')); return m
# ---- balon, vzducholoď
def blmats(m): mats(m,re=(RD,G_),ye=(YE,G_),wh=(WH,G_),ro=(WD,{}),bs=(['#4c2810','#84501c','#b88034','#e0ac58','#f8d890','#fff4c8'],{}),dk=(DK,{}),cl=(WH,dict(w=.8)),st=(ST,G_),fi=(FI,L_),pu=(BL,G_))
def gores(m,g,c,r,mats_,n=10,ax='y'):
    m.ell(mats_[0],g,c,r,None,0)
    for i in range(0,n,2):
        a=i*TAU/n; m.ell(mats_[1],g,(c[0]+r[0]*.2*math.cos(a),c[1],c[2]+r[2]*.2*math.sin(a)) if ax=='y' else (c[0],c[1]+r[1]*.2*math.sin(a),c[2]+r[2]*.2*math.cos(a)),(r[0]*.86,r[1]*.99,r[2]*.86) if ax=='y' else (r[0]*.99,r[1]*.86,r[2]*.86),None,0)
def balloonie():
    m=Mon(); blmats(m); c=(0,48,0); m.ell('re','bl',c,(20,22,20))
    for i in range(12): 
        if i%2: a=i*TAU/12; m.chain('ye','bl',[(20.4*math.sin(t)*math.cos(a),48+22.4*math.cos(t),20.4*math.sin(t)*math.sin(a)) for t in np.linspace(.12,2.7,9)],[.9,2,3,3.8,4.2,3.9,3,2,1.2],0)
    m.chain('re','nk',[(0,28,0),(0,24,0)],[8,6],2); ring(m,'ye','nk',(0,23.4,0),6,6,1.6,12); box(m,'bs','bk',(0,7,0),(8.6,6.4,8.6),e=2); ring(m,'ro','bk',(0,13.4,0),8.6,8.6,1.7,14); [m.chain('dk',f'rp{i}',[(7*math.cos(a),13,7*math.sin(a)),(6*math.cos(a),25,6*math.sin(a))],[.7,.7],0) for i,a in enumerate((.8,2.3,3.9,5.5))]
    m.ell('fi','fl',(0,18,0),(2.6,4,2.6)); [m.blade('cl',f'w{z}',(0,48,z*18),(-6,56,z*32),6,2,side=(1,0,0)) for z in(1,-1)]; eye(m,(17,52,9.4),(19.4,52,-8.4),('#2458a0','#88c8ff'),s=2); m.stamp((20.6,42.6,1),["B...B",".BBB."],dict(B='#5a1020')); [m.stamp((18.6,45.4,z),["pp"],dict(p='#ffd0c0')) for z in(12,-9)]; return m
def zeppelord():
    m=Mon(); blmats(m); c=(0,62,0); m.ell('pu','bl',c,(46,25,25))
    for i in range(12):
        if i%2: a=i*TAU/12; m.chain('ye','bl',[(46.4*math.cos(t),62+25.4*math.sin(t)*math.sin(a),25.4*math.sin(t)*math.cos(a)) for t in np.linspace(.35,2.95,11)],[1,2,3,3.8,4.2,4.4,4.2,3.6,2.8,2,1],0)
    ring(m,'st','rg',(0,0,0),1,1,1,4) if 0 else None
    for q in(0,90,180,270): a=math.radians(q+45); m.poly('re',f'fn{q}',(-40,62+15*math.sin(a),15*math.cos(a)),(1,0,0),(0,math.sin(a),math.cos(a)),[(-14,-8),(8,-10),(2,10),(-10,18),(-18,16)],1.6,1)
    box(m,'bs','gn',(2,31,0),(22,7,9),e=2.6); box(m,'st','gn',(2,38,0),(20,1.6,8),e=.8); [m.poly('ye',f'wn{i}',(-10+i*8,32,9.6),(1,0,0),(0,1,0),[(-2.6,-2.6),(2.6,-2.6),(2.6,2.6),(-2.6,2.6)],.8,.5) for i in range(4)]; m.ell('dk','ch',(22,25,0),(3,3,3))
    for z in(1,-1):
        m.chain('st',f'e{z}',[(-6,36,z*8),(-8,38,z*22)],[2.4,2.4],0); m.ell('st',f'e{z}',(-8,38,z*25),(8,5,5)); disc(m,'cl',f'pr{z}',(-17,38,z*25),(1,0,0),9.6,.6); m.ell('re',f'e{z}',(-17,38,z*25),(2,2,2)); [m.poly('dk',f'pr{z}{k}',(-18,38,z*25),(0,math.sin(k),math.cos(k)),(0,math.cos(k),-math.sin(k)),[(-9.6,-1.4),(9.6,-1.4),(9.6,1.4),(-9.6,1.4)],.7,.4) for k in(.5,2.07)]
        m.chain('dk',f'mu{z}',bez([(44,55,z*2),(46,52,z*9),(42,56,z*18),(36,64,z*23)],6),[2.6,3.6,3.4,2.8,2,1.2,.6],1)
    m.ell('dk','cp',(20,86,0),(15,4,15)); m.ell('pu','cp',(16,89,0),(14,7,14)); m.poly('dk','cv',(33,85,0),(0,0,1),(1,-.25,0),[(-12,-2),(12,-2),(8,7),(-8,7)],1,.6); star(m,'ye','cb',(28.6,90,2),4.4,u=(-.3,0,1),t=1.2,n=5,inn=.5); m.chain('dk','an',[(4,24,0),(4,12,0)],[.8,.8],0); m.chain('st','an2',bez([(-4,14,0),(-2,6,0),(4,5,0),(10,6,0),(12,14,0)],6),[1.4,1.8,2,2.2,2,1.8,1.4],0); m.chain('st','an3',[(4,20,0),(4,6,0)],[1.4,1.8],0)
    eye(m,(41,67,12),(44,67,-10),('#a06410','#ffd860'),s=2,mad=1); m.stamp((46,49,1),["BBBBB",".BrB."],dict(B='#101c48',r='#e07080')); return m
# ---- dort
def ckmats(m): mats(m,ca=(['#5c3010','#9c5c24','#d49048','#f0bc78','#fce4b0','#fff8e0'],{}),cr=(['#8a5078','#cc88a8','#f4b8cc','#fcdce4','#fff4f6','#ffffff'],{}),wh=(['#a08c94','#d4c4cc','#f4ecf0','#ffffff','#ffffff','#ffffff'],{}),ch=(RD,G_),cc=(['#2c1410','#54281c','#844430','#b06c4c','#d8a07c','#f8dcc0'],{}),gl=(YE,L_),gr=(GR,{}),bl=(BL,G_))
def drip(m,mat,g,y,r,n,L,seed=0):
    rn=np.random.RandomState(seed); [m.chain(mat,g,[(r*math.cos(a),y,r*math.sin(a)),(r*1.02*math.cos(a),y-L*rn.uniform(.35,1),r*1.02*math.sin(a))],[r*.17,r*.15],1) for a in np.arange(n)*TAU/n]
def muffink():
    m=Mon(); ckmats(m); lathe(m,'cc','b',[(13,3),(18,20)]); [m.chain('cr',f'b{i}',[(13.4*math.cos(a),3.4,13.4*math.sin(a)),(18.4*math.cos(a),20,18.4*math.sin(a))],[1.3,1.6],0) for i,a in enumerate(np.arange(14)*TAU/14)]; feet(m,'cc',8,8,(6.6,3.4,4.6),3)
    m.ell('cr','t',(0,24,0),(22,9,21)); m.ell('cr','t2',(0,34,0),(17,8,16.4)); m.ell('cr','t3',(-1,43,0),(11,7,10.6)); m.ell('cr','t4',(-3,50,0),(6,5,5.6)); m.ell('ch','ch',(-3,57,0),(5,5,5)); m.chain('gr','st',bez([(-3,61,0),(-4,68,0),(-10,71,2)],3),[1]*4,0)
    [m.chain('gl' if i%3==0 else 'bl' if i%3==1 else 'gr',f'sp{i}',[(p[0],p[1],p[2]),(p[0]+2*math.cos(i),p[1]+1.6,p[2]+2*math.sin(i))],[1,1],0) for i,p in enumerate(((18,30,12),(4,33,20),(-8,40,14),(13,41,8),(20,31,-4),(-14,31,16),(8,47,5)))]; [m.ell('cr',f'a{z}',(12,20,z*17),(5,4.4,4.4)) for z in(1,-1)]
    eye(m,(18,30,10),(20,30,-8.6),('#7c3458','#f0a0c0'),s=2); m.stamp((21.6,21.6,1),["B...B",".BrB."],dict(B='#6a2c48',r='#ff90a0')); return m
def gateaugre():
    m=Mon(); ckmats(m)
    for z in(1,-1): m.chain('cc',f'l{z}',[(0,20,z*14),(4,8,z*17)],[8.6,8],2); m.ell('cc',f'l{z}',(8,5,z*17),(12,5.4,8.6))
    cyl(m,'ca','b',(0,16,0),(0,42,0),32,32,20); ring(m,'cr','b',(0,29,0),32,32,2.4,30); ring(m,'wh','b',(0,16,0),31,31,4,20,j=1.2); m.ell('cr','bt',(0,42,0),(33,5,33)); drip(m,'cr','bt',42,31,13,13,2)
    cyl(m,'ca','c',(0,44,0),(0,70,0),24,24,20); ring(m,'wh','c',(0,46,0),24,24,3.6,18,j=1); m.ell('cr','ct',(0,70,0),(25,5,25)); drip(m,'cr','ct',70,23.4,11,11,3)
    cyl(m,'ca','d',(0,72,0),(0,88,0),16,16,18); ring(m,'wh','d',(0,74,0),16,16,3,14,j=.8); m.ell('cr','dt',(0,88,0),(17,5,17)); drip(m,'cr','dt',88,16,9,8,4); [m.chain('bl' if i%2 else 'wh',f'cn{i}',[(9*math.cos(a),90,9*math.sin(a)),(9*math.cos(a),103,9*math.sin(a))],[1.7,1.7],0) or m.crystal('gl',f'fl{i}',(9*math.cos(a),104,9*math.sin(a)),(9*math.cos(a),113,9*math.sin(a)),2.6,6,.7) for i,a in enumerate(np.arange(5)*TAU/5+.3)]; m.ell('ch','cy',(0,95,0),(5.6,5.6,5.6))
    [m.ell('ch',f'sb{i}',(28*math.cos(a),48,28*math.sin(a)),(4,5,4)) for i,a in enumerate((.9,1.5,2.2,-1.0,-1.7))]
    for z in(1,-1): y=26 if z>0 else 72; h=(28,y,z*48); m.chain('cr',f'a{z}',[(4,56,z*24),(10,46 if z>0 else 56,z*42),h],[8.6,7.6,7.4],3); m.ell('wh',f'a{z}',h,(9,8.6,8.6)); [m.cap('wh',f'a{z}',h,(h[0]+10,h[1]+3,h[2]+q),3,2,1) for q in(-5,0,5)]
    m.chain('gl','fk',[(32,72,-48),(32,100,-48)],[1.6,1.6],0) if 0 else None; m.poly('bl','sp',(33,86,-48),(0,0,1),(0,1,0),[(-1.6,-16),(1.6,-16),(1.6,10),(-1.6,10)],1.4,.5); m.ell('bl','sp',(33,102,-48),(3,9,6))
    eye(m,(22.6,60,12),(25,60,-11),('#7c3458','#f0a0c0'),s=2,mad=1); m.stamp((34.6,33.6,1.6),["BBBBBBBBBBBBB","BWWBWWBWWBWWB","BrrrrrrrrrrrB",".BWWBWWBWWBB.","..BBBBBBBBB.."],dict(B='#4a1c30',W='#ffffff',r='#c03850')); return m
# ---- sněžítko
def sgmats(m): mats(m,gs=(['#5878b0','#88b0dc','#b4d8f0','#d8f0fc','#f4fcff','#ffffff'],dict(gloss=.9,t=(.1,.24,.4,.58,.76))),wd=(WD,{}),go=(GO,G_),wh=(WH,{}),gr=(TE,{}),re=(RD,{}),ic=(BL,G_),gl=(YE,L_),sk=(['#141c44','#243470','#3c549c','#6484c4','#9cb8e4','#dcecfc'],{}))
def flurriball():
    m=Mon(); sgmats(m); lathe(m,'wd','b',[(18,2),(19,7),(15,12)]); ring(m,'go','b',(0,7,0),19,19,1.6,22); feet(m,'wd',10,9,(6,3,4.4),2.6); m.ell('gs','g',(0,31,0),(20.6,20.6,20.6)); m.ell('wh','sn',(0,16.6,0),(15.6,5,15.6),None,0,mode=0)
    m.ell('wh','cp',(-3,51,0),(10,3.4,10)); m.chain('re','cp2',bez([(-3,53,0),(-6,66,0),(-18,64,4)],5),[9,7.4,5.8,4.2,2.8,1.6],2); m.ell('wh','cp3',(-19,63,4),(3.6,3.6,3.6)); [star(m,'wh',f's{i}',p,3,u=(-.6,0,.8),t=.9,n=6,inn=.35) for i,p in enumerate(((15,42,14),(4,38,21),(17,24,14),(-6,28,21)))]
    [m.ell('ic',f'a{z}',(9,24,z*19.6),(5,4,4)) for z in(1,-1)]; eye(m,(17.6,34,10),(20,34,-8.6),('#2458a0','#88c8ff'),s=2); m.stamp((20.6,25,1),["B...B",".BBB."],dict(B='#24386c')); [m.stamp((18.4,28,z),["pp"],dict(p='#f8a0b8')) for z in(12.4,-9.4)]; return m
def globelisk():
    m=Mon(); sgmats(m); lathe(m,'wd','b',[(30,3),(31,10),(25,16),(23,24)]); ring(m,'go','b',(0,10,0),31,31,2.2,26); ring(m,'go','b',(0,24,0),23,23,2.4,22); [m.ell('ic',f'gm{i}',(31.6*math.cos(a),10,31.6*math.sin(a)),(3,3.4,3),None,0) for i,a in enumerate((.2,.9,-.55,1.6,-1.3))]
    m.ell('gs','g',(0,60,0),(37,37,37)); m.ell('wh','sn',(3,40,3),(31,12,31),None,0); 
    for x,z,h in((30,17,20),(20,31,15),(34,-3,13)): c=(x*.92,46,z*.92); [m.crystal('gr',f't{x}{i}',(c[0],c[1]+i*h*.26,c[2]),(c[0],c[1]+h*.6+i*h*.26,c[2]),h*.34*(1-i*.22),7,.95) for i in range(3)]
    box(m,'wd','hs',(27,47,-20),(5,5,6),e=.8); m.crystal('re','hs2',(26,52,-20),(26,61,-20),8.6,4,.95,.8)
    [m.crystal('ic',f'ic{i}',(-8+i*2,92,z),(-16+i*3,112-abs(z)*.5,z*1.7),5-abs(z)*.08,6,.7) for i,z in enumerate((-20,-10,0,10,20))]; [star(m,'wh',f's{i}',p,4.4,u=(-.6,0,.8),t=1,n=6,inn=.35) for i,p in enumerate(((26,82,20),(6,84,32),(32,74,-12),(10,64,38)))]; m.ell('gl','mo',(22,86,-14),(5,5,5),None,0)
    for z in(1,-1): h=(24,44 if z>0 else 76,z*50); m.chain('ic',f'a{z}',[(2,48,z*34),(10,46 if z>0 else 58,z*47),h],[5.4,5,5],2); [m.crystal('ic',f'h{z}{q}',h,(h[0]+11,h[1]+5,h[2]+q*1.6),3,6,.8) for q in(-4,0,4)]
    eye(m,(31,69,17),(35,69,-15),('#2458a0','#a0dcff'),s=2); m.stamp((38,54.6,1.6),["BB.....BB",".BBBBBBB.","..BWWWB.."],dict(B='#1c2c5c',W='#ffffff')); return m
# ---- prostěradlo
def shmats(m): mats(m,wh=(['#646488','#9c9cc4','#c8cae4','#e8eaf6','#fbfbff','#ffffff'],{}),dk=(['#0c0818','#1c1434','#342454','#543c7c','#8060ac','#b89cdc'],{}),pk=(PK,{}),bl=(['#5c78c0','#8cacec','#b8d0fc','#dce8ff','#f6faff','#ffffff'],{}),gl=(['#4030c0','#7060f0','#a098ff','#ccc8ff','#eceaff','#ffffff'],L_),go=(GO,G_))
def sheetle():
    m=Mon(); shmats(m); m.ell('wh','b',(0,34,0),(17,18,16.6)); [m.blade('wh','sk',(11*math.cos(a),32,11*math.sin(a)),(21*math.cos(a),4+(i%2)*4,20*math.sin(a)),9,3.4,side=(-math.sin(a),0,math.cos(a)),k=2) for i,a in enumerate(np.arange(10)*TAU/10)]; lathe(m,'dk','in',[(13,6),(15,20)])
    [m.poly('pk' if i%2 else 'bl',f'p{i}',(17.4*math.cos(a),30+i%3*6-4,17*math.sin(a)),(-math.sin(a),0,math.cos(a)),(0,1,0),[(-4,-4),(4,-4),(4,4),(-4,4)],.9,.5) for i,a in enumerate((1.25,2.2,-1.3))]; 
    for z in(1,-1): m.chain('wh',f'a{z}',[(6,34,z*13),(14,32 if z>0 else 42,z*22)],[5,3.6],3)
    e=dict(B='#1c1434',b='#5040a0',I='#ffffff'); m.stamp((15,40,8.4),[".BBB.","BBBBB","BIBBB","BBBBB","BBBbB",".BBB."],e); m.stamp((17.4,40,-7),[".BB.","BBBB","BIBB","BBBB","BBbB",".BB."],e); m.stamp((18.6,30.6,1),["BBB","B.B"],dict(B='#1c1434')); return m
def phantasheet():
    m=Mon(); shmats(m); m.ell('wh','b',(0,82,0),(25,26,24)); m.ell('wh','b',(-2,58,0),(27,24,27))
    for i,a in enumerate(np.arange(14)*TAU/14): m.blade('wh','sk',(20*math.cos(a),62,20*math.sin(a)),(39*math.cos(a+.15),8+(i%3)*7,38*math.sin(a+.15)),13,4,side=(-math.sin(a),0,math.cos(a)),k=3)
    lathe(m,'dk','in',[(22,16),(25,44)]); [m.ell('gl',f'wp{i}',(18*math.cos(i*2.1),8+i*4,18*math.sin(i*2.1)),(3,4,3)) for i in range(4)]
    for z in(1,-1): h=(24,60 if z>0 else 92,z*50); m.chain('wh',f'a{z}',bez([(2,82,z*20),(6,84,z*40),h],5),[11,9.4,8,7,6,5.4],3); m.blade('wh',f'a{z}',(h[0]-4,h[1],h[2]-z*4),(h[0]-10,h[1]-24,h[2]+z*2),8,2,side=(1,0,0),k=2); [m.cap('dk',f'h{z}',h,(h[0]+9,h[1]+4-abs(q)*.5,h[2]+q*1.4),2,.8,1) for q in(-4,0,4)]
    [m.poly('pk' if i%3==0 else 'bl' if i%3==1 else 'go',f'p{i}',(r*math.cos(a),y,r*math.sin(a)),(-math.sin(a),0,math.cos(a)),(-.15*math.cos(a),1,-.15*math.sin(a)),[(-6,-6),(6,-6),(6,6),(-6,6)],1.2,.6) for i,(a,y,r) in enumerate(((1.2,86,25.4),(2.1,64,29),(-1.2,70,28),(.75,54,31),(-2.2,88,25),(1.7,46,33)))]; m.crystal('go','cw',(-2,107,0),(-4,120,0),1,4,.5) if 0 else None
    ring(m,'go','cr',(-3,106,0),11,11,2.4,14); [m.crystal('go',f'c{i}',(-3+11*math.cos(a),106,11*math.sin(a)),(-3+13*math.cos(a),116,13*math.sin(a)),2.4,5,.7) for i,a in enumerate(np.arange(6)*TAU/6+.2)]
    e=dict(B='#0c0818',v='#6050e0',V='#c0b8ff',W='#ffffff'); m.stamp((20,88,12.6),[".BBBB..","BBBBBB.","BBvvBBB","BvVVvBB","BvWVvBB","BBvvBBB",".BBBBB."],e); m.stamp((24.4,88,-10.6),[".BBB.","BBBBB","BBvvB","BvVVB","BvWVB","BBvvB",".BBB."],e); m.stamp((26,72,1.6),["..BBBBB..",".BBBBBBB.","BBBvvvBBB","BBvVVVvBB",".BBvvvBB.","..BBBBB.."],e); return m
# ---- origami
def ogmats(m): mats(m,pa=(['#a03050','#d85870','#f48c94','#fcb8b4','#ffe0d8','#fff8f4'],{}),wh=(['#8088a8','#b8c0d8','#dce0f0','#f4f6fc','#ffffff','#ffffff'],{}),bl=(BL,{}),go=(GO,G_),pu=(PU,{}),gr=(TE,{}),dk=(DK,{}))
def tri(m,mat,g,a,b,c,t=.8):
    a,b,c=[np.array(q,float) for q in(a,b,c)]; u=N(b-a); n=N(np.cross(u,c-a)); v=np.cross(n,u); o=(a+b+c)/3; m.poly(mat,g,tuple(o),tuple(u),tuple(v),[((q-o)@u,(q-o)@v) for q in(a,b,c)],t,.3)
def foldle():
    m=Mon(); ogmats(m); W_=[]
    for z in(1,-1): tri(m,'pa',f'w{z}',(8,24,z*2),(-12,22,z*2),(-6,52,z*24)); tri(m,'wh',f'v{z}',(8,24,z*3),(-2,23,z*5),(-6,52,z*24),.6); tri(m,'pa',f'b{z}',(14,22,z*1),(-14,20,z*1),(0,6,z*9),1.4); tri(m,'wh',f'n{z}',(12,20,z*2.4),(2,16,z*4),(25,50,0),1); tri(m,'pa',f't{z}',(-10,20,z*2.4),(-4,14,z*3),(-32,44,0),1)
    tri(m,'pa','h1',(24,51,2.4),(20,42,0),(38,44,0),1.6); tri(m,'pa','h2',(24,51,-2.4),(20,42,0),(38,44,0),1.6); tri(m,'go','bk',(33,46,1.6),(33,46,-1.6),(39,43,0),1.2)
    for z in(1,-1): m.chain('dk',f'l{z}',[(0,8,z*4),(4,2,z*6)],[1.2,1.2],0); m.ell('go',f'f{z}',(6,1.8,z*6.4),(4,1.6,2.4))
    m.stamp((27,47.4,3.4),["BB","IB"],dict(B='#2c1428',I='#ffffff')); m.stamp((29,47.6,-2.4),["B"],dict(B='#2c1428')); return m
def originor():
    m=Mon(); ogmats(m)
    for z in(1,-1):
        tri(m,'pu',f'w{z}',(12,56,z*5),(-22,52,z*5),(-10,116,z*46),1.6); tri(m,'pa',f'w2{z}',(12,56,z*6),(-6,54,z*7),(4,102,z*54),1.4); tri(m,'go',f'w3{z}',(12,56,z*7),(4,55,z*8),(18,86,z*56),1.2); tri(m,'pu',f'w4{z}',(-14,52,z*5),(-26,50,z*4),(-34,92,z*40),1.4)
        tri(m,'wh',f'b{z}',(26,54,z*2),(-30,48,z*2),(2,18,z*22),2.6); tri(m,'pa',f'b2{z}',(28,55,z*3),(4,26,z*20),(24,28,z*12),2); tri(m,'pu',f'b3{z}',(-30,48,z*3),(2,22,z*20),(-24,22,z*12),2)
        tri(m,'wh',f'n{z}',(24,54,z*6),(8,44,z*11),(38,98,0),2); tri(m,'pa',f'n2{z}',(20,60,z*5),(12,50,z*8),(30,88,z*1),1.6); tri(m,'pa',f't{z}',(-22,48,z*5),(-12,34,z*8),(-62,78,z*3),1.8); tri(m,'go',f't2{z}',(-20,44,z*7),(-12,32,z*9),(-56,48,z*14),1.4)
        m.chain('dk',f'l{z}',[(4,22,z*10),(8,8,z*14)],[2.4,2],0); tri(m,'go',f'f{z}',(4,2.6,z*14-5),(4,2.6,z*14+5),(20,2,z*14),1.6); tri(m,'pu',f'c{z}',(32,100,z*2),(24,96,z*3),(14,118,z*9),1.2)
    tri(m,'wh','h1',(34,104,5),(30,86,1),(62,88,0),3); tri(m,'wh','h2',(34,104,-5),(30,86,-1),(62,88,0),3); tri(m,'pa','h3',(35,105,4),(35,105,-4),(56,92,0),2.2); tri(m,'go','bk',(54,93,2.6),(54,93,-2.6),(67,86,0),2); eye(m,(43,97,6.6),(46,97,-4.6),('#a06410','#ffd860'),s=1,mad=1); return m
# ================================================================ legendy
def errorix():
    """rozbitý kus hry: kostky, které do sebe nesedí"""
    m=Mon(); mats(m,bk=(['#08040c','#141020','#241c38','#3c3058','#605080','#9484b4'],{}),mg=(['#6c0058','#b80090','#f020c0','#ff60d8','#ffa8ec','#ffe8fa'],L_),cy=(['#005868','#0090a8','#10d0e0','#60f0f4','#b0fcfc','#f0ffff'],L_),ye=(YE,L_),wh=(WH,{}),gr=(['#085020','#109038','#20d050','#70f080','#c0ffc0','#f0fff0'],L_))
    rn=np.random.RandomState(5); C=['bk','bk','bk','mg','cy','wh','gr','bk']
    for i in range(46):
        y=rn.uniform(10,104); w=(26-abs(y-66)*.36)*rn.uniform(.5,1); a=rn.uniform(0,TAU); s=rn.uniform(4,10.4); box(m,C[rn.randint(0,8)],f'c{i}',(round(w*math.cos(a)/4)*4,round(y/4)*4,round(w*math.sin(a)/4)*4),(s,s*rn.uniform(.5,1),s),e=.8)
    box(m,'bk','co',(0,62,0),(20,32,18),e=1); box(m,'bk','hd',(4,94,0),(22,16,20),e=1)
    for i,(p,s,c) in enumerate((((-34,96,26),6,'mg'),((-42,70,-20),5,'cy'),((26,24,-36),5,'gr'),((-26,30,34),5.4,'cy'),((34,112,-22),4.4,'mg'),((-20,118,8),6,'wh'),((8,122,22),4,'gr'),((-46,48,12),3.4,'ye'))): box(m,c,f'f{i}',p,(s,s,s),e=.8)
    for z in(1,-1): 
        for k in range(5): box(m,('bk','mg','bk','cy','bk')[k],f'a{z}{k}',(6+k*6,66-(k*7 if z>0 else -k*3),z*(24+k*6)),(5.4,4.6,5.4),e=.8)
    e=dict(M='#ff20c0',C='#20e8f0',W='#ffffff',Y='#fff040',B='#08040c'); m.stamp((26.4,97,9.4),["MMMMMM.","MWWWWMC","MWBBWMC","MWBBWMC","MWWWWMC","MMMMMMC",".CCCCCC"],e); m.stamp((26.4,97,-10),["YYY","YBY","YYY"],e); m.stamp((26.4,84,1),["W.WW.W.WWW.W",".W.WWW.W.WWW"],e); [m.stamp((21,70-i*9,(-1)**i*4),[["CCCCCCC"],["MMMM..MM"],["GG.GGGG"],["CC..C"]][i%4],dict(C='#20e8f0',M='#ff20c0',G='#40f070')) for i in range(4)]; return m
def amalgon():
    """bůh fúzí: polovina světlo, polovina stín, uprostřed šev"""
    m=Mon(); mats(m,li=(['#a08048','#d8bc78','#f8e4a8','#fff8dc','#ffffff','#ffffff'],{}),dk=(['#0c0820','#1c1440','#342468','#543c98','#8460cc','#c4a4f4'],{}),co=(['#a01878','#e038a0','#ff70c0','#ffb0dc','#ffe0f0','#ffffff'],L_),go=(GO,G_),cy=(['#105088','#1c88c8','#48c0f0','#98e4fc','#d8f8ff','#ffffff'],L_),st=(ST,G_))
    for z,M_ in((1,'li'),(-1,'dk')):
        m.ell(M_,f'b{z}',(0,62,z*7),(19,24,13)); m.ell(M_,f'b{z}',(0,82,z*10),(20,14,16)); m.chain(M_,f'b{z}',bez([(0,44,z*6),(-6,28,z*9),(-20,14,z*12),(-38,18,z*16)],7),[14,12.4,10.6,8.8,7,5.2,3.4,1.6],3)
        m.ell(M_,f'h{z}',(4,107,z*6),(13.6,14,9.6)); m.ell('go' if z>0 else 'st',f'p{z}',(0,88,z*28),(14,9,12)); [m.crystal('go' if z>0 else 'st',f'ps{z}{i}',(-2+i*5,94,z*(28+i*2)),(-10+i*7,110-abs(i-1)*4,z*(38+i*3)),3.4,6,.8) for i in range(3)]
        y=62 if z>0 else 78; h=(30,y,z*42); m.chain(M_,f'a{z}',[(2,86,z*28),(10,70 if z>0 else 78,z*42),h],[8,6.8,6.4],3); m.ell('go' if z>0 else 'st',f'a{z}',(24,y+1,z*42),(8,8,8)); [m.crystal(M_,f'cl{z}{q}',(33,y,z*42+q),(44,y+3,z*42+q*1.7),2.6,6,.85) for q in(-4.6,0,4.6)]
        for i in range(3): 
            if z>0: m.blade('li',f'w{i}',(-10,82-i*8,20),(-34-i*3,122-i*30,58-i*6),11,2.2,side=(1,0,.2)); m.blade('go',f'wg{i}',(-10,82-i*8,20.6),(-28-i*3,112-i*26,48-i*5),5,2.6,side=(1,0,.2))
            else: m.poly('dk',f'w{i}',(-24-i*2,100-i*22,-42+i*3),(-.5,.75-i*.55,-.8),(1,0,0),[(-26,-3),(30,0),(24,-12),(10,-7),(4,-20),(-8,-9),(-22,-14)],1.6,1); m.chain('st',f'wb{i}',[(-10,84-i*8,-20),(-38-i*2,122-i*32,-66+i*8)],[3,1.4],1)
    m.crystal('co','cr',(18,66,0),(18,90,0),8,6,.5); ring(m,'go','cr',(17,78,0),2,11,2.2,18,ty=11); [m.crystal('co',f's{i}',(14-i*.4,58-i*6,0),(15-i*.6,54-i*6,0),2,5,.5) for i in range(4)]
    [m.crystal('go',f'hl{i}',(2,118,i*3),(-8+i*2,134-i*3,i*9),3,6,.85) for i in(1,2)]; [m.crystal('dk',f'hd{i}',(2,118,-i*4),(-10-i*4,132-i*4,-i*11),4,6,.9) for i in(1,2)]; m.crystal('co','fo',(16,112,0),(15,121,0),3,6,.5)
    ring(m,'co','rg',(-22,84,0),1,36,1.6,30,ty=40,mode=0) if 0 else None; P=[(-24,82+42*math.sin(a),42*math.cos(a)) for a in np.linspace(0,TAU,31)]; [m.cap('co' if (i//5)%2 else 'cy',f'rg',P[i],P[i+1],1.7,1.7,1) for i in range(30)]
    eye(m,(16.4,108,9),(19,108,-7.4),('#c89018','#fff0a0'),s=2,mad=1); m.stamp((19,108,-7.4),["....",".BB.","BvVB","BvvB",".BB."],dict(B='#0c0820',v='#b060ff',V='#f0d0ff')); m.stamp((19.6,99,1),["B..B",".BB."],dict(B='#40203c')); return m
def hoardrake():
    """drak složený ze ztracených věcí"""
    m=Mon(); mats(m,sc=(['#141c30','#28405c','#406c88','#6c9cb0','#a4ccd4','#e4f8f4'],{}),go=(GO,G_),re=(RD,{}),wd=(WD,{}),st=(ST,G_),wh=(WH,{}),pk=(PK,{}),gl=(YE,L_),pu=(PU,{}),gr=(GR,{}),bl=(BL,{}))
    for z in(1,-1): m.chain('sc',f'l{z}',[(-10,44,z*16),(0,28,z*24),(-6,12,z*24)],[17,12,9.6],3); m.ell('re',f'l{z}',(4,7,z*24),(17,8,10)); m.ell('wd',f'l{z}',(3,2.4,z*24),(20,2.8,10.6)); ring(m,'wh',f'l{z}',(-6,14,z*24),9.6,9,3,12)
    m.ell('sc','b',(-6,56,0),(25,27,23)); m.ell('gl','b',(10,52,0),(14,22,17),None,0,mode=1); [m.chain('go',f'bl{i}',[(23-i*.6,66-i*8,-11),(24.6-i*.6,65-i*8,0),(23-i*.6,66-i*8,11)],[1.7,2,1.7],0) for i in range(4)]
    m.chain('sc','n',bez([(-2,74,0),(8,90,0),(6,104,0),(18,112,0)],6),[17,14,12,11,11,12,13],3); m.ell('sc','h',(24,115,0),(16,12.6,13)); m.ell('sc','h',(38,110,0),(12,7.6,10),None,4); m.ell('wd','j',(34,102,0),(14,4.4,9.6)); [m.crystal('wh',f'tt{i}',(44-abs(z)*.6,106,z),(45-abs(z)*.6,100,z),1.8,5,.8) for i,z in enumerate((-7,-2.6,2.6,7))]
    for z in(1,-1): m.chain('st',f'hn{z}',bez([(18,124,z*8),(6,136,z*14),(-6,132,z*18)],4),[3,2.6,2.2,2.2,3.4],1); m.poly('st',f'hk{z}',(-8,131,z*18),(1,0,0),(0,1,0),[(-6,-5),(-2,-5),(-2,0),(2,0),(2,-5),(6,-5),(6,3),(3,6),(-3,6),(-6,3)],1.4,.6)
    P=bez([(-24,46,0),(-50,30,0),(-66,36,6),(-66,58,10)],8); m.chain('sc','t',P,[15,13,11.4,10,8.6,7.2,6,5,4.4],3); q=P[-1]; m.poly('go','key',(q[0],q[1]+8,q[2]),(1,0,0),(0,1,0),[(-3,-10),(3,-10),(3,12),(-3,12)],2,.8); ring(m,'go','key2',(q[0],q[1]+26,q[2]),0.01,7,2.6,14,ty=7) ; [box(m,'go','key',(q[0]-6,q[1]+1+i*5,q[2]),(4,1.6,2),e=.6) for i in range(2)]
    U=(('re',(-24,80),6),('bl',(-32,68),5),('wd',(-40,54),5)); 
    # hřbet: hrnek, budík, ponožka, míč, deštník
    lathe(m,'wh','cup',[(6,82),(8,92)],'y',(-24,0,8)); m.chain('wh','cup',bez([(-31,90,10),(-39,90,12),(-32,83,10)],4),[1.4]*5,0); m.ell('go','clk',(-30,82,-9),(5,9,9)); disc(m,'wh','clk',(-26,82,-9),(1,0,0),7,1); [m.ell('st',f'cb{s}',(-30,92,-9+s*5),(3,3,3)) for s in(1,-1)]
    m.chain('pk','sk',[(-40,70,4),(-42,82,6)],[5,5],1); m.chain('pk','sk',[(-42,82,6),(-50,86,10)],[5,4.6],2); ring(m,'wh','sk',(-39.6,69,4),5,5,1.8,10); m.ell('bl','bll',(-46,56,-6),(9,9,9)); ring(m,'wh','bll',(-46,56,-6),9,9,1.4,16)
    for z in(1,-1):
        S=(-14,84,z*18); E=[(-30,128,z*62),(-44,104,z*66),(-52,80,z*58)]; m.chain('wd',f'w{z}',[S,(-22,110,z*36),E[0]],[4,3,2],1); [m.chain('st',f'wr{z}{i}',[(-22,110,z*36),e],[1.8,1],0) for i,e in enumerate(E[1:])]
        Q=[(-22,110,z*36)]+E+[(-34,72,z*32),S]; tri(m,'re' if z>0 else 'bl',f'wm{z}0',Q[0],E[0],E[1],1); tri(m,'pu' if z>0 else 'gr',f'wm{z}1',Q[0],E[1],E[2],1); tri(m,'gl' if z>0 else 'pk',f'wm{z}2',Q[0],E[2],Q[4],1); tri(m,'re' if z>0 else 'bl',f'wm{z}3',Q[0],Q[4],S,1)
        y=58 if z>0 else 74; m.chain('sc',f'a{z}',[(6,72,z*20),(16,62 if z>0 else 68,z*30),(28,y,z*28)],[8,6.6,6],2); m.ell('wd',f'a{z}',(30,y,z*28),(8,7,7)); [m.crystal('st',f'c{z}{q}',(34,y,z*28+q),(42,y-3,z*28+q*1.4),2,5,.8) for q in(-4,0,4)]
    eye(m,(34,118,9.6),(37,118,-7.6),('#c05010','#ffd040'),s=2,mad=1); return m
def nebuwhale():
    """hvězdná velryba"""
    m=Mon(); mats(m,sk=(['#0c1034','#1c2464','#30409c','#4c6ccc','#80a4ec','#c8e0ff'],{}),be=(['#5c4c98','#9484c8','#c4b8e8','#e4dcf8','#fbf8ff','#ffffff'],{}),gl=(YE,L_),ga=(['#7020a0','#b048d8','#e080f4','#f8b4fc','#ffe4ff','#ffffff'],dict(w=1.6,b=.15,glow=1)),cl=(['#8090c8','#b4c4ec','#dce8fc','#f6faff','#ffffff','#ffffff'],{}),cy=(['#105088','#1c88c8','#48c0f0','#98e4fc','#d8f8ff','#ffffff'],L_))
    m.ell('sk','b',(6,62,0),(46,30,31)); m.ell('be','b',(12,50,0),(44,21,28),None,0,mode=0); [m.chain('sk',f'gr{i}',bez([(52-i*2,46-i*3,z*(4+i*5)),(30,34-i*.6,z*(6+i*5.4)),(4,34,z*(7+i*5))],5),[.9]*6,0) for i in range(4) for z in(1,-1)]
    P=bez([(-28,60,0),(-54,64,0),(-64,82,0)],6); m.chain('sk','t',P,[21,17,13.4,10.4,8,6.4,5.4],4); [m.poly('sk',f'fk{z}',(-68,92,z*14),(-.3,.35,z*.9),(1,.3,0),[(-15,-4),(0,-8),(17,-2),(12,5),(0,3),(-14,8)],2.4,2) for z in(1,-1)]
    for z in(1,-1): m.poly('sk',f'fn{z}',(12,38,z*44),(-.4,-.45,z*.8),(1,0,0),[(-20,-10),(4,-11),(24,-3),(20,5),(0,9),(-18,10)],2.8,3); m.poly('ga',f'fg{z}',(13,40.4,z*44),(-.4,-.45,z*.8),(1,0,0),[(-12,-4),(16,-2),(14,2),(-10,4)],3,1)
    rn=np.random.RandomState(3)
    for i in range(26): a=rn.uniform(-.1,1.5)*(1 if i%2 else -1)+math.pi/2; t=rn.uniform(-.85,.75); r=math.sqrt(1-t*t); star(m,'gl' if i%3 else 'cy',f's{i}',(6+46*t,62+30.6*r*math.sin(a),31.6*r*math.cos(a)),rn.uniform(2,4.6),u=(-.6,0,.8),t=1,n=4,inn=.3)
    m.chain('ga','gx',[(6+46*math.cos(t),62+30.6*math.sin(t)*.8,31.6*math.sin(t)*.6) for t in np.linspace(.5,2.6,12)],[1.6,3,4.4,5.4,6,6.2,6,5.4,4.6,3.6,2.4,1.2],1); m.chain('cy','sp',bez([(-6,92,0),(-6,108,0),(8,118,4)],5),[3,3.4,3.6,3.4,2.8,1.6],1); m.chain('cy','sp2',bez([(-6,92,0),(-8,108,0),(-24,116,-4)],5),[3,3.4,3.6,3.4,2.8,1.6],1); star(m,'gl','ss',(-7,122,0),8,u=(-.6,0,.8),t=1.6,n=5,inn=.45)
    [m.ell('cl',f'c{i}',p,r) for i,(p,r) in enumerate((((-18,8,22),(18,7,11)),((0,5,30),(14,5.4,9)),((24,7,-10),(18,6.4,11)),((-34,12,2),(14,6,10))))]; m.crystal('gl','hr',(44,82,0),(62,104,0),4,6,.9)
    eye(m,(40,66,24),(46,66,-20),('#4830a8','#c8b0ff'),s=2); m.stamp((53,53,3),["B.........B",".BBB...BBB.","....BBB...."],dict(B='#141c50')); return m
def thundrum():
    """bouřkový hudebník: bubny, kytara, blesky"""
    m=Mon(); mats(m,cl=(['#3c4468','#68749c','#98a4c8','#c4cee4','#ecf2fc','#ffffff'],{}),re=(RD,G_),go=(GO,G_),sk=(['#6a4a28','#b08c58','#e4c890','#fbecc8','#ffffff','#ffffff'],{}),bo=(YE,L_),dk=(DK,{}),pu=(PU,{}),st=(ST,G_),bl=(BL,{}))
    [m.ell('cl','cl',(24*math.cos(a)*.9,14+(i%2)*5,24*math.sin(a)),(14,11,13)) for i,a in enumerate(np.arange(8)*TAU/8)]; m.ell('cl','cl',(0,20,0),(24,13,24)); m.ell('pu','b',(0,54,0),(21,26,20)); m.ell('bl','b',(10,50,0),(14,20,15),None,0,mode=1); m.ell('pu','b',(0,74,0),(23,14,26)); [m.poly('go',f'bx{i}',(20,66-i*10,0),(0,0,1),(0,1,0),[(-9,-1.6),(9,-1.6),(9,1.6),(-9,1.6)],1.2,.5) for i in range(3)]
    P=[(-22,76+44*math.sin(a),44*math.cos(a)) for a in np.linspace(-.35,math.pi+.35,17)]; [m.cap('go','ar',P[i],P[i+1],2,2,1) for i in range(16)]
    for i in range(7): a=-.2+i*(math.pi+.4)/6; c=np.array((-21,76+44*math.sin(a),44*math.cos(a))); cyl(m,'re',f'd{i}',tuple(c-A(5,0,0)),tuple(c+A(5,0,0)),9.4,9.4,14); disc(m,'sk',f'd{i}',tuple(c+A(6,0,0)),(1,0,0),7.6,.8); m.poly('bo',f'db{i}',tuple(c+A(7,0,0)),(0,0,1),(0,1,0),[(1,5),(-3,-.6),(0,-.6),(-1,-5),(3,.8),(0,.8)],.6,.3)
    m.ell('pu','h',(5,96,0),(16,15,15.4)); m.ell('sk','h',(13,92,0),(10,9,11),None,0,mode=1); [m.crystal('bo',f'hr{i}',(2-abs(z)*.2,107,z),(-8-abs(z)*.3,132-abs(z)*.9,z*2.1),4.4,4,.7) for i,z in enumerate((-11,-5.6,0,5.6,11))]; [m.crystal('go',f'hn{z}',(9,107,z*10),(16,122,z*17),3.4,6,.85) for z in(1,-1)]
    for z in(1,-1): y=52 if z>0 else 92; h=(30,y,z*40); m.chain('pu',f'a{z}',[(2,78,z*25),(12,66 if z>0 else 78,z*40),h],[9.4,8,7.4],3); m.ell('go',f'a{z}',(23,y+3,z*41),(8.4,8.4,8.4)); m.ell('sk',f'a{z}',h,(8,7.6,7.6)); m.chain('dk',f'st{z}',[(26,y-6,z*36),(48,y+16,z*50)],[1.8,1.8],0); m.ell('bo',f'st{z}',(49,y+17,z*50.6),(5,5,5))
    eye(m,(19,98,9),(21.4,98,-8),('#1c60c0','#80e0ff'),s=2,mad=1); m.stamp((24,87,1),["BBBBBBBBB","BWWWWWWWB",".BrrrrrB.","..BBBBB.."],dict(B='#241838',W='#ffffff',r='#d84858')); [m.stamp((17,91,z),["y.y"],dict(y='#ffd848')) for z in(12,-11)]; return m
def milmo():
    """úplně první Milmon"""
    m=Mon(); mats(m,fu=(['#a86c48','#dcac78','#f8dcac','#fff4d8','#ffffff','#ffffff'],dict(fur=.03)),mi=(['#1c6c78','#38a8a8','#78dcd0','#b8f8e8','#ecfffa','#ffffff'],{}),go=(GO,G_),pk=(PK,{}),gl=(YE,L_),gs=(['#3888b0','#60bce0','#98e4f8','#d0f8ff','#f4ffff','#ffffff'],L_),pu=(PU,{}))
    m.ell('fu','b',(0,24,0),(14,15,13.6)); m.ell('mi','b',(8,21,0),(8.4,11,9.4),None,0,mode=1); feet(m,'fu',6,7.4,(8,4.6,5.6),7.6); m.crystal('gs','cr',(14.6,17,0),(14.6,29,0),3.6,6,.5)
    P=bez([(-10,18,0),(-28,14,0),(-34,30,4),(-24,40,8),(-20,32,8)],10); m.chain('fu','tl',P,[4.6,5,5.4,6,6.6,7,7.2,7,6.4,5.4,4],2); star(m,'gl','ts',(-22,33,12),6.4,u=(-.6,0,.8),t=1.6,n=5,inn=.5)
    for z in(1,-1): hand(m,'fu',f'a{z}',[(5,29,z*12),(14,26 if z>0 else 36,z*17)],3.6,3.4,4.2); m.blade('gs',f'w{z}',(-8,34,z*6),(-22,54,z*26),8,1.4,side=(1,0,.3)); m.blade('gs',f'v{z}',(-8,30,z*6),(-24,32,z*26),6,1.4,side=(1,0,.3))
    m.at((3,42,0),(0,-20,0)); m.ell('fu','h',(4,53,0),(18.4,16,17.4)); m.ell('fu','h',(12,48,0),(12,8.4,13),None,3)
    for z in(1,-1): m.chain('fu',f'e{z}',bez([(0,64,z*9),(-6,82,z*14),(-20,88,z*22)],5),[6,6.4,6.4,5.8,4.6,2.6],2); m.chain('mi',f'e{z}',bez([(4,66,z*10.4),(-2,82,z*16),(-15,87,z*23)],5),[3,3.6,3.6,3,2.2,1.2],1); m.ell('pk',f'ck{z}',(17,46,z*12),(2,2.4,2.8),None,0,mode=1)
    m.crystal('gl','st',(8,68,0),(6,84,0),4.6,6,.55); ring(m,'go','hb',(4,66.4,0),10,10,1.7,14,ty=.8); tuft(m,'fu','h',(3,53),(15,15.4),5,7,3.6,75,125,z=0,curl=.4); eye(m,(19,54,10.6),(21.6,54,-9),('#1c7c98','#90f0f8'),s=2); m.stamp((24.6,46.6,1),["B.B.B",".BWB."],dict(B='#5a3040',W='#ff9cb0')); m.home(); return m
M4B=[('pantofel',pantofel,1.15),('pantoflon',pantoflon,1.0),('pantozaur',pantozaur,.93),('truhlin',truhlin,1.1),('mimicrown',mimicrown,1.0),('beamlet',beamlet,1.1),('pharosaur',pharosaur,1.0),('balloonie',balloonie,1.0),('zeppelord',zeppelord,1.05),('muffink',muffink,1.05),('gateaugre',gateaugre,1.02),('flurriball',flurriball,1.0),('globelisk',globelisk,1.0),('sheetle',sheetle,1.15),('phantasheet',phantasheet,1.0),('foldle',foldle,1.1),('originor',originor,1.0),('errorix',errorix,.96),('amalgon',amalgon,.94),('hoardrake',hoardrake,.9),('nebuwhale',nebuwhale,1.0),('thundrum',thundrum,.94),('milmo',milmo,.95)]
if __name__=='__main__': run4(M4B,128,'/home/claude/m3/t/new4b.png',sys.argv[1:])
