"""Odznaky 48×48, výzdoba eventů a nové předměty (verze 3.0)"""
import sys,json,numpy as np
from items import *
import items
def disc(m,mt,g,r,z,t=2,n=28): m.poly(mt,g,(0,0,z),U,V,[(r*math.cos(a),r*math.sin(a)) for a in np.linspace(0,math.tau,n+1)[:-1]],t,1.1)
def badge(i):
    m=base(a=ram([.93,.55,.68,.30,.02,.14][i],1.05),b=ram([.13,.50,.14,.24,.08,.60][i],1.05),c=ram([.07,.60,.72,.36,.99,.75][i],1.0),d=ram([.55,.47,.80,.42,.13,.13][i],.9)); G='m'
    if i==0:
        for k,mt in enumerate('abcd'): a=k*math.pi/2+math.pi/4; m.poly('go',f'g{k}',(0,0,0),U,V,[(0,0)]+[(9*math.cos(a)+11.4*math.cos(t),9*math.sin(a)+11.4*math.sin(t)) for t in np.linspace(a-1.9,a+1.9,14)],2,1); m.poly(mt,f'p{k}',(0,0,2.4),U,V,[(9*math.cos(a)+8.4*math.cos(t),9*math.sin(a)+8.4*math.sin(t)) for t in np.linspace(0,math.tau,17)[:-1]],2,2)
    elif i==1:
        P=[(0,21),(8,9),(14,0),(14.6,-8),(9,-16),(0,-19),(-9,-16),(-14.6,-8),(-14,0),(-8,9)]; m.poly('go',G,(0,0,0),U,V,[(x*1.0,y) for x,y in P],2.4,1.2); m.poly('a','q',(0,-.6,2.6),U,V,[(x*.80,y*.80) for x,y in P],2.4,3)
        for y in(-9,-3): m.poly('wh','q',(0,y,2),U,V,[(-11,-1),(-6,2),(0,-1),(6,2),(11,-1),(11,-3),(6,0),(0,-3),(-6,0),(-11,-3)][::-1],20,.3,mode=1)
    elif i==2:
        m.poly('go',G,(0,0,0),U,V,star(5,22,.52),2.4,1.4); m.poly('a','q',(0,0,2.6),U,V,star(5,16.6,.52),2.6,3); disc(m,'b','w',5,5,1.6); m.ell('wh','w',(2,2,7),(1.6,1.6,1.6),None,0)
    elif i==3:
        P=[(0,22),(9,15),(15,4),(13,-8),(6,-15),(0,-18),(-6,-15),(-13,-8),(-15,4),(-9,15)]; m.poly('go',G,(0,0,0),U,V,P,2.4,1.2); m.poly('a','q',(0,0,2.6),U,V,[(x*.8,y*.8) for x,y in P],2.6,3); m.cap('go','v',(0,-21,3),(0,14,5),1.1,.7)
        for y in(-6,0,6): [m.cap('go','v',(0,y,5),(s*7,y+5,4.4),.8,.5) for s in(1,-1)]
    elif i==4:
        P=[(0,23),(5,13),(9,16),(14,4),(13,-8),(7,-16),(0,-18),(-7,-16),(-13,-8),(-14,3),(-9,8),(-6,17)]; m.poly('go',G,(0,0,0),U,V,P,2.4,1.2); m.poly('a','q',(0,-.6,2.6),U,V,[(x*.8,y*.8) for x,y in P],2.6,2.6); m.poly('b','w',(0,-5,5),U,V,[(0,12),(5,3),(5,-4),(0,-8),(-5,-4),(-4,2)],2,2)
    else:
        disc(m,'go',G,20,0,2.4); disc(m,'c','q',16.4,2.6,2.2); m.poly('a','w',(0,0,5.2),U,V,[(x*2.9,y*2.9) for x,y in BOLT],2.4,1.6)
    if i in(0,): disc(m,'go','x',6,4.4,1.8); disc(m,'wh','x2',3.6,6,1.4)
    return m
