"""Šiba: štěně a čtyři kamenné evoluce (jaro, léto, podzim, zima)"""
from kit import *
import sys
RED=['#4a1c10','#8e3e18','#bc5e22','#dc8236','#f0a654','#fccc88']; CRE=['#5c4236','#a88a76','#d2baa2','#eedec8','#fcf4e6','#ffffff']
def base(m,fur=RED,cre=CRE,**kw):
    m.mat('fu',fur); m.mat('cr',cre,t=(.08,.17,.28,.42,.60)); m.mat('no',['#0e0a10','#1a141c','#2c2430','#443a48','#7c7080','#c8c0cc'],w=2.2)
    m.mat('ea',['#5a2c28','#8a4a40','#b87460','#dca084','#f0c4a4','#fae0c8']); m.mat('to',['#7a2434','#b84458','#e8707e','#f8949c','#ffb8b8','#ffd8d4'],w=2)
    m.mat('ti',['#241210','#3c2018','#54301e','#704428','#8c5a38','#a87450'],w=1.3)
    m.mat('sc',['#123c2c','#1c5c40','#2a8058','#44a474','#74c898','#b4ecc4']); m.mat('sw',['#2a5c48','#8cc4a0','#c0e8cc','#e4f8e8','#ffffff','#ffffff'],w=1.2)
    m.mat('ro',['#5c1420','#8c2030','#b83444','#dc5458','#f08078','#fcb0a0'],w=1.4); m.mat('st',['#2c2c38','#4c4c5c','#707084','#9898a8','#c0c0cc','#ecece8'],w=1.6)
def head(m,c,s=1.,mz=1.,fur='fu',cr='cr',ear=1.,tip=None,cheek=1.,smile=True,grp='head',open_=0,dots=None,tan=None,lay=0,snarl=0,teeth=True):
    P=lambda x,y,z:(c[0]+x*s,c[1]+y*s,c[2]+z*s); r=lambda *a:tuple(q*s for q in a)
    m.ell(fur,grp,P(0,0,0),r(14.6,13.4,15.2)); m.ell(fur,grp,P(3,4,0),r(12,9.4,13),None,4*s)
    for z in(1,-1): m.ell(fur,grp,P(1.5,-5.2,z*8.4),r(10.6,8.6,8.4),None,5*s)
    L=8+10*mz; m.cap(fur,grp,P(8,-5.6,0),P(L,-6.6,0),7.4*s,4.9*s,5*s)
    if tan:
        dots=dots or tan
        for z in(1,-1): m.ell(tan,grp,P(5,-6.6,z*12.2),r(11.4,8.6,8.8),(0,0,14),0,mode=1); m.ell(tan,grp,P(L-2,-6.8,z*5),r(11,5.6,5),None,0,mode=1)
    # urajiro: tváře, tlama, brada
    for z in(1,-1): m.ell(cr,grp,P(7.6,-9.4,z*11.4),r(10.6,7.4,8.4),(0,0,14),0,mode=1); m.ell(cr,grp,P(L-1,-9.4,z*4.2),r(9.4,5.7,5.2),None,0,mode=1); m.ell(dots or cr,grp,P(11.4,7.3,z*6.6),r(4.4,2.2,2.9),(z*18,0,-20),0,mode=1)
    m.ell(cr,grp,P(6,-15,0),r(16,6.6,15),None,0,mode=1)
    m.ell('no','nose',P(L+4.3,-4.0,0),r(2.6,2.1,3.1))
    if open_: m.ell('to','tong',P(L+1.4,-12.6,.6),r(3.2,3.4,2.7),(0,0,-24)); 
    if snarl:
        # otevřená tlama: spodní čelist, temný chřtán, zuby
        d=snarl; m.cap(cr,'jaw',P(5,-14.4,0),P(L-2.4,-17.6-5*d,0),5.6*s,3.5*s,2); m.ell(tan or fur,'jaw',P(3,-17,0),r(9,6.4,12),None,0,mode=1); m.ell('mo','maw',P(L-4,-12.6-2.2*d,0),r(6.6,3.4+1.9*d,5.4),(0,0,-14),0); teeth and m.ell('to','tong',P(L-3.4,-15.6-3.4*d,0),r(5,1.5,2.7),(0,0,-20))
        # řezáky v řadě a čtyři pořádné tesáky (zepředu je kreslí razítko SN*)
        if teeth:
            m.cap('fg','tu0',P(L+1.8,-10.9,-2.6),P(L+1.8,-10.9,2.6),1.0*s,None,0); m.cap('fg','td0',P(L-.6,-15.6-4.4*d,-2),P(L-.6,-15.6-4.4*d,2),.9*s,None,0)
            for z in(1,-1):
                m.cap('fg',f'tv{z}',P(L+.4,-10.6,z*4),P(L-6,-10.4,z*6.6),.95*s,.7*s,0); m.cap('fg',f'tw{z}',P(L-1.6,-15.2-4*d,z*3),P(L-6.6,-14-2.6*d,z*4.6),.8*s,.6*s,0)
                m.cap('fg',f'tu{z}',P(L+1.2,-10,z*3.9),P(L+2,-16.6,z*4.1),1.75*s,.35); m.cap('fg',f'td{z}',P(L-.8,-16-4.2*d,z*2.9),P(L-.2,-10.8-3.4*d,z*3.2),1.45*s,.3)
        for z in(1,-1):
            m.ell(fur,grp,P(12.4,4.0,z*7.6),r(4.4,1.9,4.6),(z*22,0,-24),1.2*s); m.ell(fur,grp,P(L-1,-1.8,z*2.6),r(3.4,1.1,1.6),(0,0,24),.8*s)
    # tlusté trojúhelníkové uši nakloněné dopředu
    for z in(1,-1):
        g=f'er{z}'; e=ear
        for dz,q in((3.0,3.5),(12.6,3.5),(7.8,4.1)): m.cap(fur,g,P(-1.5,6.6,z*dz),P(2.6-10*lay,8+13*e-3*lay,z*(9.8+1.4*e+3*lay)),q*s,.9*s,1.5*s)
        if tip: m.ell(tip,g,P(1.2,8+14.4*e,z*(10.4+.6*e)),r(4,2.9,3.4),None,0,mode=1)
        m.poly('ea',f'ei{z}',P(5.0,8.2,z*7.7),(-.12,0,z),(-.02-.72*lay,1-.1*lay,z*(.2+.2*lay)),[(-3.6*s,0),(4.2*s,0),(1.9*s,8.6*e*s),(.9*s,9.2*e*s)],1.2*s,2*s)
        for i,(dy,l) in enumerate(((-4,5.2),(-9,6.4),(-13,5))): m.blade(cr if i else fur,grp,P(0,dy+1,z*13),P(-5.5-l*.3,dy-2.4-i,z*(14.2+l*.52*cheek)),3.6*s,2.2*s,side=(0,1,0),k=1.6*s)
    return P,L
