"""7.3: nábytek do vlastního pokoje: list k4 z Gemini, kusy vystřižené z domku (home.png), dveře a maska stěn a podlahy.
výstup: assets/nabytek.png + nabytekkusy.js (NAB), assets/pokojm.png (maska: červená = omítka, zelená = podlaha). python3 nabytek73.py <složka hry>"""
import sys,re,cv2,json,numpy as np
sys.path.insert(0,'.')
import svet72 as S
from scipy import ndimage as ndi
D=sys.argv[1].rstrip('/')+'/'; S.OUT=D; R={}
O=S.najdi('k4_domov.jpg')
if '-n' in sys.argv:
    for i,q in enumerate(O): print(i,q.shape)
N=['pelisek/30','miska0/17','miska1/19','hracka/20','micek/14','skrabadlo/62','bouda/52','vana/48','sit/44','hnizdo/30','inkub0/42','inkub1/42','pohovka/48','televize/58','akvarium/56','susistul/40','cinky/54','koberec/44']
for n,q in zip(N,O):
    k,h=n.split('/'); R[k]=S.prevod(q,int(h),24)
# ---------- kusy z domku: obrys je tmavý, takže podlaha kolem se vylije od kraje
H=cv2.cvtColor(cv2.imread(D+'assets/home.png'),cv2.COLOR_BGR2RGB); P0=cv2.cvtColor(cv2.imread(D+'assets/pokoj.png'),cv2.COLOR_BGR2RGB)
def vyrez(*P,plus=None):
    """body jsou z dvojnásobně zvětšeného obrázku"""
    m=np.zeros((H.shape[0]*4,H.shape[1]*4),np.uint8)
    for p in P: cv2.fillPoly(m,[np.array([(x*2,y*2) for x,y in p],np.int32)],255)
    a=cv2.resize(m,(H.shape[1],H.shape[0]),interpolation=cv2.INTER_AREA)>120
    if plus is not None: a|=plus
    A=np.dstack([H,np.where(a,255,0)]).astype(np.uint8); A[~a]=0
    # tmavý obrys po celém kraji, ať kus drží na každé podlaze
    k=a&~ndi.binary_erosion(a); A[k,:3]=(A[k,:3]*.42).astype(np.uint8); ys,xs=np.where(a); return A[ys.min():ys.max()+1,xs.min():xs.max()+1]
