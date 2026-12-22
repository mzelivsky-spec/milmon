"""Interiéry: domy, aréna 2 (klouzačka), aréna 3 (teleporty), jeskyně, chrám"""
import json, random, numpy as np, cv2
from collections import deque
import rooms as R0
from rooms import Cv,floor,wall,shelf,plant,window,mat,machine,T
from PIL import Image
rooms=R0.rooms; pr=np.load('props.npz')
def save(n,cv,grid,q=96,**k): Image.fromarray(cv.a).quantize(q,dither=0).save(f'game/assets/{n}.png'); rooms[n]=dict(grid=grid,w=len(grid[0]),h=len(grid),**k)
def paste(cv,o,cx,by):
    h,w=o.shape[:2]; x,y=int(cx-w/2),int(by-h); y0=max(0,-y); a=o[y0:,:,3]>0; d=cv.a[y+y0:y+h,x:x+w]; d[a[:d.shape[0],:d.shape[1]]]=o[y0:,:,:3][:d.shape[0],:d.shape[1]][a[:d.shape[0],:d.shape[1]]]
def bed(cv,x,y,c): X,Y=x*T,y*T; cv.r(X+2,Y+T*2-2,T-2,4,(150,110,80)); cv.box(X+1,Y-6,T-2,T*2+2,(168,112,68)); cv.box(X+3,Y+2,T-6,T*2-10,(244,240,232)); cv.box(X+3,Y+16,T-6,T*2-24,c); cv.r(X+5,Y+18,T-10,3,np.array(c)*1.2); cv.box(X+6,Y+4,T-12,9,(255,255,255))
def table(cv,x,y,w,c=(186,130,82)): X,Y=x*T,y*T; cv.r(X+3,Y+T-3,w*T-6,5,(150,110,80)); cv.box(X+1,Y-2,w*T-2,T,c); cv.r(X+2,Y-1,w*T-4,16,np.array(c)*1.18); cv.r(X+2,Y-1,w*T-4,2,np.array(c)*1.34)
def stove(cv,x,y): X,Y=x*T,y*T; cv.box(X,Y-14,T*2,T+12,(206,212,222)); cv.r(X+4,Y-10,T*2-8,10,(70,76,96)); cv.el(X+16,Y-5,6,3,(230,90,70)); cv.el(X+40,Y-5,6,3,(120,126,146)); cv.box(X+8,Y+3,T*2-16,9,(90,98,120))
def house(n,wc,tr,c1,c2,flip,bc):
    w,h=10,8; cv=Cv(w,h,(0,0,0)); floor(cv,w,h,c1,c2,'wood'); wall(cv,w,wc,tr); window(cv,4.6); g=[list('#'*w),list('#'*w)]+[list('.'*w) for _ in range(6)]; f=lambda x,k=1:(w-k-x) if flip else x
    def block(x,y,k=1,c='#'):
        for i in range(k): g[y][x+i]=c
    shelf(cv,f(0,2),2,2,3+flip); block(f(0,2),2,2); stove(cv,f(7,2),2); block(f(7,2),2,2); bed(cv,f(0),4,bc); block(f(0),4,1,'e'); block(f(0),5,1,'e')
    cv.el(5*T,5*T+2,50,30,np.array(tr)*1.05); cv.el(5*T,5*T+2,44,25,np.array(tr)*1.22); table(cv,4,4,2); block(4,4,2); cv.box(4*T+14,4*T-6,14,8,(250,250,246)); cv.el(4*T+36,4*T+4,5,3,(230,120,90))
    plant(cv,f(9),6); block(f(9),6); mat(cv,4,7,(90,130,190) if flip else (190,72,70)); g[7][4]=g[7][5]='D'; save(n,cv,[''.join(r) for r in g],exit=[4,7])
