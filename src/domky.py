"""Domky 4.7: komíny, květináče, břečťan, markýzy, prapory a velké znaky na arénách, léčebně a laboratoři"""
import numpy as np, json
from PIL import Image, ImageDraw
H=122
def hx(s): s=s.lstrip('#'); return tuple(int(s[i:i+2],16) for i in(0,2,4))+(255,)
def mix(a,b,k): return tuple(int(a[i]*(1-k)+b[i]*k) for i in range(3))+(255,)
OUT=hx('#3c2430')
def komin(P,x,s):
    """komín na pravém svahu střechy; x = levý kraj"""
    y0=1; w=11
    for i in range(w):
        yb=int(round(2+(x+i-P.ox-48)*.485))+9
        for y in range(y0+4,yb):
            c=['#c87858','#b06048','#8c4838'][0 if i<4 else 1 if i<8 else 2]
            if (y-y0)%4==3 or (i+((y-y0)//4%2)*3)%6==5: c='#7c4034'
            P.p(x+i,y,hx(c))
        P.p(x+i,yb,hx('#5c2c2c'))
    for y in range(y0+4,24):
        if y<int(2+(x-P.ox-48)*.485)+10: P.p(x-1,y,OUT)
        if y<int(2+(x+w-P.ox-48)*.485)+10: P.p(x+w,y,OUT)
    P.r(x-2,y0,w+4,5,OUT); P.r(x-1,y0+1,w+2,3,hx('#a89c98')); P.r(x-1,y0+1,w+2,1,hx('#d8ccc4')); P.r(x+w-2,y0+2,3,2,hx('#7c706c'))
    P.r(x+2,y0,w-4,1,hx('#2c2028'))
    if s==3: P.r(x-2,y0-1,w+4,3,hx('#f4f8ff')); P.r(x-1,y0+2,3,2,hx('#f4f8ff')); P.r(x+5,y0+2,4,1,hx('#c8dcf0')); P.r(x-2,y0-1,w+4,1,hx('#ffffff')); [P.p(x-2+i,y0-2,OUT) for i in range(w+4)]
KV=[(['#ff8cb8','#ffd84a','#ffffff'],'#4c9c40'),(['#f04848','#ffb040','#ff70a0'],'#3c8838'),(['#f08828','#e04c28','#f8c040'],'#8c7c30'),(['#d83040','#d83040','#ffffff'],'#2c6848')]
def kvetinac(P,x,s,w=27,seed=0):
    y=104; rs=np.random.RandomState(seed+s*7); F,L=KV[s]
    P.r(x-1,y-1,w+2,7,OUT); P.r(x,y,w,5,hx('#a86c3c')); P.r(x,y,w,1,hx('#d89c5c')); P.r(x,y+4,w,1,hx('#7c4828'))
    for i in range(0,w,2):
        h=rs.randint(1,4)
        for k in range(h): P.p(x+i,y-1-k,hx(L)); P.p(x+i+1,y-1-k,mix(hx(L),(255,255,220),.22))
    for i in range(1,w-1,4):
        c=hx(F[rs.randint(0,3)]); j=rs.randint(2,5); P.r(x+i,y-j,2,2,c); P.p(x+i,y-j,mix(c,(255,255,255),.5))
    if s==3: P.r(x+1,y-2,6,1,hx('#ffffff')); P.r(x+14,y-3,7,1,hx('#ffffff')); P.r(x,y,w,1,hx('#f4f8ff'))
def brectan(P,x,s,seed):
    rs=np.random.RandomState(seed); C=[['#2f7a38','#4c9c44','#7cc460'],['#276c30','#3f8c3c','#6cb450'],['#9c3428','#c85030','#f08c40'],['#4c5c50','#6c7c68','#f4f8ff']][s]
    for i in range(150 if s!=3 else 70):
        t=rs.rand()**.8; y=int(114-t*62); xx=int(x+rs.normal(0,3.2+2.4*(1-abs(t-.5))));  yy=y
        if t>.62: xx=int(x+(t-.62)*46+rs.normal(0,3)); yy=int(76-(t-.62)*30+rs.normal(0,2.4))
        c=C[0 if rs.rand()<.3 else 1 if rs.rand()<.6 else 2]
        if not P.a(xx,yy): continue
        P.r(xx,yy,3,2,hx(C[0])); P.r(xx,yy,2,2,hx(c)); P.p(xx,yy,mix(hx(c),(255,255,230),.25))
def markyza(P,x,w,c,s,y=80):
    a=hx(c); b=hx('#fff6e4'); n=w//5
    for i in range(w):
        q=a if (i//5)%2==0 else b
        for k in range(8): P.p(x+i,y+k,mix(q,(255,255,255),.25) if k==0 else mix(q,(40,20,40),.16*(k>5)))
        if i%5 in(1,2,3): P.p(x+i,y+8,mix(q,(40,20,40),.2))
        P.p(x+i,y+8 if i%5 in(0,4) else y+9,OUT); P.p(x+i,y-1,OUT)
        P.p(x+i,y+10,(30,16,24,90) if P.a(x+i,y+10) else (0,0,0,0),1)
    for k in range(-1,9): P.p(x-1,y+k,OUT); P.p(x+w,y+k,OUT)
    if s==3: P.r(x,y-1,w,2,hx('#f4f8ff')); P.r(x+3,y+1,6,1,hx('#ffffff')); P.r(x+17,y+1,8,1,hx('#ffffff'))
def prapor(P,x,y,c,h=26,w=9):
    a=hx(c); P.r(x-2,y-2,w+4,3,OUT); P.r(x-1,y-1,w+2,1,hx('#f0c860'))
    for i in range(w):
        d=h-abs(i-w//2)*0+(-(3-abs(i-w//2)) if abs(i-w//2)<3 else 0)
        for k in range(1,d): P.p(x+i,y+k,mix(a,(255,255,255),.3) if i<2 else mix(a,(20,10,40),.25) if i>w-3 else a)
        P.p(x+i,y+d,OUT)
    for k in range(1,h): P.p(x-1,y+k,OUT); P.p(x+w,y+k,OUT)
    P.r(x+2,y+5,w-4,1,hx('#fff0c0')); P.r(x+3,y+7,w-6,6,hx('#fff0c0')); P.r(x+2,y+8,w-4,3,hx('#fff0c0')); P.r(x+2,y+14,w-4,1,hx('#fff0c0'))
def deska(P,cx,cy,rad,ring,face):
    for y in range(-rad-2,rad+3):
        for x in range(-rad-2,rad+3):
            d=(x*x+y*y)**.5
            if d<=rad+1.6: 
                q=OUT if d>rad+.5 else ring if d>rad-2.6 else hx('#5c3820') if d>rad-3.6 else face
                if rad-2.6<d<=rad+.5: q=mix(ring,(255,255,255),.45) if x+y<-rad*.5 else mix(ring,(80,30,0),.35) if x+y>rad*.6 else ring
                elif d<=rad-3.6: q=mix(face,(255,255,255),.18) if x+y<-rad*.35 else mix(face,(10,0,30),.18) if x+y>rad*.7 else face
                P.p(cx+x,cy+y,q)
def srdce(P,cx,cy):
    M=[' ooo  ooo ','oRRRooRRRo','oRWRRRRRRo','oWRRRRRRRo','oRRRRRRRRo',' oRRRRRRo ','  oRRRRo  ','   oRRo   ','    oo    ']
    for j,l in enumerate(M):
        for i,ch in enumerate(l):
            c={'o':hx('#8c1c34'),'R':hx('#f04860'),'W':hx('#ffc8d0')}.get(ch)
            if c: P.r(cx-15+i*3,cy-12+j*3,3,3,c)
def banka(P,cx,cy):
    d=ImageDraw.Draw(P.im); o=P.y0
    d.polygon([(cx-3,o+cy-14),(cx+3,o+cy-14),(cx+3,o+cy-4),(cx+12,o+cy+11),(cx+9,o+cy+14),(cx-9,o+cy+14),(cx-12,o+cy+11),(cx-3,o+cy-4)],fill=hx('#e8f8ff'),outline=hx('#28486c'))
    d.polygon([(cx-6,o+cy+3),(cx+6,o+cy+3),(cx+10,o+cy+11),(cx+8,o+cy+13),(cx-8,o+cy+13),(cx-10,o+cy+11)],fill=hx('#38c8a0')); d.line([(cx-6,o+cy+3),(cx+6,o+cy+3)],fill=hx('#a0f8d8')); P.r(cx-5,cy-16,11,3,hx('#28486c')); P.r(cx-4,cy-15,9,1,hx('#a8d0e8')); P.r(cx-2,cy+7,2,2,hx('#c8ffe8')); P.r(cx+3,cy+9,2,2,hx('#c8ffe8')); P.r(cx-2,cy-11,1,7,hx('#ffffff'))
def pohar(P,cx,cy):
    d=ImageDraw.Draw(P.im); o=P.y0; G=hx('#f8c840')
    d.arc([cx-15,o+cy-12,cx-4,o+cy+1],90,270,fill=hx('#b87818'),width=2); d.arc([cx+4,o+cy-12,cx+15,o+cy+1],270,90,fill=hx('#b87818'),width=2)
    d.polygon([(cx-9,o+cy-14),(cx+9,o+cy-14),(cx+7,o+cy-1),(cx+2,o+cy+4),(cx+2,o+cy+8),(cx+7,o+cy+12),(cx-7,o+cy+12),(cx-2,o+cy+8),(cx-2,o+cy+4),(cx-7,o+cy-1)],fill=G,outline=hx('#7c4c10')); P.r(cx-7,cy-12,3,9,hx('#fff0b0')); P.r(cx+4,cy-12,3,8,hx('#d89820')); P.r(cx-9,cy-15,19,2,hx('#ffe890'))
class Pl:
    def __init__(s,im,x0,y0,ox=0): s.im=im; s.px=im.load(); s.x0=x0; s.y0=y0; s.ox=ox
    def p(s,x,y,c,al=0):
        X,Y=int(x)+s.x0,int(y)+s.y0
        if not(0<=y<H-2 and 0<=X<s.im.width): return
        if al:
            q=s.px[X,Y]
            if q[3]>200: s.px[X,Y]=mix(q,c,c[3]/255)
            return
        s.px[X,Y]=c
    def r(s,x,y,w,h,c):
        for j in range(h):
            for i in range(w): s.p(x+i,y+j,c)
    def a(s,x,y): return 0<=y<H-4 and 0<=x+s.x0<s.im.width and s.px[int(x)+s.x0,int(y)+s.y0][3]>200
def barvy(im,x0,y0,xs,ys):
    from collections import Counter
    C=Counter(im.getpixel((x0+x,y0+y)) for x in xs for y in ys); return C
AR={'gym':(0,'#8858b8'),'gym2':(1,'#30a8b0'),'gym3':(2,'#4848b0'),'gym4':(3,'#3ca848'),'gym5':(4,'#d04828'),'gym6':(5,'#7c3cc0'),'kolo':(6,'#e0a820'),'center':(7,'#e04848'),'lab':(8,'#3c80c8')}
def uprav(im,AT,deco):
    """im: celý atlas objektů (4 řádky), AT: slovník pozic"""
    im=im.copy()
    for s in range(4):
        hs=AT['house']; h0=im.crop((hs[0],s*H,hs[0]+101,s*H+118))
        # zmizí malé cedulky: vzor střechy z obyčejného domku, barvy podle okolí
        for k,(b,col) in AR.items():
            a=AT[k]
            for ox in(0,95):
                mp={}
                for y in range(6,50):
                    for x in range(20,76):
                        if 36<=x<=58 and 24<=y<=42: continue
                        A=h0.getpixel((x,y)); B=im.getpixel((a[0]+ox+x,s*H+y))
                        if A[3]>200 and B[3]>200: mp.setdefault(A,{}); mp[A][B]=mp[A].get(B,0)+1
                for y in range(24,43):
                    for x in range(36,59):
                        A=h0.getpixel((x,y))
                        if A in mp: im.putpixel((a[0]+ox+x,s*H+y),max(mp[A].items(),key=lambda q:q[1])[0])
                        else:
                            n=min(mp,key=lambda q:sum((q[i]-A[i])**2 for i in range(3))); im.putpixel((a[0]+ox+x,s*H+y),max(mp[n].items(),key=lambda q:q[1])[0])
        for i,k in enumerate(('house','house2','house_b','house_y','house_p')):
            a=AT[k]; P=Pl(im,a[0],s*H); komin(P,68,s); kvetinac(P,60,s,seed=i*3)
            if k in('house2','house_p'): brectan(P,8,s,i+3)
            if k in('house_b','house_y'): brectan(P,91,s,i+9) if 0 else None
            dv={'house2':'#4c9058','house_b':'#4878b8','house_y':'#b84838','house_p':'#8458a0'}.get(k)
            if dv:
                D=hx(dv)
                for y in range(85,116):
                    for x in range(28,52):
                        q=im.getpixel((a[0]+x,s*H+y))
                        if q[3]>200 and q[0]>q[2]+30 and 30<=x<=49 and y>=87: l=(q[0]*.4+q[1]*.45+q[2]*.15)/120; im.putpixel((a[0]+x,s*H+y),tuple(min(255,int(D[j]*l)) for j in range(3))+(255,))
        for k,(b,col) in AR.items():
            a=AT[k]; P=Pl(im,a[0],s*H); markyza(P,25,30,col,s)
            for n,x in enumerate((61,121,156)): kvetinac(P,x-1,s,seed=b*5+n)
            if b<7:
                prapor(P,89,82,col); prapor(P,184,82,col)
            else: P2=Pl(im,a[0],s*H,95); komin(P2,95+68,s)
            cx,cy=97,40
            if b<6:
                deska(P,cx,cy,24,hx('#e8b048'),mix(hx(col),(20,10,40),.62)); q=deco.crop((b*48,0,b*48+48,48)); bb=q.getbbox(); q=q.crop(bb); im.alpha_composite(q,(a[0]+cx-q.width//2,s*H+cy-q.height//2+(1 if b!=3 else 2)))
            elif b==6: deska(P,cx,cy,22,hx('#e8b048'),hx('#8c2840')); P.y0=s*H; Pp=Pl(im,a[0],s*H); im2=Image.new('RGBA',im.size); Q=Pl(im2,0,0); pohar(Q,60,60); c=im2.crop((40,40,82,80)); im.alpha_composite(c,(a[0]+cx-20,s*H+cy-19))
            elif b==7: deska(P,cx,cy,22,hx('#e8b048'),hx('#fff8ec')); srdce(P,cx,cy)
            else:
                deska(P,cx,cy,22,hx('#e8b048'),hx('#1c4878')); im2=Image.new('RGBA',(120,120)); Q=Pl(im2,0,0); banka(Q,60,60); im.alpha_composite(im2.crop((40,40,82,80)),(a[0]+cx-20,s*H+cy-20))
            if s==3:
                for i in range(-15,16):
                    y=int(cy-(24.5**2-i*i)**.5)-1; h=2+(i*7%5==0)+(abs(i)<9)
                    P.r(cx+i,y,1,h,hx('#f4f8ff')); P.p(cx+i,y+h,hx('#c8dcf0'))
    return im
if __name__=='__main__':
    w=json.load(open('game/world.json')); w3=json.load(open('game/world3.json')); w2=json.load(open('game/world2.json')); A={**w['atlas'],**w2['atlas'],**w3['atlas']}
    im=uprav(Image.open('src/zem/objects.png').convert('RGBA'),A,Image.open('game/assets/deco.png').convert('RGBA'))
    S=Image.new('RGBA',(1500,1010),(120,170,120,255)); x=y=0
    for n,k in enumerate(['house','house2','house_b','house_y','house_p','gym','gym2','gym3','gym4','gym5','gym6','kolo','center','lab']):
        a=A[k]; s=[0,1,2,3][n%4] if n<5 else [0,3,1,2][n%4]; c=im.crop((a[0],s*122,a[0]+a[2],s*122+118)); c=c.resize((c.width*2,c.height*2),0)
        if x+c.width>1500: x=0; y+=245
        S.alpha_composite(c,(x,y)); x+=c.width+10
    S.save('t/bud3.png')
