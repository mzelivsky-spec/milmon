"""příroda na mapy podle Milanových obrázků z Gemini, převedená do stejně velkých pixelů jako Milmoni (1 bod = 1 herní bod)
výstup: assets/priroda.png + prirodakusy.js (PRI = [x,y,w,h]), tráva zvlášť assets/trava.png"""
import sys,cv2,json,numpy as np
sys.path.insert(0,'.')
from mice68 import stred,km,dopix
S='src/gem_predlohy/priroda/'; OUT=sys.argv[1] if len(sys.argv)>1 else 'g69/'
F={1:'1_more',2:'2_hory',3:'3_sopka',4:'4_trava',5:'5_les'}; BOD={1:4.267,2:7.111,3:5.333,4:4.267,5:4.267}
# jméno: (obrázek, řada, sloupec, výška ve hře, počet barev)
K=dict(palma1=(1,0,0,62,18),palma2=(1,0,1,57,18),koral=(1,0,2,31,18),drevo=(1,1,0,27,14),hrad=(1,1,1,38,14),rakos=(1,1,2,34,16),
 smrk=(2,0,0,64,16),smrksnih=(2,0,1,64,18),balvan=(2,0,2,32,14),mech=(2,1,0,32,18),kmen=(2,1,1,27,18),kvetker=(2,1,2,27,18),
 uhel=(3,0,0,62,12),uhelzar=(3,0,1,62,16),obsidian=(3,0,2,38,14),lavakam=(3,1,0,32,16),vyvod=(3,1,1,30,14),popelker=(3,1,2,31,12),
 dub=(5,0,0,72,20),briza=(5,0,1,70,20),houby=(5,0,2,32,14),parez=(5,1,0,34,20),krystal=(5,1,1,40,18),krapnik=(5,1,2,42,20))
def rd(i):
    I=cv2.cvtColor(cv2.imread(S+F[i]+'.jpg'),cv2.COLOR_BGR2RGB).astype(np.float32); d=np.abs(I-np.array([255,0,255],np.float32)).sum(2); a=np.clip((d-130)/90,0,1)
    m=np.minimum(I[...,0],I[...,2])-I[...,1]; e=cv2.erode((a>.5).astype(np.uint8),np.ones((9,9),np.uint8) if i==4 else np.ones((5,5),np.uint8)); kr=(a>0)&(e<1); sp=np.where(kr,np.clip(m-8,0,None)*.85,0); I[...,0]-=sp; I[...,2]-=sp; return I,a
def epx(A):
    """zdvojnásobení pixelové kresby bez rozmazání (hory jsou v předloze ve větších bodech než zbytek)"""
    H,W=A.shape[:2]; P=np.pad(A,((1,1),(1,1),(0,0)),'edge'); c=P[1:-1,1:-1]; u,d,l,r=P[:-2,1:-1],P[2:,1:-1],P[1:-1,:-2],P[1:-1,2:]; q=lambda a,b:np.abs(a.astype(int)-b.astype(int)).sum(2)<26
    O=np.zeros((H*2,W*2,4),A.dtype); w=lambda m,a,b:np.where(m[...,None],a,b)
    O[0::2,0::2]=w(q(u,l)&~q(u,r)&~q(l,d),u,c); O[0::2,1::2]=w(q(u,r)&~q(u,l)&~q(r,d),u,c); O[1::2,0::2]=w(q(d,l)&~q(d,r)&~q(l,u),d,c); O[1::2,1::2]=w(q(d,r)&~q(d,l)&~q(r,u),d,c); return O
def kus(I,a,i,ry,sl,cols=3):
    H,W=a.shape; y0,y1=ry*H//2,(ry+1)*H//2; x0,x1=sl*W//cols,(sl+1)*W//cols
    if i==2: y0,y1=(0,345) if ry==0 else (375,683)
    if i in(3,): y0,y1=(0,345) if ry==0 else (365,683)
    if i==5: y0,y1=(0,345) if ry==0 else (375,683)
    A=a[y0:y1,x0:x1]; ys,xs=np.where(A>.5); y2,y3,x2,x3=ys.min(),ys.max()+1,xs.min(),xs.max()+1; c=np.dstack([I[y0:y1,x0:x1],A])[y2:y3,x2:x3]; return c
