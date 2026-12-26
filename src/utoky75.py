"""7.5: kusy efektů útoků z Milanových listů z Gemini, převedené do herních pixelů. python3 utoky75.py <složka hry> -> assets/utoky.png + utokykusy.js (UTO = [x,y,š,v])
Listy: ohen, voda (3×2: střela, paprsek, sloup / záblesk, výbuch, doznívání), ohen2, voda2 (vlastní věci), ostatní 4×3 (střela, paprsek, dech, sloup / záblesk, výbuch, doznívání, A / B, C, D, E)."""
import sys,cv2,json,os,numpy as np
sys.path.insert(0,'.')
import svet72 as S
from scipy import ndimage as ndi
G=sys.argv[1].rstrip('/')+'/'; Q='utoky75/'; R={}
# pozadí: 1 zelené, 0 fialové, 2 modré; vlastní věci: jméno: (řada, sloupec, [delší strana ve hře…])
ZAKL=dict(strela=(0,0,[46,28]),paprsek=(0,1,[92]),dech=(0,2,[178]),sloup=(0,3,[104]),zablesk=(1,0,[34]),vybuch=(1,1,[84,50]),dozniva=(1,2,[86]))
L=dict(
 list=(0,dict(bic=(1,3,[134]),cepel=(2,0,[50]),kvet=(2,1,[34]),pyl=(2,2,[74]),koreny=(2,3,[104]))),
 blesk=(0,dict(blesk=(1,3,[150]),koule=(2,0,[46,30]),kruh=(2,1,[100]),mrak=(2,2,[80]),hak=(2,3,[66]))),
 led=(0,dict(snehk=(1,3,[34,70]),kopi=(2,0,[88]),vlocka=(2,1,[15,31]),vir=(2,2,[106]),hroty=(2,3,[104]))),
 zeme=(0,dict(praskl=(1,3,[112]),hrouda=(2,0,[46]),bahno=(2,1,[76]),balvan=(2,2,[22,44,76]),vrtak=(2,3,[72]))),
 vitr=(0,dict(tornado=(1,3,[124]),srp=(2,0,[72]),pera=(2,1,[92]),krouzek=(2,2,[80]),proud=(2,3,[100]))),
 stin=(1,dict(drapy=(1,3,[88]),celist=(2,0,[100]),spirala=(2,1,[104]),ruce=(2,2,[108]),zatm=(2,3,[74]))),
 drak=(1,dict(drapy=(1,3,[88]),pletenec=(2,0,[112]),hlava=(2,1,[104]),perla=(2,2,[66,36]),vir=(2,3,[98]))),
 mysl=(1,dict(oko=(1,3,[104,40]),kruhy=(2,0,[116]),spirala=(2,1,[96]),oblak=(2,2,[100,42]),lotos=(2,3,[84,34]))),
 hmyz=(0,dict(sit=(1,3,[112]),kusadla=(2,0,[88]),roj=(2,1,[104]),srpy=(2,2,[96]),motyli=(2,3,[98]))),
 boj=(1,dict(pest=(1,3,[86,44]),dlan=(2,0,[80,42]),kop=(2,1,[98]),uderh=(2,2,[92]),aura=(2,3,[88]))),
 kosmos=(1,dict(meteor=(1,3,[78,46]),galaxie=(2,0,[108]),dira=(2,1,[114]),planeta=(2,2,[78,34]),hvezdy=(2,3,[104]))),
 cas=(0,dict(hodinky=(1,3,[84]),presyp=(2,0,[80]),rucicky=(2,1,[84]),bublina=(2,2,[84]),vir=(2,3,[104]))),
 zver=(0,dict(drapy=(1,3,[86]),ocas=(2,0,[92]),naraz=(2,1,[84,46]),ryv=(2,2,[104]),tlama=(2,3,[92]))),
 ocel=(0,dict(ozub=(1,3,[64,34]),ostny=(2,0,[70]),pila=(2,1,[62]),kovadlina=(2,2,[62]),kotva=(2,3,[130]))),
 jed=(0,dict(tlama=(1,3,[78]),louze=(2,0,[92]),lebka=(2,1,[84,40]),zihadlo=(2,2,[86]),trny=(2,3,[104]))),
 svetlo=(0,dict(svatozar=(1,3,[90]),srpek=(2,0,[68]),hvezda=(2,1,[22,44]),kriz=(2,2,[116]),mec=(2,3,[100]))))