EY=dict(B='#140c12',b='#4c2414',o='#8a4a20',I='#ffffff',i='#d8b8a8')
def paws(m,g,x,y,z,r,mat='cr',toe=True):
    m.ell(mat,g,(x,y,z),r,None,2)
    if toe:
        for q in(-1,0,1): m.ell(mat,f'{g}t{q}',(x+r[0]*.62,y-.35,z+q*r[2]*.6),(r[0]*.44,r[1]*.86,r[2]*.36))
def curl(m,cx,cy,cz,R0,rs,a0,a1,mat='fu',n=11,dz=0,g='tail',sq=.42):
    """preclíkový ocas: spirála ve svislé rovině, konec se stáčí dovnitř"""
    pts=[];
    for i in range(n+1): t=i/n; a=math.radians(a0+(a1-a0)*t); q=R0*(1-sq*t**1.6); pts.append((cx+q*math.cos(a),cy+q*math.sin(a),cz+dz*t))
    r=[np.interp(i/n,np.linspace(0,1,len(rs)),rs) for i in range(n+1)]; m.chain(mat,g,pts,r,2.4); return pts,r
def stone(m,p,r,mat='st',g='gem',seed=3,rot=(0,0,0)): m.rock(mat,g,p,r,seed,14,0,rot,.2)
def shibble(v='f'):
    m=Mon(); base(m)
    # tělíčko: kulaté bříško, bílá náprsenka
    m.ell('fu','body',(-7,15,0),(13,10.6,10.2)); m.ell('fu','body',(3,16.5,0),(9,10,9.4)); m.ell('cr','body',(7,14.5,0),(6.6,9,7.6),None,4); m.ell('cr','body',(-4,4.4,0),(16,5.6,8),None,0,mode=1)
    for z,dx in((5.8,0),(-5.8,2.6)):
        m.cap('fu',f'pf{z}',(4+dx,12,z),(5.4+dx,6.4,z),4.6,3.9,3); m.cap('cr',f'pf{z}',(5.4+dx,5.4,z),(5.8+dx,3.4,z),3.9,3.6,1); paws(m,f'pf{z}',7.4+dx,2.6,z,(4.7,2.8,4.2))
        m.ell('fu',f'pb{z}',(-14+dx,11.5,z*.98),(7.6,8,5.2)); m.cap('cr',f'pb{z}',(-14.6+dx,5.6,z),(-13.8+dx,3.4,z),3.9,3.6,2); paws(m,f'pb{z}',-12.2+dx,2.6,z,(4.9,2.8,4.2))
    # ocas
    pts,r=curl(m,-15.5,29.5,1,8.4,[4.6,5.6,6.2,6,5.2,3.6],-112,-420,n=12,dz=3); m.ell('cr','tail',(-15.8,29.6,2),(6.2,6.2,9),None,0,mode=1); m.ell('cr','tail',pts[-1],(4.8,4.8,5),None,0,mode=1)
    # šátek furošiki se zavinutým vzorem a kámen na šňůrce
    m.ell('sc','scarf',(6.6,25,0),(10.4,3.6,11.4),(0,0,-14)); m.poly('sc','sc2',(13.6,24.4,1.5),(.25,0,1),(.32,-1,.08),[(-7.6,0),(7.6,0),(1.6,10.4),(-1,10.4)],1.5,2.4)
    for x,y,z in((8,25.4,10.5),(1,26.4,10),(-3,27,8),(13.6,20.4,-3.6),(13.6,21,7.4)): m.ell('sw','scarf' if y>24 else 'sc2',(x,y,z),(1.5,1.4,3),None,0,mode=1)
    m.cap('ro','cord',(14.6,24.4,2.4),(17,21.6,2.6),1.1,1.0,0); stone(m,(18.2,18.8,2.8),(4.2,4.6,4.4))
    m.at((8,34,0),(0,-10 if v=='b' else -31,5 if v=='f' else 0)); P,L=head(m,(10,38.8,0),1.06,.55,ear=.92,open_=1)
    m.stamp(P(12.4,.6,8.2),[".BBBB.","BBBBBB","BIIBBB","BIIBbB","BBBboB","BBbooB",".BBBB."],EY); m.stamp(P(14.6,.6,-6.4),[".BBB.","BBBBB","BIIBB","BIIbB","BBboB","BbooB",".BBB."],EY)
    m.stamp(P(L+3.4,-9.2,.2),["B...B...B",".BBB.BBB."],dict(B='#5c3a34'))
    m.home(); return m
