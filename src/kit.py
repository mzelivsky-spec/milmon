import numpy as np, ctypes, colorsys, math
from PIL import Image
lib=ctypes.CDLL('/home/claude/m3/sculpt/rm.so')
NP=164
LAST=[None]*4   # projekce posledního snímku: x=p@R+LAST[2], y=LAST[3]-p@U
class CP(ctypes.Structure): _fields_=[('type',ctypes.c_int),('mat',ctypes.c_int),('grp',ctypes.c_int),('mode',ctypes.c_int),('k',ctypes.c_float),('bc',ctypes.c_float*3),('br',ctypes.c_float),('n',ctypes.c_int),('p',ctypes.c_float*NP)]
A=lambda *a:np.array(a,float)
def N(a): a=np.asarray(a,float); return a/(np.linalg.norm(a)+1e-9)
def hx(s): s=s.lstrip('#'); return tuple(int(s[i:i+2],16) for i in (0,2,4))
def ramp(cols,n=7):
    """tmavá→světlá, interpolace v lineárním prostoru s jemným posunem odstínu už v zadaných barvách"""
    c=np.array([hx(x) for x in cols],float); t=np.linspace(0,len(c)-1,n); return np.array([[np.interp(q,range(len(c)),c[:,k]) for k in range(3)] for q in t]).round().astype(int)