H0=H.copy(); H[248:267,449:473]=H[248:267,404:428][:,::-1]     # knihovna bez kytky, která stojí před ní
R['knihovna']=vyrez([(808,386),(828,386),(830,381),(862,381),(864,386),(884,386),(890,378),(918,374),(932,378),(932,386),(946,386),(946,533),(808,533)]); H=H0
R['postel']=vyrez([(827,179),(840,179),(842,192),(862,184),(906,183),(932,192),(934,179),(948,179),(948,355),(936,355),(934,338),(842,338),(840,355),(827,355)])
R['stolek']=vyrez([(757,199),(775,199),(780,186),(786,177),(794,186),(808,199),(818,199),(818,232),(812,235),(812,270),(803,270),(803,262),(771,262),(771,270),(762,270),(762,235),(757,232)])
R['kamna']=vyrez([(748,387),(770,387),(770,447),(796,447),(796,479),(790,481),(790,516),(798,537),(782,537),(776,525),(742,525),(737,537),(721,537),(728,516),(728,481),(722,479),(722,447),(748,447)])
R['stul']=vyrez([(168,433),(284,433),(284,515),(281,515),(281,554),(265,554),(263,518),(189,518),(187,554),(173,554),(173,515),(168,515)],[(107,439),(118,437),(128,435),(133,474),(162,478),(165,490),(161,500),(163,527),(152,529),(148,507),(125,512),(125,536),(113,536),(113,490)],[(343,439),(332,437),(322,435),(317,474),(288,478),(285,490),(289,500),(287,527),(300,529),(304,507),(327,512),(327,536),(339,536),(339,490)])
R['truhla']=vyrez([(900,577),(908,570),(937,570),(946,577),(946,638),(900,638)])
R['sud']=vyrez([(396,215),(406,207),(440,207),(450,215),(450,262),(438,277),(408,277),(396,262)])
R['bednicka']=vyrez([(649,484),(711,484),(711,533),(649,533)])
q=H.astype(int); ze=np.zeros(H.shape[:2],bool); ze[246:272,448:474]=((q[...,1]>q[...,0]+6)&(q[...,1]>q[...,2]+10))[246:272,448:474]; ze=ndi.binary_dilation(ndi.binary_opening(ze,np.ones((2,2)))); R['kytka']=vyrez([(904,533),(940,533),(934,566),(910,566)],plus=ze)
# ---------- dveře do pokoje
def dvere():
    w,h=52,68; A=np.zeros((h,w,4),np.uint8); r=np.random.RandomState(2); hx=lambda s:np.array([int(s[i:i+2],16) for i in(1,3,5)]); 
    def R_(x,y,a,b,c): A[y:y+b,x:x+a,:3]=hx(c); A[y:y+b,x:x+a,3]=255
    R_(0,0,w,h,'#3a2016'); R_(1,1,w-2,h-1,'#a8683a'); R_(1,1,w-2,2,'#d89a5c'); R_(1,8,w-2,1,'#6c3c22'); R_(1,9,7,h-9,'#a8683a'); R_(w-8,9,7,h-9,'#94582f'); R_(1,9,1,h-9,'#d0905a'); R_(8,9,w-16,h-9,'#3a2016')
    for i in range(4): x=9+i*9-(i>0); c=['#8a5230','#925a34','#865030','#8e5632'][i]; R_(9+i*9-0*(i>3),10,8,h-10,c); R_(9+i*9,10,1,h-10,'#a8703f')
    R_(9,18,35,3,'#5c4a44'); R_(9,18,35,1,'#8c7a70'); R_(9,h-14,35,3,'#5c4a44'); R_(9,h-14,35,1,'#8c7a70'); R_(38,40,3,4,'#e8b840'); R_(38,40,1,1,'#fff0a0')
    for i in range(26): x,y=r.randint(10,42),r.randint(23,h-17); A[y:y+r.randint(2,6),x,:3]=(A[y,x,:3]*.86).astype(np.uint8)
    # cedulka s hvězdou
    R_(18,24,17,13,'#3a2016'); R_(19,25,15,11,'#f4e4bc'); R_(19,25,15,1,'#fffaf0')
    for (x,y,a) in((26,26,1),(25,27,3),(22,28,9),(23,29,7),(24,30,5),(23,31,7),(23,32,3),(27,32,3),(22,33,2),(29,33,2)): R_(x,y,a,1,'#e8a020')
    return A