# ---------------------------------------------------------------- dospělá šiba
def adult(m,v,fur='fu',cr='cr',lift=0,b=1.,sock='cr',far=7,paw=None):
    m.ell(fur,'body',(12,38,0),(13*b,14.5*b,11.8*b)); m.ell(fur,'body',(-5,37.5,0),(16,10.6*b,9.8*b)); m.ell(fur,'body',(-20,37.5,0),(11.5*b,12.4*b,10.6*b)); m.cap(fur,'body',(15,46,0),(24,59,0),10.8*b,8.6*b,5)
    m.ell(cr,'body',(26,38,0),(10.5,19,9.6*b),None,0,mode=1); m.ell(cr,'body',(0,25.4,0),(24,5.6,8*b),None,0,mode=1)
    for z,dx in((6.8*b,0),(-6.8*b,far)):
        g=f'l{z:.0f}'
        if lift and z>0: m.chain(fur,g,[(15,36,z),(29,30,z+2),(31,20,z+2)],[7.6,4.9,4],3.6); m.cap(sock,g,(30.8,22,z+2),(31.2,18,z+2),4.2,3.9,1); paws(m,g,33,15.4,z+2,(5.4,3.8,4.7),paw or sock)
        else: m.chain(fur,g,[(14+dx*.4,34,z),(15+dx*.8,21,z),(16+dx,11,z)],[7.8*b,5*b,4.2*b],3.6); m.cap(sock,g,(16+dx,12,z),(16.4+dx,5,z),4.5*b,4.3*b,1); paws(m,g,19+dx,3.4,z,(6.3*b,3.5*b,5.1*b),paw or sock)
        g=f'h{z:.0f}'; d2=-dx*.75; m.ell(fur,g,(-20+d2*.3,35.5,z*.98),(10*b,12.4*b,6.6*b)); m.chain(fur,g,[(-17+d2*.5,27,z),(-27+d2,17.4,z),(-25.4+d2,10,z)],[7.4*b,4.9*b,4.1*b],3.6); m.cap(sock,g,(-25.6+d2,12,z),(-25+d2,5,z),4.4*b,4.2*b,1); paws(m,g,-22.4+d2,3.4,z,(6.2*b,3.4*b,5*b),paw or sock)
def turn(m,v,y=-24,z=0): m.at((24,60,0),(0,-6 if v=='b' else y,z))
def basis(n):
    n=N(n); u=N(np.cross((0,1,0) if abs(n[1])<.9 else (1,0,0),n)); return n,u,np.cross(n,u)
def flower(m,g,p,n,r,mat='pe',mid='ye',a0=0):
    n,u,w=basis(n); p=np.asarray(p,float)
    for i in range(5):
        a=a0+i*2*math.pi/5; d=u*math.cos(a)+w*math.sin(a); q=np.cross(n,d); P=[(-.16*r,0),(-.52*r,.52*r),(-.34*r,.98*r),(0,.80*r),(.34*r,.98*r),(.52*r,.52*r),(.16*r,0)]
        m.poly(mat,f'{g}p{i%2}{i//4}',p+n*(.25*(i%2)),q,d+n*.16,P,.75,1)
    m.ell(mid,f'{g}m',p+n*.9,(r*.27,)*3)
def leaf(m,g,p,d,n,L,w,mat='le'): p=np.asarray(p,float); d=N(d); m.blade(mat,g,p,p+d*L,w,.9,side=np.cross(d,N(n)))
def maple(m,g,p,n,r,mat='ma',a0=0):
    n,u,w=basis(n); P=[]
    for i in range(7):
        a=(i-3)*.80; R=r*(1.05 if i==3 else .95 if i in(1,5) else .62 if i in(2,4) else .5); P+=[(R*math.sin(a),R*math.cos(a)),(.5*r*math.sin(a+.40),.5*r*math.cos(a+.40))]
    P=P[:-1]; c,s_=math.cos(a0),math.sin(a0); uu=u*c+w*s_; ww=w*c-u*s_; m.poly(mat,g,p,uu,ww,P,.8,1); m.cap('br',g,p,np.asarray(p,float)-ww*r*.75,.55,.4,0)
