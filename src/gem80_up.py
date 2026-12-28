# opravy barev a výřezů u třetí várky (načítá gem80.py)
def dej(c,z,b,l=None): l=lum(c) if l is None else l; c[z]=np.clip(l[...,None]*np.array(b,np.float32),0,255)[z]
def bliz(a,r): return cv2.dilate(a.astype(np.uint8),cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(2*r+1,2*r+1)))>0
def sat(c): return 1-c.min(2)/np.maximum(c.max(2),1)
def mnoho(s,*Q):
    a=np.zeros(s,np.uint8)
    for q in Q: cv2.fillPoly(a,[np.array(q)],1)
    return a>0
def velka(m,k):
    lb,n=nd.label(m,np.ones((3,3))); z=nd.sum(m,lb,range(1,n+1)); return np.isin(lb,[i+1 for i in range(n) if z[i]>=k])
OHEN=(1.62,.86,.20); ZLATO=(1.30,.98,.36)
@uprava('Volcanomil')
def _(c,m,b,p,O):
    s=m.shape; R,G,B=c[...,0],c[...,1],c[...,2]; m&=~(okno(s,164,200,56,96)|okno(s,164,200,440,486))
    # ohnivý kruh nad hlavou a zelený kouř pryč
    k=mnoho(s,[(232,56),(306,56),(306,98),(304,110),(297,115),(286,121),(279,128),(270,131),(263,131),(262,121),(243,121),(241,110),(236,106),(232,95)]) if b==0 else mnoho(s,[(326,446),(396,446),(396,513),(391,508),(386,500),(378,493),(374,480),(372,478),(368,484),(366,494),(368,506),(340,507),(331,508),(328,500),(326,480)])
    m&=~k
    kw=okno(s,285,392,80,200) if b==0 else okno(s,225,335,475,600); zk=m&kw&(G>R*.96)&(R<170)&(lum(c)<150)&(lum(c)>50); m&=~zk
    z=m&(G>R*.78)&(B<G*.75)&(p>.02); l=np.clip(lum(c)*1.02,46,205); dej(c,z,OHEN,l); z=m&(G>R*.98); dej(c,z,(1.5,.72,.2),np.clip(lum(c),30,170))
    m[:]=velka(m,60)
@uprava('Tsunamil')
def _(c,m,b,p,O):
    R,G,B=c[...,0],c[...,1],c[...,2]; s=m.shape   # vodní korunka pryč, korály zůstanou
    k=mnoho(s,[(816,60),(896,60),(896,90),(890,106),(884,114),(830,113),(826,100),(816,90)]) if b==0 else mnoho(s,[(978,448),(1056,448),(1056,482),(1044,500),(1032,498),(1026,497),(1008,503),(1000,497),(992,491),(989,488),(978,474)]); cer=bliz(m&k&(R>B*1.06)&(R>G*1.2),1); m&=~(k&~cer)
    z=m&(G>B*1.02)&(R<G*.86); dej(c,z,(.62,1.10,1.28)); m[:]=velka(m,40)
PR['Thornamil']=(.45,100)
@uprava('Thornamil')
def _(c,m,b,p,O):
    R,G,B=O[...,0],O[...,1],O[...,2]; ru=(R>150)&(R>G*1.08)&(B>G*.9)   # květy
    hned=(R>B*1.12)&(R>G*.92); zeln=(G>B*1.62)&(G>R*1.02)&~((G>185)&(B>95)); tm=(O.max(2)<70)&(B<O.max(2)*1.02)&(p<.12)
    z=(ru|hned|zeln|tm)&m; z=nd.binary_closing(z,np.ones((3,3)),iterations=3)&m; z=velka(nd.binary_opening(z,np.ones((2,2))),46); d=nd.binary_fill_holes(z)&~z; ld,n=nd.label(d); a=nd.sum(d,ld,range(1,n+1)) if n else []; z|=np.isin(ld,[i+1 for i in range(n) if a[i]<14]); m[:]=z
    R,G,B=c[...,0],c[...,1],c[...,2]; q=m&(B>np.maximum(R,G)*.80)&~ru; c[...,2]=np.where(q,np.maximum(R,G)*.55,B)
    zar=m&(O[...,1]>118)&(O[...,2]>O[...,1]*.42)&(O[...,1]>O[...,0]*1.04)&~ru; bz=bliz(m&hned,7)&(nd.uniform_filter((m&hned).astype(np.float32),13)>.22); dej(c,zar&bz,(1.18,.86,.58),np.clip(lum(c)*.62,40,120)); dej(c,zar&~bz,(.62,1.22,.42),np.clip(lum(c)*.8,40,150))   # světelné kruhy přes ruce a plášť