def xtree():
    m=base(ba=ram(.58,1.1),tr=['#0c2c24','#154a38','#28704a','#48985c','#7cc078','#c0e8a4']); rs=np.random.RandomState(3); m.cap('br','k',(0,0,0),(0,14,0),5,4.4); m.ell('re','pt',(0,3,0),(13,5,13)); m.ell('go','pt',(0,7,0),(13.4,1.6,13.4))
    for q,(y,r,h) in enumerate(((12,27,26),(28,22,25),(44,16.6,24),(59,11,22))):
        for i in range(16): a=i*math.tau/16+q*.2; m.blade('tr',f't{q}{i%2}',(0,y+h,0),(r*math.cos(a),y+(i%2)*2.4,r*math.sin(a)),6.4*r/22,2.6,side=(-math.sin(a),.2,math.cos(a)),k=1)
        m.ell('tr',f't{q}0',(0,y+h*.45,0),(r*.62,h*.5,r*.62))
        for i in range(5+(3-q)): a=.4+i*math.tau/(8-q)*1.0+q; c=['re','go','ba','wh'][(i+q)%4]; m.ell(c,f'o{q}{i}',(r*.86*math.cos(a),y+6,r*.86*math.sin(a)),(2.6,2.6,2.6))
        for i in range(10): a=i*math.tau/10+q*.5; m.ell('go',f'l{q}',(r*.62*math.cos(a),y+13+2*math.sin(a*2),r*.62*math.sin(a)),(1.2,1.2,1.2))
    m.poly('go','st',(0,87,4),U,V,star(5,8.6,.45),2,1); m.poly('cr','st2',(0,87,6.4),U,V,star(5,4,.45),1,.6); return m
def gift(c,r):
    m=base(p=c,q=r); 
    m.poly('p','b',(0,7,0),U,V,[(8,7.4),(-8,7.4),(-8,-7.4),(8,-7.4)],8,.8); m.poly('p','l',(0,15,0),U,V,[(9.4,2.4),(-9.4,2.4),(-9.4,-2.4),(9.4,-2.4)],9.2,.8); m.poly('q','b',(0,7,0),U,V,[(1.8,12),(-1.8,12),(-1.8,-9),(1.8,-9)],40,.2,mode=1); m.poly('q','l',(0,15,0),U,V,[(1.8,12),(-1.8,12),(-1.8,-9),(1.8,-9)],40,.2,mode=1)
    for s in(1,-1): m.ell('q',f'm{s}',(s*4,20,0),(4,2.6,3),(0,0,s*18)); m.ell('q','mm',(0,19,0),(1.8,1.8,2)); return m
def pumpk():
    m=base(o=ram(.075,1.15,1.),y=['#c86008','#f49c14','#ffd038','#ffec78','#fffac8','#ffffff']); [m.ell('o','p',(5*math.cos(i*math.tau/7),8,5*math.sin(i*math.tau/7)),(6,8,6),None,.6) for i in range(7)]; m.cap('le','s',(0,15,0),(-1,19,0),1.8,1.3)
    for x in(-4,4): m.poly('y','p',(x,10,8),U,V,[(0,2.6),(2.6,-1.6),(-2.6,-1.6)][::-1],30,.2,mode=1)
    m.poly('y','p',(0,4.6,8),U,V,[(6,1.6),(3,.4),(0,1.4),(-3,.4),(-6,1.6),(-3,-2.4),(3,-2.4)],30,.2,mode=1); return m
def egg(c,d):
    m=base(a=c,b=d); m.ell('a','e',(0,8,0),(6.6,8.6,6.6)); m.ell('b','e',(0,8,0),(9,2,9),None,0,mode=1)
    for x in(-3.4,0,3.4): m.ell('wh','e',(x,8,6),(1.1,1.1,4),None,0,mode=1); m.ell('b','e',(x,13-abs(x)*.3,5),(1.1,1.1,4),None,0,mode=1); m.ell('b','e',(x,3+abs(x)*.3,5),(1.1,1.1,4),None,0,mode=1)
    return m
def star5(c): m=base(q=c); m.poly('q','s',(0,10,0),U,V,star(5,10.4,.5),3,3); m.ell('wh','s2',(1.6,12.4,3.4),(1.5,1.5,1)); return m
def new_items():
    O={}
    O['strip']=lambda:star5(ram(.13,.95,1.05)); O['darek']=lambda:gift(ram(.985,1.1),Go); O['pernik']=lambda:pernik(); O['mince2']=lambda:tok()
    O['prsten']=lambda:ringi(); O['srdceb']=lambda:hb(); O['rukav']=lambda:glove(); O['baterka']=lambda:tuba(); O['kridlo']=lambda:wing(); O['zrcad']=lambda:mirror(); O['kniha']=lambda:book(); O['listek']=lambda:ticket(); return O