class Mon:
    def __init__(s): s.R=np.eye(3); s.T=np.zeros(3); s.ps=[]; s.mats={}; s.names=[]; s.st=[]; s.g=0; s.gid={}
    def mat(s,name,cols,**kw): s.mats[name]=dict(i=len(s.names),r=ramp(cols),**kw); s.names.append(name)
    def at(s,pivot=(0,0,0),rot=(0,0,0),move=(0,0,0),sc=1): s.R=rotm(*rot).T; s.T=np.asarray(pivot,float)+np.asarray(move,float)-s.R@np.asarray(pivot,float); return s
    def home(s): s.R=np.eye(3); s.T=np.zeros(3)
    def X(s,p): return s.R@np.asarray(p,float)+s.T
    def G(s,name): 
        if name not in s.gid: s.gid[name]=len(s.gid)
        return s.gid[name]
    def _a(s,t,mat,grp,k,bc,br,p,mode=0,n=0): s.ps.append((t,s.mats[mat]['i'],s.G(grp) if grp is not None else -1,mode,k,bc,br,n,p))
    def ell(s,mat,grp,c,r,rot=None,k=3,mode=0):
        M=(np.eye(3) if rot is None else rotm(*rot))@s.R.T; c=s.X(c); s._a(0,mat,grp,k,c,max(r),[*c,*r,*M.ravel()],mode)
    def cap(s,mat,grp,a,b,r1,r2=None,k=3,mode=0):
        r2=r1 if r2 is None else r2; a=np.asarray(a,float); b=np.asarray(b,float)
        if np.linalg.norm(a-b)<=abs(r1-r2)+.01: return s.ell(mat,grp,tuple(a if r1>r2 else b),(max(r1,r2),)*3,None,k,mode)
        a=s.X(a); b=s.X(b)
        s._a(1,mat,grp,k,(a+b)/2,np.linalg.norm(a-b)/2+max(r1,r2),[*a,*b,r1,r2],mode)
    def chain(s,mat,grp,pts,rs,k=3,mode=0):
        for i in range(len(pts)-1): s.cap(mat,grp,pts[i],pts[i+1],rs[i],rs[i+1],k,mode)
    def crystal(s,mat,grp,a,b,r,n=6,tip=.35,tw=0,base=.8):
        a=s.X(a); b=s.X(b); ax=N(b-a); h=np.linalg.norm(b-a); u=N(np.cross(ax,(0,0,1) if abs(ax[2])<.9 else (1,0,0))); w=np.cross(ax,u); pl=[]
        th=h*(1-tip); sl=(1-base)*r/max(th,1)
        for i in range(n):
            q=tw+i*2*math.pi/n; d=u*math.cos(q)+w*math.sin(q)
            # stěna: od base*r dole po r nahoře
            m=N(d*th-ax*(r-base*r)); pl.append([*m,m@(a+d*base*r)])
            t=N(d*(h-th)+ax*r); pl.append([*t,t@b])
        pl.append([*(-ax),-ax@a]); s._a(2,mat,grp,0,(a+b)/2,h/2+r,np.array(pl).ravel().tolist(),0,len(pl))
    def rock(s,mat,grp,c,r,seed=0,n=16,box=.0,rot=(0,0,0),j=.16):
        """osekaný kámen: konvexní těleso z rovin kolem elipsoidu / kvádru"""
        rn=np.random.RandomState(seed); D=[N(v) for v in ((1,0,0),(-1,0,0),(0,1,0),(0,-1,0),(0,0,1),(0,0,-1))] if box else []
        i=np.arange(n)+.5; ph=np.arccos(1-2*i/n); th=math.pi*(1+5**.5)*i+rn.uniform(0,6)
        D+= [N(A(math.cos(t)*math.sin(p),math.cos(p),math.sin(t)*math.sin(p))+rn.uniform(-.18,.18,3)) for t,p in zip(th,ph)]
        r=np.asarray(r,float); M=rotm(*rot).T; c=s.X(c); pl=[]
        for q,d in enumerate(D[:23]):
            sup=np.linalg.norm(d*r); 
            if box and q>=6: sup=(np.abs(d)*r).sum()*(1-box*.0)*rn.uniform(.80,.90)
            elif not box: sup*=rn.uniform(1-j,1)
            w=s.R@(M@d); pl.append([*w,w@c+sup])
        s._a(2,mat,grp,0,c,max(r)*(1.5 if box else 1.12),np.array(pl).ravel().tolist(),0,len(pl))
    def poly(s,mat,grp,o,u,v,pts,t=1.2,e=3,by=0,bx=0,k=0,mode=0):
        o=s.X(o); u=s.R@N(u); v=s.R@np.asarray(v,float); v=N(v-u*(u@v)); w=np.cross(u,v); pts=np.asarray(pts,float); r=np.abs(pts).max(0); R=np.linalg.norm(pts,axis=1).max(); bend=abs(by)*r[1]**2+abs(bx)*r[0]**2
        s._a(3,mat,grp,k,o,R+t+bend+1,[*o,*u,*v,*w,t,e,by,bx,*pts.ravel()],mode,len(pts))
    def blade(s,mat,grp,a,b,w,t=1.4,side=None,curve=0,k=0,sharp=1.5,mode=0):
        """list / pramen srsti / pero od a do b"""
        a=np.asarray(a,float); b=np.asarray(b,float); L=np.linalg.norm(b-a); v=N(b-a); side=np.asarray(side if side is not None else (0,0,1),float); u=side-v*(side@v); u=N(u) if np.linalg.norm(u)>1e-3 else N(np.cross(v,(1,0,0)))
        P=[]; n=6
        for i in range(n+1): q=i/n; P.append((w*math.sin(math.pi*min(1,.12+q*.88))**(1/sharp)*(1 if q<.55 else ((1-q)/.45)**.75)+curve*q*q,q*L))
        for i in range(n-1,-1,-1): q=i/n; P.append((-w*math.sin(math.pi*min(1,.12+q*.88))**(1/sharp)*(1 if q<.55 else ((1-q)/.45)**.75)+curve*q*q,q*L))
        s.poly(mat,grp,a,u,v,P,t,w*.9,k=k,mode=mode)
    def stamp(s,p,rows,cols,ax='c',view='f',ref=None): s.st.append((s.X(p),rows,{c:hx(q) for c,q in cols.items()},view))