def zalep(q,k=16):
    """malé dírky uvnitř těla zalepí barvou souseda"""
    a=q[...,3]>127; d=~a; ld,n=nd.label(d); z=nd.sum(d,ld,range(1,n+1)); dr=np.isin(ld,[i+1 for i in range(n) if z[i]<=k]); i=nd.distance_transform_edt(~a,return_distances=False,return_indices=True); q[dr]=q[tuple(i)][dr]
    lb,n=nd.label(a,np.ones((3,3))); z=nd.sum(a,lb,range(1,n+1)); q[np.isin(lb,[i+1 for i in range(n) if z[i]<26])]=0
@uprava('Illusior')
def _(c,m,b,p,O):
    s=m.shape; R,G,B=c[...,0],c[...,1],c[...,2]; OR,OG,OB=O[...,0],O[...,1],O[...,2]; fi=(OB>OG*1.35)&(OR>OG*1.15)&(p<.5); w=(okno(s,725,860,258,384)|okno(s,1000,1138,258,384)) if b==0 else (okno(s,728,866,650,764)|okno(s,994,1140,650,764))
    z=m&w&bliz(m&fi&(p<.30),5)&(R>G*1.02)&(B<R*1.02); dej(c,z,(1.12,.72,1.75)); n=w&m&(p>.42); m&=~n; mo=m&(OB>OR*2.2)&(OB>OG*1.9)&(p>.25); m&=~mo; m[:]=velka(m,40)
@uprava('Shishultan')
def _(c,m,b,p,O):
    s=m.shape; R,G,B=c[...,0],c[...,1],c[...,2]; y0=0 if b==0 else 391; pe=okno(s,60,205,150+y0,340+y0)|okno(s,425,570,150+y0,340+y0); l=lum(c)
    z=m&pe&(G>R*.93)&(B<G*.86); m&=~(z&(p>.34)); dej(c,z,(1.24,.98,.50),np.clip(l,60,215)); z=m&~pe&(G>R*1.0)&(G>B*1.0); dej(c,z,(1.03,.98,1.02)); m[:]=velka(m,60)
@uprava('Mothessa')
def _(c,m,b,p,O):
    R,G,B=c[...,0],c[...,1],c[...,2]; OR,OG,OB=O[...,0],O[...,1],O[...,2]; l=lum(c)
    zl=m&(OG>OR*1.0)&(OG>OB*1.10); hv=zl&(p>.22); m&=~hv; z=m&(G>R*.90)&(B<G*.80); dej(c,z,ZLATO); z=m&(G>B*.98)&(G>R*1.0); dej(c,z,(.95,.80,1.5)); m[:]=velka(nd.binary_opening(m,np.ones((3,3))),700)