def pernik():
    m=base(g=['#4a2410','#7c401c','#b0662c','#d48c44','#ecb470','#fcdcac']); m.ell('g','h',(0,16,0),(5.4,5.2,2.6)); m.ell('g','h',(0,7,0),(5.4,6,2.6)); [m.cap('g','h',(s*4,10,0),(s*8.6,11.6,0),2.5) for s in(1,-1)]; [m.cap('g','h',(s*3,4,0),(s*4.6,-.6,0),2.7) for s in(1,-1)]
    for y in(5,9): m.ell('re','h',(0,y,3),(1.1,1.1,2),None,0,mode=1)
    for s in(1,-1): m.ell('bk','h',(s*2,17,3),(.9,1.1,2),None,0,mode=1); m.cap('wh','h',(s*7.4,9.4,2),(s*7.4,13.6,2),.7,None,0,1); m.cap('wh','h',(s*2.4,.8,2),(s*6,.8,2),.7,None,0,1)
    m.poly('wh','h',(0,13.6,2),U,V,[(2.4,.8),(0,-.6),(-2.4,.8),(0,.4)],20,.2,mode=1); return m
def tok(): m=base(q=ram(.77,1.)); m.ell('q','c',(0,9,0),(9.4,9.4,2.6)); m.ell('go','c',(0,9,3),(7.6,7.6,1.2),None,0,mode=1); m.ell('q','c2',(0,9,1.2),(6.8,6.8,2.4)); m.poly('go','c2',(0,9,3),U,V,star(5,5.4,.45),20,.3,mode=1); return m
def ringi():
    m=base(k=ram(.50,1.1)); P=[(6.6*math.cos(a),6.4+6.6*math.sin(a),0) for a in np.linspace(0,math.tau,19)]; m.chain('go','r',P,[1.6]*19,0); m.crystal('k','g',(0,12,0),(0,20,0),4,6,.45,.2,.5); return m
