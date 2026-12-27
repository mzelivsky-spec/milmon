"""MILMON 7.7: želví ostrov, lanovka, sněžný hřeben, zrcadlové bludiště a vitrína z Milanových obrázků (src/gem_predlohy/v3d). Spustit: python3 zazitky77.py složka_hry"""
import sys,os,json
from svet72 import *
import krasa
from PIL import Image
OUT=sys.argv[1] if len(sys.argv)>1 else 'g77'; V='v3d/'
def pre(c,sc,npal,tma=.55,sv=1.04): return prevod(c,max(6,round(c.shape[0]*sc)),npal,tma,sv)
def cel(p,W,H,npal,x0=0,x1=1344,y0=0,y1=756,mg=0,hsv=1.):
    I=cv2.cvtColor(cv2.imread(S+V+p),cv2.COLOR_BGR2RGB)[y0:y1,x0:x1]; a=np.ones(I.shape[:2],np.float32)
    if mg: J,A=rd(V+p,mg==2); I=J[y0:y1,x0:x1]; a=A[y0:y1,x0:x1]
    I=np.clip(I,0,255).astype(np.float32); C=cv2.resize(I*a[...,None],(W,H),interpolation=cv2.INTER_AREA); A=cv2.resize(a,(W,H),interpolation=cv2.INTER_AREA); C/=np.maximum(A,.01)[...,None]; A=A>.5
    pal=km(C[A][::max(1,A.sum()//40000)],npal); o=np.zeros((H,W,4),np.uint8); P=C[A]
    ix=np.concatenate([((q[:,None]-pal[None])**2*np.array([.9,1.2,.7],np.float32)).sum(2).argmin(1) for q in np.array_split(P,max(1,len(P)//20000))]); o[A]=np.c_[np.clip(pal[ix],0,255),np.full(len(P),255)].astype(np.uint8); return o
K={}
# ---------------------------------------------------------------- želva
SEA=np.array([37,111,181]); I,a=rd(V+'z1.jpg'); ys,xs=np.where(a>.5); X0,Y0=xs.min(),ys.min(); ZC=np.dstack([I,cista(a)])[Y0:ys.max()+1,X0:xs.max()+1]; Z=pre(ZC,.5,48); zh,zw=Z.shape[:2]; yy,xx=np.mgrid[:zh,:zw]
g=Z[...,:3].astype(int); ze=g[...,1]>g[...,0]+4
voda=((yy>=150)&(((xx-297)/201.)**2+((yy-150)/113.)**2>1))|((yy<150)&(((xx-297)/199.)**2+((yy-150)/119.)**2>1)&~ze); voda&=~((xx>455)&(yy>150)&(yy<222)); voda=cv2.morphologyEx(voda.astype(np.uint8),cv2.MORPH_OPEN,np.ones((3,3),np.uint8))>0
ZT=Z.copy(); v=voda&(Z[...,3]>0); ZT[v,:3]=(Z[v,:3]*.62+SEA*.38).astype(np.uint8)
pl=v&(yy>200)&((xx<232)|(xx>362)); telo=ZT.copy(); telo[pl]=0; P=np.zeros_like(ZT); P[pl]=ZT[pl]
K['zelva']=telo; K['plv_l']=P[232:340,0:236]; K['plv_p']=P[232:340,358:zw]
# pěna: čárkovaný okraj kolem toho, co je nad hladinou, ve dvou krocích
nad=((Z[...,3]>0)&~voda).astype(np.uint8); nad[250:,250:346]=np.maximum(nad[250:,250:346],(Z[250:,250:346,3]>0).astype(np.uint8)); nad=cv2.copyMakeBorder(nad,10,10,10,10,cv2.BORDER_CONSTANT,value=0)
for n,r_ in((0,3),(1,5)):
    el=lambda q:cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(2*q+1,2*q+1)); e=cv2.dilate(nad,el(r_))-cv2.dilate(nad,el(r_-2)); yy2,xx2=np.nonzero(e); k=((xx2//5+yy2//4+n*3)%5)<3; o=np.zeros(nad.shape+(4,),np.uint8); o[yy2[k],xx2[k]]=(196,230,245,235 if n==0 else 150); K['pena%d'%n]=o
I,a=rd(V+'z2.jpg')
for i,n in enumerate(['spi','mrk','ziv','smi']): K['h_'+n]=pre(kus(I,a,0,i,4,2),.47,32)
I,a=rd(V+'z3.jpg'); VEC='mus skala sit zvon molo ohen kormid hnizd lampa koral lahev lodka'.split(); Z3={}
for i,n in enumerate(VEC): Z3[n]=kus(I,a,i//4,i%4,4,3); K[n]=pre(Z3[n],.42,20)
# malá želva na moře: složená z předlohy a pak převedená
M=ZC.astype(np.float32).copy()
def dej(M,q,cx,by,sc):
    q=cv2.resize(q.astype(np.float32),None,fx=sc,fy=sc,interpolation=cv2.INTER_AREA); h,w=q.shape[:2]; x,y=int(cx-w/2),int(by-h); al=(q[...,3:]/(255. if q[...,3].max()>1.5 else 1.)); M[y:y+h,x:x+w,:3]=M[y:y+h,x:x+w,:3]*(1-al)+q[...,:3]*al
for n,cx,by in(('sit',345,112),('hnizd',404,138),('mus',214,133),('ohen',352,166),('kormid',298,222),('lampa',420,212)): dej(M,Z3[n],cx*2,by*2,.84*1.12)
mz=pre(M,.152,40,.5,1.08); h,w=mz.shape[:2]; y2,x2=np.mgrid[:h,:w]; s_=w/zw; vz=voda&~((xx>240)&(xx<352)&(yy>244)); vm=cv2.resize(vz.astype(np.uint8),(w,h),interpolation=cv2.INTER_NEAREST)>0; q=vm&(mz[...,3]>0); mz[q,:3]=(mz[q,:3]*.62+SEA*.38).astype(np.uint8); K['zmala']=mz
# ---------------------------------------------------------------- lanovka
I,a=rd(V+'z5.jpg')
for i,n in enumerate('kab kabf kabo kabs stoz stozs dol hor kolo pult lavka cedule'.split()):
    c=kus(I,a,i//4,i%4,4,3); K['l_'+n]=pre(c,.42 if n in('dol','hor') else .34 if n in('kab','kabf','kabo','kabs') else .40,20)
    if n in('stoz','stozs'): K['l_'+n+'v']=pre(c,.95,24)
    if n in('kab','kabs'): K['l_'+n+'v']=pre(c,.62,22)
def snih(o,P):    # sníh na střešních plochách (mnohoúhelníky), světlost podle původních tašek
    o=o.copy(); m=np.zeros(o.shape[:2],np.uint8); cv2.fillPoly(m,[np.array(q,np.int32) for q in P],1); c=o[...,:3].astype(float); L=c@np.array([.3,.59,.11]); m=(m>0)&(o[...,3]>0)&(L>46)
    C=np.array([[164,188,220],[206,222,242],[232,242,252],[250,253,255]],float); o[m,:3]=C[np.clip(((L[m]-62)/70*4).astype(int),0,3)]; return o
def dira(o):      # průhledná okna uvnitř domku vyplnit tmou
    f=(o[...,3]==0).astype(np.uint8); f=cv2.copyMakeBorder(f,1,1,1,1,cv2.BORDER_CONSTANT,value=1); n,l=cv2.connectedComponents(f,connectivity=4); d=(l!=l[0,0])&(f>0); o[d[1:-1,1:-1]]=(38,28,44,255); return o
K['l_dol']=dira(K['l_dol']); K['l_hor']=dira(K['l_hor'])
o_=K['l_dol']; ox=np.where(o_[...,3].any(0))[0][0]; oy=np.where(o_[...,3].any(1))[0][0]; K['l_dol3']=snih(o_,[[(x+ox,y+oy) for x,y in q] for q in([(13,31),(48,1),(86,31),(58,60)],[(1,51),(19,37),(41,50),(24,65)],[(48,0),(122,45),(114,47),(86,30)])]); K['l_stoz3']=K['l_stozs']
# ---------------------------------------------------------------- pavilon, trofeje, vitrína
I,a=rd(V+'z8.jpg',1); ys,xs=np.where(a>.5); c=np.dstack([I,cista(a)])[ys.min():ys.max()+1,xs.min():xs.max()+1]; K['sal']=pre(c,.30,36); 
I,a=rd(V+'z11.jpg')
for i,n in enumerate('zlaty stribrny bronz hvezda tlapa ryba pantofle susi cinka vejce kompas lucerna'.split()): K['t_'+n]=pre(kus(I,a,i//4,i%4,4,3),1/2.8,16)
I,a=rd(V+'z12.jpg')
for i,n in enumerate('vitr vitro poklop police'.split()): q=kus(I,a,i//2,i%2,2,2); K[n]=pre(q,1/2.8,18); 
K['vitrp']=pre(kus(I,a,0,0,2,2),.215,18)
def oz(a): ys,xs=np.where(a[...,3]>0); return a[ys.min():ys.max()+1,xs.min():xs.max()+1]
# ---------------------------------------------------------------- list
W=1024; it=sorted([(k,v if k.startswith(('plv','zelva','pena')) else oz(v)) for k,v in K.items()],key=lambda q:-q[1].shape[0]); x=y=hh=0; R={}; L_=[]
for k,v in it:
    h,w=v.shape[:2]
    if x+w>W: x=0; y+=hh+2; hh=0
    R[k]=[x,y,w,h]; L_.append((x,y,v)); x+=w+2; hh=max(hh,h)
A=np.zeros((y+hh,W,4),np.uint8)
for x,y,v in L_: A[y:y+v.shape[0],x:x+v.shape[1]]=v
A[A[...,3]==0]=0; Image.fromarray(A).save(OUT+'/assets/zazitky.png',optimize=True)
# ---------------------------------------------------------------- bludiště: stěny 64 × 64 a věci
X=[201,448,694,941]; T={}
for i,n in enumerate('opona dvere karty vychod'.split()): T[n]=cel('z9.jpg',64,64,20,X[i]+5,X[i]+197,284,475)
for i,n in enumerate('sach mozaika strop zed'.split()): d=5; T[n]=cel('z9.jpg',64,64,20,X[i]+d,X[i]+203-d,515+d,717-d)
for i,n in enumerate('zrc prask mlha svic'.split()): T[n]=cel('z9.jpg',64,64,20,X[i]+1,X[i]+201,45,245,mg=2)
# šachovnice znovu ze dvou čtverců předlohy, ať na sebe políčka navazují
sq=cv2.cvtColor(cv2.imread(S+V+'z9.jpg'),cv2.COLOR_BGR2RGB)[516:716,202:402]; Lq=cv2.GaussianBlur(sq.astype(np.float32).mean(2),(0,0),3); CB=[]
for bila in(1,0):
    best=None
    for y in range(10,160,2):
        for x in range(10,150,2):
            q=Lq[y:y+28,x:x+34]; v=(q.min() if bila else -q.max()); 
            if best is None or v>best[0]: best=(v,x,y)
    print('čtverec',best,sq[best[2]:best[2]+28,best[1]:best[1]+34].reshape(-1,3).mean(0).round()); CB.append(cv2.resize(sq[best[2]:best[2]+28,best[1]:best[1]+34],(16,16),interpolation=cv2.INTER_AREA).astype(float))
SA=np.zeros((64,64,4),np.uint8); SA[...,3]=255; rr=np.random.RandomState(6)
for j in range(4):
    for i in range(4):
        q=CB[(i+j)%2].copy(); q=q[:,::-1] if rr.rand()<.5 else q; q=q[::-1] if rr.rand()<.5 else q; q*=rr.uniform(.94,1.04); q[0]*=.62; q[:,0]*=.62; q[1,1:]*=1.06; SA[j*16:j*16+16,i*16:i*16+16,:3]=q.clip(0,255)
T['sach']=SA
hol=T['zed'].copy()
for x in range(64): hol[:,x]=T['zed'][:,2+(x%14)]
hol[...,3]=255; B=np.zeros((64,64*13,4),np.uint8)
for i,n in enumerate(['','zrc','prask','mlha','svic','opona','dvere','karty','vychod','zed','sach','mozaika','strop']):
    t=hol.copy() if not n else T[n].copy()
    if 1<=i<=4:
        q=t[...,:3].astype(int); zl=(((q[...,1]>q[...,0]*.8)&(q[...,2]<q[...,1]*.45)&(q[...,0]<215))|((q[...,1]>q[...,0]*.85)&(q[...,2]<q[...,1]*.7)&(q[...,0]<200)))&(t[...,3]>0); zl[11:53,11:54]=False; t[...,1][zl]=(q[...,0]*.66)[zl].astype(np.uint8); t[...,2][zl]=(q[...,0]*.34)[zl].astype(np.uint8)
        o=hol.copy(); m=t[...,3]>0; o[m]=t[m]; gl=np.zeros((64,64),bool); gl[11:53,11:54]=True
        if i==4:
            for x0,x1 in((8,18),(44,56)): gl[26:42,x0:x1]=False
        o[...,3]=255; o[gl,3]=128; t=o      # 128 = sklo, odráží
    elif i==5: t[60:]=hol[60:]; t[:,63:]=t[:,62:63]; t[...,3]=255
    else: t[...,3]=255
    B[:,i*64:(i+1)*64]=t
# průhlednost jako barva zvlášť, ať ji prohlížeč nepřepočítá: druhý řádek je maska skla
B2=np.zeros((128,64*13,4),np.uint8); B2[:64]=B; B2[:64,:,3]=255; B2[64:,:,0]=(B[...,3]==128)*255; B2[64:,:,3]=255; Image.fromarray(B2).save(OUT+'/assets/bludiste.png',optimize=True)
I,a=rd(V+'z10.jpg',1); x=0; Q=[]; RB={}
for i,n in enumerate('svicka strep klic hodiny sasek oval klobouky maska skrinka dalek truhla lucerna'.split()): q=oz(pre(kus(I,a,i//4,i%4,4,3),.32,18)); RB[n]=[x,0,q.shape[1],q.shape[0]]; Q.append((x,q)); x+=q.shape[1]+2
C=np.zeros((max(q.shape[0] for _,q in Q),x,4),np.uint8)
for x,q in Q: C[:q.shape[0],x:x+q.shape[1]]=q
Image.fromarray(C).save(OUT+'/assets/bludveci.png',optimize=True)
# ---------------------------------------------------------------- kabina 480 × 408: na šířku stačí horních 320 řádků
kb=cel('z6.jpg',569,320,44,mg=1)[:,44:524]; D=np.zeros((408,480,4),np.uint8); D[:320]=kb; src=kb[284:318]
for y in range(320,408):
    t=y-320
    if t<30: q=src[min(33,t*34//30)]; f=1+t*.004; xi=np.clip(((np.arange(480)-240)/f+240).astype(int),64+t//2,416-t//2); D[y]=q[xi]; D[y,:,:3]=(D[y,:,:3]*(1.02-.002*t)).clip(0,255)
    elif t<33: D[y]=(58,30,22,255)
    elif t<50: D[y]=D[290+(t%6)][np.clip(np.arange(480),70,410)]; D[y,:,:3]=(D[y,:,:3]*(.80-.012*(t-33))).astype(np.uint8)
    elif t<53: D[y]=(40,20,18,255)
    else: k=.52-.0085*(t-53); D[y]=kb[246][np.arange(480)]; D[y,:,:3]=(D[y,:,:3]*k).astype(np.uint8)
D[320:,:,3]=255; Image.fromarray(D).quantize(96,method=2,dither=0).save(OUT+'/assets/kabina.png',optimize=True)
# krajina za okny, každý pruh se opakuje po 400 bodech
F=[]; RP={}; y=0
for n,y0,y1 in(('hory',46,190),('kopce',230,378),('jezero',393,566),('lesy',606,756)):
    q=cel('z7.jpg',400,round((y1-y0)*400/672),28,0,672,y0,y1,mg=1)
    if n=='jezero':
        rx=np.array([30+26*max(0,min(1,(x-318)/22)) if x>200 else 30+26*max(0,min(1,(12-x)/12)) for x in range(400)]); jj=np.arange(q.shape[0])[:,None]; al=np.clip((jj+1)/rx[None],0,1)**1.4; q[...,3]=(q[...,3]*al).astype(np.uint8)
    if n=='lesy':
        s=q.copy(); c=s[...,:3].astype(float); L=c@np.array([.3,.59,.11]); hr=L>np.quantile(L[s[...,3]>0],.58); PS=np.array([[150,176,206],[198,216,236],[236,244,252]]); m=hr&(s[...,3]>0); s[m,:3]=PS[np.clip(((L[m]-np.quantile(L[s[...,3]>0],.58))/18).astype(int),0,2)]; F.append((y,s)); RP['lesysnih']=[0,y,400,s.shape[0]]; y+=s.shape[0]+2
    if n=='kopce':
        s=q.copy(); c=s[...,:3].astype(float); L=c@np.array([.3,.59,.11]); m=s[...,3]>0; dom=(c[...,0]>c[...,1]*1.34)&(c[...,0]>c[...,2]*1.5)&m; PS=np.array([[58,84,104],[96,126,150],[156,182,210],[206,222,240],[238,246,254]],float); q1,q2=np.quantile(L[m],[.12,.62]); ix=np.clip((L-q1)/(q2-q1)*3.6,0,4).astype(int); s[m&~dom,:3]=PS[ix[m&~dom]].astype(np.uint8); F.append((y,s)); RP['kopcesnih']=[0,y,400,s.shape[0]]; y+=s.shape[0]+2
    F.append((y,q)); RP[n]=[0,y,400,q.shape[0]]; y+=q.shape[0]+2
E=np.zeros((y,400,4),np.uint8)
for y,q in F: E[y:y+q.shape[0]]=q
Image.fromarray(E).save(OUT+'/assets/panorama.png',optimize=True)
# ---------------------------------------------------------------- domek z mušle uvnitř: 17 × 10 políček
m=cel('z4.jpg',498,280,48)[:,11:487]; Image.fromarray(m[...,:3]).quantize(96,dither=0).save(OUT+'/assets/musle.png',optimize=True)
# ---------------------------------------------------------------- sněžný hřeben: zem
HG=json.load(open('src/hreben.json')); gr=HG['grid']; H_,W_=len(gr)*28,len(gr[0])*28; o=np.zeros((H_,W_,3),np.uint8); n=krasa.vnoise(H_,W_,26,7)+.5*krasa.vnoise(H_,W_,11,8); o[:]=(235,242,250); o[n>.62]=(245,250,255); o[n<-.95]=(224,234,246)
d=krasa.sd(gr,'#D',2,1.4,5); o[(d>-3)&(d<=0)]=(184,196,220); r=np.random.RandomState(3); p=d>0; o[p]=(214,210,216); q=p&(r.rand(H_,W_)<.03); o[q]=(196,190,202); q=p&(r.rand(H_,W_)<.02); o[q]=(230,226,232); o[(d>0)&(d<2)]=(198,196,210)
d=krasa.sd(gr,'w',1,1.2,9); o[(d>-3)&(d<=0)]=(158,184,214); w=d>0; o[w]=(178,222,242); o[w&(n>.25)]=(198,234,248); o[(d>0)&(d<3)]=(236,248,255)
r=np.random.RandomState(12)
for _ in range(60):
    x,y=r.randint(W_),r.randint(H_); a_=r.rand()*3
    for t in range(r.randint(8,30)):
        X_,Y_=int(x+t*np.cos(a_)),int(y+t*np.sin(a_)*.6)
        if 0<=X_<W_ and 0<=Y_<H_ and d[Y_,X_]>3: o[Y_,X_]=(246,253,255)
o=krasa.skala(o,gr,3,krasa.SK[3]); o=krasa.flora(o,dict(grid=gr,buildings=[],doors={}),3,2); Image.fromarray(o).quantize(128,dither=0).save(OUT+'/assets/hreben.png',optimize=True)
# ---------------------------------------------------------------- kam se dá na želvě šlápnout: zelená louka pod nohama
OX,OY=68,76; OW,OH=26,17; grd=[]
for y in range(OH):
    l=''
    for x in range(OW):
        a_,b_=x*28+4-OX,y*28+14-OY; q=np.zeros((14,20),bool)
        for j in range(14):
            for i in range(20):
                if 0<=b_+j<zh and 0<=a_+i<zw: c=Z[b_+j,a_+i]; q[j,i]=c[3]>0 and 60<c[0]<150 and c[1]>150 and c[1]>int(c[2])+50
        l+='.' if q.mean()>.72 else '#'
    grd.append(l)
print('\n'.join('%2d %s'%(i,l) for i,l in enumerate(grd)))
json.dump(grd,open('src/zelva_grid.json','w'))
open(OUT+'/zazkusy.js','w').write("'use strict';\n/* výřezy pro zážitky 7.7, dělá zazitky77.py */\nFILES.push('zazitky','bludiste','bludveci','kabina','panorama','musle','hreben');\nconst ZAZ="+json.dumps(R,separators=(',',':'))+",ZAB="+json.dumps(RB,separators=(',',':'))+",ZAP="+json.dumps(RP,separators=(',',':'))+",HRG="+json.dumps(gr)+";\n")
print(A.shape,{f:os.path.getsize(OUT+'/assets/'+f)//1024 for f in('zazitky.png','bludiste.png','bludveci.png','kabina.png','panorama.png','musle.png','hreben.png')}); print({k:v[2:] for k,v in R.items()})