OKO={('Volcanomil',0):((264,158),(255,236,130),(70,20,16)),('Tsunamil',0):((853,150),(255,232,170),(150,30,40))}
def oci(n,b,q,sh):
    """oko, které se při zmenšení ztratilo: střed z obrázku, světlý bod, tmavý okraj"""
    if (n,b) not in OKO: return
    (x,y),sv,tm=OKO[(n,b)]; x0,x1,y0,y1=sh; k=np.ptp(np.where(q[...,3].any(1))[0])/(y1-y0); X=int(round(118+(x-(x0+x1)/2)*k)); Y=int(round(163-(y1-y)*k)); print('oko',n,X,Y)
    for dx,dy,f in((-2,0,tm),(-1,0,sv),(0,0,sv),(1,0,sv),(2,0,tm),(0,1,sv),(-1,1,tm),(1,1,tm),(-1,-1,tm),(0,-1,tm),(1,-1,tm)): q[Y+dy,X+dx,:3]=f
def kus(n,b,okna,barva,mer,zrc=False,od=0):
    """kousek obrázku ve velikosti hry: okno v obrázku, podmínka na barvu, měřítko proti předku. Vrací RGBA."""
    f,K,s,ha,hb,g=FA[n]; I,M,p,O=nacti(f,K); c,m=I.copy(),M.copy(); UP[n](c,m,b,p,O); x0,x1,y0,y1=okna; q=m[y0:y1,x0:x1]&barva(c[y0:y1,x0:x1]); q=nd.binary_closing(q,iterations=2)&m[y0:y1,x0:x1]; q=nd.binary_opening(q,np.ones((2,2)))
    lb,nn=nd.label(q,np.ones((3,3))); z=nd.sum(q,lb,range(1,nn+1)); q=lb==1+int(np.argmax(z)); d=nd.binary_fill_holes(q)&m[y0:y1,x0:x1]; q=d; c=c[y0:y1,x0:x1]
    i=nd.distance_transform_edt(~nd.binary_erosion(q),return_distances=False,return_indices=True); c=np.where(q[...,None],c,c[tuple(i)]*.55); H,W=q.shape; J4=hladce(cv2.resize(c.astype(np.float32),(W*4,H*4),interpolation=cv2.INTER_LANCZOS4)); m4=cv2.GaussianBlur(cv2.resize(q.astype(np.float32),(W*4,H*4)),(0,0),2)>.5
    C,t,_,_=Z.zmensi(J4,m4,np.zeros(m4.shape,np.float32),int(round(np.ptp(np.where(q.any(1))[0])*mer))); o=np.dstack([np.clip(C,0,255),t*255.]).astype(np.uint8); xs=np.where(t.any(0))[0]; ys=np.where(t.any(1))[0]; o=o[ys.min():ys.max()+1,xs.min():xs.max()+1]; return o[:,::-1] if zrc else o
def poloz(P,k,x,y):
    H,W=k.shape[:2]; x0,y0=max(0,-x),max(0,-y); x1,y1=min(W,P.shape[1]-x),min(H,P.shape[0]-y); q=k[y0:y1,x0:x1]; z=q[...,3]>127; P[y+y0:y+y1,x+x0:x+x1][z]=q[z]
ZEL=lambda c:(c[...,1]>c[...,0]*1.16)&(c[...,2]>c[...,0]*.90); FIA=lambda c:(c[...,2]>c[...,1]*1.18)&(c[...,0]>c[...,1]*1.02)&(c.max(2)>70); VSE=lambda c:np.ones(c.shape[:2],bool)
def mens(c,m,h):
    """barva a maska ve velikosti hry (jako bunky)"""
    i=nd.distance_transform_edt(~nd.binary_erosion(m),return_distances=False,return_indices=True); c=np.where(m[...,None],c,c[tuple(i)]*.55); H,W=m.shape
    J4=hladce(cv2.resize(c.astype(np.float32),(W*4,H*4),interpolation=cv2.INTER_LANCZOS4)); m4=cv2.GaussianBlur(cv2.resize(m.astype(np.float32),(W*4,H*4)),(0,0),2)>.5; C,t,_,_=Z.zmensi(J4,m4,np.zeros(m4.shape,np.float32),h); return C,t