def rotm(ax,ay,az):
    x,y,z=[math.radians(q) for q in (ax,ay,az)]; cx,sx,cy,sy,cz,sz=math.cos(x),math.sin(x),math.cos(y),math.sin(y),math.cos(z),math.sin(z)
    return (np.array([[1,0,0],[0,cx,-sx],[0,sx,cx]])@np.array([[cy,0,sy],[0,1,0],[-sy,0,cy]])@np.array([[cz,-sz,0],[sz,cz,0],[0,0,1]])).T
def bez(p,n):
    p=[np.asarray(q,float) for q in p]; o=[]
    for i in range(n+1):
        t=i/n; q=p
        while len(q)>1: q=[q[j]*(1-t)+q[j+1]*t for j in range(len(q)-1)]
        o.append(q[0])
    return o
def camera(view,yaw,pitch):
    a,p=math.radians(yaw),math.radians(pitch); s,c=math.sin(a),math.cos(a)
    if view=='f': R=A(-c,0,s); F0=A(s,0,c)
    else: R=A(c,0,s); F0=A(-s,0,c)
    F=F0*math.cos(p)+A(0,1,0)*math.sin(p); U=A(0,1,0)*math.cos(p)-F0*math.sin(p); return R,U,F
def render(m,view='f',yaw=36,pitch=13,scale=1.0,SS=5,W=230,H=190,light=(-.52,.74,.50),lines=2.0,tiny=False):
    R,U,F=camera(view,yaw,pitch); L=N(np.array(light)); Lw=R*L[0]+U*L[1]+F*L[2]
    arr=(CP*len(m.ps))()
    for i,(t,ma,g,mo,k,bc,br,n,p) in enumerate(m.ps):
        a=arr[i]; a.type,a.mat,a.grp,a.mode,a.k,a.br,a.n=t,ma,g,mo,k,br,n; a.bc[:]=[float(q) for q in bc]; a.p[:len(p)]=[float(q) for q in p]
    w,h=W*SS,H*SS; I=lambda:np.zeros((h,w),np.int32); D=lambda c=1:np.zeros((h,w)+((c,) if c>1 else ()),np.float32)
    mat,grp,prm,dep,sh,nr=I(),I(),I(),D(),D(),D(3); f=lambda a:a.ctypes.data_as(ctypes.c_void_p)
    # měřítko: kamera se škáluje přes SS (jednotka = 1/scale px)
    cam=np.array([*R,*U,*F],np.float32); lt=np.array(Lw,np.float32)
    lib.render(arr,len(m.ps),W,H,SS,ctypes.c_float(-W/2/scale),ctypes.c_float(H*.80/scale),ctypes.c_float(scale),f(cam),f(lt),f(mat),f(grp),f(prm),f(dep),f(sh),f(nr))
    detail(m,mat,dep,sh,nr,R,U,F,-W/2/scale,H*.80/scale,scale*SS,L[0]*R+L[1]*U+L[2]*F)
    return pix(m,view,mat,grp,prm,dep,sh,nr,SS,W,H,(R*scale,U*scale,F),lines/scale,tiny)
# ---------- povrch: srst, šupiny, skála s prasklinami, dřevo, plech, látka, žíly, hvězdy
def _h(i,j,k,s=0): n=(i*374761393+j*668265263+k*2147483647+s*1274126177)&0xffffffff; n=((n^(n>>13))*1274126177)&0xffffffff; return ((n^(n>>16))&0xffff)/65535.
def noise3(P,s=0):
    I=np.floor(P).astype(np.int64); f=P-I; f=f*f*(3-2*f); o=0
    for a in(0,1):
        for b in(0,1):
            for c in(0,1): o=o+_h(I[:,0]+a,I[:,1]+b,I[:,2]+c,s)*(f[:,0] if a else 1-f[:,0])*(f[:,1] if b else 1-f[:,1])*(f[:,2] if c else 1-f[:,2])
    return o
