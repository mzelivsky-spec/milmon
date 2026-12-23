"""Verze 4.0: rekvizity Říše ztracených věcí (obří ztracené věci) a stroje"""
from new4a import *
P0=dict(yaw=24,pitch=30,SS=5)
def go(m,scale=1,**k): return render(m,W=230,H=230,scale=scale,**{**P0,**k})
MT=dict(wd=(WD,{}),go=(GO,G_),st=(ST,G_),wh=(WH,G_),dk=DK,re=(RD,{}),bl=(BL,{}),gr=(GR,{}),pk=PK,pu=(PU,{}),te=(TE,{}),pa=(['#8a7c5c','#c4b088','#e8d8b0','#f8eed0','#fffaec','#ffffff'],{}),gl=(['#c89018','#f0c838','#fff080','#fffcd0','#ffffff','#ffffff'],L_),cy=(['#1c6c9c','#38b0dc','#7ce4f8','#c8fcff','#ffffff','#ffffff'],L_),mg=(['#6c1c9c','#b048e0','#e08cfc','#fcd0ff','#ffffff','#ffffff'],L_))
def new(): m=Mon(); mats(m,**MT); return m
def button(c='re',s=1):
    m=new(); m.at((0,2,0),(38,0,0),(0,6,0)); lathe(m,c,'b',[(17,8),(19,9.6),(19,12),(17,14)]); ring(m,c,'r',(0,14,0),16,16,2.2,26); disc(m,c,'b',(0,13.4,0),(0,1,0),14,1)
    for a,b in((4,4),(-4,4),(4,-4),(-4,-4)): m.ell('dk','h',(a,14.4,b),(2.2,.9,2.2),None,0,mode=1)
    m.home(); return go(m,s)
def yarn(c='pk',s=1):
    m=new(); m.ell(c,'y',(0,17,0),(17,17,17))
    for k in range(9):
        a=k*.7; n=N((math.cos(a),.5*math.sin(a*2.3),math.sin(a))); u=N(np.cross(n,(0,1,.2))); v=np.cross(n,u); m.chain(c,f'w{k}',[tuple(A(0,17,0)+16.6*(u*math.cos(t)+v*math.sin(t))) for t in np.linspace(0,TAU,19)],[1.5]*19,0)
    m.chain(c,'t',bez([(10,3,12),(24,1,16),(16,1,26),(34,1,22)],8),[1.6]*9,0)
    for z in(1,-1): m.cap('wd','n',(-14*z,40,-4),(12*z,8,6),1.5,1.2); m.ell('go','n',(-14*z,41,-4),(3,3,3))
    return go(m,s)
def books(n=4,seed=1,s=1):
    m=new(); r=random.Random(seed); y=0; C=['re','bl','gr','pu','te','wd','pk']; r.shuffle(C)
    for i in range(n):
        h=r.uniform(3.4,5.4); w,d=r.uniform(17,22),r.uniform(12,15); a=r.uniform(-16,16); m.at((0,y+h,0),(0,a,0)); c=C[i%7]
        box(m,'pa',f'p{i}',(1,y+h,0),(w-1.6,h-1.1,d-1)); box(m,c,f'c{i}',(0,y+h*2-.6,0),(w,.8,d)); box(m,c,f'c{i}',(0,y+.6,0),(w,.8,d)); m.cap(c,f'c{i}',(-w,y+h,-d+2),(-w,y+h,d-2),h-.4,h-.4,0)
        for z in(-6,6): m.cap('go',f'g{i}',(-w-1.2,y+h-1,z),(-w-1.2,y+h+1,z),h*.72,h*.72,0) if i%2 else None
        y+=h*2; m.home()
    return go(m,s)
def bookwall(seed=1,s=1):
    """řada stojících knih"""
    m=new(); r=random.Random(seed); x=-26; C=['re','bl','gr','pu','te','wd','pk','dk']
    i=0
    while x<24:
        w=r.uniform(3,5.2); h=r.uniform(24,38); c=r.choice(C); m.at((x+w,0,0),(0,0,r.choice([0,0,0,5,-6]))); box(m,c,f'b{i}',(x+w,h/2,0),(w-.3,h/2,11)); box(m,'pa',f'q{i}',(x+w,h/2+1,0),(w-1.2,h/2,10)); 
        for q in(.25,.75): box(m,'go',f'g{i}',(x+w,h*q,.6),(w,1.1,11)); 
        m.home(); x+=w*2; i+=1
    return go(m,s,yaw=8)