house('h1',(248,232,204),(206,146,92),(222,176,120),(196,148,98),0,(98,150,214)); house('h2',(220,232,236),(120,156,170),(206,168,128),(178,138,102),1,(222,104,112))
# ---------- aréna 2: mokrá podlaha
def solve(g,s,goal):
    H,W=len(g),len(g[0]); blk=lambda x,y: not(0<=x<W and 0<=y<H) or g[y][x]=='#'
    def nx(p):
        o=[]
        for dx,dy in((0,1),(0,-1),(-1,0),(1,0)):
            x,y=p; m=False
            while not blk(x+dx,y+dy):
                x+=dx;y+=dy;m=True
                if g[y][x]!='i': break
            if m: o.append((x,y))
        return o
    D={s:0}; q=deque([s]); E={}
    while q:
        p=q.popleft(); E[p]=nx(p)
        for n in E[p]:
            if n not in D: D[n]=D[p]+1; q.append(n)
    if goal not in D: return None
    rev={}
    for a,b in E.items():
        for c in b: rev.setdefault(c,[]).append(a)
    ok={goal}; q=deque([goal])
    while q:
        for a in rev.get(q.popleft(),[]):
            if a not in ok: ok.add(a); q.append(a)
    return D[goal] if all(p in ok for p in D) else None
best=None; rnd=random.Random(11); W,H=13,18
for t in range(20000):
    g=[list('#'*W),list('#'*W)]+[list('.'*W) for _ in range(3)]+[list('i'*W) for _ in range(9)]+[list('.'*W) for _ in range(3)]+[list('######DD#####')]
    for x in range(W):
        if x!=6: g[4][x]='#'
        if x not in(5,6,7): g[14][x]='#'
    for _ in range(rnd.randint(9,14)): g[rnd.randint(5,13)][rnd.randint(0,12)]='#'
    for _ in range(2): g[rnd.randint(6,12)][rnd.randint(1,11)]='.'
    d=solve(g,(6,15),(6,4))
    if d and 7<=d<=8: best=(d,g); break
print('klouzačka tahů',best[0]); g=best[1]; g=[''.join(r) for r in g]
cv=Cv(W,H,(0,0,0)); floor(cv,W,H,(206,226,236),(190,214,228)); wall(cv,W,(74,140,170),(240,214,140))
for y in range(2,H):
    for x in range(W):
        X,Y=x*T,y*T
        if g[y][x]=='i': 
            cv.r(X,Y,T,T,(126,204,232) if (x+y)%2 else (118,196,228)); cv.r(X,Y,T,1,(170,228,244)); cv.r(X+4,Y+6,9,2,(214,246,255)); cv.r(X+6,Y+9,5,1,(214,246,255)); cv.r(X+17,Y+19,6,1,(190,238,250))
        elif g[y][x]=='#' and y in(4,14): cv.box(X,Y-6,T,T+4,(78,130,164)); cv.r(X+1,Y-5,T-2,8,(140,196,220)); cv.r(X+1,Y+10,T-2,2,(240,214,140))
        elif g[y][x]=='#' and 5<=y<=13: cv.r(X+3,Y+T-5,T-4,5,(86,160,194)); paste(cv,pr['rock'],X+14,Y+26)
        elif g[y][x]=='.' and 5<=y<=13: cv.box(X+1,Y+1,T-2,T-2,(236,210,150)); cv.r(X+4,Y+4,T-8,2,(255,240,196))
for x in(1,4,8,11): cv.box(x*T+4,10,18,34,(150,220,240)); cv.r(x*T+8,14,3,24,(230,250,255))
for y in(2,3): cv.r(5*T+2,y*T,3*T-4,T,(40,110,150)); cv.r(5*T+6,y*T,3*T-12,T,(62,146,186))
plant(cv,0,3); plant(cv,12,3); mat(cv,6,17,(62,146,186)); save('gym2',cv,g,exit=[6,17],slip=1)
# ---------- aréna 3: hvězdné teleporty; místnosti 3×3
W,H=16,18; g=[['#']*W for _ in range(H)]; C=lambda c,r:(1+c*5,3+r*5)
for r in range(3):
    for c in range(3):
        x,y=C(c,r)
        for j in range(4):
            for i in range(4): g[y+j][x+i]='.'
g[17][7]=g[17][8]='D'
warps={}; col={}
def pad(a,pa,b,pb,k):
    (ax,ay),(bx,by)=C(*a),C(*b); A=(ax+pa[0],ay+pa[1]); B=(bx+pb[0],by+pb[1]); g[A[1]][A[0]]='p'; g[B[1]][B[0]]='p'; warps[f'{A[0]},{A[1]}']=['',B[0],B[1],0]; warps[f'{B[0]},{B[1]}']=['',A[0],A[1],0]; col[A]=col[B]=k