def ringpts(n,c,ax,r,r2=None,ph=0):
    n_,u,w=basis(ax); c=np.asarray(c,float); return [(c+u*r*math.cos(a)+w*(r2 or r)*math.sin(a),N(u*math.cos(a)*(r2 or r)+w*math.sin(a)*r)) for a in (ph+2*math.pi*i/n for i in range(n))]
CREAM=['#6a4248','#b08a88','#dcbcb4','#f4e0d8','#fff4ee','#ffffff']
def eyes(m,P,E,a=.4): m.stamp(P(12.6,a,7.9),[".BBBBB.","BBBBBBB","BIIBbbB","BIBbooB",".BbooB.","..BBB.."],E); m.stamp(P(14.4,a,-6.2),[".BBBB.","BBBBBB","BIIbbB","BIbooB",".BooB.","..BB.."],E)
def mouth(m,P,L,c='#5c3a34'): m.stamp(P(L+3.2,-9.4,.2),["B...B...B",".BBB.BBB."],dict(B=c))
def shibloom(v='f'):
    m=Mon(); base(m,['#7a2c40','#b4506a','#e07e8e','#f4a8a8','#fdccc0','#fff0e4'],CREAM)
    m.mat('pe',['#b04878','#dc7ca4','#f6a8c6','#ffd0e0','#ffeaf2','#ffffff'],t=(.10,.20,.32,.48,.66),w=1.3); m.mat('ye',['#a06410','#d89818','#f8c828','#ffe460','#fff6a8','#ffffff'],w=1.6); m.mat('le',['#1c5430','#2c7c3c','#48a848','#78cc5c','#b0e880','#e0fcb8'],w=1.2); m.mat('br',['#34201c','#54342c','#785040','#9c7058','#c09878','#e0c4a4'],w=1.2); m.mat('gm',['#8c1c5c','#cc3c84','#f468a8','#ff9cc8','#ffd0e4','#ffffff'],gloss=.93,w=1.6)
    adult(m,v,lift=1)
    pts,r=curl(m,-26,57,1,12.4,[6,7.8,9,8.8,7.6,5],-110,-425,n=14,dz=4); m.ell('cr','tail',(-26.4,57,3),(9,9,12),None,0,mode=1); m.ell('cr','tail',pts[-1],(6,6,7),None,0,mode=1)
    for i in range(5): a=i*1.257+.3; m.ell('pe','h7',(-23+5*math.cos(a),37+5*math.sin(a),13),(3.3,1.9,5),(0,0,math.degrees(a)),0,mode=1)
    m.ell('ye','h7',(-23,37,13),(1.7,1.7,5),None,0,mode=1)
    # kvetoucí větev ovinutá kolem ocasu
    B=[A(-24,46,10),A(-35,50,10),A(-42,58,6),A(-41,69,5),A(-32,76,6),A(-20,77,6),A(-11,82,3),A(-6,90,0)]; m.chain('br','brn',B,[2,2,1.9,1.8,1.7,1.5,1.3,.9],1); m.cap('br','brn',B[3],(-50,77,3),1.5,.8,1); m.cap('br','brn',B[5],(-22,88,8),1.3,.7,1)
    F=(.5,.28,.82)
    for i,(p,q,n) in enumerate((((-37,55,12),5.4,(-.1,0,1)),((-43,66,8),4.8,(-.4,.3,.9)),((-50,78,4),5.6,F),((-30,78,9),5.8,(.2,.4,.9)),((-22,89,9),5.4,F),((-6,91,2),5.8,F),((-14,81,5),4,(.3,.6,.7)))): flower(m,f'ft{i}',p,n,q,a0=i*.5)
    for i,(p,d) in enumerate((((-46,72,4),(-1,.1,0)),((-36,75,5),(-.4,1,.2)),((-16,82,5),(.1,1,.2)),((-9,87,2),(1,.3,.2)),((-26,82,8),(-.6,1,.2)))): leaf(m,f'fl{i}',p,d,(0,.2,1),8,2.9)
    # věnec
    for i,(p,n) in enumerate(ringpts(11,(20,51,0),(.55,.83,0),12.4,13.4,.2)):
        q=n+A(.35,-.1,0); leaf(m,f'wl{i}',p-n*.5,n*.7+A(.2,-.8,0) if i%2 else n*.7+A(0,.7,0),q,8.4,3); flower(m,f'wf{i}',p+n*2.1,q,5.6 if i%2 else 4.9,a0=i)
    stone(m,(32.6,41.4,1),(3.6,4.4,3.8),'gm')
    turn(m,v,-26,2); P,L=head(m,(29,69.6,0),1.02,.78,ear=1.05); flower(m,'fe',P(3.6,12.2,12.4),(.55,.5,.75),6.6); flower(m,'fe2',P(-3,9,14.6),(.2,.3,1),4.6,a0=1); leaf(m,'lea',P(-4,12,13),(-1,.5,.3),(0,.4,1),9,3.2); leaf(m,'leb',P(7,8,13.4),(.5,-.6,.4),(.4,.2,1),6.5,2.6)
    eyes(m,P,dict(B='#3c1428',b='#a03468',o='#f078a8',I='#ffffff')); mouth(m,P,L,'#8a4a54'); m.home()
    for i,(x,y,z) in enumerate(((-58,62,4),(-46,94,4),(8,92,8),(-60,76,2))): m.poly('pe',f'fp{i}',(x,y,z),(math.cos(i),.4,math.sin(i)),(.3,1,.2),[(0,-2.6),(1.8,0),(.6,2.6),(0,1.7),(-.6,2.6),(-1.8,0)],.7,1)
    return m
