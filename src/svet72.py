"""7.2: věci do světa podle Milanových obrázků z Gemini (13 listů + dřívější list městských a tajných věcí), převedené do pixelů ve velikosti hry.
výstup: assets/svet.png + svetkusy.js (SVE = [x,y,w,h]). Použití: python3 svet72.py <složka hry>"""
import sys,cv2,json,numpy as np
sys.path.insert(0,'.')
from mice68 import stred,km,dopix
from scipy import ndimage as ndi
OUT=sys.argv[1].rstrip('/')+'/'; S='src/gem_predlohy/'
# jméno: (list, řada, sloupec, výška ve hře, počet barev)
K=dict(studna=(0,0,0,56,20),mlynek=(0,0,1,92,18),vozik=(0,1,0,42,16),bedny=(0,1,1,44,18),fontana=(0,1,2,56,20),
 fistrom=(3,0,0,74,18),bleskstrom=(3,0,1,66,20),bleskvez=(3,0,2,104,18),civka=(3,1,0,76,22),fikrystal=(3,1,1,44,16),
 vodopad=(4,0,0,72,22),skalnik=(4,0,1,92,20),dulni=(4,0,2,46,20),muzik=(4,1,0,48,16),rozhledna=(4,1,1,104,18),hnizdo=(4,1,2,54,20),
 pralesak=(5,0,0,108,22),kaprad=(5,0,1,34,14),rudokvet=(5,0,2,48,16),totem=(5,1,0,76,18),sloup=(5,1,1,72,20),lackovka=(5,1,2,54,20),
 hydrant=(6,0,0,32,14),skokan=(6,0,1,32,14),tunel=(6,0,2,38,16),houpacka=(6,1,0,34,14),kostlav=(6,1,1,34,14),pantofle=(6,1,2,54,18),
 ponozka=(7,0,0,84,22),klicak=(7,0,1,84,22),destnik=(7,0,2,76,20),kufry=(7,1,0,74,24),hodiny=(7,1,1,72,22),ovladac=(7,1,2,78,24),
 stalagmit=(8,0,0,52,16),modrohub=(8,0,1,48,18),geoda=(8,0,2,46,18),zkamen=(8,1,0,42,16),lucerna=(8,1,1,58,18),zlatokam=(8,1,2,44,16),
 utes=(9,0,0,42,20),vrak=(9,0,1,84,22),chaluha=(9,0,2,50,16),boje=(9,1,0,66,20),clun=(9,1,1,44,20),leknin=(9,1,2,23,16),
 majka=(10,0,0,100,24),lampiony=(10,0,1,62,24),dynevuz=(10,0,2,48,22),vanoc=(10,1,0,92,26),ledhvez=(10,1,1,62,16),rachejtle=(10,1,2,44,22),
 gejzir=(11,0,0,74,18),lavamisa=(11,0,1,36,18),obsbrana=(11,0,2,74,16),ohkrystal=(11,1,0,44,16),ohruze=(11,1,1,48,18),ohniste=(11,1,2,52,20),
 rozcestnik=(12,0,0,40,14),kvetbrana=(12,0,1,74,22),vratka=(12,0,2,34,14),kamlampa=(12,1,0,54,16),seno=(12,1,1,48,16),brectan=(12,1,2,38,20))
def rd(p,zel=0):
    I=cv2.cvtColor(cv2.imread(S+p),cv2.COLOR_BGR2RGB).astype(np.float32); R,G,B=I[...,0],I[...,1],I[...,2]
    if zel: d=np.abs(I-np.array([0,255,0],np.float32)).sum(2); m=G-np.maximum(R,B)
    else: d=np.abs(I-np.array([255,0,255],np.float32)).sum(2); m=np.minimum(R,B)-G
    a=np.clip((d-130)/90,0,1); a[m>62]=0; e=cv2.erode((a>.5).astype(np.uint8),np.ones((5,5),np.uint8)); kr=(a>0)&(e<1); sp=np.where(kr|(m>30),np.clip(m-6,0,None)*.9,0)
    if zel: I[...,1]-=sp
    else: I[...,0]-=sp; I[...,2]-=sp
    return I,a
def cista(A,mn=26):
    """pryč s osamocenými smítky (jiskry, dým, listí ve vzduchu)"""
    L,n=ndi.label(A>.5,np.ones((3,3))); 
    if n<2: return A
    v=ndi.sum(A>.5,L,range(1,n+1)); hl=v.max(); A=A.copy()
    for i,q in enumerate(v,1):
        if q<max(mn,hl*.004): A[L==i]=0
    return A
def kus(I,a,ry,sl,cols=3,rows=2,y=None):
    H,W=a.shape; y0,y1=ry*H//rows,(ry+1)*H//rows; x0,x1=sl*W//cols,(sl+1)*W//cols
    A=cista(a[y0:y1,x0:x1]); ys,xs=np.where(A>.5); y2,y3,x2,x3=ys.min(),ys.max()+1,xs.min(),xs.max()+1; return np.dstack([I[y0:y1,x0:x1],A])[y2:y3,x2:x3]