def cup(c='bl',s=1,sp=0):
    m=new(); m.mat('tea',['#4a1c08','#8a4010','#c06c1c','#e0983c','#f4c06c','#ffe8b0'],gloss=.93); m.mat('sm',WH,w=.7)
    if sp: m.at((0,14,0),(0,0,-74))
    lathe(m,'wh','c',[(13,1),(17,5),(20,18),(21,32)]); ring(m,'go','r',(0,32,0),20,20,1.4,26); ring(m,c,'c',(0,12,0),18.4,18.2,1.6,24); m.ell('tea','t',(0,31,0),(19,1.4,19)); m.chain('wh','h',bez([(-19,26,0),(-34,28,0),(-33,9,0),(-16,10,0)],7),[3]*8,1); star(m,c,'s',(13,20,16),6,u=(.7,0,-.7),t=1.4,n=5,inn=.5); m.home()
    if not sp: steam(m,'sm','q',(2,33,2),20,.9)
    return go(m,s)
def pencil(c='go',s=1):
    m=new(); m.at((0,6,0),(0,18,0)); m.crystal(c,'b',(-34,6,0),(18,6,0),6,6,.02,0,1); m.crystal('pa','c',(18,6,0),(32,6,0),6,6,.9,0,1); m.crystal('dk','t',(28,6,0),(35,6,0),2.2,6,.9,0,1); m.cap('st','f',(-36,6,0),(-31,6,0),6,6,0); m.cap('pk','e',(-43,6,0),(-37,6,0),5.4,5.8,0); m.home(); return go(m,s)
def die(s=1,sd=0,c='wh'):
    m=new(); m.at((0,14,0),(0,22+sd*30,0)); box(m,c,'d',(0,14,0),(14,14,14),e=3)
    P={(1,0,0):[(0,0)],(0,1,0):[(-6,-6),(6,6),(-6,6),(6,-6),(0,0)],(0,0,1):[(-6,-6),(0,0),(6,6)]}
    for n,L in P.items():
        n=A(*n); u=A(0,1,0) if abs(n[1])<.5 else A(1,0,0); v=np.cross(n,u)
        for a,b in L: disc(m,'dk' if c!='dk' else 'wh','p',tuple(A(0,14,0)+n*14.2+u*a+v*b),n,2.6,.5)
    m.home(); return go(m,s)
def spool(c='te',s=1):
    m=new(); cyl(m,'wd','a',(0,0,0),(0,5,0),15,15,20); cyl(m,'wd','b',(0,29,0),(0,34,0),15,15,20); cyl(m,c,'t',(0,5,0),(0,29,0),11.6,11.6,20); [ring(m,c,'t',(0,7+i*3.4,0),11.6,11.6,1.6,22) for i in range(7)]; disc(m,'dk','h',(0,34.2,0),(0,1,0),3.4,.6); m.chain(c,'tl',bez([(11,9,4),(22,2,12),(30,1,2),(38,1,12)],8),[1.2]*9,0); return go(m,s)
def key(s=1):
    m=new(); m.at((0,0,0),(0,20,0)); ring(m,'go','r',(-20,4,0),11,11,3.4,24); m.cap('go','k',(-9,4,0),(30,4,0),3,3); [m.cap('go','k',(x,4,0),(x,4,l),2.6,2.6,0) for x,l in((28,12),(20,9))]; m.ell('re','g',(-20,5,0),(4,3,4)); m.home(); return go(m,s)
def clock(s=1):
    m=new(); 
    for z in(1,-1): m.chain('st',f'l{z}',[(0,12,z*8),(0,0,z*14)],[2.6,3]); m.ell('go',f'b{z}',(0,43,z*11),(7,6,7)); 
    m.cap('st','h',(0,38,0),(0,50,0),1.6); m.ell('st','h',(0,51,0),(4,3,4)); ring(m,'re','f',(1,25,0),18,18,3.6,28,) if 0 else None
    m.at((0,25,0),(0,0,-90)); lathe(m,'re','c',[(15,18),(19,20),(19.6,27),(19,31)]); disc(m,'wh','f',(0,31.4,0),(0,1,0),16.6,.8); m.home()
    for i in range(12): a=i*TAU/12; m.ell('dk','n',(7,25+13.6*math.sin(a),13.6*math.cos(a)),(.8,1.5 if i%3==0 else 1,1.5 if i%3==0 else 1),None,0,mode=1)
    m.cap('dk','n',(7.4,25,0),(7.4,34,-4),1.1); m.cap('dk','n',(7.4,25,0),(7.4,27,11),.9); return go(m,s,yaw=52)