L3=dict(ohen=('ohen',1,dict(strela=(0,0,[46,28]),paprsek=(0,1,[92]),sloup=(0,2,[108]),zablesk=(1,0,[34]),vybuch=(1,1,[88,52]),dozniva=(1,2,[70]))),
 ohen2=('ohen',1,dict(dech=(0,0,[182]),kolo=(0,1,[62]),plam=(0,2,[20,30,42]),kruh=(1,0,[104]),lava=(1,1,[88]),uhlik=(1,2,[26,48]))),
 voda=('voda',0,dict(strela=(0,0,[46,28]),paprsek=(0,1,[100]),sloup=(0,2,[112]),zablesk=(1,0,[34]),vybuch=(1,1,[96,56]),dozniva=(1,2,[86]))),
 voda2=('voda',0,dict(bublina=(0,0,[9,13,19,28,44]),prask=(0,1,[20,36]),vlna=(0,2,[124]),vir=(1,0,[116]),para=(1,1,[34,60]),kapka=(1,2,[12,20]))))
OB=dict(ohen=(58,16,24),voda=(20,44,92),list=(20,46,34),blesk=(96,54,10),led=(26,60,112),zeme=(48,28,20),vitr=(52,72,104),stin=(20,10,34),svetlo=(122,72,14),ocel=(24,24,38),jed=(38,14,48),drak=(44,28,78),mysl=(66,22,92),hmyz=(40,48,16),boj=(88,26,20),kosmos=(30,24,70),cas=(70,40,22),zver=(66,34,20),vec=(40,24,32))
UHLY=(5,14,23)
def otoc(c,uhel):
    h,w=c.shape[:2]; D=int(np.hypot(h,w))+4; M=cv2.getRotationMatrix2D((w/2,h/2),-uhel,1); M[:,2]+=[D/2-w/2,D/2-h/2]; q=c.astype(np.float32).copy(); q[...,:3]*=q[...,3:]; q=cv2.warpAffine(q,M,(D,D),flags=cv2.INTER_CUBIC); a=np.clip(q[...,3:],1e-3,1); q[...,:3]=np.clip(q[...,:3]/a,0,255); q[...,3]=np.clip(q[...,3],0,1); ys,xs=np.where(q[...,3]>.5); return q[ys.min():ys.max()+1,xs.min():xs.max()+1]
def barvy(t,n,f,M):
    """zbytky barvy pozadí pryč, barvy čistě podle živlu"""
    r_,g_,b_=f[...,0],f[...,1],f[...,2]
    if t=='ohen':
        m=M&(r_-b_>62)&(r_<178); g_[m]=np.minimum(g_,r_*.42)[m]; m=M&(r_-b_<=62)&(r_<190); u=f.mean(2)
        for i,v in enumerate((1.,.93,.98)): f[...,i][m]=(u*v+6)[m]
    elif t in('voda','led','vitr'): r_[M]=np.minimum(r_,g_)[M]; b_[M]=np.maximum(b_,g_)[M]
    elif t=='list' and n not in('kvet','okvet','pyl','koreny'): m=M&(np.minimum(r_,b_)>g_-4); u=np.minimum(r_,b_)-g_+4; r_[m]-=u[m]; b_[m]-=u[m]
    elif t in('blesk','svetlo') and n!='mrak': b_[M]=np.minimum(b_,g_*.92)[M]; g_[M]=np.maximum(g_,r_*.55)[M]
    elif t=='zeme' or n in('pyl','koreny'): b_[M]=np.minimum(b_,g_*.95)[M]
    elif t=='ocel': u=f.mean(2); [f.__setitem__((M,i),(u*v)[M]) for i,v in enumerate((.97,.99,1.06))]
    elif t=='drak': g_[M]=np.minimum(g_,np.maximum(r_*.93,b_*.9))[M]
    elif t=='mysl': g_[M]=np.minimum(g_,np.minimum(r_,b_)*.97)[M]
    elif t in('boj','zver'): b_[M]=np.minimum(b_,g_*.95)[M]; g_[M]=np.minimum(g_,r_*.98)[M]
    elif t=='kosmos' and n!='meteor': g_[M]=np.minimum(g_,np.maximum(b_,r_*.95))[M]
    elif t=='kosmos': g_[M]=np.minimum(g_,r_*.95)[M]
    elif t=='cas' and n not in('bublina','presyp'): m=M&(np.minimum(r_,b_)>g_-2); g_[m]=np.minimum(r_,b_)[m]*.98
    elif t in('cas','hmyz'): m=M&(np.minimum(r_,b_)>g_+4); g_[m]=np.minimum(r_,b_)[m]-4
    elif t=='stin': g_[M]=np.minimum(g_,np.minimum(r_,b_)*.92)[M]