pad((1,2),(0,0),(0,2),(3,3),0); pad((1,2),(3,0),(2,2),(0,3),1); pad((0,2),(0,0),(0,1),(0,3),2); pad((0,1),(3,0),(0,0),(3,3),3); pad((2,2),(3,0),(2,1),(3,3),4); pad((2,1),(0,0),(1,1),(3,3),5); pad((1,1),(0,0),(2,0),(0,3),6); pad((2,0),(3,0),(1,0),(3,3),7)
cv=Cv(W,H,(14,14,40)); rs=np.random.RandomState(3)
for y in range(H):
    for x in range(W):
        X,Y=x*T,y*T
        if g[y][x]!='#':
            cv.r(X,Y,T,T,(62,66,130) if (x+y)%2 else (54,58,120)); cv.r(X,Y+T-1,T,1,(44,46,100)); cv.r(X+T-1,Y,1,T,(44,46,100))
            for _ in range(3): a,b=X+rs.randint(3,25),Y+rs.randint(3,25); cv.r(a,b,1,1,(170,180,240))
        elif y+1<H and g[y+1][x]!='#': cv.r(X,Y,T,T,(86,78,150)); cv.r(X,Y,T,8,(120,112,190)); cv.r(X,Y+8,T,2,(230,190,90)); cv.r(X,Y+T-4,T,4,(48,42,96))