def flame(m,g,p,d,L,w,mat='fl',k=0,side=None,cv=0):
    p=np.asarray(p,float); d=N(d); m.blade(mat,g,p,p+d*L,w,w*.55,side=side if side is not None else np.cross(d,A(.59,.1,.81)),k=k,curve=cv,sharp=1.2)
def shiblaze(v='f'):
    m=Mon(); base(m,['#54100c','#94240e','#cc4414','#ee6e1e','#fc9c34','#ffcc68'],['#7a3c20','#c08850','#e8c08c','#fbe2b4','#fff6dc','#ffffff'])
    m.mat('fl',['#b42808','#ec5408','#fc8c14','#ffbc2c','#ffe460','#fffbd0'],t=(.12,.24,.38,.54,.72),glow=1,w=1.2,soft=1); m.mat('fi',['#ec7808','#fcac18','#ffd438','#fff07c','#fffcc8','#ffffff'],t=(.08,.16,.28,.42,.6),glow=1,w=1.2); m.mat('rp',['#6c4c1c','#ac8434','#dcb860','#f4dc94','#fff2c4','#fffdf0'],t=(.10,.22,.36,.52,.70),w=1.8); m.mat('sh',['#8c8494','#bcb4c0','#e0dce4','#f8f6fa','#ffffff','#ffffff'],w=1.4); m.mat('ch',['#1c1014','#34201f','#54332c','#784a3a','#a0684c','#cc9468']); m.mat('gm',['#8c2408','#d44c0c','#fc8418','#ffb840','#ffe48c','#ffffff'],gloss=.93,w=1.6)
    adult(m,v,far=9)
    for i in range(8): a=i*.785; m.ell('fi' if i%2 else 'fl','h7',(-22+5.4*math.cos(a),37+5.4*math.sin(a),13),(2.6,1.2,5),(0,0,math.degrees(a)),0,mode=1)
    m.ell('fi','h7',(-22,37,13),(3.1,3.1,5),None,0,mode=1)
    # sluneční ocas: preclík a věnec plamenů
    for i in range(15):
        a=math.radians(-150+i*20.5); c=A(-26,58,-1.5); d=A(math.cos(a),math.sin(a),0); L=(17 if i%2 else 12)*(1 if 1<i<13 else .7); flame(m,f'sf{i}',c+d*15,d+A(-.25,.35,0),L+5,4.6,cv=(2 if i%2 else -2)); 
        if i%2: flame(m,f'sg{i}',c+d*15+A(0,0,2.4),d+A(-.25,.35,0),L*.62+4,2.7,'fi')
    pts,r=curl(m,-26,58,2,12.4,[6,8,9.2,9,7.6,5],-110,-425,n=14,dz=4); m.ell('cr','tail',(-26.4,58,3),(9,9,12),None,0,mode=1); m.ell('fi','tail',pts[-1],(6,6,7),None,0,mode=1)
    # ohnivá hříva
    for k,(R_,cx,cy,n,L,w) in enumerate(((10,12,54,11,17,5),(9.6,18,56,10,13,4.6))):
        for i,(p,q) in enumerate(ringpts(n,(cx,cy,0),(.62,.78,0),R_,R_*1.08,.2+k*.3)):
            if q[0]>.45 or (k==0 and q[1]<-.35): continue
            flame(m,f'mf{k}{i}',p,q+A(-.75,.55,0),L*(1.12 if i%2 else .85),w,cv=2 if i%2 else -2); 
            if i%2==k: flame(m,f'mg{k}{i}',p+q*1.6,q+A(-.6,.5,0),L*.6,w*.55,'fi')
    for z in(6.8,-6.8):
        dx=0 if z>0 else 9
        for q,(x,y) in enumerate(((16+dx,13),(-25.6-dx*.75,13))):
            for i in range(6): a=i*1.047+.3; flame(m,f'an{z}{q}{i}',(x+4*math.cos(a),y-1,z+4*math.sin(a)),(math.cos(a)*.6-.45,1,math.sin(a)*.6),8.5 if i%2 else 6.5,2.6)
    # posvátné lano šimenawa s papírovými blesky
    R1=ringpts(24,(18.5,44.5,0),(.62,.78,0),13.6,15)
    for i,(p,n) in enumerate(R1): a=i*1.45; u=N(A(.62,.78,0)); m.ell('rp',f'rp{i%2}',p+n*1.3*math.cos(a)+u*1.3*math.sin(a),(3.1,3.1,3.1))
    for i,(p,s_) in enumerate((((32,37.5,-6),1),((33,36.6,7),1.15),((21.4,36.5,16),1.1)) if v=='f' else ()):
        n=N(A(.75,.1,.65)); u=N(np.cross((0,1,0),n)); m.poly('sh',f'sh{i}',p,u,(.06,1,0),[(q*s_,-w*s_) for q,w in((-2.2,0),(2,0),(2,3.6),(4,3.6),(4,7.4),(6,7.4),(3.4,13),(1.6,9.4),(1.6,9),(-.4,9),(-.4,5.2),(-2.2,5.2))],.9,1)
    stone(m,(33.8,40.6,.6),(3.7,4.4,3.9),'gm')
    turn(m,v,-26,2); P,L=head(m,(29,69.6,0),1.04,.82,ear=1.08,dots='fi')
    for z in(1,-1):
        flame(m,f'bf{z}',P(12.4,8.6,z*6.6),(-.35,1,z*.42),8.4,2.5,'fl'); flame(m,f'bg{z}',P(13,8.6,z*6.7),(-.35,1,z*.42),5,1.5,'fi')
        for i,(y,l) in enumerate(((-3,11),(-9,13))): flame(m,f'cf{z}{i}',P(-2,y,z*14),(-1,.35-i*.2,z*.42),l,3.2)
    for i,(x,z,l) in enumerate(((2,0,15),(-4,4,12),(-4,-4,12),(-9,0,13))): flame(m,f'tf{i}',P(x,11,z),(-.55,1,z*.05),l,3.8); 
    flame(m,'tg',P(3,11,.8),(-.55,1,.04),9.5,2.1,'fi')
    m.stamp(P(12.6,.4,7.9),["BB.....","BBBBBB.","BIIBooB","BIBoyoB",".BBooB.","..BBB.."],dict(B='#34100c',o='#f06410',y='#ffd848',I='#ffffff')); m.stamp(P(14.4,.4,-6.2),["....BB",".BBBBB","BIIooB","BIoyoB",".BooB.","..BB.."],dict(B='#34100c',o='#f06410',y='#ffd848',I='#ffffff')); mouth(m,P,L,'#7a3420'); m.home()
    return m