def obrys(C,a,pal,tm):
    """tmavý obrys, ale tenké věci (větve, klíče, jiskry, lana) si nechají svou barvu"""
    P=C[a]; o=C.copy(); o[a]=pal[((P[:,None]-pal[None])**2*np.array([.9,1.2,.7],np.float32)).sum(2).argmin(1)]
    b=np.pad(a,1); vn=a&b[:-2,1:-1]&b[2:,1:-1]&b[1:-1,:-2]&b[1:-1,2:]; kr=a&~vn; u=ndi.binary_dilation(vn,np.ones((3,3)))
    o[kr&u]=tm; t=kr&~u; o[t]=o[t]*.86; o[~a]=0; return np.dstack([np.clip(o,0,255),a*255]).astype(np.uint8)
def prevod(c,h,npal,tma=.55,sv=1.):
    H,W=c.shape[:2]; sc=h/H; N=int(np.ceil(max(H,W)*sc))+6; C,A=stred(np.pad(c,((20,20),(20,20),(0,0))),0,W/2+20,H/2+20,sc,N); A0=A.copy()
    L,n=ndi.label(A,np.ones((3,3)))
    if n>1:
        for i,q in enumerate(ndi.sum(A,L,range(1,n+1)),1):
            if q<5: A[L==i]=False
    if sv!=1: C=np.clip(C*sv,0,255)
    pal=km(C[A],npal); lum=pal@np.array([.3,.59,.11],np.float32); tm=pal[lum.argmin()]*tma+np.array([6,5,10]); Z=obrys(C,A,pal,tm); ys,xs=np.where(Z[...,3]>0); return Z[ys.min():ys.max()+1,xs.min():xs.max()+1]
def najdi(p):
    """dřívější listy nemají pravidelnou mřížku: věci se najdou samy, zleva doprava po řadách"""
    I,a=rd(p); m=ndi.binary_dilation(a>.5,np.ones((9,9))); L,n=ndi.label(m); O=[]
    for i,s in enumerate(ndi.find_objects(L),1):
        A=np.where(L[s]==i,a[s],0); ys,xs=np.where(A>.5)
        if len(ys)<500: continue
        O.append((s[0].stop,(s[0].start+s[0].stop)/2,s[1].start,np.dstack([I[s],cista(A)])[ys.min():ys.max()+1,xs.min():xs.max()+1]))
    H=a.shape[0]; O.sort(key=lambda q:(int(q[1]*3/H),q[2])); return [q[3] for q in O]
def snih(Z,k=.72,t=2):
    q=Z.copy(); a=q[...,3]>0; H=len(a)
    for x in range(a.shape[1]):
        ys=np.where(a[:,x])[0]
        if len(ys)<5 or ys[0]>H*k: continue
        n=t+((x*7)%3==0); q[ys[0]+1:ys[0]+1+n,x,:3]=(246,250,255); q[ys[0]+1+n,x,:3]=(190,210,236)
    q[~a]=0; return q
def sbal(R,W,jm,js,var,kom):
    x=y=rh=0; P={}
    for n in sorted(R,key=lambda n:-R[n].shape[0]):
        h,w=R[n].shape[:2]
        if x+w+2>W: x=0; y+=rh+2; rh=0
        P[n]=[x,y,w,h]; x+=w+2; rh=max(rh,h)
    A=np.zeros((y+rh+2,W,4),np.uint8)
    for n,(x,y,w,h) in P.items(): A[y:y+h,x:x+w]=R[n]
    cv2.imwrite(OUT+'assets/'+jm+'.png',cv2.cvtColor(A,cv2.COLOR_RGBA2BGRA)); open(OUT+js,'w').write("'use strict';\n/* "+kom+" */\nFILES.push('"+jm+"');\nconst "+var+"="+json.dumps(P,separators=(',',':'))+";\n"); print(jm,A.shape,len(P)); return P