for _ in range(260):
    a,b=rs.randint(0,W*T-2),rs.randint(0,H*T-2)
    if g[b//T][a//T]=='#' and not(b//T+1<H and g[b//T+1][a//T]!='#'): cv.r(a,b,1+(rs.rand()<.15),1,[(255,240,190),(170,190,255),(120,130,200)][rs.randint(3)])
PC=[(255,120,140),(120,220,255),(160,240,140),(255,210,100),(200,140,255),(255,160,90),(120,160,255),(255,240,160)]
for (x,y),k in col.items():
    X,Y=x*T+14,y*T+14; c=np.array(PC[k]); cv.el(X,Y,13,12,c*.35); cv.el(X,Y,11,10,c*.7); cv.el(X,Y,8,7,c*.4); cv.el(X,Y,5,4.4,c); cv.el(X,Y,2,2,(255,255,255))
x,y=C(1,0); cv.r(x*T+2,(y-1)*T+12,4*T-4,4,(255,220,120)); paste(cv,pr['cryst'],x*T+16,y*T+20); paste(cv,pr['cryst2'],(x+4)*T-16,y*T+20); g[y][x]='#'; g[y][x+3]='#'
x,y=C(1,2); mat(cv,7,17,(90,80,170)); save('gym3',cv,[''.join(r) for r in g],120,exit=[7,17],warps=warps,items={'2,4':['star',1],'13,5':['ether',2]})
# ---------- skalní prostory
def vn(h,w,c,seed): r=np.random.RandomState(seed).rand(h//c+3,w//c+3).astype(np.float32); return cv2.resize(r,None,fx=c,fy=c,interpolation=cv2.INTER_CUBIC)[:h,:w]*2-1
def rockroom(n,g,P,deco,q=80,**k):
    H,W=len(g),len(g[0]); cv=Cv(W,H,(0,0,0)); o=cv.a; ph,pw=H*T,W*T; m=np.kron(np.array([[c=='#' for c in r] for r in g],np.uint8),np.ones((T,T),np.uint8)).astype(np.float32); b=cv2.GaussianBlur(m,(0,0),5)>.5
    n1=vn(ph,pw,30,1)+vn(ph,pw,7,2)*.35; fl=np.array(P['f'],float); o[:]=(fl*np.select([n1>.45,n1>-.35],[1.08,1.0],.92)[...,None]).clip(0,255).astype(np.uint8)
    r=np.random.RandomState(4)
    for _ in range(W*H//3):
        a,c=r.randint(2,pw-6),r.randint(2,ph-5)
        if not b[c,a]: o[c:c+2,a:a+4]=(fl*.8).astype(np.uint8); o[c,a:a+3]=(fl*1.2).clip(0,255).astype(np.uint8)
    wa=np.kron(np.array([[c=='w' for c in r_] for r_ in g],np.uint8),np.ones((T,T),np.uint8)).astype(np.float32); wb=cv2.GaussianBlur(wa,(0,0),5)>.5; 
    if wb.any(): ed=wb&~cv2.erode(wb.astype(np.uint8),np.ones((5,5),np.uint8)).astype(bool); o[wb]=P['w']; o[ed]=(np.array(P['w'])*1.5).clip(0,255); o[wb&~ed&(vn(ph,pw,12,6)>.55)]=(np.array(P['w'])*1.22).clip(0,255)
    face=b&~np.roll(b,-30,0); face[-30:]=False; vs=cv2.resize(r.rand(ph//15+2,pw//8+2).astype(np.float32),(pw,ph),interpolation=cv2.INTER_NEAREST)*2-1+vn(ph,pw,6,7)*.4; wl=np.array(P['r'],float)
    o[b]=(np.array(P['t'],float)*np.select([n1>.5,n1>-.3],[1.12,1.0],.9)[...,None])[b].clip(0,255).astype(np.uint8); o[face]=(wl*np.select([vs>.6,vs>0,vs>-.55],[1.18,1.0,.86],.7)[...,None])[face].clip(0,255).astype(np.uint8)
    lip=face&~np.roll(face,3,0); o[lip]=(wl*1.45).clip(0,255).astype(np.uint8); e=b&~cv2.erode(b.astype(np.uint8),np.ones((3,3),np.uint8)).astype(bool); o[e]=(wl*.38).astype(np.uint8); sh=~b&np.roll(b,7,0); o[sh]=(o[sh]*.72).astype(np.uint8)
    for k_,x,y in deco: cv.el(x*T+14,y*T+25,13,3,fl*.7); paste(cv,pr[k_],x*T+14,y*T+27); g[y]=g[y][:x]+'#'+g[y][x+1:] if g[y][x] not in 'D' else g[y]
    for y in range(H):
        for x in range(W):
            if g[y][x]=='D' and 'glow' in P: cv.el(x*T+14,y*T+16,20,13,np.array(P['glow'])); 
    save(n,cv,g,q,**k)
cave=["####################################","####DD##############################","####..####......########.....#######","####..###........######.......######","####......w......#####....#....#####","#####....www..#........##......#####","######..wwwww.##......####....######","######...www..###....######..#######","#######.......####..#######..#######","########..#########..#####...#######","#######....########......#....######","######......#######......#.....#####","#####...#....#####...##........#####","#####..###....###...####.....w######","#####..####........#####....www#####","#####...####......######....wwww####","######...###..#..#######.....ww#####","######........##...#####......######","#######.....#####...####..##..######","########..########...##...###..#####","########..#########......####...####","#######....########......###....####","######......########....####...#####","######..##...#######..######..######","#######.###...######..#####...######","###########....####..######..#######","############......................##","#############..........##..####...##","###################DD###############"]
W=max(map(len,cave)); cave=[r.ljust(W,'#') for r in cave]
rockroom('cave',cave,dict(f=(92,94,124),r=(118,110,142),t=(44,42,66),w=(60,150,200)),[('cryst',6,5),('cryst2',12,3),('cryst',26,3),('cryst2',23,10),('cryst',8,12),('cryst2',28,20),('cryst',14,26),('rock',11,11),('rock',25,20),('cryst2',20,13),('cryst',32,26),('rock',9,21)],
  warps={'4,1':['w2',27,50,1],'5,1':['w2',28,50,1],'19,28':['w1',46,2,0],'20,28':['w1',47,2,0]},exit=[19,27],items={'15,2':['uball',2],'30,11':['star',1],'5,13':['cball',5],'12,24':['ether',2],'31,21':['plast',1],'9,17':['revive',2],'33,26':['repel',3]})
temple=["######################","######################","########......########","#######........#######","#######........#######","########......########","#########....#########","###.....#....#.....###","###.....#....#.....###","###................###","###.....#....#.....###","###.....#....#.....###","#########....#########","#########....#########","####....##..##....####","####....##..##....####","####..............####","####....##..##....####","####....##..##....####","##########..##########","########......########","########......########","########......########","##########DD##########"]
rockroom('temple',temple,dict(f=(84,70,104),r=(110,84,130),t=(32,24,44),w=(120,40,90)),[('cryst2',8,3),('cryst2',13,3),('cryst2',3,8),('cryst2',18,8),('cryst2',4,15),('cryst2',17,15),('cryst2',8,21),('cryst2',13,21)],exit=[10,23],items={'3,10':['maxp',3],'18,10':['uball',4],'4,18':['star',1]})
i=np.array(Image.open('game/assets/temple.png').convert('RGB'))
for y in range(6,23): i[y*T:(y+1)*T,10*T+2:12*T-2]=(120,32,62); i[y*T:(y+1)*T,10*T+6:12*T-6]=(156,46,78); i[y*T:(y+1)*T,10*T+2:10*T+4]=(226,180,90); i[y*T:(y+1)*T,12*T-4:12*T-2]=(226,180,90)
yy,xx=np.ogrid[:i.shape[0],:i.shape[1]]
for r_,c in((62,(226,180,90)),(59,(60,30,70)),(40,(250,190,80)),(36,(20,10,26))): i[((xx-11*T)/(r_*1.15))**2+((yy-(3*T+22))/(r_*.72))**2<=1]=c
Image.fromarray(i).quantize(96,dither=0).save('game/assets/temple.png')
json.dump(rooms,open('game/rooms.json','w'))
# ---------- postavy navíc a míčky
C=np.array(Image.open('game_v13/assets/chars.png').convert('RGBA')); B=np.array(Image.open('game_v13/assets/balls.png').convert('RGBA'))
def tint(o,f): 
    h=cv2.cvtColor(o[...,:3],cv2.COLOR_RGB2HSV).astype(np.float32); skin=(h[...,0]>5)&(h[...,0]<20)&(h[...,1]<150)&(h[...,2]>150); h=f(h,~skin&(o[...,3]>0)); r=o.copy(); r[...,:3]=cv2.cvtColor(h.clip(0,255).astype(np.uint8),cv2.COLOR_HSV2RGB); r[o[...,3]==0]=0; return r
def hue(d,s=1.,v=1.,sat=40,to=None):
    def f(h,m): k=m&(h[...,1]>sat); h[...,0][k]=(h[...,0][k]+d)%180 if to is None else to; h[...,1][k]=h[...,1][k]*s; h[...,2][k]=h[...,2][k]*v; return h
    return f
def gr(h,m): k=m&(h[...,1]>30); h[...,0][k]=140; h[...,1][k]=np.clip(h[...,1][k]*.55,0,140); h[...,2][k]*=.55; k2=m&(h[...,1]<=30); h[...,2][k2]*=.72; return h
ch=lambda i:C[:,i*256:i*256+256]
ex=[tint(ch(6),gr),tint(ch(1),gr),tint(ch(7),hue(0,.8,1.05,40,108)),tint(ch(5),hue(-22,1,1.05)),tint(ch(2),hue(0,1.1,.8,20,122)),tint(ch(4),lambda h,m:(gr(h,m)))]
ex[4][...,:3]=np.where((ex[4][...,:3].astype(int).sum(2)>560)[...,None],np.array([168,160,236],np.uint8),ex[4][...,:3])
Image.fromarray(np.concatenate([C[:,:2560]]+ex,1)).save('game/assets/chars.png')
r0=B[:24]; Image.fromarray(np.concatenate([B[:96],tint(r0,hue(0,1.15,1.1,40,22)),tint(r0,hue(0,.8,.8,40,60))],0)).save('game/assets/balls.png')
if __name__=='__main__':
    L=[Image.open(f'game/assets/{n}.png').convert('RGB') for n in('h1','h2','gym2','gym3','cave','temple')]; W=Image.new('RGB',(2100,1300)); W.paste(L[0],(0,0)); W.paste(L[1],(290,0)); W.paste(L[2],(0,240)); W.paste(L[3],(380,240)); W.paste(L[4],(850,0)); W.paste(L[5].resize((462,504)),(1000,800)); c=Image.open('game/assets/chars.png').convert('RGBA'); q=Image.new('RGB',(64*16,64),(150,190,140)); 
    for i in range(16): t=c.crop((i*256,0,i*256+64,64)); q.paste(t,(i*64,0),t)
    W.paste(q,(0,800)); b=Image.open('game/assets/balls.png').convert('RGBA'); W.paste(b.resize((b.width*2,b.height*2),0).convert('RGB'),(0,900)); W.save('t/rooms2.png')