def shiboulder(v='f'):
    m=Mon(); base(m,['#2c1814','#54301f','#824c2c','#ac6e3e','#d0965c','#ecc490'],['#503c34','#94796a','#c0a690','#e0ccb4','#f6ead8','#ffffff'])
    m.mat('rk',['#26242c','#44424c','#66646e','#8c8a90','#b4b2b0','#dcdad0'],t=(.16,.30,.46,.64,.82)); m.mat('r2',['#2c2624','#4e4540','#746860','#9c8e80','#c4b6a0','#e8dcc4'],t=(.16,.30,.46,.64,.82)); m.mat('mo',['#28401c','#406424','#60882c','#88ac3c','#b4cc58','#dce88c'],w=1.2); m.mat('ma',['#8c1c14','#c83c18','#ec6c20','#fc9c30','#ffc858','#ffecaa'],t=(.10,.22,.36,.54,.74),w=1.4); m.mat('br',['#34201c','#54342c','#785040','#9c7058','#c09878','#e0c4a4']); m.mat('gm',['#7a3c04','#bc6c08','#ec9c18','#fcc848','#ffec98','#ffffff'],gloss=.92,w=1.5)
    b=1.12; adult(m,v,b=b,far=8,sock='rk',paw='rk')
    # kamenné rukavice a chrániče
    for z,dx in((7.6,0),(-7.6,8)):
        m.rock('rk',f'gl{z}',(16.4+dx,11.5,z),(7.4,7.6,6.9),4+int(z>0),13); m.rock('r2',f'gk{z}',(-26-dx*.75,11,z),(7,7,6.6),9+int(z>0),13); m.rock('rk',f'sp{z}',(13+dx*.4,41,z*1.5),(10.4,10,5.4),21+int(z>0),14,rot=(0,0,12)); m.rock('r2',f'hp{z}',(-22-dx*.2,41,z*1.42),(9.4,8.6,5),31+int(z>0),14)
        for q in(-1.9,0,1.9): m.crystal('gm',f'cw{z}{q}',(23+dx,3,z+q*1.2),(28.6+dx,1.4,z+q*1.5),1.5,5,.6,.3,1)
    # hřbetní pláty s mechem
    for i,(x,y,r_,s_) in enumerate(((9,54,(9,7.4,9),41),(-3,52,(8.4,7,9.4),42),(-14,51,(7.6,6.4,8.6),47))): m.rock('rk' if i%2 else 'r2',f'bp{i}',(x,y,0),r_,s_,15,rot=(0,20*i,8)); m.ell('mo',f'bp{i}',(x-1,y+r_[1]*.95,4-i),(r_[0]*.95,r_[1]*.55,r_[2]*.8),None,0,mode=1)
    for i,(x,y,z,h) in enumerate(((6,60,3.6,11),(9,60,-1,8),(-5,58,-3,9))): m.crystal('gm',f'bc{i}',(x,y-2,z),(x-3+i,y+h,z*1.6),2.7,6,.4,.3*i,.8)
    # ocas jako zkamenělý amonit
    n=19; c=A(-28,60,2); 
    for i in range(n+1):
        t=i/n; a=math.radians(-105-t*640); R_=15.4*(1-t*.86); q=c+A(R_*math.cos(a),R_*math.sin(a),t*5); w_=8.2*(1-t*.70); m.ell('r2' if i%2 else 'rk','am' if i%2 else 'an',q,(w_*.86,w_*1.02,w_*1.05),(0,0,math.degrees(a)),0)
    m.ell('gm','amc',c+A(0,0,8.4),(2.3,2.3,1.8)); m.ell('mo','am',(-30,77,2),(11,3.6,6),None,0,mode=1); m.ell('mo','an',(-30,77,2),(11,3.6,6),None,0,mode=1); m.chain('fu','tb',[(-26,44,0),(-31,45,1),(-35,49,1)],[7,6.6,6],3)
    # podzimní listí
    for i,(p,n_,r_) in enumerate((((-42,76,7),(-.2,.2,.95),7.4),((-20,78,9),(.4,.2,.9),8),((0,61,9),(.4,.4,.8),7),((22,52,17),(.5,.2,.85),7.4))): maple(m,f'mp{i}',p,n_,r_,a0=.5*i-.6)
    m.rock('r2','col1',(26,48,6),(5.4,5,6),51,12); m.rock('rk','col2',(27.4,47.6,-5),(5.2,5,6),52,12); m.rock('rk','col3',(18,49,12.6),(6,5.4,4.6),53,12); stone(m,(32,44.4,1),(4,4.8,4.2),'gm')
    turn(m,v,-26,0); P,L=head(m,(29,68,0),1.08,.74,ear=.98)
    m.rock('rk','br',P(8.8,9.2,0),(7.6,4.8,7),61,14,rot=(0,0,-22)); m.ell('mo','br',P(6,13,1),(5,2.4,5),None,0,mode=1); m.crystal('gm','bg',P(13,10,0),P(17.4,14.2,0),2.6,5,.5,.3,.9)
    for z in(1,-1): m.rock('r2',f'ck{z}',P(-2.4,-5,z*14.2),(6,6.6,3.8),63+z,12); m.rock('rk',f'er{z}',P(-2,10,z*13.6),(3.8,4.4,3.2),66+z,11)
    m.stamp(P(12.8,-.2,8),["BBBB...","BBBBBB.","BIIBooB","BIBoyoB",".BBooB.","..BBB.."],dict(B='#24140f',o='#b06814',y='#ffcc48',I='#ffffff')); m.stamp(P(14.6,-.2,-6.3),["..BBBB",".BBBBB","BIIooB","BIoyoB",".BooB.","..BB.."],dict(B='#24140f',o='#b06814',y='#ffcc48',I='#ffffff')); mouth(m,P,L); m.home(); return m
