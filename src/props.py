"""Rekvizity světa: palma, borovice, skály, maják, loď, lampa, bedna, krystal, hvězdárna, vchod do jeskyně"""
from kit import *
P0=dict(yaw=24,pitch=34,SS=6)
def go(m,scale=1,**k): return render(m,W=220,H=230,scale=scale,**{**P0,**k})
def base(m):
    t=(.17,.32,.49,.67,.86)
    m.mat('wd',['#3a2014','#6a4024','#986238','#c48a54','#e4b880','#f8dcb0'],t=t); m.mat('lf',['#14381c','#246030','#3c8c3c','#64b44c','#98d868','#d0f498'],t=t); m.mat('l2',['#102c1c','#1c4c30','#2c7440','#489c54','#78c470','#b4e898'],t=t)
    m.mat('pi',['#0e2824','#184438','#26644a','#3c8858','#68ac6c','#a4d490'],t=t); m.mat('p2',['#0c2020','#14382e','#1e543e','#30744c','#549860','#8cc480'],t=t); m.mat('sn',['#8098b8','#b4c8dc','#d8e6f2','#eef6fc','#ffffff','#ffffff'],t=t)
    m.mat('rk',['#2c2830','#544c54','#807478','#a89c98','#ccc0b4','#ece4d4'],t=t); m.mat('r2',['#282430','#4a4450','#706874','#948c94','#b8b0b0','#dcd4cc'],t=t)
    m.mat('wh',['#58586c','#8c90a4','#bcc2d0','#e0e4ec','#f6f8fc','#ffffff'],t=t); m.mat('rd',['#5c1420','#982430','#cc3c40','#ec6860','#fca090','#ffd8cc'],t=t); m.mat('ye',['#8c5c10','#d09820','#f8cc40','#ffe87c','#fff8c0','#ffffff'],w=1.4,t=(.06,.14,.28,.48,.7),glow=1)
    m.mat('dk',['#10121c','#242838','#3c4258','#5c647c','#8890a4','#bcc4d0'],t=t); m.mat('bl',['#102c5c','#1c4c94','#3074cc','#58a0ec','#98ccfc','#dcf0ff'],t=t); m.mat('cr',['#103c6c','#2070b0','#40a8e4','#80d8fc','#c4f4ff','#ffffff'],w=1.3,t=(.12,.26,.42,.60,.80),glow=1); m.mat('c2',['#3c1468','#6c2cac','#a054e0','#cc90fc','#ecc8ff','#ffffff'],w=1.3,t=(.12,.26,.42,.60,.80),glow=1)
    m.mat('go',['#5c3808','#a07018','#d8a430','#f8d458','#fff094','#fffcd8'],w=1.3,t=t); m.mat('bk',['#040408','#08080e','#0c0c14','#12121c','#181826','#202030'])
def palm():
    m=Mon(); base(m); P=bez([(0,0,0),(5,20,0),(3,44,0)],7); 
    for i in range(7): m.cap('wd',f't{i}',P[i],P[i+1],3.9-i*.24,3.2-i*.24,0)
    c=P[-1]
    for k,(n,L,dr,mt) in enumerate(((7,30,15,'l2'),(7,27,5,'lf'),(5,17,-7,'lf'))):
        for i in range(n):
            a=i/n*6.283+k*.45+.2; d=A(math.cos(a),0,math.sin(a)); q=bez([c,c+d*L*.55+A(0,9-k*1.0,0),c+d*L+A(0,-dr,0)],3)
            for j in range(3): m.blade(mt if (i+j)%3 else ('lf' if mt=='l2' else 'l2'),f'f{k}{i}',q[j]-(q[j+1]-q[j])*.15,q[j+1]+(q[j+1]-q[j])*.25,4.4-j*.7,1.2,side=N(np.cross(d,(0,1,0))))
    for a in(.4,2.2,4.4): m.ell('wd',f'co{a}',(c[0]+3.6*math.cos(a),c[1]-3.4,3.6*math.sin(a)),(2.8,2.8,2.8))
    return go(m,.92)