def umbrella(c='pu',s=1):
    m=new(); m.at((0,20,0),(0,0,24)); m.cap('st','p',(0,0,0),(0,44,0),1.4); m.chain('wd','h',bez([(0,2,0),(0,-8,0),(9,-8,0),(8,0,0)],5),[2.2]*6,0)
    for i in range(8):
        a,b=i*TAU/8,(i+1)*TAU/8; q=(a+b)/2; m.blade(c if i%2 else 'wh',f'u{i}',(0,46,0),(27*math.cos(q),27,27*math.sin(q)),11,1.6,side=(-math.sin(q),0,math.cos(q)))
    m.ell(c,'t',(0,42,0),(17,7,17)); m.cap('st','p',(0,44,0),(0,52,0),1.4,.8); m.home(); return go(m,s)
def lamp(s=1):
    m=new(); cyl(m,'go','b',(0,0,0),(0,4,0),12,9,20); m.cap('go','p',(0,4,0),(0,40,0),2); m.ell('go','p',(0,20,0),(4,5,4)); lathe(m,'pa','s',[(20,38),(17,46),(12,58)]); ring(m,'re','s',(0,38,0),20,20,1.4,26); ring(m,'re','s',(0,58,0),12,12,1.2,20); m.ell('gl','g',(0,38,0),(9,3,9),None,0); m.chain('go','c',[(9,38,13),(9,27,13)],[.7,.7],0); m.ell('go','c',(9,26,13),(1.8,1.8,1.8),None,0); return go(m,s)
def blocks(s=1,seed=0):
    m=new(); L=[((-9,8,0),'re','A'),((9,8,3),'bl','B'),((0,24,1),'go','C')]
    for i,(c,k,t) in enumerate(L): m.at(c,(0,[10,-8,24][i],0)); box(m,k,f'b{i}',c,(8,8,8),e=1.6); box(m,'pa',f'b{i}',(c[0],c[1],c[2]+.6),(5.4,5.4,8),e=.6); box(m,'pa',f'b{i}',(c[0]+.6,c[1],c[2]),(8,5.4,5.4),e=.6); star(m,k,f's{i}',(c[0],c[1],c[2]+8.8),4,u=(1,0,0),t=.8,n=[4,5,6][i],inn=.45); m.home()
    return go(m,s)
def coins(s=1,seed=1):
    m=new(); r=random.Random(seed)
    for i,(x,z,n) in enumerate(((-9,-4,7),(9,-7,4),(2,9,3))):
        for k in range(n): dx,dz=r.uniform(-1.2,1.2),r.uniform(-1.2,1.2); cyl(m,'go' if (i+k)%5 else 'st',f'c{i}{k}',(x+dx,k*3.4,z+dz),(x+dx,k*3.4+3,z+dz),9,9,20)
    m.at((22,5,10),(0,0,58)); cyl(m,'go','l',(22,4,10),(22,7,10),9,9,20); m.home(); return go(m,s)
def sock(m,g,p,c,c2,a=0,s=1):
    m.at(p,(0,a,0),sc=1); x,y,z=p; m.chain(c,g,[(x-9*s,y+3*s,z),(x+1*s,y+3*s,z),(x+8*s,y+4*s,z)],[5*s,5.2*s,5.4*s],2); m.chain(c2,g+'b',[(x+8*s,y+4*s,z),(x+13*s,y+8*s,z+3*s)],[5.6*s,5*s],1); m.ell(c2,g,(x-10*s,y+3*s,z),(4.6*s,4.6*s,5*s)); m.home()
def heap(k=0,s=1):
    """hromádka ponožek a drobností: tudy se brodí (náhrada trávy)"""
    m=new(); r=random.Random(k+3); C=['re','bl','gr','pk','pu','te','wh','go']; r.shuffle(C)
    for i,(x,z,y) in enumerate(((-9,9,0),(9,9,0),(0,-3,0),(-7,3,5),(8,2,5),(0,4,9))): sock(m,f's{i}',(x,y,z),C[i],C[(i+4)%8],r.uniform(0,360),.95)
    [b for b in ()]; m.at((11,3,13),(40,0,0)); lathe(m,'go','bt',[(4,2),(4.6,3),(4,4)]); m.home(); m.ell(C[6],'yb',(-12,4,13),(4,4,4)); return go(m,s,pitch=42)