def hb(): m=base(); m.poly('pk','h',(0,10,0),U,V,[(x*1.9,y*1.9) for x,y in HEART],3.4,3); m.ell('wh','h2',(3.4,13.4,4.4),(1.7,2.2,1)); m.poly('go','b',(0,10,5),U,V,[(x*.7,y*.7) for x,y in BOLT],1.4,.6); return m
def glove(): m=base(); m.ell('re','g',(0,12,0),(7.6,7.4,6)); m.ell('re','t',(6.6,10,2),(2.8,4,3)); m.cap('wh','c',(0,2.4,0),(0,4.6,0),5.2,5.4); m.ell('go','c',(0,5.8,0),(6,1.2,6)); m.ell('wh','g',(-2.6,15,5),(1.6,1.6,2),None,0,mode=1); return m
def tuba(): m=base(y=ram(.14,1.1)); m.cap('bk','b',(0,1,0),(0,13,0),5,5); m.ell('y','b',(0,3,0),(9,4.6,9),None,0,mode=1); m.ell('gr','t',(0,17.4,0),(4.6,1.4,4.6)); m.cap('gr','t2',(0,18,0),(0,19,0),1.9); m.poly('wh','b',(0,8.6,5),U,V,[(x*.7,y*.7) for x,y in BOLT],30,.3,mode=1); return m
def wing(): m=base(); [m.blade('wh' if i%2 else 'gl',f'f{i%2}',(-7,4+i*2.6,0),(9-i*.8,6+i*3.4,1),3.4,1.4,side=(0,1,0)) for i in range(5)]; m.ell('go','j',(-7,9,1),(2.8,6.4,2.4)); return m
def mirror(): m=base(); m.at((0,10,0),(0,0,-24)); m.ell('go','r',(0,13,0),(7.4,8,2.2)); m.ell('gl','r',(0,13,1.6),(5.6,6.2,2),None,0,mode=1); m.cap('go','h',(0,5,0),(0,-3,0),1.8,2.2); m.poly('wh','r',(1.4,14.6,2),U,V,star(4,3.4,.25),20,.2,mode=1); return m
def book(): m=base(c=ram(.62,1.)); m.poly('c','b',(0,9,0),U,V,[(8,9.6),(-8,9.6),(-8,-9.6),(8,-9.6)],2.6,.8); m.poly('cr','p',(-.8,8.6,0),U,V,[(7.6,8.6),(-8.4,8.6),(-8.4,-8.6),(7.6,-8.6)],2,.4); m.poly('go','b',(6,9,0),U,V,[(1,9.6),(-1,9.6),(-1,-9.6),(1,-9.6)],30,.2,mode=1); m.poly('go','s',(0,10,2.6),U,V,star(5,4.6,.45),1,.5); return m
def ticket(): m=base(t=ram(.07,1.)); m.at((0,9,0),(0,0,-16)); m.poly('t','a',(0,9,0),U,V,[(10.4,5.6),(-10.4,5.6),(-10.4,1.6),(-8.6,0),(-10.4,-1.6),(-10.4,-5.6),(10.4,-5.6),(10.4,-1.6),(8.6,0),(10.4,1.6)],1.2,.5); m.poly('cr','a',(0,9,1),U,V,[(6.4,3.4),(-6.4,3.4),(-6.4,-3.4),(6.4,-3.4)],20,.2,mode=1); m.poly('go','s',(0,9,1.4),U,V,star(5,3,.45),.8,.4); return m
if __name__=='__main__':
    G='/home/claude/m3/game/assets/'; out={}
    B=[render(badge(i),'f',yaw=0,pitch=6,scale=1.0,W=80,H=160,lines=1.2) for i in range(6)]
    D=dict(xtree=render(xtree(),'f',yaw=0,pitch=14,scale=1.0,W=110,H=150,lines=1.4),gift0=render(gift(ram(.985,1.1),Go),'f',yaw=28,pitch=24,scale=.92,W=60,H=60,lines=1.2),gift1=render(gift(ram(.60,1.05),WH),'f',yaw=28,pitch=24,scale=.8,W=60,H=60,lines=1.2),gift2=render(gift(ram(.38,1.05),ram(.985,1.1)),'f',yaw=28,pitch=24,scale=.86,W=60,H=60,lines=1.2),pumpk=render(pumpk(),'f',yaw=20,pitch=14,scale=1.05,W=60,H=60,lines=1.2),egg0=render(egg(ram(.93,.8),Go),'f',yaw=20,pitch=10,scale=.9,W=60,H=60,lines=1.2),egg1=render(egg(ram(.55,.9),WH),'f',yaw=20,pitch=10,scale=.9,W=60,H=60,lines=1.2),egg2=render(egg(ram(.30,.9),ram(.93,.9)),'f',yaw=20,pitch=10,scale=.9,W=60,H=60,lines=1.2))
    S=np.zeros((150,700,4),np.uint8); x=0
    for i,b in enumerate(B): c=np.zeros((48,48,4),np.uint8); h,w=b.shape[:2]; assert h<=48 and w<=48,(h,w); c[(48-h)//2:(48-h)//2+h,(48-w)//2:(48-w)//2+w]=b; S[0:48,i*48:i*48+48]=c
    for k,o in D.items(): h,w=o.shape[:2]; S[50:50+h,x:x+w]=o; out[k]=[x,50,w,h]; x+=w+2
    Image.fromarray(S[:,:max(x,300)]).save(G+'deco.png'); json.dump(out,open('/home/claude/m3/src/deco.json','w'))
    # nové předměty na konec atlasu
    ks=[k for k in json.load(open('/home/claude/m3/src/items.json')) if k not in new_items()]; I=np.array(Image.open(G+'items.png')); O=new_items(); al=ks+list(O); J=np.zeros((24*((len(al)+9)//10),240,4),np.uint8); J[:min(I.shape[0],J.shape[0])]=I[:J.shape[0]]
    for k,f in O.items():
        i=R0(f(),{'darek':28}.get(k,8),{'darek':22}.get(k,8),{'darek':.86}.get(k,.98)); 
        if max(i.shape[:2])>24: print('velké',k,i.shape); i=i[:24,:24]
        j=al.index(k); J[j//10*24:j//10*24+24,j%10*24:j%10*24+24]=cell(i)
    Image.fromarray(J).save(G+'items.png'); json.dump(al,open('/home/claude/m3/src/items.json','w'))
    P=Image.new('RGB',(1300,760),(150,196,130)); q=Image.fromarray(S[:,:x]); P.paste(q.resize((q.width*2,q.height*2),0),(0,0),q.resize((q.width*2,q.height*2),0)); q=Image.fromarray(J[96:]); q=q.resize((q.width*4,q.height*4),0); P.paste(q,(0,320),q); P.save('/home/claude/m3/t/deco.png'); print(out,len(al))