def vor(P,s=0):
    I=np.floor(P).astype(np.int64); d1=np.full(len(P),9.); d2=np.full(len(P),9.); c1=np.zeros(len(P))
    for a in(-1,0,1):
        for b in(-1,0,1):
            for c in(-1,0,1):
                J=I+np.array((a,b,c)); h=[_h(J[:,0],J[:,1],J[:,2],s+q) for q in(1,2,3)]; q=np.stack([J[:,i]+.15+.7*h[i] for i in range(3)],1)-P; d=np.sqrt((q*q).sum(1)); n=d<d1; d2=np.where(n,d1,np.minimum(d2,d)); c1=np.where(n,h[0],c1); d1=np.where(n,d,d1)
    return d1,d2,c1
def detail(m,mat,dep,sh,nr,R,U,F,ox,oy,k,Lw):
    z=mat>=0; n=nr[z]; f=np.clip(1-np.abs(n[:,2]),0,1); b=np.clip(n[:,0]*.80-n[:,1]*.10,0,1); sh[z]+=(getattr(m,'rim',.42)*.62*np.clip((f-.52)/.48,0,1)**1.6*np.clip(b*1.5,0,1)).astype(np.float32); base=sh.copy()
    for nme in m.names:
        q=m.mats[nme]; pt=q.get('pat')
        if not pt: continue
        ys,xs=np.where(mat==q['i'])
        if not len(ys): continue
        P=(R[None]*((xs+.5)/k+ox)[:,None]+U[None]*(oy-(ys+.5)/k)[:,None]+F[None]*dep[ys,xs][:,None]).astype(float); n=nr[ys,xs]; d=np.zeros(len(ys)); sw=None
        for t in (pt if isinstance(pt,list) else [pt]):
            kd,f,a=t[:3]; tgt=t[3] if len(t)>3 else None; w=t[4] if len(t)>4 else None
            if kd=='fur':
                D=N(w if w is not None else (-.45,-1,.15)); Q=P-np.outer(P@D,D)*.80; v=noise3(Q/f,1)*.7+noise3(Q/f*2.1+7,2)*.3; d+=a*2*np.clip((v-.5)*1.7,-.6,.6)
            elif kd=='scale':
                b=P[:,1]/f; r=np.floor(b); u=(P[:,0]*.75+P[:,2]*.95)/(f*1.25)+.5*(r%2); u=u-np.floor(u)-.5; v=b-r; e=np.sqrt((u*2)**2*.9+(1-v)**2*1.1); d+=np.where(e>1.0,-a,a*.35*(1-e))
            elif kd=='rock':
                d1,d2,c=vor(P/f,5); d+=(c-.5)*a; cr=(d2-d1)<(w or .10); 
                if tgt: sw=(cr,tgt) if sw is None else sw
                else: d[cr]-=a*1.1
            elif kd=='crack':
                W=P+np.stack([noise3(P/8.+q*13.7,20+q)-.5 for q in range(3)],1)*9.; d1,d2,c=vor(W/f,5); d+=(c-.5)*a; k2=np.clip(noise3(P/17.+3.3,31)*2.6-.75,0,1.25)*(w or .10); cr=(d2-d1)<k2; sw=(cr,tgt); d[(d2-d1)<k2+.07]-=.05
            elif kd=='wood':
                v=P[:,0]*.35+P[:,2]*.35+noise3(P/(f*4),3)*f*3.4; d+=np.where((v/f-np.floor(v/f))<.30,-a,a*.2)
            elif kd=='wood2':
                v=P[:,1]+noise3(P/(f*4),3)*f*2; d+=np.where((v/f-np.floor(v/f))<.28,-a,a*.2)
            elif kd=='plate':
                u=(P[:,0]*.8+P[:,2]*.8)/f; v=P[:,1]/f+.5*(np.floor(u)%2); g=np.minimum(np.abs(u-np.round(u)),np.abs(v-np.round(v)))*f; d+=np.where(g<.55,-a,0)
            elif kd=='cloth':
                th=np.arctan2(P[:,2],P[:,0]+(w or 0)); v=np.sin(th*f+noise3(P/14,4)*4.4+P[:,1]*.02); d+=a*np.where(v<-.35,-1,np.where(v>.55,.55,0))
            elif kd=='vein':
                v=np.abs(noise3(P/f,6)-.5); cr=v<(w or .035); sw=(cr,tgt) if tgt else sw
                if not tgt: d[cr]-=a
            elif kd=='stripe':
                v=np.sin(P@N(w if w is not None else (1,.25,0))/f*6.283+noise3(P/(f*1.6),8)*4.5); cr=v>(a or .45); sw=(cr,tgt)
            elif kd=='star':
                C=np.floor(P/f).astype(np.int64); h=_h(C[:,0],C[:,1],C[:,2],11); q3=(C+.5)*f-P; cr=(h>.72)&(np.sqrt((q3*q3).sum(1))<a); sw=(cr,tgt)
            elif kd=='mot': v=noise3(P/f,9); d+=a*np.where(v>.62,1,np.where(v<.36,-1,0))
        q0=base[ys,xs]; w=.48+.52*np.exp(-((q0-.40)/.20)**2); sh[ys,xs]+=(d*w).astype(np.float32)
        if sw is not None:
            cr,tg=sw; z=cr; mat[ys[z],xs[z]]=m.mats[tg]['i']