def drawer(s=1):
    """trůn z komody"""
    m=new(); box(m,'wd','b',(0,34,-6),(34,34,16),e=1.4)
    for i in range(3): y=12+i*21; o=[12,4,8][i]; box(m,'wd',f'd{i}',(0,y,10+o/2),(30,9,o/2+2),e=1); box(m,'go',f'e{i}',(0,y,10+o+1.6),(27,6.6,.8),e=.4); box(m,'wd',f'f{i}',(0,y,10+o+2.2),(26,5.6,.8),e=.4); [m.ell('go',f'k{i}',(x,y,14+o),(3,3,3)) for x in(-14,14)]
    for i,c in enumerate(('re','bl','pk','gr')): sock(m,f's{i}',(-20+i*13,57,14),c,'wh',30+i*50,.8)
    box(m,'pu','cu',(0,71,-4),(26,3.4,14),e=2); box(m,'go','bk',(0,92,-18),(30,22,3),e=2); box(m,'pu','bk2',(0,92,-15),(25,18,2),e=2)
    for i in range(5): m.crystal('go',f'c{i}',(-24+i*12,112,-18),(-24+i*12,126+(6 if i==2 else 0),-18),4,6,.7)
    star(m,'gl','st',(0,96,-12),10,u=(1,0,0),t=1.6,n=5,inn=.5); return go(m,s,yaw=0,pitch=26)
def wardrobe(op=0,s=1):
    m=new(); box(m,'wd','b',(0,34,0),(24,34,11),e=1.2); box(m,'wd','t',(0,70,0),(27,3,13),e=1); box(m,'wd','p',(0,2,0),(26,2.4,12.4),e=1); m.ell('go','o',(0,75,8),(9,4,3))
    if op: box(m,'mg','g',(0,34,10.8),(20,29,.8),e=.4); [star(m,'gl',f's{i}',(x,y,12.2),r_,u=(1,0,0),t=.6,n=4,inn=.35) for i,(x,y,r_) in enumerate(((-9,46,4),(8,30,3),(-4,20,3),(11,52,2.6)))]
    for z in(1,-1):
        if op: m.at((z*21,34,11),(0,z*-62 if 0 else (-66 if z>0 else 66),0)); 
        x=z*11.4; box(m,'wd',f'd{z}',(x,34,11.6),(10.6,30,1.2),e=.8); box(m,'go',f'e{z}',(x,46,12.8),(7.4,14,.5),e=.3); box(m,'wd',f'h{z}',(x,46,13.2),(6.4,13,.5),e=.3); box(m,'go',f'e2{z}',(x,17,12.8),(7.4,9,.5),e=.3); box(m,'wd',f'h2{z}',(x,17,13.2),(6.4,8,.5),e=.3); m.ell('go',f'k{z}',(z*3,32,14),(1.9,1.9,1.9)); m.home()
    return go(m,s,yaw=0,pitch=24)
def fuser(s=1,on=0):
    """slepovací stroj: dva válce a trychtýř"""
    m=new(); box(m,'st','b',(0,7,0),(36,7,15),e=2); box(m,'go','b2',(0,14.6,0),(37,1.4,16),e=1)
    for z,c in((1,'cy'),(-1,'mg')):
        cyl(m,'st',f'p{z}',(z*22,15,0),(z*22,20,0),11,10,20); m.cap(c,f'g{z}',(z*22,24,0),(z*22,44,0),8.6,8.6,0); cyl(m,'st',f'q{z}',(z*22,48,0),(z*22,54,0),10,11,20); m.ell('go',f'q{z}',(z*22,56,0),(4,3,4)); m.chain('go',f't{z}',bez([(z*22,54,0),(z*20,68,0),(z*8,68,0),(0,56,0)],7),[2.6]*8,0)
    cyl(m,'wh','m',(0,15,0),(0,40,0),9.6,9.6,20); m.ell('gl','ml',(0,46,0),(9,9,9)); ring(m,'go','m',(0,40,0),10,10,1.8,22); m.ell('re','bt',(-6,17,15),(3,3,3)); m.ell('gr','bt2',(4,17,15),(2.4,2.4,2.4)); disc(m,'wh','ga',(0,28,9.8),(0,0,1),5.6,1); m.cap('re','ga2',(0,28,11),(3,32,11),.8,.6,0); return go(m,s,yaw=0,pitch=24)
def pillow(s=1):
    m=new(); m.ell('wh','p',(0,8,0),(26,8,17)); [m.crystal('wh','p',(x*20,8,z*11),(x*29,9,z*19),4,6,.7) for x in(1,-1) for z in(1,-1)]; [m.ell('bl','s',(x,15.2-abs(x)*.12,z),(1.6,.8,1.6),None,0) for x in(-14,-5,4,13) for z in(-7,0,7)]; star(m,'gl','st',(0,17,0),7,u=(1,0,0),v=(0,.3,-1) if 0 else None,t=1.2,n=5,inn=.5) if 0 else None; return go(m,s)