def pix(t,n,c,d,npal=9,hrana=None):
    H,W=c.shape[:2]; h=max(5,round(d*H/max(H,W))); q=S.prevod(c,h,npal); M=q[...,3]>0; f=q[...,:3].astype(float); barvy(t,n,f,M)
    kr=M&~ndi.binary_erosion(M); lim=112 if t not in('blesk','svetlo','vitr') else 150; m=kr&(f.mean(2)<lim); ob=OB[t]
    if n=='sit': return q
    if n=='dozniva' and t=='ohen': ob=(44,36,46)
    if n=='mrak': ob=(28,26,52)
    if n in('kvet','okvet'): ob=(122,40,78)
    if n=='pyl': ob=(122,82,20)
    if n=='koreny': ob=(44,26,20)
    f[m]=ob; q[...,:3]=np.where(M[...,None],f,0).clip(0,255).astype(np.uint8); return q
def nejv(c,k=0):
    """k-tý největší souvislý kousek"""
    Lb,n=ndi.label(c[...,3]>.5,np.ones((3,3))); v=ndi.sum(c[...,3]>.5,Lb,range(1,n+1)); i=np.argsort(-v)[k]+1; q=c.copy(); q[...,3]=np.where(Lb==i,q[...,3],0); ys,xs=np.where(q[...,3]>.5); return q[ys.min():ys.max()+1,xs.min():xs.max()+1]
def kusy(t,I,a,D,cols,rows,zel):
    for n,(ry,sl,vel) in D.items():
        c=S.kus(I,a,ry,sl,cols,rows)
        if t in('blesk','svetlo'):   # záře do fialova: kraj se ořízne až tam, kde je barva opravdu žlutá
            q=c[...,:3]; z=np.minimum(q[...,0],q[...,2])-q[...,1]; 
            if n!='mrak': c[...,3]=np.where((z>-6)&(q[...,1]<236),c[...,3]*.4,c[...,3])
            ys,xs=np.where(c[...,3]>.5); c=c[ys.min():ys.max()+1,xs.min():xs.max()+1]
        if zel: q=c[...,:3]; m=np.maximum(q[...,0],q[...,2]); q[...,1]=np.where(q[...,1]>m,m,q[...,1])
        if n=='dech':
            z=cv2.resize(c,(c.shape[1],int(c.shape[0]*(.62 if t!='ohen' else .66))),interpolation=cv2.INTER_AREA); k=vel[0]/z.shape[1]
            for u in UHLY: o=otoc(z,-u); R[f'{t}_dech{u}']=pix(t,n,o,max(o.shape[:2])*k)
            continue
        if n=='paprsek': c=c[:,int(c.shape[1]*.03):int(c.shape[1]*.97)]
        for i,d in enumerate(vel): R[f'{t}_{n}'+(str(i) if len(vel)>1 else '')]=pix(t,n,c,d,9 if d>18 else 6)
        if n=='snehk':
            for i,d in enumerate(vel): R[f'led_snehk{i}']=pix(t,n,nejv(c),d-2,9)
        if n=='kovadlina': R['ocel_kovadlina']=pix(t,n,nejv(c),60,10)
        if n=='strela' and t=='ocel': R['ocel_dyka']=pix(t,n,nejv(c),34,7)
        if n=='pera': R['vitr_pero']=pix(t,n,otoc(nejv(c),0),26,5)
        if t=='list' and n=='kvet': R['list_okvet']=pix(t,'okvet',nejv(c,1),13,4); R['list_kvitek']=pix(t,'kvet',nejv(c),22,6)
        if t=='list' and n=='strela': R['list_listek']=pix(t,n,nejv(c),19,6)
        if t=='led' and n=='dozniva': R['led_strep']=pix(t,n,nejv(c),15,5)