RIM=[0]; TK=[.90,.0]
def pix(m,view,mat,grp,prm,dep,sh,nr,SS,W,H,cam,lines,tiny=False):
    B=lambda a:a.reshape(H,SS,W,SS,-1).transpose(0,2,1,3,4).reshape(H,W,SS*SS,-1)
    M,Gp,Dp,Sh,Nr=B(mat)[...,0],B(grp)[...,0],B(dep)[...,0],B(sh)[...,0],B(nr)
    cov=(M>=0).mean(2); a=cov>=.5; nm=len(m.names); wt=np.array([m.mats[n].get('w',1.) for n in m.names])
    cnt=np.stack([(M==i).sum(2)*wt[i] for i in range(nm)],2); mm=cnt.argmax(2); sel=M==mm[...,None]; c=np.maximum(sel.sum(2),1)
    s=(Sh*sel).sum(2)/c; d=np.where(sel,Dp,0).sum(2)/c; n=(Nr*sel[...,None]).sum(2)/c[...,None]
    for _ in range(2):
        acc=s*2.0; ww=np.full((H,W),2.0)
        for j,i,wg in((1,0,1),(-1,0,1),(0,1,1),(0,-1,1),(1,1,.6),(1,-1,.6),(-1,1,.6),(-1,-1,.6)):
            s2=np.roll(s,(j,i),(0,1)); ok=np.roll(a,(j,i),(0,1))&a&(np.roll(mm,(j,i),(0,1))==mm)&(np.abs(np.roll(d,(j,i),(0,1))-d)<3.2); e=wg*ok*np.exp(-((s2-s)/.13)**2); acc+=s2*e; ww+=e
        s=acc/ww
    g=np.zeros((H,W),int)
    for y,x in zip(*np.where(a)): g[y,x]=np.bincount(Gp[y,x][sel[y,x]]).argmax()
    tone=np.zeros((H,W),int)
    for i,nme in enumerate(m.names):
        q=m.mats[nme]; T=q.get('t',(.17,.30,.45,.62,.80)); T=tuple(v*TK[0]+TK[1] for v in T); z=a&(mm==i); t=np.digitize(s+q.get('b',0),T)+1
        if q.get('gloss'): hv=N(np.array([-.52,.74,1.5])); t=np.where((n@hv)/np.maximum(np.linalg.norm(n,axis=2),1e-6)>q['gloss'],6,t)
        t=np.clip(t,1,6); tone[z]=t[z]
    # osamělé tóny pryč
    for _ in range(2):
        t2=tone.copy()
        for y in range(1,H-1):
            for x in np.where(a[y])[0]:
                if x<1 or x>W-2: continue
                nb=[tone[y+j,x+i] for j,i in((1,0),(-1,0),(0,1),(0,-1)) if a[y+j,x+i] and mm[y+j,x+i]==mm[y,x]]
                if len(nb)>=3 and tone[y,x] not in nb: t2[y,x]=int(np.median(nb))
        tone=t2
    # vnitřní linky: vzdálenější strana hloubkového skoku
    ln=np.zeros((H,W),bool)
    for j,i in((1,0),(-1,0),(0,1),(0,-1)):
        d2=np.roll(d,(j,i),(0,1)); a2=np.roll(a,(j,i),(0,1)); g2=np.roll(g,(j,i),(0,1)); m2=np.roll(mm,(j,i),(0,1)); dd=d2-d
        soft=np.array([m.mats[n_].get('soft',0) for n_ in m.names],bool)
        ln|=a&a2&((dd>lines*2.2)|((g2!=g)&(dd>lines*.45)))&~(soft[mm]&soft[m2]&(dd<lines*3))
    p=np.pad(a,1); bd=a&~(p[:-2,1:-1]&p[2:,1:-1]&p[1:-1,:-2]&p[1:-1,2:])
    rgb=np.zeros((H,W,4),np.uint8); 
    for i,nme in enumerate(m.names):
        z=a&(mm==i); q=m.mats[nme]; r=q['r']; t=tone.copy(); lt=q.get('line',1)
        t[ln]=np.minimum(t[ln],lt); 
        if not q.get('glow'): t[bd]=0
        else: t[bd]=np.minimum(t[bd],q.get('glow'))
        rgb[z,:3]=r[t[z]]; rgb[z,3]=255
    R,U,F=cam
    for si,(p3,rows,cols,vw) in enumerate(m.st):
        if vw!=view or (tiny and si>1): continue
        if tiny: B_=cols.get('B',(10,10,30)); rows=['IB','BB'] if si==0 else ['B','B']; cols=dict(B=B_,I=(255,255,255))
        p3=np.asarray(p3,float); x=int(round(p3@R+W/2)); y=int(round(H*.80-p3@U)); rh=len(rows); rw=max(len(q) for q in rows)
        for j,l in enumerate(rows):
            for i,ch in enumerate(l):
                if ch in cols: 
                    Y,X=y-rh//2+j,x-rw//2+i
                    if 0<=Y<H and 0<=X<W and rgb[Y,X,3]: rgb[Y,X,:3]=cols[ch]
    ys,xs=np.where(rgb[...,3]>0); LAST[:]=[R,U,W/2-xs.min(),H*.80-ys.min()]; return rgb[ys.min():ys.max()+1,xs.min():xs.max()+1]