if __name__=='__main__':
    LI={}; R={}
    for n,(i,ry,sl,h,p) in K.items():
        if i not in LI: LI[i]=rd(f'svet72/s{i:02d}.jpg',i==3)
        R[n]=prevod(kus(*LI[i],ry,sl),h,p,sv={'bleskvez':1.12,'kaprad':1.15,'chaluha':1.15,'klicak':1.1}.get(n,1.))
        if n=='gejzir':
            q=R[n][...,:3].astype(int); m=(q.min(2)>120)&(np.minimum(q[...,0],q[...,2])>=q[...,1]-2); g=q.mean(2); R[n][m,:3]=np.stack([g-6,g+2,g+6],-1).clip(0,255)[m]
    # dřívější listy: město a tajná místa (pořadí = pořadí na listu), None = nepoužije se
    for p,L in (('k3_mesto',['lampa0/56','lampa1/56','lavicka/36','','','schranka/34','vestnik/44','stanek/58','kvetvuz/46','packa/54','kolo/38','balon/56','piknik/34','ul/40','strasak/48']),
                ('k6_tajne',['svatyne/54','portal0/64','portal1/64','','','ohen/40','stan/46','dumstrom/104','pramen/58','zebra/56','vagon/50','oblouk/68'])):
        O=najdi(p+'.jpg')
        for q,z in zip(O,L):
            if z: n,h=z.split('/'); R[n]=prevod(q,int(h),20); K[n]=0
    # nádech pozadí na skle a vodě
    for n in('portal1','fontana','vodopad','pramen','ledhvez','leknin','lampa1','lucerna'):
        q=R[n][...,:3].astype(int); m=(np.minimum(q[...,0],q[...,2])-q[...,1]>26)&(R[n][...,3]>0); q[m,0]=q[m,1]; R[n][...,:3]=q.clip(0,255).astype(np.uint8) if n!='portal1' else R[n][...,:3]
    ZIM='studna mlynek vozik bedny fontana fistrom bleskstrom civka fikrystal muzik rozhledna pralesak totem sloup hydrant skokan tunel houpacka kostlav pantofle clun vrak boje rozcestnik kvetbrana vratka kamlampa seno brectan lavicka schranka vestnik stanek kvetvuz packa kolo balon ul strasak svatyne portal0 stan dumstrom vagon oblouk dulni hnizdo zebra lampa0 lampa1 rudokvet lackovka kaprad piknik destnik lucerna'.split()
    for n in ZIM: R[n+'3']=snih(R[n],.8 if n in('fistrom','pralesak','dumstrom') else .72)
    P=sbal(R,1024,'svet','svetkusy.js','SVE','věci do světa, dělá je src/svet72.py')
    # ---------- sedmý druh trávy: fialová pro Bouřkový ostrov, stejným postupem jako priroda69.py
    src=open('priroda69.py' if __import__('os').path.exists('priroda69.py') else 'src/priroda69.py').read(); i=src.index("TR=['jaro'"); j=src.index("VR=13; VD=11"); G_={'np':np,'cv2':cv2,'stred':stred,'km':km,'OUT':OUT}; exec(src[i:j],G_); TW=G_['TW']; VR,VD=13,11
    def travnik(c,npal):
        H,W=c.shape[:2]; sc=75/W; N=82; C,A=stred(np.pad(c,((20,20),(20,20),(0,0))),0,W/2+20,H/2+20,sc,N); pal=km(C[A],npal); pal=pal[pal[:,1]<pal[:,2]]; o=np.zeros((N,N,4),np.uint8); q=C[A]; k=((q[:,None]-pal[None])**2).sum(2).argmin(1); l=pal@np.array([.3,.59,.11],np.float32); z=l[:,None]+(pal-l[:,None])*.72; z=z*1.04+2
        o[A,:3]=np.clip(z[k],0,255); o[A,3]=255; ys,xs=np.where(A); return o[ys.min():ys.max()+1,xs.min():xs.max()+1]
    T0=cv2.cvtColor(cv2.imread(OUT+'assets/trava.png',-1),cv2.COLOR_BGRA2RGBA)[:6*(TW+2)]; o=travnik(kus(*LI[3],1,2),13); L,M=G_['svar'](o); G=np.zeros((TW+2,T0.shape[1],4),np.uint8); M[...,3]=255; G[:TW,:TW]=M; a=L[:VR].copy(); b=L[-VD:].copy()
    for x in range(TW): a[VR-1-(x*7%5)%4:,x]=0; b[:(x*5%7)%4,x]=0
    G[:VR,TW+2:TW*2+2]=a; G[:VD,TW*2+4:TW*3+4]=b; G[:TW,TW*3+6:TW*3+13]=o[6:6+TW,:7]; G[:TW,TW*3+16:TW*3+23]=o[6:6+TW,-7:]; cv2.imwrite(OUT+'assets/trava.png',cv2.cvtColor(np.vstack([T0,G]),cv2.COLOR_RGBA2BGRA))
    # přehled s postavičkou pro srovnání
    ch=cv2.cvtColor(cv2.imread(OUT+'assets/chars.png',-1),cv2.COLOR_BGRA2RGBA)[:38,:36]
    Z=3; V=np.zeros((1700//Z*2,2400//Z,3),np.uint8); V[:]=(110,170,96); x=y=6; rh=0
    for n in K:
        q=R[n]; h,w=q.shape[:2]
        if x+w+44>V.shape[1]: x=6; y+=rh+8; rh=0
        for s,xx in((q,x),(ch,x+w+1)):
            hh,ww=s.shape[:2]; yy=y+max(h,38)-hh; m=s[...,3]>0
            if yy+hh<V.shape[0] and xx+ww<V.shape[1]: V[yy:yy+hh,xx:xx+ww][m]=s[m][:,:3]
        x+=w+40; rh=max(rh,h,38)
    V=V[:y+rh+8]; cv2.imwrite('t/svet72.png',cv2.cvtColor(cv2.resize(V,None,fx=Z,fy=Z,interpolation=cv2.INTER_NEAREST),cv2.COLOR_RGB2BGR)); print(V.shape)