def rdJ(p):
    """jed: fialová na fialovém pozadí, pozadí se pozná jen podle vzdálenosti od čisté barvy, okraj se vezme zevnitř kusu"""
    I=cv2.cvtColor(cv2.imread(S.S+p),cv2.COLOR_BGR2RGB).astype(np.float32); d=np.sqrt(((I-np.array([255,0,255],np.float32))**2).sum(2)); a=np.clip((d-70)/50,0,1); u=(d>118)
    _,ix=ndi.distance_transform_edt(~ndi.binary_erosion(u,iterations=1),return_indices=True); k=(a>0)&~ndi.binary_erosion(u,iterations=1); I[k]=I[ix[0][k],ix[1][k]]; return I,a
for f,(zel,D) in L.items(): I,a=rdJ(Q+f+'.jpg') if f=='jed' else S.rd(Q+f+'.jpg',zel); kusy(f,I,a,{**ZAKL,**D},4,3,zel)
for f,(t,zel,D) in L3.items(): I,a=S.rd(Q+f+'.jpg',zel); kusy(t,I,a,D,3,2,zel)
# bublina času: sklo je průhledné do fialova, bere se podle vzdálenosti od pozadí
I,a=rdJ(Q+'cas.jpg'); c=S.kus(I,a,2,2,4,3); h,w=c.shape[:2]; yy,xx=np.mgrid[:h,:w]; m=np.hypot((xx-w/2)/(w/2),(yy-h/2)/(h/2))<.985; q=c[...,:3]; z=m&(np.minimum(q[...,0],q[...,2])-q[...,1]>24); l=q.mean(2); q[z]=np.stack([l*.62,l*.95,np.minimum(255,l*1.32)],-1)[z]; c[...,3]=np.where(m,1,0); q=S.prevod(c,84,14); R['cas_bublina']=q
# lucernička z dřívějšího listu věcí do světa
I,a=S.rd('svet72/s08.jpg',0); c=S.kus(I,a,1,1); h,w=c.shape[:2]; c=c[int(h*.14):int(h*.66),int(w*.56):]; ys,xs=np.where(c[...,3]>.5); c=c[ys.min():ys.max()+1,xs.min():xs.max()+1]; q=R['vec_lucerna']=S.prevod(c,34,14)
b=q.copy(); f=q[...,:3].astype(int); m=(q[...,3]>0)&(f[...,0]>f[...,2]+70)&(f[...,0]>150); l=f.max(2); b[m]=np.stack([l*.42,l*.86,np.minimum(255,l*1.04),l*0+255],-1).clip(0,255).astype(np.uint8)[m]; R['vec_lucmod']=b
# čelist se rozdělí na horní a dolní, ať může kousnout
def napul(n,linie):
    q=R.pop(n); h,w=q.shape[:2]; yy,xx=np.mgrid[:h,:w]; y=np.interp(xx/w,[p[0] for p in linie],[p[1] for p in linie])*h
    a=q.copy(); a[yy>y]=0; b=q.copy(); b[yy<=y]=0; R[n+'H']=a; R[n+'D']=b
napul('zver_tlama',[(0,.50),(.35,.55),(.55,.56),(1,.50)])
napul('hmyz_kusadla',[(0,.5),(1,.5)])
for n in('hmyz_kusadlaH','hmyz_kusadlaD'): q=R[n]; ys=np.where(q[...,3].any(1))[0]; R[n]=q[ys.min():ys.max()+1]
# věci: jídlo a další předměty, dvě velikosti
VECI=dict(v1_jidlo=(0,'toust feferon cibule parek sklen bochnik preclik nigiri maki onigiri wasabi lahev'),v2_doma=(0,'kniha stranka svitek konzerva bota pantofle budik hrnek cajnik polstar darek mince'),v3_zbrane=(0,'kosa dyka katana kmec kopi trojz vidlicka lzice nuz lopata perlik rukav'),
 v4_hudba=(0,'trubka kytara buben zvonek nota2 karta kostka ckostka maska maska3 lampa zrcadlo'),v5_priroda=(2,'javor mandar hrib kaktus dyne slunec ruze jehla seminko malina0 klep -'),
 v6_poklady=(0,'rubin smaragd diamant - perla runa kost amonit netopyr vlastovka jerab truhla'),v7_ruzne=(1,'zastrcka kosik cepicka svicka pomla kopyto roh ovce foto srdce pytlik slehac'))