def pine(snow=0):
    m=Mon(); base(m); m.cap('wd','t',(0,0,0),(0,12,0),4,3.6)
    for k in range(5):
        y=10+k*12.4; r=24-k*4.2; n=11-k
        for i in range(n):
            a=i/n*6.283+k*.6; d=A(math.cos(a),0,math.sin(a)); m.blade('pi' if (i+k)%2 else 'p2',f'b{k}{i}',(0,y+13,0),tuple(d*r+A(0,y,0)),6.4-k*.6,3,side=N(np.cross(d,(0,1,0))))
            if snow and (snow>1 or (i*3+k)%4==0): e=d*r*.72+A(0,y+5.6,0); m.ell('sn',f'b{k}{i}',tuple(e+A(0,2.6,0)),(4.6 if snow>1 else 3,2.6,4.6 if snow>1 else 3),None,0)
        m.ell('p2',f'c{k}',(0,y+9,0),(r*.52,7,r*.52))
    m.cap('sn' if snow>1 else 'pi','top',(0,68,0),(0,82,0),4,.4); return go(m,.86)
def rock(sd=1,s=1,big=0):
    m=Mon(); base(m)
    if big:
        for i,(x,y,z,r) in enumerate(((-9,12,-3,(16,16,14)),(12,9,2,(13,12,12)),(1,6,12,(12,9,10)))): m.rock(['rk','r2','rk'][i],f'r{i}',(x,y,z),r,sd+i,15,.0)
    else: m.rock('rk','r',(0,9,0),(12.4,11,11),sd,15,.0); m.rock('r2','q',(9,3.6,7),(4.6,4.4,4.4),sd+3,12)
    return go(m,s)
def lighthouse():
    m=Mon(); base(m); m.rock('rk','b',(0,3,0),(25,8,24),4,18,.0)
    for i in range(6): r0,r1=16-i*1.15,16-(i+1)*1.15; m._a(0,m.names[m.mats['rd' if i%2 else 'wh']['i']],f'z{i}',0,A(0,8+i*14,0),30,[0,8+i*14+7,0,1,1,1,1,0,0,0,1,0,0,0,1]) if False else [m.crystal('rd' if i%2 else 'wh',f's{i}',(0,8+i*14,0),(0,8+i*14+15,0),r0,16,.02,0,1.05)]
    m.crystal('dk','g',(0,90,0),(0,95,0),14,14,.1,0,1); m.crystal('ye','l',(0,94,0),(0,107,0),8,10,.05,0,1); 
    for a in range(6): m.cap('dk',f'p{a}',(9*math.cos(a*1.047),94,9*math.sin(a*1.047)),(9*math.cos(a*1.047),107,9*math.sin(a*1.047)),.8)
    m.crystal('rd','rf',(0,106,0),(0,121,0),12,12,.95,0,1); m.ell('go','bl',(0,121,0),(2.2,2.2,2.2))
    F=A(math.sin(math.radians(24)),0,math.cos(math.radians(24))); m.ell('wd','dr',tuple(F*15+A(0,15,0)),(6,9,3)); m.ell('dk','w1',tuple(F*13+A(0,45,0)),(2.8,4,2.4)); m.ell('dk','w2',tuple(F*11+A(0,72,0)),(2.6,3.6,2.2)); return go(m,.92)
def boat():
    m=Mon(); base(m); k=A(1,0,0)
    m.ell('wd','h',(0,8,0),(38,13,15)); m.ell('bk','h',(0,24,0),(60,15,40),None,0,mode=2) if False else None
    m.ell('rd','st',(0,11.4,0),(39.4,3.4,16.2)); m.ell('wh','dk',(0,13.6,0),(35,2.8,13)); m.crystal('wh','cb',(-10,14,0),(-10,29,0),12,4,.06,.78,1); m.crystal('bl','rf',(-10,28.6,0),(-10,33,0),14,4,.2,.78,1); m.cap('wd','ms',(12,13,0),(12,56,0),1.7,1.2); m.poly('rd','fl',(12,54,0),(1,0,0),(0,1,0),[(0,0),(13,-4),(0,-9)],1,1)
    for x in(-16,-5): m.ell('bl',f'w{x}',(x,23,9.4),(3,3,2)); 
    m.cap('wd','bw',(34,13,0),(43,19,0),2.4,1.2); return go(m,.95,yaw=8)
def lamp():
    m=Mon(); base(m); m.cap('dk','p',(0,0,0),(0,33,0),1.6,1.4); m.ell('dk','b',(0,1.4,0),(4.4,2,4.4)); m.ell('ye','l',(0,38,0),(5,5.4,5)); m.crystal('dk','c',(0,42,0),(0,47,0),6,8,.9,0,1); return go(m,.92)
