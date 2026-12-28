# opravy barev u jednotlivých Milmonů (načítá gem79.py)
def ruz(c): R,G,B=c[...,0],c[...,1],c[...,2]; return (B>G*1.10)&(R>G*1.10)&(B>R*.36)
def zel(c,q=.62): R,G,B=c[...,0],c[...,1],c[...,2]; return (G>R*.93)&(B<G*q)
def dej(c,z,b,l=None): l=lum(c) if l is None else l; c[z]=np.clip(l[...,None]*np.array(b,np.float32),0,255)[z]
def bliz(a,r): return cv2.dilate(a.astype(np.uint8),cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(2*r+1,2*r+1)))>0
OHEN=(1.62,.86,.20); ZLATO=(1.30,.98,.36); PISEK=(1.22,.98,.62)
def zhar(c,z):
    """lem plamene: od tmavě rudé po oranžovou podle jasu"""
    l=np.clip(lum(c)*1.05,46,210); dej(c,z,OHEN,l)
@uprava('Ursamaul')
def _(c,m,b,p,O):
    R,G,B=c[...,0],c[...,1],c[...,2]; oh=m&(R>215)&(G>105)&(B<120); z=m&ruz(c); bl=bliz(oh,9)&(R>120); f=(R>G*1.9)&~bl; zhar(c,z&bl); c[...,2]=np.where(z&f,np.minimum(B,G*1.05),B); dej(c,z&~bl&~f,(1,.98,1.02))
@uprava('Orchestron')
def _(c,m,b,p,O):
    z=m&ruz(c); l=lum(c); s=z&(l>135); dej(c,z&~s,(1.28,.95,.48)); dej(c,s,(1.06,1,.92)); s=m&(c[...,2]>c[...,1]*1.02)&(c[...,0]>c[...,1]*1.02); dej(c,s,(1.08,1,.86))
    for w in ((70,122,160,216),(396,440,205,240)) if b==0 else (): m&=~okno(m.shape,*w)|(c[...,0]>c[...,2]*1.6)
@uprava('Harvesthorn')
def _(c,m,b,p,O):
    R,G,B=c[...,0],c[...,1],c[...,2]; l=lum(c); z=m&zel(c,.8)&(G>B*1.12); hor=bliz(m&(R>200)&(G>90)&(G<R*.92)&(B<130),12); zhar(c,z&(l>62)&hor); dej(c,z&((l<=62)|~hor),(1.22,.98,.66)); q=m&(G>R*1.0)&(lum(c)>110)&(B<G*.7); zhar(c,q)
@uprava('Moirachne')
def _(c,m,b,p,O):
    R,G,B=c[...,0],c[...,1],c[...,2]; s=1-c.min(2)/np.maximum(c.max(2),1); z=m&(G>R*.97)&(G>B*1.05); dej(c,z&(s>.30),ZLATO); dej(c,z&(s<=.30),(1,1,1.05))
def koruna(c,m,b,p,O): z=m&zel(c,.62); dej(c,z,ZLATO)
UP['Grimoirex']=UP['Personarch']=koruna
@uprava('Kronoverse')
def _(c,m,b,p,O):
    s=np.zeros(m.shape,np.uint8); T=[[(262,108),(362,92),(368,150),(334,178),(392,238),(390,268),(304,288),(300,238),(322,190),(276,150)]] if b==0 else [[(212,512),(306,516),(300,566),(250,606),(272,660),(262,694),(168,668),(180,630),(226,596),(212,556)]]
    for q in T: cv2.fillPoly(s,[np.array(q)],1)
    z=m&(c[...,2]>c[...,1]*1.04)&(c[...,0]>c[...,1]*.98); sk=z&(s>0); dej(c,sk,(.86,1.02,1.22)); r=m&~(s>0)&(c[...,2]>c[...,1]*.92)&(c[...,0]>c[...,1]*1.12); dej(c,r,PISEK)
def fial(c,m,b,p,O):
    R,G,B=c[...,0],c[...,1],c[...,2]; s=1-c.min(2)/np.maximum(c.max(2),1); z=m&(s>.16)&(B>G*1.10)&(R>G*.94)&(B>70); l=c.mean(2); c[...,0]=np.where(z,np.minimum(R,l*.62),R); c[...,1]=np.where(z,np.maximum(G,l*.98),G)