VELKE=set('sklen perlik pantofle kosik cepicka pytlik polstar darek truhla dyne kopyto klep kaktus slehac lopata bochnik kosa zrcadlo rukav budik kytara trubka zvonek buben roh slunec srdce'.split())
def rdB(p):
    """modré pozadí"""
    I=cv2.cvtColor(cv2.imread(S.S+p),cv2.COLOR_BGR2RGB).astype(np.float32); R_,G_,B_=I[...,0],I[...,1],I[...,2]; d=np.abs(I-np.array([0,0,255],np.float32)).sum(2); m=B_-np.maximum(R_,G_); a=np.clip((d-130)/90,0,1); a[m>62]=0
    I[...,2]=np.where(m>0,np.maximum(R_,G_)*.96,B_); return I,a
def veci(f,zel,J):
    global MAL
    I,a=rdB(Q+f+'.jpg') if zel==2 else S.rd(Q+f+'.jpg',zel)
    for i,n in enumerate(J.split()):
        if n=='-': continue
        if n=='malina0': MAL=S.kus(I,a,i//4,i%4,4,3); continue
        c=S.kus(I,a,i//4,i%4,4,3)
        if zel==1: q=c[...,:3]; m=np.maximum(q[...,0],q[...,2]); q[...,1]=np.where((q[...,1]>m)&(q[...,1]>m*1.02),m,q[...,1])
        if n=='seminko': c=nejv(c,0) if False else c
        H,W=c.shape[:2]
        for j,d in enumerate((60,32)): q=S.prevod(c,max(6,round(d*H/max(H,W))),16 if j==0 else 11); R[f'vec_{n}{j}']=q
        if n in VELKE: R[f'vec_{n}2']=S.prevod(c,max(6,round(104*H/max(H,W))),18)
for f,(zel,J) in VECI.items(): veci(f,zel,J)
# modrá lampa duší, malina v bublině, fotka v rámečku
for j in(0,1):
    # Milan: tvar nové lucerny, ale barva té první (tmavé železo, oranžové světlo)
    b=R[f'vec_lampa{j}']; f=b[...,:3].astype(int); l=f.mean(2); m=(b[...,3]>0)&(f[...,0]>f[...,2]+60)&(f[...,0]>196); k=(b[...,3]>0)&~m; yy=np.mgrid[:b.shape[0],:b.shape[1]][0]; m&=(yy>b.shape[0]*.42)&(yy<b.shape[0]*.82); k=(b[...,3]>0)&~m
    t=np.clip((l-20)/170,0,1); Z=np.array([[40,24,32],[68,58,66],[104,94,98],[150,138,134],[196,184,172]],float); i=np.minimum(3,(t*4).astype(int)); u=(t*4-i)[...,None]; q=Z[i]*(1-u)+Z[i+1]*u; b[...,:3][k]=(q/6).round()[k]*6
    w=np.clip((l-120)/110,0,1)[...,None]; O_=np.array([[196,92,28],[240,150,44],[255,206,104],[255,244,196]],float); i=np.minimum(2,(w[...,0]*3).astype(int)); u=(w[...,0]*3-i)[...,None]; q=O_[i]*(1-u)+O_[i+1]*u; b[...,:3][m]=q[m]
    b=R[f'vec_lampa{j}'].copy(); f=b[...,:3].astype(int); m=(b[...,3]>0)&(f[...,0]>f[...,2]+60)&(f[...,0]>196); l=f.max(2); b[m]=np.stack([l*.42,l*.86,np.minimum(255,l*1.04),l*0+255],-1).clip(0,255).astype(np.uint8)[m]; R[f'vec_lampam{j}']=b
    b=R['voda_bublina4' if j==0 else 'voda_bublina3'].copy(); f=b[...,:3].astype(float); l=f.mean(2); b[...,:3]=np.stack([np.minimum(255,l*1.18+22),l*.78,l*.95+8],-1).clip(0,255).astype(np.uint8); b[b[...,3]==0]=0
    h=b.shape[0]; q=S.prevod(np.dstack([MAL[...,:3],MAL[...,3]]),round(h*.62),9); y=(h-q.shape[0])//2; x=(b.shape[1]-q.shape[1])//2; m=q[...,3]>0; b[y:y+q.shape[0],x:x+q.shape[1]][m]=q[m]; R[f'vec_malina{j}']=b
    b=R[f'vec_foto{j}']; h,w=b.shape[:2]; L_,_=ndi.label(b[...,3]==0); k=L_[h//2,w//2]; yy,xx=np.mgrid[:h,:w]; hr=h*.62+np.sin(xx/w*6)*h*.05; q=np.where((yy>hr)[...,None],(120,186,92),(168,216,240)); q=np.where((np.hypot(xx-w*.62,yy-h*.36)<w*.09)[...,None],(255,240,170),q); m=L_==k; b[m]=np.dstack([q,np.full((h,w),255)]).astype(np.uint8)[m]
for n in [n for n in R if n.startswith('vec_malina0') and n not in('vec_malina0','vec_malina1')]: R.pop(n)
napul('jed_tlama',[(0,.44),(.30,.52),(.6,.54),(1,.56)])
napul('stin_celist',[(0,.56),(.30,.60),(.55,.58),(1,.62)])
if __name__=='__main__':
    # šest obrázků s vlastní paletou (255 barev), živly podobných barev pohromadě, ať se skoro nic neztratí a stahuje se méně
    from PIL import Image
    SK=(('utoky1','ohen zeme boj zver cas'),('utoky2','voda led vitr ocel'),('utoky3','list hmyz jed stin mysl'),('utoky4','blesk svetlo drak kosmos'),('utoky5','vec1'),('utoky6','vec2'))
    V1=set((VECI['v1_jidlo'][1]+' '+VECI['v5_priroda'][1]+' '+VECI['v2_doma'][1]+' malina').split()); jv=lambda n:'vec1' if __import__('re').sub(r'\d$','',n[4:]) in V1 else 'vec2'; P={}; sz=0; W=1024; cv2.setRNGSeed(5)
    for f,(jm,T) in enumerate(SK):
        T=T.split(); N=[n for n in R if (jv(n) if n.startswith('vec_') else n.split('_')[0]) in T]; x=y=rh=0; Q_={}
        for n in sorted(N,key=lambda n:-R[n].shape[0]):
            h,w=R[n].shape[:2]
            if x+w>W: x=0; y+=rh+1; rh=0
            Q_[n]=(x,y,w,h); x+=w+1; rh=max(rh,h)
        A=np.zeros((y+rh,W,4),np.uint8)
        for n,(x,y,w,h) in Q_.items(): A[y:y+h,x:x+w]=R[n]; P[n]=[x,y,w,h,f+1]
        m=A[...,3]>0; q=A[m][:,:3]; u,ix,c=np.unique(q,axis=0,return_inverse=True,return_counts=True); ix=ix.ravel(); K=min(255,len(u))
        if len(u)>255:
            wq=np.repeat(u,np.minimum(40,1+(np.sqrt(c)/2).astype(int)),axis=0).astype(np.float32); _,lb,C=cv2.kmeans(wq,K,None,(3,40,.2),2,cv2.KMEANS_PP_CENTERS); C=C.round().clip(0,255).astype(np.uint8)
            k=((u[:,None].astype(int)-C[None])**2).sum(2).argmin(1); er=np.sqrt(((u-C[k].astype(float))**2).sum(1)); print(jm,A.shape,len(u),'odchylka',round(float((er*c).sum()/c.sum()),2))
        else: C=u; k=np.arange(len(u))
        I8=np.full(m.shape,255,np.uint8); I8[m]=k[ix]; im=Image.fromarray(I8,'P'); pal=np.zeros((256,3),np.uint8); pal[:len(C)]=C; im.putpalette(pal.tobytes()); im.save(G+'assets/'+jm+'.png',transparency=255); sz+=os.path.getsize(G+'assets/'+jm+'.png')
    if os.path.exists(G+'assets/utoky.png'): os.remove(G+'assets/utoky.png')
    open(G+'utokykusy.js','w').write("'use strict';\n/* kusy efektů útoků [x,y,š,v,obrázek], dělá je src/utoky75.py */\nFILES.push('utoky1','utoky2','utoky3','utoky4','utoky5','utoky6');\nconst UTO="+json.dumps(P,separators=(',',':'))+";\n"); print(len(P),'kusů',sz//1024,'KB')