def crate():
    m=Mon(); base(m); m.rock('wd','b',(0,9,0),(9.6,9.6,9.6),2,8,.1); 
    for y in(1.6,16.4): m.poly('wd','h%s'%y,(0,y,0),(1,0,0),(0,0,1),[(-10.6,-10.6),(10.6,-10.6),(10.6,10.6),(-10.6,10.6)],1.4,1)
    m.cap('wd','d',(-8,3,10),(8,15,10),1.3); return go(m,.92)
def crystal(c2=0):
    m=Mon(); base(m); a,b=('c2','cr') if c2 else ('cr','c2')
    for i,(x,z,L,r_,lx) in enumerate(((0,0,29,5.6,0),(-7,3,19,4.2,-.35),(7,2,21,4.4,.32),(2,8,13,3.4,.1),(-3,-5,22,4,-.12))): m.crystal(b if i==3 else a,f'k{i}',(x,0,z),(x+L*lx,L,z*1.2),r_,6,.4,.3+i,.85)
    m.rock('rk','b',(0,1,2),(12,4.4,9),5,14); return go(m,.95)
def observatory():
    m=Mon(); base(m); m.crystal('wh','b',(0,0,0),(0,42,0),45,18,.02,0,1.02); m.crystal('bl','bn',(0,37,0),(0,43,0),47,18,.02,0,1); m.crystal('rk','ft',(0,0,0),(0,6,0),47.6,18,.02,0,1)
    m.ell('dk','dm',(0,42,0),(42,38,42)); F=A(math.sin(math.radians(12)),0,math.cos(math.radians(12))); m.ell('bk','dm',tuple(F*26+A(6,66,0)),(7,22,22),None,0,mode=1); m.cap('go','tl',tuple(F*18+A(6,60,0)),tuple(F*40+A(14,92,0)),6.4,8); m.ell('cr','tl',tuple(F*42+A(15,95,0)),(7,7,7),None,0,mode=1)
    for a in range(-2,3):
        q=math.radians(78+a*30+12*0); d=A(math.cos(q),0,math.sin(q)); 
        if a==0: m.poly('wd','dr',tuple(d*44.4+A(0,1,0)),(math.sin(q),0,-math.cos(q)),(0,1,0),[(-8,0),(-8,22),(-4,27),(4,27),(8,22),(8,0)],1.6,1.4); m.ell('go','dr',tuple(d*46+A(5,12,0)),(1.6,1.6,1.6),None,0,mode=1)
        else: m.poly('cr',f'w{a}',tuple(d*44.4+A(0,14,0)),(math.sin(q),0,-math.cos(q)),(0,1,0),[(-5,0),(-5,12),(0,16),(5,12),(5,0)],1.2,1.2)
    m.crystal('go','st',(0,79,0),(0,90,0),3,6,.5,.3,.8); return go(m,.98,yaw=12)
def cave():
    m=Mon(); base(m)
    for i,(x,y,z,r) in enumerate(((-34,18,-6,(20,27,18)),(34,18,-6,(20,27,18)),(-15,44,-8,(22,17,18)),(16,43,-8,(22,17,18)),(0,56,-12,(20,12,16)),(-46,8,2,(12,13,12)),(47,8,2,(12,12,12)),(-26,7,6,(9,9,8)),(27,7,6,(9,8,8)))): m.rock('rk' if i%2 else 'r2',f'r{i}',(x,y,z),r,i+3,16,.0)
    m.ell('bk','h',(0,14,-2),(19,27,10)); m.ell('bk','h',(0,2,2),(17,3,9))
    m.crystal('cr','c1',(-20,1,12),(-23,20,14),4,6,.4,.3,.85); m.crystal('c2','c2',(23,1,12),(26,16,14),3.6,6,.4,.3,.85); return go(m,.98,yaw=0,pitch=26)
ALL=dict(palm=palm,pine=pine,pine_s=lambda:pine(1),pine_w=lambda:pine(2),rock=rock,rockb=lambda:rock(7,1,1),light=lighthouse,boat=boat,lamp=lamp,crate=crate,cryst=crystal,cryst2=lambda:crystal(1),obs=observatory,cave=cave)
if __name__=='__main__':
    o={k:f() for k,f in ALL.items()}; print({k:v.shape[:2] for k,v in o.items()}); np.savez_compressed('/home/claude/m3/props.npz',**o); L=list(o.values()); sheet(L[:9],'p1.png',3,bg=(153,196,123)); sheet(L[9:],'p2.png',3,bg=(153,196,123))