def mirror(s=1):
    m=new(); 
    for z in(1,-1): m.chain('go',f'l{z}',[(z*13,8,0),(z*18,0,6)],[3,3.4])
    m.ell('go','f',(0,36,0),(22,32,4)); m.ell('cy','g',(0,36,2.4),(18,27,3.4)); m.ell('re','j',(0,69,2),(4,4,3)); star(m,'gl','s',(-6,46,6),4,u=(1,0,0),t=.7,n=4,inn=.35); star(m,'gl','s2',(7,28,6),3,u=(1,0,0),t=.7,n=4,inn=.35); return go(m,s,yaw=0,pitch=18)
def balloon(c='re',s=1):
    m=new(); m.chain('wh','t',bez([(0,0,0),(5,10,0),(-4,20,0),(0,30,0)],7),[.7]*8,0); m.ell(c,'b',(0,46,0),(14,17,14)); m.crystal(c,'b',(0,33,0),(0,27,0),3,6,.8); return go(m,s)
def toast(s=1):
    m=new(); m.at((0,5,0),(0,30,0)); box(m,'wd','c',(0,4,0),(19,4,17),e=3); m.mat('tb',['#a06828','#d09848','#f0cc80','#fce8b0','#fffae0','#ffffff']); box(m,'tb','i',(0,6,0),(16.4,3,14.4),e=2); m.ell('go','bu',(2,10,1),(7,2,6)); m.home(); return go(m,s)
import random
PR=dict(but_r=lambda:button('re'),but_b=lambda:button('bl',.8),but_g=lambda:button('go',1.15),yarn1=lambda:yarn('pk'),yarn2=lambda:yarn('te',1.15),bk1=lambda:books(4,1),bk2=lambda:books(6,5),bk3=lambda:books(9,8,1.02),bw1=lambda:bookwall(1,1.05),bw2=lambda:bookwall(4,1.05),bw3=lambda:bookwall(9,1.05),cup1=lambda:cup('bl',1.25),cup2=lambda:cup('re',1.05),cup3=lambda:cup('gr',1.15,1),pen1=lambda:pencil('go'),pen2=lambda:pencil('re'),pen3=lambda:pencil('bl'),die1=lambda:die(1.15),die2=lambda:die(.9,1,'re'),sp1=lambda:spool('te'),sp2=lambda:spool('re',.85),key1=lambda:key(1.05),clk=lambda:clock(1.2),umb=lambda:umbrella('pu',1.15),umb2=lambda:umbrella('re',.95),lmp=lambda:lamp(1.15),blk=lambda:blocks(1.2),coi=lambda:coins(1.05),coi2=lambda:coins(.8,7),hp0=lambda:heap(0,.86),hp1=lambda:heap(1,.86),hp2=lambda:heap(2,.86),hp3=lambda:heap(4,.86),dra=lambda:drawer(1),war=lambda:wardrobe(0,.86),war2=lambda:wardrobe(1,.86),fus=lambda:fuser(.86),pil=lambda:pillow(.8),mir=lambda:mirror(.9),bal1=lambda:balloon('re',1.1),bal2=lambda:balloon('bl',.95),toa=lambda:toast(1.05))
def run(k): return k,PR[k]()
if __name__=='__main__':
    import json
    from multiprocessing import Pool
    with Pool(2) as p: r=dict(p.map(run,list(PR),chunksize=2))
    # atlas po řádcích
    W=1000; x=y=h=0; pos={}
    for k in sorted(r,key=lambda k:-r[k].shape[0]):
        i=r[k]; 
        if x+i.shape[1]>W: x=0; y+=h+1; h=0
        pos[k]=[x,y,i.shape[1],i.shape[0]]; x+=i.shape[1]+1; h=max(h,i.shape[0])
    O=np.zeros((y+h,W,4),np.uint8)
    for k,(x,y,w,h) in pos.items(): O[y:y+h,x:x+w]=r[k]
    Image.fromarray(O).save('/home/claude/m3/game/assets/lost.png'); json.dump(pos,open('/home/claude/m3/src/lost.json','w'))
    S=Image.new('RGB',O.shape[1::-1],(150,130,170)); q=Image.fromarray(O); S.paste(q,(0,0),q); S.save('/home/claude/m3/t/lost.png'); print(O.shape,len(pos))
