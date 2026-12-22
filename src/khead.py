"""Kimi – hlava od základu: šiba s klínovým čumákem, vztyčenýma ušima a oddělenou čelistí"""
from kit import *
def kmats(m):
    m.mat('kf',['#0a080e','#16121b','#252030','#393244','#575064','#8c8498'],t=(.19,.36,.58,.82,1.0))
    m.mat('kr',['#0e0b12','#1e1824','#322b3c','#4c4458','#706882','#a49cb4'],t=(.16,.32,.54,.80,.98))
    m.mat('kw',['#54484e','#9c8c90','#cfc2c2','#efe8e4','#fffcf8','#ffffff'],t=(.12,.26,.42,.58,.78),b=.13)
    m.mat('kt',['#4c1c0c','#8c3e16','#c06426','#e08e40','#f6b870','#ffdca4'],t=(.14,.28,.45,.64,.84))
    m.mat('kb',['#a8541c','#d07c34','#f0a858','#ffd090','#ffe4b4','#fff0d0'],t=(.10,.22,.36,.52,.74)); m.mat('sk',['#7c1c20','#a83434','#d05850','#ec8c78','#ffb8a4','#ffd8c8'],w=1.8)
    m.mat('kn',['#050408','#0c0a10','#17131c','#2c2634','#6c6478','#d8d4e4'],t=(.2,.4,.6,.78,.93),w=1.6)
    m.mat('ke',['#5c2428','#8c4040','#b86458','#dc9078','#f4b8a0','#ffdcc8'],w=1.2)
    m.mat('kl',['#0a0408','#14080e','#200c14','#30121c','#48202c','#603040'],w=1.3)
    m.mat('kg',['#200408','#3c0810','#5c0e18','#841c26','#ac3438','#d86058'],w=1.1)
def khead(m,c,s,lvl,open_,ear=1.,flare=0,v='f'):
    P=lambda x,y,z:(c[0]+x*s,c[1]+y*s,c[2]+z*s); r=lambda *a:tuple(q*s for q in a); G='head'; o=open_
    # lebka + čelo + líce
    m.ell('kf',G,P(0,0,0),r(13,12,13.4)); m.ell('kf',G,P(4,4.2,0),r(10,7.6,11.4),None,3*s)
    for z in(1,-1): m.ell('kf',G,P(1.5,-5,z*8.8),r(9.8,8.6,7.6),None,4*s)
    # horní čelist: klín, který se zužuje k čumáku
    m.cap('kf',G,P(9,-3.8,0),P(18.6,-6.0,0),6.2*s,4.2*s,3.4*s)
    # nadočnicové oblouky – sbíhají se dolů ke kořeni čumáku
    for z in(1,-1): m.cap('kf',G,P(12.6,1.6,z*2.4),P(10.2,5.6+lvl*.5,z*9.6),2.3*s,1.9*s,1.6*s)
    # pálení a bílá: líce, strany čumáku
    for z in(1,-1):
        m.ell('kt',G,P(3.6,-6.4,z*11.4),r(10.6,8.0,7.4),(0,0,16),0,mode=1); m.ell('kt',G,P(15.6,-6.6,z*5.4),r(9.0,3.9,3.9),(0,0,-6),0,mode=1)
        m.ell('kw',G,P(3.4,-10.2,z*11),r(10.2,7.2,7.6),(0,0,20),0,mode=1); m.ell('kw',G,P(16.6,-8.8,z*4.8),r(8.2,3.8,4.2),(0,0,-4),0,mode=1)
    m.ell('kw',G,P(21,-9.6,0),r(4.6,3.6,5.4),None,0,mode=1); m.ell('kw',G,P(6,-15,0),r(15,6,13),None,0,mode=1)
    m.ell('kn','nose',P(22.2,-4.3,0),r(2.4,2.2,3.0))
    # chřtán, dásně, spodní čelist
    J=lambda x,y,z:P(5+(x-5)*math.cos(o)+(y+10)*math.sin(o),-10-(x-5)*math.sin(o)+(y+10)*math.cos(o),z)
    m.ell('kg','maw',P(9.4,-9.6-o*4.4,0),r(8.4,2.4+o*5.2,4.4),(0,0,-o*26),0)
    m.cap('kw','jaw',J(3,-12.8,0),J(17,-12.9-lvl*.5,0),4.8*s,(3.3+lvl*.35)*s,1.5*s); m.ell('kt','jaw',J(3,-13.6,0),r(7,6,10),None,0,mode=1)
    m.ell('kl','jaw',J(11.4,-9.4,0),r(9,1.6,4.0),None,0,mode=1)
    for z in(1,-1): m.cap('kl',G,P(19.8,-9.8,z*2.2),P(8.6,-9.8,z*6.2),.8*s,.8*s,0)
    # uši: silné trojúhelníky, vztyčené a dopředu
    for z in(1,-1):
        g=f'er{z}'; tip=(-1.5-3*flare,8+10.6*ear,z*(8.4+2.6*flare))
        for dz,dx in((2.8,-.6),(13,-3)): m.cap('kr',g,P(dx,6.4,z*dz),P(*tip),3.1*s,.7*s,1.2*s)
        m.cap('kr',g,P(-3.6,6,z*8),P(tip[0]-.6,tip[1]-.6,tip[2]),4.2*s,.8*s,1.4*s)
        b=A(*P(1.8,7.4,z*8.2)); u=N(A(*P(tip[0]+.8,tip[1],tip[2]))-b); m.poly('ke',f'ei{z}',tuple(b),(-.30*z*z,0,z),tuple(u),[(-4.3*s,0),(4.3*s,0),(2.0*s,5.6*ear*s),(.2*s,8.6*ear*s),(-1.7*s,5.6*ear*s)],1.0*s,2*s)
        m.blade('kw',f'eh{z}',P(3.2,6.4,z*5.6),P(1.2,13.4,z*8.4),1.7*s,1.0*s,side=(0,.2,1),sharp=1.2)
    # chomáče na lících
    for z in(1,-1):
        for i,(x,y,l,a,mt) in enumerate(((-1,-2,6.4,-.15,'kf'),(-.6,-6.4,7.4,-.42,'kt'),(1,-10.4,7.6,-.75,'kw'),(4,-13.4,6.2,-1.15,'kw'))):
            q=A(*P(x,y,z*(13.2-i*.9))); d=N(A(-.62*math.cos(a),math.sin(a),z*.62*math.cos(a))); m.blade(mt,G,tuple(q-d*2*s),tuple(q+d*l*s*(1+.22*lvl)),3.3*s,1.8*s,side=(0,1,0),k=1.1*s,sharp=1.2)
    return P,J
