"""Krajina titulní obrazovky 6.3 v pixelech: hory, kopce, stromy, cesta (čtyři období, šířka 960, navazuje dokola) a mraky. python3 krajina.py složka"""
import numpy as np, cv2, math, sys, json, re
from PIL import Image
from scipy import ndimage as ndi
D=sys.argv[1]; W=960; hx=lambda s:np.array([int(s[i:i+2],16) for i in(1,3,5)],float)
B4=np.array([[0,8,2,10],[12,4,14,6],[3,11,1,9],[15,7,13,5]])/16-.47
def pn(h,cx,cy,seed):   # šum, který navazuje zleva doprava
    r=np.random.RandomState(seed).rand(h//cy+4,W//cx).astype(np.float32); r=np.hstack([r,r[:,:4]]); b=cv2.resize(r,((W//cx+4)*cx,(h//cy+4)*cy),interpolation=cv2.INTER_CUBIC); return np.clip(b[:h,:W],0,1)
def ramp(C,v,k=.5): C=np.array([hx(c) for c in C]); h,w=v.shape; di=np.tile(B4,(h//4+1,w//4+1))[:h,:w]; return C[np.clip(np.floor(v*(len(C)-1)+.5+di*k),0,len(C)-1).astype(int)]
X=np.arange(W); per=lambda d:(d+W/2)%W-W/2
class L:
    def __init__(s,h): s.h=h; s.a=np.zeros((h,W,4)); s.yy=np.repeat(np.arange(h)[:,None],W,1).astype(float); s.xx=np.repeat(X[None],h,0).astype(float)
    def put(s,m,c): c=np.asarray(c,float); s.a[m,:3]=c[m] if c.ndim==3 else c; s.a[m,3]=255
    def f(s,x,y,w,h,c):
        c=hx(c) if isinstance(c,str) else c
        for i in range(int(w)):
            q=(int(x)+i)%W; a,b=max(0,int(y)),min(s.h,int(y)+int(h)); s.a[a:b,q,:3]=c; s.a[a:b,q,3]=255
    def sp(s,o,x,y):   # obrázek patou na y
        h,w=o.shape[:2]
        for j in range(h):
            Y=int(y)-h+j
            if not 0<=Y<s.h: continue
            for i in range(w):
                if o[j,i,3]>110: s.a[Y,(int(x)-w//2+i)%W]=(*o[j,i,:3],255)
SE=[dict(M=['#5c80a8','#7ca4c4','#a4c8dc','#d0e8f0'],SN=['#c4dcf0','#f0f8ff','#ffffff'],H=['#4c8c5c','#64a864','#84c474','#a8dc8c'],H2=['#3c7c48','#54984c','#74b85c','#98d074'],F=['#245c3c','#347848','#4c9850'],G=['#2c7038','#40904040'[:7],'#5cac48','#7cc858','#a4e070'],R=['#8c6438','#b8884c','#d8ac68','#ecc888','#f8e0a8'],K=['#ff90b8','#ffd84a','#ffffff'],P=['#e4a0c0','#f4c0d8']),
 dict(M=['#4c78a8','#6c9cc8','#94c0e0','#c4e0f4'],SN=['#b8d4ec','#ecf6ff','#ffffff'],H=['#3c8448','#549c4c','#74b858','#98d068'],H2=['#2c7038','#40903c','#5cac44','#80c454'],F=['#1c5430','#2c7038','#40903c'],G=['#206030','#348034','#4c9c38','#6cb844','#94d058'],R=['#8c6438','#b8884c','#d8ac68','#ecc888','#f8e0a8'],K=['#f04848','#ffb040','#ffffff'],P=['#e8d060','#d0b848']),
 dict(M=['#7c6c94','#a08ca8','#c8b0b8','#e8d0c8'],SN=['#d8ccd8','#f4ecf0','#ffffff'],H=['#94683c','#b48844','#d0a850','#e8c868'],H2=['#8c5430','#b07038','#cc9040','#e4b050'],F=['#8c3c20','#c05c28','#e08830'],G=['#6c5c28','#8c7830','#b0983c','#ccb450','#e4d070'],R=['#7c5430','#a87844','#c89c5c','#e0bc7c','#f0d49c'],K=['#f08828','#e04c28','#f8c040'],P=['#d8a040','#c07c30']),
 dict(M=['#6c84b4','#90a8d0','#b8cce4','#dce8f6'],SN=['#d4e2f4','#f4faff','#ffffff'],H=['#94aed4','#b4c8e4','#d4e2f4','#f0f6ff'],H2=['#84a0cc','#a8c0e0','#ccdcf0','#ecf4ff'],F=['#2c5468','#487488','#dce8f8'],G=['#90a8d0','#b4c8e4','#d4e2f4','#ecf4fd','#ffffff'],R=['#7c90b8','#a0b4d4','#c0d0e8','#d8e4f4','#ecf4ff'],K=['#d8404c','#ffffff','#a8c4e8'],P=['#c4d4ec','#dce8f8'])]
SE[0]['G'][1]='#40904c'
O=Image.open(f'{D}/assets/objects.png').convert('RGBA'); t=open(f'{D}/meta.js').read(); At={m[0]:list(map(int,m[1].split(','))) for m in re.findall(r'"(\w+)":\[(\d+,\d+,\d+,\d+)\]',t[t.index('ATLAS'):t.index('ROWH')])}
def ob(n,s): a=At[n]; return np.array(O.crop((a[0],s*122,a[0]+a[2],s*122+a[3])))
def hory(S,k):
    s=L(104); r=np.random.RandomState(5); n1=pn(104,12,8,31); n2=pn(104,4,4,32); n3=pn(104,30,26,33)
    for vr,(N,h0,h1,w0) in enumerate(((13,46,76,1.25),(11,60,98,1.05))):
        P=[((i+.5)*W/N+r.uniform(-20,20),r.uniform(h0,h1)*(1 if vr else 1)) for i in range(N)]; P=[(x,h if vr==0 else h*.86) for x,h in P]; H=np.zeros(W); I=np.zeros(W,int)
        for i,(cx,h) in enumerate(P): q=h-np.abs(per(X-cx))/w0+ (n1[int(i*7)%100][X]-.5)*9+(n2[int(i*3)%100][X]-.5)*5; I=np.where(q>H,i,I); H=np.maximum(H,q)
        H=np.maximum(H,14+n3[10]*12); top=s.h-H; m=s.yy>=top[None]; cx=np.array([p[0] for p in P])[I]; ph=np.array([p[1] for p in P])[I]; d=per(X-cx)[None]; dp=s.yy-(s.h-ph[None]); lit=d<(n1-.5)*26+np.sin(dp*.28)*4+dp*.10; v=np.where(lit,.72,.26)+(n2-.5)*.34-dp/110*.10+(.12 if vr==0 else 0); C=S['M'] if vr else [('#%02x%02x%02x'%tuple(int(a*.62+b*.38) for a,b in zip(hx(c),(225,236,248)))) for c in S['M']]; s.put(m,ramp(C,v,.5))
        lim=(ph[None]*(.36 if k!=3 else .62)+(n1-.5)*22+np.abs(d)*.12); z=m&(dp<lim)&(ph[None]>52); s.put(z,ramp(S['SN'],np.where(lit,.95,.18)+(n2-.5)*.3,.5))
        e=m&~np.roll(m,1,0); s.a[e,:3]=s.a[e,:3]*.8+51 if k!=3 else 255
    # opar u paty
    q=np.clip((s.yy-66)/38,0,1); f=(q*.72>np.tile(B4,(27,241))[:104,:W]+.5)&(s.a[...,3]>0); s.a[f,:3]=s.a[f,:3]*.35+hx(S['M'][-1])*.65; return s
def kopce(S,k):
    s=L(96); r=np.random.RandomState(8); w=math.tau/W
    for vr,(b,A,C,sd) in enumerate(((30,[(3,11,0),(7,6,1.4),(13,3,2.2)],S['H'],41),(56,[(4,9,2.1),(9,5,.4),(17,2,1)],S['H2'],44))):
        top=b-sum(a*np.sin(X*w*f+p) for f,a,p in A); m=s.yy>=top[None]; d=s.yy-top[None]; n=pn(96,20,8,sd); n2=pn(96,4,3,sd+1); sl=np.gradient(top)[None]; v=.80-d*.012-sl*1.1+(n-.5)*.42+(n2-.5)*.24; s.put(m,ramp(C,v,.6)); e=m&(d<1); s.a[e,:3]=np.minimum(255,s.a[e,:3]*1.12+10)
        # políčka
        for i in range(9 if vr==0 else 7):
            x=int(r.randint(0,W)); wd=r.randint(26,54); ht=r.randint(8,14); y0=top[x]+r.randint(6,14); c=hx(S['P'][i%2]) if i%3 else hx(C[-1])
            for j in range(ht):
                for u in range(wd):
                    q=(x+u+j)%W; y=int(y0+j+(top[q]-top[x])*.8)
                    if 0<=y<96 and s.a[y,q,3]: s.a[y,q,:3]=s.a[y,q,:3]*.45+c*.55 if (j%3) else s.a[y,q,:3]*.82
        # lesíky z malých stromků
        for i in range(15 if vr==0 else 17):
            x=r.randint(0,W); n_=r.randint(3,9)
            for q in range(n_):
                X0=(x+q*5+r.randint(-2,3))%W; Y0=int(top[X0]+r.randint(3,9)+vr*3); h=r.randint(7,12)+vr*4
                if (i%3)==0 or k==3:
                    for j in range(h): hw=int((j/h)*h*.36)+(j%3==0); s.f(X0-hw,Y0-h+j,hw*2+1,1,S['F'][0 if j%3==2 else 1]); s.f(X0-hw,Y0-h+j,max(1,hw),1,S['F'][2 if j%3==0 or k==3 and j%3<2 else 1])
                else:
                    R=h*.42; s.f(X0,Y0-3,1,4,'#5c4030')
                    for j in range(int(R*2)): hw=int(math.sqrt(max(0,R*R-(j-R)**2))); s.f(X0-hw,Y0-3-R*2+j,hw*2+1,1,S['F'][0] if j>R*1.4 else S['F'][1]); s.f(X0-hw+1,Y0-3-R*2+j,max(1,hw),1,S['F'][2] if j<R*1.2 else S['F'][1])
                    if k==0 and q%4==1: s.f(X0-1,Y0-3-R*1.5,3,2,'#ffc0dc')
        # vesničky
        for x0 in((130,420,760) if vr==0 else (270,610)):
            for q,c in enumerate((['#c04838','#4878b8','#d8a040','#c04838'])[:3+vr]):
                x=(x0+q*13+vr*q*3)%W; y=int(top[x]+8+vr*4+q%2*3); z=8+vr*3; s.f(x,y-z//2,z,z//2+1,'#f0e4cc'); s.f(x+z-2,y-z//2,2,z//2+1,'#c8b494'); [s.f(x-1+j,y-z//2-1-j,z+2-j*2,1,c if k<3 else '#f4faff') for j in range(z//2)]; s.f(x-1,y-z//2-1,z+2,1,hx(c)*.7); s.f(x+2,y-z//2+2,2,2,'#5c88b0'); s.f(x+z//2+1,y-2,2,3,'#7c4c30')
        if vr==1:   # větrný mlýn a zámeček velmistrů
            x=900; y=int(top[x]+6); [s.f(x-3-j//7,y-22+j,7+j//7*2,1,'#efe4d0') for j in range(23)]; [s.f(x+2+j//9,y-22+j,2,1,'#c0ac90') for j in range(23)]; [s.f(x-3+j,y-23-j,7-2*j,1,'#a84838') for j in range(4)]; s.f(x-1,y-6,3,7,'#7c4c30')
            for a in range(4): [s.f(round(x+math.cos(a*1.571+.5)*q),round(y-21+math.sin(a*1.571+.5)*q),2,2 if q>4 else 1,'#fff8e8' if q%3 else '#a08868') for q in range(1,14)]
            x=500; y=int(top[x]+4); [(s.f(x+a,y-h,w_,h,'#e4e0f0'),s.f(x+a+w_-2,y-h,2,h,'#a8a0c4'),[s.f(x+a-1+j,y-h-1-j,w_+2-2*j,1,'#4c54b0' if k<3 else '#f4faff') for j in range((w_+3)//2)],s.f(x+a+w_//2-1,y-h+4,2,3,'#ffd060')) for a,w_,h in((-15,7,18),(-7,14,13),(8,7,22),(0,5,28))]
    return s
def stromy(S,k):
    s=L(84); r=np.random.RandomState(12); T=['tree','dub','briza','pine','tree2' if k in(0,2) else 'tree','pine2' if k==3 else 'pine','dub','briza']
    b=[]; x=0
    while x<W-20: n=T[len(b)%len(T)]; b.append((x+r.randint(0,8),n,r.randint(0,6))); x+=r.choice([44,58,86,128])
    for x,n,dy in sorted(b,key=lambda q:q[2]): s.sp(ob(n,k),x,78+dy)
    for i in range(16): s.sp(ob(['bush','fern'][i%2],k),r.randint(0,W),83)
    return s
def zem(S,k):
    s=L(96); r=np.random.RandomState(21); n=pn(96,20,10,51); n2=pn(96,4,3,52); G=S['G']; v=.52+(n-.5)*.62+(n2-.5)*.34; s.put(s.yy>=1.5+pn(96,8,8,53)[3][None]*3.4+(pn(96,2,2,54)[3][None]>.6)*1.6,ramp(G,v,.7))
    ed=lambda sd,y:y+(pn(96,16,16,sd)[5]-.5)*7+(pn(96,4,4,sd+1)[9]-.5)*3; a,b=ed(61,32),ed(63,70); m=(s.yy>=a[None])&(s.yy<b[None]); R=S['R']; v=.56+(pn(96,24,6,65)-.5)*.5+(pn(96,4,2,66)-.5)*.34; d1=s.yy-a[None]; d2=b[None]-s.yy; v=np.where(d1<4,v-.26*(1-d1/4),v); v=np.where(d2<3,v+.12,v); s.put(m,ramp(R,v,.6))
    for y0 in(44,58): q=m&(np.abs(s.yy-y0-(pn(96,40,40,67)-.5)*4)<1.6)&(n2>.35); s.a[q,:3]*=.90
    e=m&(d1<1); s.a[e,:3]=hx(G[0])*.8; e=m&(d2<=1); s.a[e,:3]=hx(G[1]); e=~m&(np.roll(m,1,0))&(s.yy>50); s.a[e,:3]=hx(G[4])
    for i in range(70): x,y=r.randint(0,W),r.randint(38,66); w=r.randint(2,6); s.f(x,y+1,w,1,hx(R[0])); s.f(x,y,w,1,R[3]); s.f(x,y,1,1,R[4])
    for i in range(330):
        x,y=r.randint(0,W),r.randint(3,95); 
        if a[x]-3<y<b[x]+5: continue
        h=r.randint(3,6)
        for u in(-2,0,2): [s.f(x+u+(1 if u>0 else -1 if u<0 else 0)*(j//2),y-j,1,1,G[min(4,1+j//1)]) for j in range(h)]
        s.f(x-2,y+1,5,1,hx(G[0]))
    for i in range(120):
        x,y=r.randint(0,W),r.randint(4,94)
        if a[x]-3<y<b[x]+4: continue
        c=S['K'][r.randint(3)]; s.f(x-1,y,3,1,c); s.f(x,y-1,1,3,c); s.f(x,y,1,1,'#fff0a0' if k!=3 else c)
        if k!=3: s.f(x,y+2,1,2,G[1])
    for i in range(24):   # kameny u cesty
        x=r.randint(0,W); y=int(a[x]-1) if i%2 else int(b[x]+4); w=r.randint(6,11); C=['#4c5464','#7c8698','#a8b2c0','#d0d8e0'] if k!=3 else ['#6c7ca0','#a0b0cc','#d8e4f4','#ffffff']; s.f(x-1,y-w//2,w+2,w//2+1,C[0]); s.f(x,y-w//2-1,w,w//2+1,C[1]); s.f(x,y-w//2-1,w-2,w//2-1,C[2]); s.f(x+1,y-w//2-1,w//2,1,C[3])
    return s
def mraky():
    s=L(150); r=np.random.RandomState(33); n=pn(150,12,8,71); n2=pn(150,4,4,72)
    for i in range(11):
        cx=(i*W/11+r.uniform(-24,24))%W; cy=[34,92,58,124,24,104,72,46,130,30,86][i]; z=r.uniform(15,27)*(1.15 if cy<70 else .72); B=[(0,-z*.55,z)]+[(u*z*.75+r.uniform(-4,4),-z*(.45-abs(u)*.16)+r.uniform(-3,3),z*(.86-abs(u)*.20)) for u in(-2.2,-1.5,-.8,.8,1.5,2.2)]; M=np.zeros((150,W),bool); V=np.full((150,W),-9.)
        for bx,by,q in B: dx,dy=per(s.xx-cx-bx),s.yy-cy-by; d=np.hypot(dx,dy)+(n-.5)*7+(n2-.5)*2.4; m=(d<q)&(s.yy<cy+2+(n2-.5)*2); M|=m; V=np.where(m,np.maximum(V,.62-(dx*.35+dy*.80)/q*.44-np.clip((s.yy-cy+z*.5)/z,0,1)*.24),V)
        s.put(M,ramp(['#7c9ccc','#a8c4e4','#cce0f2','#e8f4fd','#ffffff'],V+(n2-.5)*.16,.7))
    return s
if __name__=='__main__':
    H=104+96+84+96; o=np.zeros((H*4+150,W,4),np.uint8)
    for k,S in enumerate(SE):
        y=k*H
        for f in(hory,kopce,stromy,zem): a=f(S,k).a; o[y:y+a.shape[0]]=np.clip(a,0,255); y+=a.shape[0]
    o[H*4:]=np.clip(mraky().a,0,255); o[o[...,3]<128]=0; im=Image.fromarray(o); al=o[...,3]>0; q=Image.fromarray(o[...,:3]).quantize(255,method=Image.Quantize.MEDIANCUT,dither=0); a=np.array(q)+0; P=q.getpalette()[:255*3]; a=np.where(al,a,255).astype(np.uint8); z=Image.fromarray(a,'P'); z.putpalette(P+[0,0,0]); z.save(f'{D}/assets/kraj4.png',transparency=255); print(z.size)