def prevod(c,h,npal,bod):
    H,W=c.shape[:2]; n=H/bod
    if h>n*1.25:   # nejdřív na vlastní mřížku, pak zdvojnásobit
        gh,gw=max(1,round(H/bod)),max(1,round(W/bod)); C,A=stred(np.pad(c,((8,8),(8,8),(0,0))),0,W/2+8,H/2+8,1/bod,max(gh,gw)+4); N=max(gh,gw)+4; G=np.dstack([np.clip(C,0,255),A*255]).astype(np.uint8)
        G=epx(G); c=cv2.resize(G,None,fx=6,fy=6,interpolation=cv2.INTER_NEAREST).astype(np.float32); c[...,3]/=255; ys,xs=np.where(c[...,3]>.5); c=c[ys.min():ys.max()+1,xs.min():xs.max()+1]; H,W=c.shape[:2]
    sc=h/H; N=int(np.ceil(max(H,W)*sc))+6; C,A=stred(np.pad(c,((20,20),(20,20),(0,0))),0,W/2+20,H/2+20,sc,N); P=C[A]; pal=km(P,npal); lum=pal@np.array([.3,.59,.11],np.float32); tm=pal[lum.argmin()]*.7+np.array([6,5,10])
    Z=dopix(C,A,pal,tm); ys,xs=np.where(Z[...,3]>0); return Z[ys.min():ys.max()+1,xs.min():xs.max()+1]
def hsv(Z,f):
    q=Z.copy(); h=cv2.cvtColor(q[...,:3],cv2.COLOR_RGB2HSV).astype(np.float32); m=q[...,3]>0; h2=f(h.copy(),m); q[...,:3]=cv2.cvtColor(np.clip(h2,0,255).astype(np.uint8),cv2.COLOR_HSV2RGB); q[~m]=0; return q
def obdobi(Z,kind):
    """listnaté stromy ve čtyřech obdobích: mění se jen zelené body"""
    zel=lambda h:(h[...,0]>24)&(h[...,0]<95)&(h[...,1]>55)
    def jaro(h,m): z=zel(h)&m; h[z,0]=h[z,0]*.86+4; h[z,2]=np.minimum(255,h[z,2]*1.14+8); return h
    def podzim(h,m): z=zel(h)&m; h[z,0]=np.interp(h[z,2],[40,120,230],[6,13,21]); h[z,1]=np.minimum(235,h[z,1]*1.12+30); h[z,2]=np.minimum(250,h[z,2]*1.2+18); return h
    def zima(h,m): z=zel(h)&m; v=h[z,2]; h[z,0]=np.where(v>105,104,100); h[z,1]=np.where(v>130,18,np.where(v>95,52,110)); h[z,2]=np.where(v>130,250,np.where(v>95,214,np.minimum(200,v*1.35+30))); return h
    return [hsv(Z,jaro),Z,hsv(Z,podzim),hsv(Z,zima)]
def snih(Z,k=.34):
    """zimní poprašek na horní hrany věcí"""
    q=Z.copy(); a=q[...,3]>0; H=len(a)
    for x in range(a.shape[1]):
        ys=np.where(a[:,x])[0]
        if len(ys)<4 or ys[0]>H*.72: continue
        n=2+((x*7)%3==0); q[ys[0]+1:ys[0]+1+n,x,:3]=(246,250,255); q[ys[0]+1+n,x,:3]=(190,210,236)
    return q
I={i:rd(i) for i in F}; R={}
for n,(i,ry,sl,h,p) in K.items():
    Z=prevod(kus(*I[i],i,ry,sl),h,p,BOD[i])
    if n in('dub','briza'):
        for s,q in enumerate(obdobi(Z,n)): R[f'{n}{s}']=q
    else:
        R[n]=Z
        if n in('balvan','mech','kmen','parez','kvetker','koral','drevo'): R[n+'3']=snih(Z)
        if n=='kvetker': R[n+'2']=obdobi(Z,n)[2]
        if n=='rakos': R[n+'3']=obdobi(Z,n)[2]
        if n=='parez': R[n+'2']=obdobi(Z,n)[2]
# trsy pískové trávy: z písečného čtverce zůstanou jen stébla
q=kus(*I[4],4,1,1); C,A=stred(np.pad(q,((20,20),(20,20),(0,0))),0,q.shape[1]/2+20,q.shape[0]/2+20,60/q.shape[1],70); m=(A&(C[...,1]>=C[...,0]-10)&(C.sum(2)<560)).astype(np.uint8); m=cv2.morphologyEx(m,cv2.MORPH_CLOSE,np.ones((2,2),np.uint8)); n,L,st,_=cv2.connectedComponentsWithStats(cv2.dilate(m,np.ones((3,3),np.uint8)),connectivity=8)
for j,k in enumerate(sorted(range(1,n),key=lambda k:-st[k,4])[:3]):
    M=(L==k)&(m>0); Z=np.dstack([np.clip(C,0,255),M*255]).astype(np.uint8); Z[~M]=0; ys,xs=np.where(M); R[f'trs{j}']=Z[ys.min():ys.max()+1,xs.min():xs.max()+1]
W=512; x=y=rh=0; P={}
for n in sorted(R,key=lambda n:-R[n].shape[0]):
    h,w=R[n].shape[:2]
    if x+w+2>W: x=0; y+=rh+2; rh=0
    P[n]=[x,y,w,h]; x+=w+2; rh=max(rh,h)