def face(m,c,s,lvl,v='f',open_=None):
    o=(.16,.52,.86)[lvl] if open_ is None else open_
    P,J=khead(m,c,s,lvl,o,ear=(1.12,1.22,1.26)[lvl],flare=(.15,.35,.4)[lvl],v=v); G='head'
    # tečky nad očima (maro): kulaté -> šikmé -> plameny
    for z in(1,-1):
        if lvl==0: m.ell('kb',G,P(12.4,6.4,z*5.6),(2.6*s,1.5*s,2.3*s),(z*-24,0,0),0,mode=1)
        else: m.cap('kb',G,P(14,4.6,z*3.6),P(10.8,8.6+lvl,z*9),1.5*s,.6*s,0,mode=1)
    KA=dict(B='#f09a28',K='#0a060a',o='#d06a14',y='#ffc840',I='#ffffff',b='#7a3408'); KB=dict(B='#ff4a18',K='#0a060a',R='#c01818',o='#ff6a20',y='#ffd850',W='#fff6d0',r='#7a0c14')
    E=[(["......KK","...KKKKK",".KKKKoIK","KKboyyoK",".KKboobK","...KKKK."],["KK....","KKKK..","KIoKKK","KyybK.",".KKK.."]),
       (["........K",".....KKKK","..KKKKKoK","KKKRoyyRK",".KKKRyoK.","...KKKK.."],["K.....","KKKK..","KoRKKK","KyyRKK",".KRKK.",]),
       (["..........r.","........rRr.",".......KRoR.","....KKKKyoR.",".KKKKyWWyRK.","KKKRoyyoRK..","..KKRRRKK...","....KKK....."],[".r.....","rRK....","KoKKK..","KyWoKKK","KoyRKK.",".KRKK.."])][lvl]
    q=KA if lvl==0 else KB; m.stamp(P(12.6,.5,7.4),E[0],q); m.stamp(P(14.2,.9,-6.2),E[1],q)
    T=[["KKKKKKKKKKKK....","KWWKWKWKWWKWKKK.","KWWKKKKKWWKKKWKK","KwKKWKWKwKWKWWK.",".KWKWKWKKWKWKWK.","..KKKKKKKKKKKK.."],
       ["KKKKKKKKKKKKKKKKK..","KWWKWWKWWWKWKWKWKK.","KWWMWWMWWWMWMWMMK..","KWwMMMMMWWMMMMRMK..","KWMMRRRRWwMMRRMK...","KMMRTTTTWMRRRMWK...","KWMTTttTTTRRMWWK...","KWWMWTTWMWMWMWK....",".KWWWWWWWWWWKK.....","..KKKKKKKKKK......."],
       ["KKKKKKKKKKKKKKKKKK.","KWWKWWKWWWKWWKWKWKK","KWWMWWMWWWMWWMWMWMK","KWWMMWMWWWMMWMMMRK.","KWwMMMMMWWMMMMMRRK.","KWMMMRRMWwMMRRRMK..","KMMRRRRRWMRRRRMWK..","KMRRooooRRRooRMWK..","KMRooyyooooooMWK...","KWMoyFFyyyooRMWK...","KWWMoyyyyooMWWK....","KWWMWooooMWMWK.....",".KWWWMWWMWWWK......","..KKKKKKKKKK......."]][lvl]
    TC=dict(K='#0e060a',W='#ffffff',w='#d4c8cc',M='#2a060c',R='#7a141e',T='#d04050',t='#f48c88',o='#f05018',y='#ffb030',F='#fff4c0')
    m.stamp(P(23.6,-4.0,.4),[".KKKK..","KKHhKK.","KKhKKKK",".KKKnKK","..KKKK."],dict(K='#08060c',H='#d8d4e4',h='#6c6478',n='#2c2634'))
    # svraštělý čumák a čelo
    if lvl: m.stamp(P(16.4,-4.4,5.2),[[".aaa...","a...aa."],[".aaa....","a...aa..","..aaa...",".a...aa."]][lvl-1],dict(a='#94481a')); m.stamp(P(14.8,3.4,.6),[["K..K",".K.K"],["K...K",".K.K.",".K.K."]][lvl-1],dict(K='#0e0a12'))
    if lvl==2: m.stamp(P(9.6,9.6,.4),["..R..",".RoR.","RoyoR",".RyR.","..R.."],dict(R='#8c1420',o='#f05820',y='#ffd870'))
    # jizva přes oko
    if lvl: m.stamp(P(12.2,5.4,8.8),["s..","sS.",".S.",".Ss"],dict(s='#a83434',S='#f09080')); m.stamp(P(11.6,-5.0,9.6),["S..","Ss.",".S.",".sS","..s"],dict(s='#a83434',S='#f09080'))
    m.stamp(P(*((14.6,-11.6,3.4),(13.4,-14.4,3.2),(12.6,-16.4,3))[lvl]),T,TC)
    # pohled zezadu: koutek oka a zuby z boku
    m.stamp(P(9.2,1.8,9),[["KKKK",".KoyK"],["..KKK","KKoyK",".KRKK"],["..KRr","KKoyR",".KRRK"]][lvl],q,view='b')
    m.stamp(P(*((13,-11.4,4.6),(12.6,-13,4.6),(12.4,-14.4,4.6))[lvl]),[["KKKKKKK","KWKWKWW","KKWKWKW"],[".KKKKKKKK",".KWKWKWWK","..KMMMWWK","..KKWMWMW"],["KKKKKKKKK.","KWKWKWWKWK",".KMMMWWMWK",".KRRMMWMMK","..KRoRMMWK","..KKWRWMWK"]][lvl],TC,view='b')
    return P,J