def shiblizzard(v='f'):
    m=Mon(); base(m,['#303c68','#5c74a4','#8ca8cc','#b8d0e6','#dcecf6','#ffffff'],['#5c6c94','#a0b4d0','#ccdcec','#eaf4fb','#ffffff','#ffffff'])
    m.mats['fu'].update(t=(.10,.22,.38,.55,.74)); m.mat('ic',['#1c5c94','#3c90c8','#68c0e8','#a0e4f8','#d8f8ff','#ffffff'],t=(.14,.28,.44,.62,.82),gloss=.955,w=1.2); m.mat('a1',['#0c5c60','#149088','#2cc4a4','#68ecc0','#b0ffe0','#f0fff8'],w=1.3); m.mat('a2',['#38207c','#5c3cb4','#8864e4','#b494fc','#dcc8ff','#f8f0ff'],w=1.3); m.mat('gm',['#0c4c8c','#1c84cc','#40b8f4','#8ce0ff','#d8f6ff','#ffffff'],gloss=.92,w=1.6); m.mats['ea'].update(r=ramp(['#3c4470','#6c70a8','#9ca0cc','#c4c8e4','#e4e4f4','#ffffff']))
    adult(m,v,far=8)
    rn=np.random.RandomState(2)
    # sněhová hříva z pramenů
    for k,(cx,cy,R_,n,L) in enumerate(((13,46,11.4,13,13),(18,51,11,12,11),(22,56,9.6,11,9))):
        for i,(p,q) in enumerate(ringpts(n,(cx,cy,0),(.55,.83,0),R_,R_*1.06,.25*k)): d=q*.75+A(-.35+.5*max(q[0],0),-.75+.25*(q[0]<0),0); m.blade('cr' if (i+k)%2 or q[0]>.3 else 'fu',f'mn{k}{i%4}',p-q*1.2,p+N(d)*L*rn.uniform(.85,1.15),5,2.6,side=np.cross(d,q))
    m.ell('cr','mnc',(26,44,0),(8,10,9))
    for i,(x,z) in enumerate(((32,0),(30,5.4),(30,-5.4),(26,9.6))): m.blade('cr',f'cf{i}',(x,46,z),(x-2,28-abs(z)*-.7,z*1.1),4.4,2.4,side=(0,0,1))
    # huňatý ocas s vějířem ledových krystalů (vločka)
    for i in range(7):
        a=math.radians(28+i*31); c=A(-27,59,-3); d=A(math.cos(a),math.sin(a),0); L=(19 if i%2==0 else 13); m.crystal('ic',f'tc{i}',c+d*13,c+d*(15+L),3.4 if i%2==0 else 2.6,6,.35,.4,.75)
        if i%2==0:
            for q in(-1,1): e=N(d+A(-d[1],d[0],0)*q*.9); m.crystal('ic',f'td{i}{q}',c+d*24,c+d*24+e*7,1.7,5,.5,.3,.9)
    pts,r=curl(m,-27,58,2,12.6,[7,9,10.4,10,8.4,5.4],-110,-425,n=14,dz=4); m.ell('cr','tail',(-27.4,58,4),(9.6,9.6,12),None,0,mode=1)
    for i in range(1,13): p=A(*pts[i]); d=N(p-A(-27,58,2)); tn=N(p-A(*pts[i-1])); e=N(d*.75+tn*.8+A(0,0,.35)); m.blade('fu' if i%3 else 'cr','tail',p+d*r[i]*.45+A(0,0,2),p+d*r[i]*.8+e*7.4,4,2.4,side=np.cross(e,(.59,.1,.81)),k=1.5)
    for z,dx in((6.8,0),(-6.8,8)):
        for q,(x,y) in enumerate(((16+dx,14),(-25.8-dx*.75,14))):
            for i in range(6): a=i*1.047+.3; m.blade('cr',f'sk{z}{q}{i%2}',(x+3.6*math.cos(a),y+1.5,z+3.6*math.sin(a)),(x+6.6*math.cos(a),y-7,z+6.6*math.sin(a)),3.1,1.8,side=(-math.sin(a),0,math.cos(a)))
    for i,(x,y,z,h,r_) in enumerate(((-4,46,3,13,3.6),(-9,46,-1,10,3),(2,47,-3,11,3.2),(-15,46,2,8,2.6))): m.crystal('ic',f'bi{i}',(x,y-1,z),(x-5,y+h,z*1.7),r_,6,.4,.2*i,.8)
    # šála z polární záře
    R1=ringpts(20,(21,55.5,0),(.5,.86,0),11,11.8)
    for i,(p,n) in enumerate(R1): m.ell('a1' if i%5<3 else 'a2','sa',p,(3.1,2.7,3.1),None,2)
    for k,(p0,p1,p2,p3,ma,w) in enumerate((((12,56,10),(-2,62,17),(-10,50,20),(-26,58,18),'a1',4.6),((12,54,10.6),(0,54,19),(-8,42,21),(-22,46,19),'a2',3.9))):
        Q=bez([p0,p1,p2,p3],7)
        for i in range(7): m.cap(ma,f'rb{k}',Q[i],Q[i+1],w*(.62+.4*math.sin(i*.55)),w*(.62+.4*math.sin((i+1)*.55)) if i<6 else .8,1.5)
        m.ell('a2' if k==0 else 'a1',f'rb{k}',Q[4],(30,1.5,30),None,0,mode=1)
    stone(m,(33,47.4,1),(3.7,4.6,3.9),'gm')
    turn(m,v,-26,2); P,L=head(m,(29,70.4,0),1.04,.8,ear=1.04,cheek=1.5)
    for i,(x,z,l) in enumerate(((3,0,9),(-2,4.6,8),(-2,-4.6,8))): m.blade('cr','head',P(x,11,z),P(x-4,12+l,z*1.3),3.4,2,side=(.3,0,1),k=1.6)
    for z in(1,-1):
        for i,(x,y,h,r_) in enumerate(((-5,9,17,3),(-8,4,13,2.6),(-8,-2,10,2.2))): m.crystal('ic',f'hc{z}{i}',P(x,y,z*(12+i)),P(x-7-i*2,y+h-i*5,z*(17+i*3)),r_,6,.4,.3,.8)
    m.crystal('gm','fg',P(12,8.8,0),P(15,14,0),2.5,4,.5,.78,.6)
    eyes(m,P,dict(B='#141c44',b='#2468b8',o='#6cd8fc',I='#ffffff')); mouth(m,P,L,'#5c6890'); m.home(); return m
if __name__=='__main__':
    o=[]
    for n in sys.argv[1:] or ['shibble']: s=dict(shibble=1.08).get(n,1.12); f=globals()[n]; o+=[render(f('f'),scale=s,W=230,H=190),render(f('b'),'b',scale=s,W=230,H=190)]
    print([q.shape for q in o]); sheet(o,'s1.png',7 if len(o)<3 else 4)