UP['Titanoid']=UP['Blizzagon']=fial
@uprava('Omakaiju')
def _(c,m,b,p,O):
    G=c[...,1]; oh=bliz(m&(G>200)&(c[...,2]<150)&(c[...,0]<235),9)&okno(m.shape,640,800,90,240)&(b==0); z=m&(c[...,2]>G*1.02)&(c[...,0]>G*1.02); dej(c,z&oh,(.62,1.25,.30)); dej(c,z&~oh,(1.05,1,.92))
@uprava('Colossherd')
def _(c,m,b,p,O):
    R,G,B=c[...,0],c[...,1],c[...,2]; z=m&(G>R*.96)&(B>R*1.05)&(lum(c)<150); dej(c,z,(1.10,.62,1.9),np.clip(lum(c),34,150))
def maska(cx,H,W,T,O):
    """přízračná oválná maska podle Milanova obrázku: levandule, zlaté kudrlinky, svítící oči. cx střed, T vršek, O = kde je na obrázku nula. Vrací barvu, masku a průhlednost."""
    k=4; Y,X=np.mgrid[0:H*k,0:W*k].astype(np.float32)/k; x=X-cx; y=Y-O; t=T-O; st=62.
    hw=np.where(y<st,127*np.sqrt(np.clip(1-np.clip((st-y)/(st-t),0,1)**2.1,0,1)),127*np.sqrt(np.clip(1-np.clip((y-st)/265,0,1)**2.0,0,1))); K=((np.abs(x)<hw)&(y>=t)).astype(np.uint8)
    bez=lambda p0,p1,p2,p3: (lambda v:(1-v)**3*np.array(p0)+3*(1-v)**2*v*np.array(p1)+3*(1-v)*v*v*np.array(p2)+v**3*np.array(p3))(np.linspace(0,1,40)[:,None])
    P=lambda q:np.round((np.array(q,float)+[cx,O])*k*16).astype(np.int32); zr=lambda q,s:np.array(q)*[s,1]
    rr_=np.sqrt((x/122)**2+((y-40)/150)**2); b=np.where((rr_<.46)[...,None],[222,190,214.],np.where((rr_<.76)[...,None],[194,152,196.],[166,122,176.])); sv=np.abs(x)<5+np.clip(60-y,0,120)*.13; A=np.where(sv[...,None],[250,232,206.],b).astype(np.uint8).copy(); AL=np.where(sv,235,205).astype(np.uint8)
    def pl(q,c,a=None):
        cv2.fillPoly(A,[P(q)],c,cv2.LINE_AA,4)
        if a: cv2.fillPoly(AL,[P(q)],a,cv2.LINE_8,4)
    def ca(q,c,w,a=255): cv2.polylines(A,[P(q)],False,c,int(w*k),cv2.LINE_AA,4); cv2.polylines(AL,[P(q)],False,a,int(w*k),cv2.LINE_8,4)
    def spir(x0,y0,r0,z,s,o=1.35): v=np.linspace(0,o*2*np.pi,60); rr=r0*(1-v/v[-1]*.82); return np.stack([x0+s*rr*np.cos(v+z),y0+rr*np.sin(v+z)],1)
    ZL=(232,184,96); SV=(255,246,184); ST=(136,88,156)
    for s in(-1,1):
        z=lambda q:zr(q,s)
        pl(z(np.concatenate([bez((12,96),(32,46),(88,38),(121,66)),bez((121,66),(112,86),(108,92),(106,98)),bez((106,98),(84,66),(44,72),(20,108))])),ST,225)   # fialové víčko
        oko=np.concatenate([bez((20,112),(40,74),(86,74),(108,100)),bez((108,100),(88,138),(44,142),(20,112))]); pl(z(oko),(236,164,72),255); m0=np.array([64,107.]); pl(z(m0+(oko-m0)*np.array([.80,.70])),SV,255)
        ca(z(bez((9,66),(14,20),(34,-6),(30,t+30))),ZL,4.6); ca(z(bez((15,74),(36,34),(66,30),(78,t+48))),ZL,4.6); ca(z(spir(47,t+30,13,np.pi,1)),ZL,4.4); ca(z(spir(92,t+66,12,np.pi,1)),ZL,4.4)
        ca(z(bez((112,82),(118,40),(112,20),(100,14))),ZL,4.4); ca(z(spir(66,146,12,np.pi*.5,1)),ZL,4.2); ca(z(bez((108,120),(106,150),(94,172),(80,176))),ZL,4.4)
    gm=np.array([(0,t+16),(9,t+32),(0,t+54),(-9,t+32)]); pl(gm,ZL,255); c0=np.array([0,t+34]); pl(c0+(gm-c0)*.55,(226,84,120),255)
    e=lambda q:cv2.erode(K,cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(2*int(q*k)+1,)*2)); r1=(K>0)&(e(8.6)==0); A[r1]=(214,150,104); AL[r1]=255; r2=(K>0)&(e(5.2)==0); A[r2]=(255,238,150); AL[r2]=255
    d=lambda q:cv2.dilate(K,cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(2*int(q*k)+1,)*2)); D2=d(6.4); D1=d(3.2); z=(D2>0)&(K==0); A[z]=(255,226,120); AL[z]=np.where(D1>0,150,80)[z]   # světelný lem
    f=lambda a,m: cv2.resize(a,(W,H),interpolation=m)
    return f(A,cv2.INTER_AREA).astype(np.float32),f(D2*255,cv2.INTER_AREA)>127,f(AL,cv2.INTER_NEAREST)