if __name__=='__main__':
    import sys
    S=9; RY=float(sys.argv[1]) if len(sys.argv)>1 else -10; out=[]
    for lv,o,sc in((0,.16,1.14),(1,.52,1.22),(2,.86,1.30)):
        m=Mon(); kmats(m); m.at((0,40,0),(0,RY,8)); face(m,(0,40,0),sc,lv,v='f'); out.append(render(m,'f',scale=(1.08,1.02,.95)[lv],W=110,H=120,SS=6))
    H=max(q.shape[0] for q in out)+2; I=Image.new('RGB',(sum(q.shape[1]+3 for q in out)*S,H*S),(168,208,140)); x=0
    for i,q in enumerate(out): p=Image.fromarray(q); p=p.resize((p.width*S,p.height*S),0); I.paste(p,(x,(H-q.shape[0])*S),p); x+=(q.shape[1]+3)*S
    
    from PIL import ImageDraw
    d=ImageDraw.Draw(I); x=0
    for q in out:
        oy=H-q.shape[0]
        for k in range(0,q.shape[1],5): d.line((x+k*S,0,x+k*S,6 if k%10 else 14),fill=(200,0,0))
        for k in range(0,q.shape[0],5): d.line((x,(oy+k)*S,x+(6 if k%10 else 14),(oy+k)*S),fill=(200,0,0))
        x+=(q.shape[1]+3)*S
    I.save('h1.png'); print(I.size,[q.shape for q in out])