R['dvere']=dvere()
# ---------- barevné varianty: posun odstínu jen u syté barvy, dřevo a obrys zůstanou
def odstin(q,h0,h1,nh,sat=1.,val=1.):
    a=q.copy(); c=cv2.cvtColor(q[...,:3],cv2.COLOR_RGB2HSV).astype(int); m=(q[...,3]>0)&(c[...,0]>=h0)&(c[...,0]<=h1)&(c[...,1]>28); c[m,0]=nh+(c[m,0]-(h0+h1)//2)//3; c[...,0]%=180; c[m,1]=np.clip(c[m,1]*sat,0,255); c[m,2]=np.clip(c[m,2]*val,0,255); o=cv2.cvtColor(c.astype(np.uint8),cv2.COLOR_HSV2RGB); a[m,:3]=o[m]; return a
R['pohovkac']=odstin(R['pohovka'],28,80,176,1.25); R['pohovkam']=odstin(R['pohovka'],28,80,106,1.2); R['peliser']=odstin(R['pelisek'],80,120,168,.9,1.04); R['koberecv']=odstin(R['koberec'],70,125,172,1.5); R['koberecz']=odstin(R['koberec'],70,125,58,1.2)
# ---------- zlatá pantofle (dárek) a hvězdný projektor
sv=json.loads(re.search(r'SVE=(\{.*?\});',open(D+'svetkusy.js').read(),re.S).group(1)); I=cv2.cvtColor(cv2.imread(D+'assets/svet.png',-1),cv2.COLOR_BGRA2RGBA); x,y,w,h=sv['pantofle']; q=I[y:y+h,x:x+w].copy()
def zlato(q,od=None):
    a=q.copy(); L=(q[...,:3].astype(float)@[.3,.59,.11]); m=q[...,3]>0; v=np.sort(L[m]); t=np.searchsorted(v,L)/len(v); G_=np.array([[62,34,10],[122,72,16],[176,112,24],[222,160,40],[248,206,84],[255,240,176]],float); k=np.clip((t*5.99).astype(int),0,5); o=G_[k]; a[m,:3]=o[m]; 
    if od is not None: a[od:]=q[od:]
    return a.astype(np.uint8)
pd=[i for i in range(h) if (q[i,:,3]>0).sum()>=w-6]; R['zpantofle']=zlato(q,pd[0] if pd and pd[0]>12 else None)
def projektor():
    A=np.zeros((30,24,4),np.uint8); P=lambda x,y,a,b,c:(A[y:y+b,x:x+a].__setitem__((slice(None),slice(None),slice(0,3)),[int(c[i:i+2],16) for i in(1,3,5)]),A[y:y+b,x:x+a].__setitem__((slice(None),slice(None),3),255))
    ly,lx=np.mgrid[:22,:24]; r=np.hypot(lx-11.5,ly-11); k=r<11; A[:22][k]=(22,24,48,255); k2=r<10; sh=np.clip(((lx-8)**2+(ly-7)**2)**.5/13,0,1); rm=np.array([[104,116,196],[74,84,160],[52,58,124],[36,40,92]]); A[:22][k2,:3]=rm[np.clip((sh[k2]*4).astype(int),0,3)]
    for x,y in((7,5),(13,4),(17,8),(10,10),(5,11),(15,13),(9,15),(18,14),(12,18)): P(x,y,2,2,'#fff0a0')
    P(5,20,14,3,'#16182c'); P(6,20,12,2,'#a07838'); P(6,20,12,1,'#e8c060'); P(3,23,18,6,'#16182c'); P(4,24,16,4,'#8c5c2c'); P(4,24,16,1,'#d89a50'); P(10,25,4,2,'#f05050')
    return A
R['projektor']=projektor()
P=S.sbal(R,512,'nabytek','nabytekkusy.js','NAB','nábytek do pokoje, dělá ho src/nabytek73.py')
j=open(D+'nabytekkusy.js').read().replace("FILES.push('nabytek');","FILES.push('nabytek','pokoj','pokojm');"); open(D+'nabytekkusy.js','w').write(j)
# ---------- maska prázdného pokoje
f=P0.astype(int); h,w=f.shape[:2]; y,x=np.mgrid[:h,:w]; mx,mn=f.max(2),f.min(2); om=(y>36)&(y<98)&(mn>118)&(f[...,0]>f[...,2]+18)&(mx-mn<110); om=ndi.binary_closing(om,np.ones((3,3)))&(mn>96)&(x>34)&(x<w-34)
for a,b in((85,139),(364,419)):
    om[37:83,a-3:b+4]=True
    for x0,x1,y0,y1 in((a,b,44,50),(a+2,b-1-(a>200),50,75),(a,b,75,80)): om[y0:y1,x0:x1]=False
pod=(y>=112)&(y<h-1)&(x>=28)&(x<w-28)&(f.sum(2)>130); pod&=~((y>322)&((x<224)|(x>279)))
M=np.zeros((h,w,3),np.uint8); M[om]=(255,0,0); M[pod]=(0,255,0); cv2.imwrite(D+'assets/pokojm.png',cv2.cvtColor(M,cv2.COLOR_RGB2BGR))
Z=3; v=np.zeros((560,512,3),np.uint8); v[:]=(120,150,170); A=cv2.cvtColor(cv2.imread(D+'assets/nabytek.png',-1),cv2.COLOR_BGRA2RGBA); q=A[...,3]>0; v[:A.shape[0]][q]=A[q][:,:3]; V=np.vstack([cv2.resize(v[:A.shape[0]+4],None,fx=Z,fy=Z,interpolation=0),np.pad(np.hstack([cv2.resize(P0,None,fx=1.5,fy=1.5,interpolation=0),cv2.resize(M,None,fx=1.5,fy=1.5,interpolation=0)]),((0,0),(0,24),(0,0)))[:, :1536]]); cv2.imwrite('t/nabytek73.png',cv2.cvtColor(V,cv2.COLOR_RGB2BGR)); print(V.shape,{n:P[n][2:] for n in P})
