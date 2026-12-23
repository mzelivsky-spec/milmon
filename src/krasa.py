"""Krása krajiny (verze 4.7): květiny, houby, listí, lekníny, mušle, kameny, záhony u domů, nové skály a dva nové stromy.
Čte čisté podklady src/zem/*.png (kopie z verze 4.6) a mapy z game/world*.json, píše game/assets. Kolize se nemění."""
import sys
import numpy as np,json,cv2,sys
from PIL import Image
from scipy import ndimage as ndi
T=28
def hx(s): return tuple(int(s[i:i+2],16) for i in(1,3,5))
def vnoise(h,w,c,seed):
    r=np.random.RandomState(seed).rand(h//c+3,w//c+3).astype(np.float32); return cv2.resize(r,None,fx=c,fy=c,interpolation=cv2.INTER_CUBIC)[:h,:w]*2-1
def sd(grid,ch,margin,rough,seed):
    a=np.array([[c in ch for c in r] for r in grid],np.uint8); p=np.kron(a,np.ones((T,T),np.uint8)).astype(np.float32); p=cv2.GaussianBlur(p,(0,0),7); b=p>.5
    d=ndi.distance_transform_edt(b)-ndi.distance_transform_edt(~b); return d-margin+rough*(vnoise(*d.shape,5,seed)*.8+vnoise(*d.shape,9,seed+1)*.7)
class Kr:
    """kreslení po pixelech s ořezem a maskou, kam se smí"""
    def __init__(s,o,ok): s.o=o; s.ok=ok; s.H,s.W=o.shape[:2]
    def p(s,x,y,c,a=1.):
        x,y=int(x),int(y)
        if 0<=x<s.W and 0<=y<s.H and s.ok[y,x]: s.o[y,x]=c if a>=1 else (s.o[y,x]*(1-a)+np.array(c)*a).astype(np.uint8)
    def sh(s,x,y,f=.80):
        x,y=int(x),int(y)
        if 0<=x<s.W and 0<=y<s.H and s.ok[y,x]: s.o[y,x]=(s.o[y,x]*f).astype(np.uint8)
    def art(s,x,y,rows,C):
        for j,r in enumerate(rows):
            for i,ch in enumerate(r):
                if ch in C: s.p(x+i,y+j,C[ch])
                elif ch=='_': s.sh(x+i,y+j)
H_=hx
KV={0:[('#fff6fb','#ffd64a'),('#ff9cc4','#fff0a0'),('#ffe45c','#f0962c'),('#c8a4ff','#fff0a8'),('#ff7a8c','#ffe890')],1:[('#ffffff','#ffc63c'),('#ff6a5c','#ffe070'),('#ffd83c','#c8641c'),('#6ea8ff','#fff4b0'),('#ff9ad0','#fff0a0')],2:[('#e86a2c','#ffd860'),('#c8503c','#f8c860'),('#f4d04c','#8c4418'),('#b46ac8','#ffe08c')],3:[('#ffffff','#a8d0f4')]}
G={0:('#5a9a50','#86c46c'),1:('#3f8a3c','#74b850'),2:('#9a6a28','#d8a044'),3:('#8fb0c8','#c4dcec')}
def kvet(k,x,y,c,cc,g,big=0):
    c,cc=hx(c),hx(cc); d=tuple(int(v*.80) for v in c); gd,gl=hx(g[0]),hx(g[1]); k.p(x,y+2,gd); k.p(x,y+3,gd); k.p(x+1,y+3,gl); k.sh(x-1,y+4); k.sh(x,y+4); k.sh(x+1,y+4)
    for a,b in((0,-1),(-1,0),(1,0)): k.p(x+a,y+b,c)
    k.p(x,y+1,d); k.p(x,y,cc)
    if big: [k.p(x+a,y+b,c if b<0 else d) for a,b in((-1,-1),(1,-1),(-1,1),(1,1))]
def tulip(k,x,y,c,g):
    c=hx(c); l=tuple(min(255,int(v*1.0+40)) for v in c); d=tuple(int(v*.74) for v in c); gd,gl=hx(g[0]),hx(g[1])
    k.p(x-1,y-2,l); k.p(x+1,y-2,c); [k.p(x+i,y-1,(l,c,d)[i+1]) for i in(-1,0,1)]; [k.p(x+i,y,(c,c,d)[i+1]) for i in(-1,0,1)]; k.p(x,y+1,d); k.p(x,y+2,gd); k.p(x,y+3,gd); k.p(x-1,y+3,gl); k.p(x+1,y+2,gl); k.sh(x,y+4); k.sh(x+1,y+4)
def klas(k,x,y,c,g):
    c=hx(c); l=tuple(min(255,int(v+44)) for v in c); gd,gl=hx(g[0]),hx(g[1]); k.p(x,y-4,l); k.p(x,y-3,c); k.p(x+1,y-3,c); k.p(x-1,y-2,l); k.p(x,y-2,c); k.p(x,y-1,c); k.p(x+1,y-1,c); k.p(x-1,y,l); k.p(x,y,c); k.p(x,y+1,gd); k.p(x,y+2,gd); k.p(x-1,y+2,gl); k.p(x+1,y+1,gl); k.sh(x,y+3); k.sh(x+1,y+3)
def trs(k,x,y,g,r):
    gd,gl=hx(g[0]),hx(g[1]); n=r.randint(3,6)
    for i in range(n): h=r.randint(3,6); dx=(i-(n-1)/2)*1.7; [k.p(x+dx+dx*.22*q/2,y-q,gl if q>h-3 else gd) for q in range(h)]
    [k.sh(x+i-n//2,y+1) for i in range(n+1)]
HOUBA=(["..rrr..",".rwrrr.","rrrrwrr","rwrrrrd",".dbbbd.","..bbs..","..bbs..","_.bbs_."],dict(r=hx('#d8402c'),w=hx('#fff4e4'),d=hx('#9c2420'),b=hx('#f6e6c4'),s=hx('#d0b48c')))
HOUB2=([".hhh.","hhhhd","dhhdd",".bb..",".bb._"],dict(h=hx('#c08048'),d=hx('#8c5428'),b=hx('#f4e0bc')))
KAM=([".lll..","llmmd.","lmmmdd","mmmddd","_dddd_"],dict(l=hx('#c8c4bc'),m=hx('#a09c98'),d=hx('#74707c')))
KAM2=([".lm.","lmmd","mdd_"],dict(l=hx('#c8c4bc'),m=hx('#a09c98'),d=hx('#74707c')))
LEKN=(["..ggggg..",".gllllgg.","gllllggd.","glllgg...",".gggggdd.","..ddddd.."],dict(g=hx('#3f9a54'),l=hx('#7cc868'),d=hx('#256c50')))
LEKK=([".p.p.","pwpwp",".wyw.","..p.."],dict(p=hx('#f088b8'),w=hx('#ffd4e8'),y=hx('#ffe070')))
MUS=([".www.","wpwpw","wpwpw",".www.","..d.."],dict(w=hx('#fff4ea'),p=hx('#f0a898'),d=hx('#c88470')))
HVEZ=(["...r...","...r...","rrryrrr",".ryyyr.","..rrr..",".rr.rr."],dict(r=hx('#f07848'),y=hx('#ffb070')))
RASA=(["g..g..","gg.g.g",".g.ggg",".gggg.","..gg.."],dict(g=hx('#4c8c50')))
VETEV=([".b.......","bbbbbbb..",".ddddbbbb","...b..dd."],dict(b=hx('#a4744c'),d=hx('#74502e')))
SKM=(["....lll.....","..llmmmd....",".llmmmmdd.ll","lmmmmmdddlmd","mmmmmddddmmd","wmmddddddddw",".wwwwwwwwww."],dict(l=hx('#c4c8d0'),m=hx('#8c94a4'),d=hx('#5c6478'),w=hx('#e8f8ff')))
KRY=(["..w...","..wl..",".wlm..",".wlmc.","wlmmcl","wlmccm",".mmcd."],dict(w=hx('#f4fcff'),l=hx('#a4e4f8'),m=hx('#58b4e8'),c=hx('#3c80cc'),d=hx('#2c4c94')))
def listi(k,x,y,r,s=2):
    C=[hx(c) for c in('#e8702c','#d4482c','#f4b03c','#b45c24','#c89030')]
    for _ in range(r.randint(7,16)): a,q=r.uniform(0,6.28),abs(r.normal(0,1)); X,Y=x+q*6*np.cos(a),y+q*3*np.sin(a); c=C[r.randint(5)]; k.p(X,Y,c); k.p(X+1,Y,c); k.p(X+r.randint(0,2),Y+1,tuple(int(v*.72) for v in c))
def zavej(k,x,y,r):
    w=r.randint(8,17); h=r.randint(3,5)
    for j in range(-h,h+1):
        for i in range(-w,w+1):
            q=(i/w)**2+(j/h)**2
            if q<1: k.p(x+i,y+j,(255,255,255) if j<h*.25-abs(i)*.06 else (222,234,246) if j<h*.7 else (196,214,234))
def stopy(k,x,y,r):
    dx=r.choice([-1,1])
    for i in range(r.randint(4,7)): X,Y=x+i*7*dx,y+(i%2)*4+i; [k.p(X+a,Y+b,(204,220,238)) for a in(0,1,2) for b in(0,1)]; k.p(X,Y+2,(255,255,255)); k.p(X+1,Y+2,(255,255,255))
# ---------------------------------------------------------------- skály
def skala(o,grid,s,PALR):
    H,W=len(grid),len(grid[0]); PH,PW=H*T,W*T; d=sd(grid,'R',1.0,1.2,23); R=d>-1.2
    if not (d>0).any(): return o
    a=np.array([[c=='R' for c in r] for r in grid]); lim=np.zeros((PH,PW))
    for x in range(W):
        for y in range(H):
            if a[y,x] and (y==H-1 or not a[y+1,x] or (y>=2 and a[y-1,x] and a[y-2,x] and (y+2<H and not a[y+2,x]))): lim[y*T:(y+1)*T,x*T:(x+1)*T]=1
    lim=cv2.GaussianBlur(lim.astype(np.float32),(0,0),3)>.5; face=R&lim; up=R&~lim
    # výška od horní hrany stěny
    v=np.zeros((PH,PW),np.float32)
    for y in range(1,PH): v[y]=np.where(face[y],np.where(face[y-1],v[y-1]+1,0),0)
    # balvany: Voronoi protažené svisle
    gw,gh=17,15; r=np.random.RandomState(8); J=r.uniform(.12,.88,(PH//gh+4,PW//gw+4,2)); tn=r.rand(PH//gh+4,PW//gw+4); yy,xx=np.mgrid[:PH,:PW].astype(np.float32); xx+=vnoise(PH,PW,9,91)*2.2; yy=yy+vnoise(PH,PW,9,92)*2.2
    gi,gj=np.floor(yy/gh).astype(int),np.floor(xx/gw).astype(int); f1=np.full((PH,PW),1e9); f2=f1.copy(); id_=np.zeros((PH,PW)); cx=np.zeros((PH,PW)); cy=cx.copy()
    for b in(-1,0,1):
        for c in(-1,0,1):
            A,B=(gi+b).clip(0,J.shape[0]-1),(gj+c).clip(0,J.shape[1]-1); py=(gi+b+J[A,B,0])*gh; px=(gj+c+J[A,B,1])*gw; q=np.hypot((xx-px)/gw,(yy-py)/gh*.92); n=q<f1; f2=np.where(n,f1,np.minimum(f2,q)); id_=np.where(n,tn[A,B],id_); cx=np.where(n,(xx-px)/gw,cx); cy=np.where(n,(yy-py)/gh,cy); f1=np.where(n,q,f1)
    C=[np.array(hx(c),np.float32) for c in PALR]; lv=2.05-cx*1.25-cy*1.75+(id_-.5)*1.3-v/52*.95+vnoise(PH,PW,4,93)*.22; lv=np.where(f2-f1<.13,-.3,np.where((f2-f1<.24)&(cy+cx*.6<-.12),lv+.9,lv)); L=np.clip(np.round(lv),0,5).astype(int); col=np.stack(C)[L]
    o=o.copy(); o[face]=col[face].astype(np.uint8)
    # náhorní plošina: klidná plocha s pár skvrnami, kamínky a prasklinami
    big=vnoise(PH,PW,34,94)+vnoise(PH,PW,11,95)*.3
    if s==3: U=[(240,246,252),(250,253,255),(226,236,247)]
    else: b=C[4]; U=[tuple(b*1.0),tuple((b*1.06).clip(0,255)),tuple(b*.93)]
    o[up]=U[0]; o[up&(big>.42)]=U[1]; o[up&(big<-.46)]=U[2]
    rk=np.random.RandomState(6); ys,xs=np.where(up&(d>9)); k=Kr(o,up&(d>3))
    for _ in range(len(ys)//2600):
        i=rk.randint(len(ys)); x,y=xs[i],ys[i]; t=rk.rand()
        if t<.30: k.art(x,y,*KAM)
        elif t<.55: k.art(x,y,*KAM2)
        elif t<.8:
            X,Y=x,y; cr=tuple(np.array(U[2])*(.80 if s!=3 else .90))
            for _ in range(rk.randint(6,14)): k.p(X,Y,cr); X+=rk.randint(-1,3); Y+=rk.randint(-1,2)
        elif s==3: zavej(k,x,y,rk)
        else: trs(k,x,y,G[s],rk)
    # hrany: světlý lem nahoře, tmavá linka, převis (tráva nebo sníh) přes stěnu
    dk=C[0]*.62; ed=R&(d<=.9); o[ed]=dk.astype(np.uint8); rim=up&~np.roll(up,3,0)&~ed; o[rim]=np.clip(np.array(U[1])*1.05,0,255).astype(np.uint8)
    lip=2+np.abs(vnoise(PH,PW,5,96))*(6 if s==3 else 3.4); z=face&(v<=lip)&(np.roll(up,1,0)|(v>0)); fromup=np.zeros_like(face)
    for y in range(1,PH): fromup[y]=face[y]&(up[y-1]|fromup[y-1])
    z&=fromup; o[z]=np.array(U[0]).astype(np.uint8); z2=face&fromup&(v>lip)&(v<=lip+1.6); o[z2]=(np.array(U[2])*(.80 if s!=3 else .86)).astype(np.uint8); z3=face&fromup&(v>lip+1.6)&(v<=lip+4); o[z3]=(o[z3]*.80).astype(np.uint8)
    bot=face&~np.roll(face,-3,0)&~ed; o[bot]=(o[bot]*.72).astype(np.uint8)
    sh=(~R)&(np.roll(R,3,0)|np.roll(R,6,0))&np.roll(face|ed,6,0); o[sh]=(o[sh]*(.80 if s!=3 else .88)).astype(np.uint8)
    return o
# ---------------------------------------------------------------- květena
def flora(o,W,s,kraj):
    g=W['grid']; H,Wd=len(g),len(g[0]); PH,PW=H*T,Wd*T; o=o.copy(); r=np.random.RandomState(40+kraj*7); gc=lambda x,y:g[y][x] if 0<=x<Wd and 0<=y<H else '#'
    trav=np.kron(np.array([[c in '.FnTBbSfgLMyoclk' for c in q] for q in g],np.uint8),np.ones((T,T),np.uint8)); K=Kr(o,trav>0); V=Kr(o,np.kron(np.array([[c=='w' for c in q] for q in g],np.uint8),np.ones((T,T),np.uint8))>0); Pk=Kr(o,np.ones((PH,PW),bool))
    n1=vnoise(H*4,Wd*4,9,50+kraj); n2=vnoise(H*4,Wd*4,13,70+kraj); zone=lambda x,y:'sopka' if kraj==3 and x>=38 and y<31 else 'boure' if kraj==3 and x>=38 else 'prales' if kraj==3 and y<31 else 'hory' if kraj==2 else ''
    bed=set()
    # záhony pod okny domů
    for b in W['buildings']:
        if b['img'] in('cave','light','boat','obs','gate','rockb','kolo') or b.get('w',4)<4: continue
        y=b['y']+b['h']; dv={int(k.split(',')[0]) for k in W['doors'] if int(k.split(',')[1])==y-1}
        for x in range(b['x'],b['x']+b['w']):
            if gc(x,y)!='.' or x in dv: continue
            bed.add((x,y)); X,Y=x*T,y*T+1; last=gc(x+1,y)!='.' or (x+1) in dv or x+1>=b['x']+b['w']; first=(x-1,y) not in bed
            for j in range(9):
                for i in range(1 if first else 0,27 if last else 28): K.p(X+i,Y+j,hx('#6c4a34') if 1<j<7 else hx('#8c6444') if j<=1 else hx('#54382c')) if s!=3 else K.p(X+i,Y+j,(236,243,250) if j<4 else (206,222,238))
                
            for q in range(4):
                fx=X+4+q*7; c=KV[s][(x+q+b['x'])%len(KV[s])] if s!=3 else None
                if s==3:
                    if (q+x)%2: continue
                    [K.p(fx+a_,Y+b_,hx('#4f7a5c')) for a_,b_ in((-2,2),(-1,1),(0,0),(1,1),(2,2),(0,2),(-1,3),(1,3))]; K.p(fx,Y+1,hx('#d8404c')); K.p(fx+1,Y+2,hx('#e8606c')); K.p(fx-1,Y-1,(255,255,255)); K.p(fx,Y-1,(255,255,255))
                elif (x+b['y'])%2: tulip(K,fx,Y+2,c[0],G[s])
                else: kvet(K,fx,Y+2,c[0],c[1],G[s],1)
    for y in range(1,H-1):
        for x in range(1,Wd-1):
            c=g[y][x]; X,Y=x*T,y*T; z=zone(x,y); a,b_=n1[y*4+1,x*4+1],n2[y*4+1,x*4+1]; t=r.rand(); near='#' in gc(x-1,y)+gc(x+1,y)+gc(x,y-1)+gc(x,y+1)
            if c in '.L' and (x,y) not in bed:
                rx=lambda m=3:X+r.randint(m,T-m); ry=lambda m=5:Y+r.randint(m+2,T-m)
                if c=='L': 
                    continue
                if z=='sopka':
                    if t<.16: K.art(rx(6),ry(6),*(KAM if r.rand()<.4 else KAM2))
                    elif t<.27 and s!=3:
                        px,py=rx(8),ry(8)
                        for _ in range(r.randint(7,15)): K.p(px,py,hx('#ff9c34')); K.p(px,py+1,hx('#c43c18')); px+=r.randint(-1,3); py+=r.randint(-1,2)
                    elif t<.36: trs(K,rx(),ry(),('#8c5c3c','#c08c54'),r)
                    continue
                if z=='boure':
                    if t<.13: K.art(rx(6),ry(8),*KRY)
                    elif t<.40 and a>-.1: [klas(K,rx(),ry(),('#b48cff','#7ce0f0','#e8a8ff')[r.randint(3)],('#4c4470','#8478b0')) for _ in range(r.randint(2,5))]
                    elif t<.52: K.art(rx(6),ry(6),*KAM2)
                    elif t<.62: trs(K,rx(),ry(),('#4c4470','#8c80b8'),r)
                    continue
                if s==3:
                    if t<.12: zavej(K,rx(9),ry(8),r)
                    elif t<.17: stopy(K,rx(4),ry(6),r)
                    elif t<.22: K.art(rx(6),ry(6),*KAM2)
                    elif t<.29: trs(K,rx(),ry(),G[3],r)
                    elif t<.31 and kraj==2: K.art(rx(6),ry(8),*KRY)
                    elif t<.34: px,py=rx(),ry(); [K.p(px+i,py-j,hx('#7a5a48')) for i,j in((0,0),(0,1),(1,2),(1,3),(-1,2),(2,4))]; [K.p(px+i,py-j,hx('#e04c50')) for i,j in((1,4),(-1,3),(3,4),(2,2))]
                    continue
                if s==2:
                    if t<.20: listi(K,rx(6),ry(6),r)
                    elif t<.25: K.art(rx(6),ry(8),*HOUBA)
                    elif t<.29: K.art(rx(6),ry(6),*HOUB2); K.art(rx(6),ry(6),*HOUB2)
                if a>.18:   # květinová louka
                    c0,c1=KV[s][int((b_+1)*2.49)%len(KV[s])]; n=r.randint(2,6) if a<.45 else r.randint(4,9)
                    for _ in range(n):
                        u=r.rand(); cc=(c0,c1) if u<.72 else KV[s][r.randint(len(KV[s]))]; kvet(K,rx(),ry(4),*cc,G[s],int(u<.25))
                    if r.rand()<.35: trs(K,rx(),ry(),G[s],r)
                elif a<-.40 and s<2: [klas(K,rx(),ry(),('#8c9cff','#b48cff')[r.randint(2)] if s==0 else ('#7c8cff','#ff8cb4')[r.randint(2)],G[s]) for _ in range(r.randint(2,6))] if t<.55 else None
                elif t<.10: K.art(rx(6),ry(6),*(KAM if r.rand()<.35 else KAM2))
                elif t<.34: trs(K,rx(),ry(),G[s],r)
                elif t<.42: c0,c1=KV[s][r.randint(len(KV[s]))]; [kvet(K,rx(),ry(4),c0,c1,G[s]) for _ in range(r.randint(1,4))]
                elif t<.45 and s==1 and z!='hory': K.art(rx(6),ry(6),*HOUB2)
                elif t<.50 and z=='prales': [klas(K,rx(),ry(),'#ff7c5c',G[s]) for _ in range(4)]
            elif c=='s':
                rx=lambda m=5:X+r.randint(m,T-m-3); ry=lambda m=5:Y+r.randint(m,T-m-2)
                if s==3:
                    if (q+x)%2: continue
                    if t<.06: Pk.art(rx(),ry(),*KAM2)
                elif t<.055: Pk.art(rx(),ry(),*MUS)
                elif t<.09: Pk.art(rx(),ry(),*HVEZ)
                elif t<.13: Pk.art(rx(),ry(),*RASA)
                elif t<.16: Pk.art(rx(),ry(),*VETEV)
                elif t<.21: Pk.art(rx(),ry(),*KAM2)
            elif c=='w' and s!=3:
                allw=all(gc(x+i,y+j)=='w' for i in(-1,0,1) for j in(-1,0,1)); small=kraj in(0,2)
                if small and t<(.20 if not allw else .10) and gc(x,y-1)=='w' and gc(x,y+1)=='w' and gc(x-1,y)=='w' and gc(x+1,y)=='w':
                    for q in range(r.randint(1,4)): px,py=X+r.randint(1,17),Y+r.randint(2,20); V.art(px,py,*LEKN); r.rand()<.4 and V.art(px+2,py-1,*LEKK)
                elif small and gc(x,y-1)!='w' and t<.45:   # rákos u horního břehu
                    for q in range(r.randint(3,7)): 
                        px=X+r.randint(2,26); h=r.randint(8,14); py=Y+r.randint(6,10)
                        for j in range(h): Pk.p(px+(j>h-4)*(q%2),py-j,hx('#4c8c44') if j%3 else hx('#7cb458'))
                        if q%2: [Pk.p(px+1,py-h-j,hx('#7c4c2c')) for j in range(4)]
                elif not small and allw and t<.022: V.art(X+6,Y+8,*SKM)
            elif c=='#' and s!=3 and t<.10: Pk.art(X+r.randint(3,20),Y+r.randint(4,20),["lm","md"],dict(l=(226,214,180),m=(196,176,136),d=(160,138,104)) if zone(x,y)!='sopka' else dict(l=(210,190,160),m=(170,150,124),d=(130,112,96)))
    return o
SK={0:['#4c4048','#6c5c60','#8c7a78','#aa9892','#c6b6aa','#dccfc0'],1:['#4c3c40','#705854','#94786e','#b2968a','#ccb4a2','#e2d0bc'],2:['#4c3834','#745444','#9c7458','#bc9470','#d4b08c','#e8ccA8'.lower()],3:['#3c4464','#586484','#7c88a8','#a0acc8','#c0cce2','#dce6f4']}
SOPKA={0:['#3a2c30','#584440','#785e54','#96786a','#b09482','#c4ac98'],1:['#3a2c30','#584440','#785e54','#96786a','#b09482','#c4ac98'],2:['#3a2828','#5c4038','#7c5848','#98705a','#b48c70','#c8a488'],3:['#3c3c54','#585870','#7c7c94','#a09cb0','#c0bccc','#dcdae6']}
# ---------------------------------------------------------------- nové stromy z listoví původního stromu
def stromy():
    A=np.array(Image.open('src/zem/objects.png').convert('RGBA')); t=[A[s*122:s*122+74,0:53].copy() for s in range(4)]; t2=[A[s*122:s*122+74,55:108].copy() for s in range(4)]; out=[]
    def chum(src,w,h,f):
        q=src[0:60]; m=(q[...,3]>0).astype(np.float32); c=cv2.resize(q[...,:3].astype(np.float32)*m[...,None],(w,h),interpolation=cv2.INTER_AREA); a=cv2.resize(m,(w,h),interpolation=cv2.INTER_AREA); c=c/np.maximum(a,1e-3)[...,None]; near=cv2.resize(q,(w,h),interpolation=cv2.INTER_NEAREST)[...,:3]; c=c*.35+near*.65; return np.dstack([np.clip(c*f,0,255),(a>.5)*255]).astype(np.uint8)
    def put(o,i,x,y):
        h,w=i.shape[:2]
        for j in range(h):
            for k in range(w):
                if i[j,k,3] and 0<=y+j<o.shape[0] and 0<=x+k<o.shape[1]: o[y+j,x+k]=i[j,k]
    def obrys(o,c):
        m=o[...,3]>0; e=m&~ndi.binary_erosion(m); o[e,:3]=(o[e,:3]*.35+np.array(c)*.65).astype(np.uint8)
    for s in range(4):
        # dub: široká koruna ze sedmi chumlů
        o=np.zeros((74,54,4),np.uint8); tr=t[s][58:74].copy(); put(o,tr,0,58)
        for x,y,w,h,f in((13,0,28,26,1.02),(1,10,27,27,.98),(26,9,27,27,.92),(0,25,27,28,.88),(27,25,27,28,.78),(13,16,30,30,.98),(12,31,30,28,.80)): put(o,chum(t[s],w,h,f),x,y)
        cr=o[:60]; obrys(cr,(26,52,38) if s<2 else (96,48,20) if s==2 else (84,108,136)); o[:60]=cr
        if s in(1,2):
            for x,y in((16,14),(34,18),(11,34),(27,27),(41,38),(24,46)): o[y:y+3,x:x+3,:3]=(204,52,44); o[y,x,:3]=(255,150,120); o[y+2,x+2,:3]=(140,24,32); o[y-1,x+1,:3]=(90,60,40)
        # bříza / topol: úzká vysoká koruna, světlý kmen
        b=np.zeros((74,40,4),np.uint8); 
        for y in range(52,73):
            for x in range(17,24): b[y,x]=(*((236,232,220) if x<21 else (190,186,184)),255)
            if y%5==1: b[y,17:21,:3]=(70,64,72)
            if y%5==4: b[y,20:24,:3]=(90,84,96)
        for y in range(70,74): b[y,14:27]=(*((206,200,190) if y<72 else (150,146,150)),255)
        for x,y,w,h,f in((9,0,22,24,1.10),(3,12,20,22,1.05),(18,12,20,22,.96),(1,25,21,23,.98),(18,25,21,23,.86),(9,18,23,24,1.06),(9,35,23,23,.92)): put(b,chum(t[s] if s!=2 else t2[s] if 0 else t[s],w,h,f),x,y)
        c=b[:60]; hs=cv2.cvtColor(c[...,:3],cv2.COLOR_RGB2HSV).astype(int); leaf=(hs[...,1]>40)&(c[...,3]>0); 
        if s<2: hs[...,0][leaf]=(hs[...,0][leaf]-3).clip(20,179); hs[...,1][leaf]=(hs[...,1][leaf]*.86).astype(int); hs[...,2][leaf]=(hs[...,2][leaf]*1.10).astype(int); c[...,:3]=cv2.cvtColor(hs.clip(0,255).astype(np.uint8),cv2.COLOR_HSV2RGB)
        obrys(c,(40,66,34) if s<2 else (110,62,20) if s==2 else (88,112,140)); b[:60]=c
        trunk=b[60:]; m=trunk[...,3]>0; e=m&~ndi.binary_erosion(m); trunk[e,:3]=(84,78,92); b[60:]=trunk; out.append((o,b))
    return A,out
def objekty():
    A,L=stromy(); w=A.shape[1]; B=np.zeros((A.shape[0],w+2+54+2+40+2,4),np.uint8); B[:,:w]=A
    for s,(o,b) in enumerate(L): B[s*122:s*122+74,w+2:w+56]=o; B[s*122:s*122+74,w+58:w+98]=b
    # tmavý šev přes střechy pryč
    at=json.load(open('game/world3.json'))['atlas']
    for n,(x,y,w_,h_) in at.items():
        if not(n.startswith('house') or n in('lab','center','gym','gym2','gym3','gym4','gym5','gym6','kolo')): continue
        for s in range(4):
            c=B[s*122:s*122+h_,x:x+w_]; q=c[17].astype(float); m=(c[17,:,3]>0)&(c[16,:,3]>0)&(c[18,:,3]>0); f=(c[16,m,:3].astype(float).sum()+c[18,m,:3].astype(float).sum())/2/max(1,q[m,:3].sum())
            if 1.06<f<1.6: c[17,m,:3]=np.clip(q[m,:3]*f,0,255).astype(np.uint8)
    import domky; AT=dict(json.load(open('game/world.json'))['atlas']); AT.update(at); B=np.array(domky.uprav(Image.fromarray(B),AT,Image.open('game/assets/deco.png').convert('RGBA')))
    Image.fromarray(B).save('game/assets/objects.png'); return {'dub':[w+2,0,54,74],'briza':[w+58,0,40,74]},B
if __name__=='__main__':
    w0=json.load(open('game/world.json')); w2=json.load(open('game/world2.json')); w3=json.load(open('game/world3.json')); pos,B=objekty(); w3['atlas'].update(pos); json.dump(w3,open('game/world3.json','w'),ensure_ascii=False)
    if 'obj' in sys.argv: sys.exit()
    for kraj,(W,nm) in enumerate(((w0,'ground%d'),(w2['regions'][0],'g1_%d'),(w2['regions'][1],'g2_%d'),(w3['region'],'g3_%d'))):
        for s in range(4):
            o=np.array(Image.open('src/zem/'+nm%s+'.png').convert('RGB')); o=skala(o,W['grid'],s,(SOPKA if kraj==3 else SK)[s]); o=flora(o,W,s,kraj); Image.fromarray(o).quantize(128,dither=0).save('game/assets/'+nm%s+'.png')
        print(nm,flush=True)