A=np.zeros((y+rh+2,W,4),np.uint8)
for n,(x,y,w,h) in P.items(): A[y:y+h,x:x+w]=R[n]
cv2.imwrite(OUT+'assets/priroda.png',cv2.cvtColor(A,cv2.COLOR_RGBA2BGRA))
# ---------- tráva: souvislý porost 2x2 políčka, který navazuje do všech stran, k tomu horní stébla, spodní okraj a boky
TR=['jaro','leto','podzim','zima','pisek','popel']; TW=56
OB=cv2.cvtColor(cv2.imread(OUT+'assets/objects.png',-1),cv2.COLOR_BGRA2RGBA)
def stary(s):
    q=OB[s*122:s*122+35,196:224]; return q[q[...,3]>0][:,:3].astype(np.float32).mean(0)
def travnik(c,npal,t):
    H,W=c.shape[:2]; sc=75/W; N=82; C,A=stred(np.pad(c,((20,20),(20,20),(0,0))),0,W/2+20,H/2+20,sc,N); pal=km(C[A],npal); f=np.minimum(pal[:,0],pal[:,2])-pal[:,1]; pal=pal[(f<9)|(pal[:,0]>200)&(pal[:,1]<170)] if t!=4 else pal[(f<4)&(pal[:,0]-pal[:,1]<48)]
    o=np.zeros((N,N,4),np.uint8); P=C[A]; k=((P[:,None]-pal[None])**2).sum(2).argmin(1); m=pal[k].mean(0); q=pal.copy()
    # ať tráva nesvítí víc než zbytek mapy: odstín se přiblíží dosavadní trávě a ubere se sytost
    if t<4: q=q+(stary(t)-m)*[.42,.42,.2,.35][t]
    l=q@np.array([.3,.59,.11],np.float32); q=l[:,None]+(q-l[:,None])*[.9,.95,.86,1,.92,1][t]
    o[A,:3]=np.clip(q[k],0,255); o[A,3]=255; ys,xs=np.where(A); return o[ys.min():ys.max()+1,xs.min():xs.max()+1]
def rez(D):
    H,ov=D.shape; E=D.copy()
    for y in range(1,H):
        for x in range(ov): E[y,x]+=E[y-1,max(0,x-1):x+2].min()
    x=int(E[-1].argmin()); r=[0]*H
    for y in range(H-1,-1,-1):
        r[y]=x
        if y: a=max(0,x-1); x=a+int(E[y-1,a:x+2].argmin())
    return r
def svar(o,ov=7):
    """vodorovně i svisle navazující kus: v překryvu se najde nejméně viditelný řez"""
    x0=(o.shape[1]-TW-ov)//2; L=o[:,x0:x0+TW].copy(); R_=o[:,x0+TW:x0+TW+ov]
    for y,x in enumerate(rez(np.abs(L[:,:ov].astype(int)-R_.astype(int)).sum(2).astype(float))): L[y,:x]=R_[y,:x]
    y0=(len(L)-TW-ov)//2+1; M=L[y0:y0+TW].copy(); D=L[y0+TW:y0+TW+ov]
    for x,y in enumerate(rez(np.abs(M[:ov].astype(int)-D.astype(int)).sum(2).astype(float).T)): M[:y,x]=D[:y,x]
    return L,M
VR=13; VD=11
G=np.zeros((6*(TW+2),TW+2+TW+2+TW+2+24,4),np.uint8)
for t in range(6):
    o=travnik(kus(*I[4],4,t//3,t%3),13,t); L,M=svar(o); y=t*(TW+2); M[...,3]=255; G[y:y+TW,:TW]=M
    a=L[:VR].copy()      # horní stébla: dole roztřepená, ať do porostu nenavazují rovnou čarou
    b=L[-VD:].copy()
    for x in range(TW): a[VR-1-(x*7%5)%4:,x]=0; b[:(x*5%7)%4,x]=0
    G[y:y+VR,TW+2:TW*2+2]=a; G[y:y+VD,TW*2+4:TW*3+4]=b
    G[y:y+TW,TW*3+6:TW*3+13]=o[6:6+TW,:7]; G[y:y+TW,TW*3+16:TW*3+23]=o[6:6+TW,-7:]
cv2.imwrite(OUT+'assets/trava.png',cv2.cvtColor(G,cv2.COLOR_RGBA2BGRA)); TH=VR
open(OUT+'prirodakusy.js','w').write("'use strict';\nFILES.push('priroda','trava');\n/* výřezy přírody, dělá je skript src/priroda69.py */\nconst PRI="+json.dumps(P,separators=(',',':'))+f",TRV={{w:{TW},vr:{VR},vd:{VD}}};\n")
print(A.shape,{n:v[2:] for n,v in P.items()})