def sheet(ims,path,S=4,bg=(168,208,140),H=None,pad=8):
    H=H or max(i.shape[0] for i in ims)+pad; W=sum(i.shape[1]+pad for i in ims)+pad; o=Image.new('RGBA',(W*S,(H+pad)*S),(*bg,255)); x=pad
    for i in ims: q=Image.fromarray(i); o.alpha_composite(q.resize((q.width*S,q.height*S),0),(x*S,(H-i.shape[0])*S)); x+=i.shape[1]+pad
    o.convert('RGB').save(path); return o.size
def grid(ims,path,cols=5,S=3,cw=130,ch=140,bg=(168,208,140),lab=None):
    from PIL import ImageDraw
    n=len(ims); rows=(n+cols-1)//cols; o=Image.new('RGB',(cols*cw*S,rows*ch*S),bg); d=ImageDraw.Draw(o)
    for k,i in enumerate(ims):
        q=Image.fromarray(i).resize((i.shape[1]*S,i.shape[0]*S),0); x=(k%cols)*cw*S+(cw*S-q.width)//2; y=(k//cols+1)*ch*S-q.height-2*S; o.paste(q,(x,y),q)
        if lab: d.text(((k%cols)*cw*S+4,(k//cols)*ch*S+2),lab[k],fill=(20,40,20))
    o.save(path); return o.size