def illusior():
    """varianta 1 od Milana (s5b.jpg, jen předek). Záda: tělo třetí podoby bez hole, ruce, karty, plameny a lucerny zrcadlené z předku, oči v dlaních zakryté"""
    X0,X1,Y0,Y1=108,592,76,392; I=cv2.cvtColor(cv2.imread('src/gem_predlohy/s5b.jpg'),cv2.COLOR_BGR2RGB).astype(np.float32); p=podil(I,BL); m=(np.sqrt(((I-BL)**2).sum(2))>112)&(p<.60); kr=~nd.binary_erosion(m,iterations=2); q=np.clip(p-.08,0,.75)[...,None]
    c=np.where((kr&m)[...,None],np.clip((I-q*BL)/(1-q),0,255),I); c=bez_lemu(c,m,BL)[Y0:Y1,X0:X1]; m=m[Y0:Y1,X0:X1]; H,W=m.shape; Y,X=np.mgrid[Y0:Y1,X0:X1]
    m&=~((Y<79)&(X<285)); R,G,B=c[...,0],c[...,1],c[...,2]
    pol=lambda q:(lambda a:(cv2.fillPoly(a,[np.array([(100+x/2-X0,72+y/2-Y0) for x,y in q]).round().astype(np.int32)],1),a)[1]>0)(np.zeros(m.shape,np.uint8))   # body čtené ze dvojnásobného náhledu
    plast=pol([(262,300),(280,440),(302,462),(325,470),(342,516),(375,490),(412,514),(445,500),(455,545),(470,548),(474,590),(504,590),(508,560),(506,490),(535,500),(568,532),(622,505),(628,450),(655,494),(702,440),(702,300)])|pol([(243,470),(280,450),(320,508),(280,527)])
    m&=~((Y>=300)&(X>214)&(X<450)&~plast)   # kouř pod nohama pryč
    for x0,x1,y0,y1 in ((200,232,178,210),(208,236,252,292),(448,478,274,308),(404,432,150,180),(480,496,198,220),(534,560,130,150),(186,204,180,195),(270,282,126,140),(400,408,112,128)): m&=~((X>=x0)&(X<x1)&(Y>=y0)&(Y<y1)&(velka(m,900)==0))   # drobné amulety a jiskry
    cy=m&(B>R*1.5)&(G>R*1.25)&(B>G*.80)&(lum(c)>70); dej(c,cy,(.60,1.12,.84)); ru=m&(((X<238)&(Y>206))|((X>452)&(Y>np.where(X>496,241,214))))&(R>G*1.04)&(B<R*1.04); dej(c,ru,(1.10,.76,1.58)); mo=m&(B>G*1.7)&(B>R*1.5); dej(c,mo,(.9,.8,1.5)); m=velka(nd.binary_opening(m,np.ones((2,2))),70)
    h=int(228*np.ptp(np.where(m.any(1))[0])/np.ptp(np.where(m.any(0))[0])); C,t=mens(c,m,h); L=Z.obrys((Z.ostre(C,t)+Z.G3.lab(np.clip(C,0,255)))/2,t); out,_=dokonci([(L,t,None,None)],72,'Illusior',None); P0=bunka(out[0])
    # záda
    dx=np.abs(X-344); ruc=m&~((dx<82)&(Y<196))&~((dx<46)&(Y<232))&~((dx<60)&(Y>=232)&(Y<266))&~((dx<112)&(Y>=266)); ruc&=~((X>214)&(X<264)&(Y>294))&~((X>249)&(X<300)&(Y>218)&(Y<268)&(dx>60)); c2=c.copy()
    oko=np.zeros(m.shape,np.uint8)
    for x,y,a,b_,u in ((184,159,17,10,-12),(167,289,20,13,8),(493,311,22,13,-8)): cv2.ellipse(oko,(x-X0,y-Y0),(a,b_),u,0,360,1,-1)
    c2=cv2.inpaint(np.clip(c2,0,255).astype(np.uint8),oko,5,cv2.INPAINT_TELEA).astype(np.float32); c2=c2[:,::-1]; ruc=velka(ruc,60)[:,::-1]
    pom=np.ptp(np.where(m.any(1))[0])/h; C,t=mens(c2,ruc,int(round(np.ptp(np.where(ruc.any(1))[0])/pom))); P1=np.zeros((164,236,4),np.uint8); k=np.dstack([np.clip(C,0,255),t*255.]).astype(np.uint8); ys=np.where(t.any(1))[0]; y0=np.where(m.any(1))[0].min(); vr=int(round((np.where(ruc.any(1))[0].min()-y0)/pom))+163-h
    xs=k.shape[1]//2; poloz(P1,k[:,:xs],118-k.shape[1]//2+5,vr-ys.min()); yd=81-(vr-ys.min()); poloz(P1,k[yd:,xs:],118-k.shape[1]//2+xs-25,81); poloz(P1,k[:yd,xs:],118-k.shape[1]//2+xs-12,vr-ys.min())
    T=cv2.cvtColor(cv2.imread('src/gem_predlohy/illusior3_1.png',-1),cv2.COLOR_BGRA2RGBA); a=T[...,3]>127; y,x=np.mgrid[:164,:236]; d=np.abs(x-(160-(y-90)*.19)); hul=(y>=86)&(d<5); vn=hul&(y>=113)&(y<147); r=T.copy(); yy,xx=np.where(vn); r[yy,xx]=T[yy,xx-11]; T[...,:3]=np.where(vn[...,None],r[...,:3],T[...,:3])
    a&=~((x>150)&(y<76))&~((x>143)&(y>=74)&(y<96))&~((x<93)&(y>=58)&(y<92))&~(hul&~vn)&~(vn&(x>=155)&(y<124))&~((x>=151)&(y<100)&(y>76)); a=velka(nd.binary_opening(a,np.ones((2,2))),40); T[...,3]=a*255
    poloz(P1,T,0,0); P1[30:46,76:85]=0; P1[128:150,54:64][(P1[128:150,54:64,1]>P1[128:150,54:64,2])]=0
    for (x0,x1,y0,y1),(px,py) in (((286,314,78,128),(94,2)),((358,390,78,123),(141,1)),((279,297,141,166),(88,31)),((384,402,138,162),(149,30))):   # plameny a lucerny na paroží
        w=(slice(y0-Y0,y1-Y0),slice(x0-X0,x1-X0)); mm=m[w].copy()
        if y1<130: mm&=(c[w][...,1]>c[w][...,0]*1.12)
        mm=velka(mm,20); C,t=mens(c[w],mm,max(4,int(round(np.ptp(np.where(mm.any(1))[0])/pom)))); k=np.dstack([np.clip(C,0,255),t*255.]).astype(np.uint8)[:,::-1]; poloz(P1,k,px-k.shape[1]//2,py)
    return [P0,P1]
ZVL={'Illusior':illusior}
def dlan(q,x,y,s=1):
    """oko v dlani: mandle 11 × 5 s tmavým krajem"""
    for dy,r in((-3,2),(-2,4),(-1,5),(0,6),(1,5),(2,4),(3,2)):
        for dx in range(-r,r+1):
            k=abs(dx)==r or abs(dy)==3; Y=y+dy+int(round(dx*s*.18)); q[Y,x+dx,:3]=(26,70,60) if k else (214,250,214)
    for dx,dy,f in((0,-1,(40,120,84)),(-1,0,(40,120,84)),(0,0,(14,40,40)),(1,0,(40,120,84)),(0,1,(40,120,84)),(1,-1,(40,120,84)),(-1,1,(40,120,84)),(-1,-1,(250,255,240)),(1,1,(40,120,84))): q[y+dy,x+dx,:3]=f
DLA={('Illusior',0):((37,56,-1),(32,123,1),(197,134,-1))}