def kral(c,m,b,I,M):
    T=64; H,W=m.shape; c2=np.zeros((H+T,W,3),np.float32); m2=np.zeros((H+T,W),bool); c2[T:]=c; m2[T:]=m; A,D,AL=maska((282,287)[b],H+T,W,(10,28)[b],T+(0,18)[b]); o=c2.copy(); z=D&~m2; o[z]=A[z]
    ok=nd.binary_dilation(m2,iterations=1)&z; o[ok]=o[ok]*.5; AL=np.where(ok,255,AL); PRU[('Personarch',b)]=np.where(z,AL,255).astype(np.uint8); return o,m2|D
SK['Personarch']=kral
def ledkral(c,m,b,I,M):
    """zezadu doplní zatočené rohy (vykukují zpoza ostnů) a ledovou kouli v ruce"""
    if not b: return c,m
    R=np.zeros(M.shape,np.uint8)
    cv2.fillPoly(R,[np.array(q) for q in([(180,8),(246,24),(248,50),(236,62),(252,88),(228,106),(200,112),(184,70)],[(286,28),(300,8),(350,20),(350,60),(332,98),(300,112),(284,104),(296,72),(312,52)])],1)
    h=(R>0)&M; ch=I[:436,:570][:,::-1]; mh=h[:436,:570][:,::-1]; H,W=m.shape; o,mm=c.copy(),m.copy()
    def vloz(cs,ms,dx,dy,pod):
        ys,xs=np.where(ms); y,x=ys+dy,xs+dx; q=(y>=0)&(y<H)&(x>=0)&(x<W); ys,xs,y,x=ys[q],xs[q],y[q],x[q]
        if pod: z=~mm[y,x]; ys,xs,y,x=ys[z],xs[z],y[z],x[z]
        o[y,x]=cs[ys,xs]; mm[y,x]=True
    vloz(ch,mh,*ROH,True)
    k=np.zeros(M.shape,np.uint8); cv2.ellipse(k,(457,246),(39,40),0,0,360,1,-1); km=(k>0)[:436,:570][:,::-1]&M[:436,:570][:,::-1]; ko=nd.binary_erosion(km,iterations=3); ch=ch.copy(); ch[km&~ko]=(44,88,150); vloz(ch,km,*KOU,False); return o,mm
ROH=(2,16); KOU=(-6,50)
SK['Blizzagon']=ledkral
DR.update(Grimoirex=75,Personarch=30,Orchestron=30,Ursamaul=30,Harvesthorn=25,Moirachne=40,Kronoverse=30,Titanoid=16,Colossherd=14,Abyssarch=30,Blizzagon=45,Omakaiju=30)
MX={'Moirachne':100,'Orchestron':90}
