"""7.2: domky krajů z Milanových obrázků (dva listy po šesti), každý ve čtyřech obdobích, a větrný mlýn s otočnými lopatkami.
výstup: assets/domky.png + domkykusy.js (DMK = [x,šířka,výška,střed dveří od levého kraje], VRT = lopatky). Použití: python3 domky72.py <složka hry>"""
import sys,cv2,json,numpy as np
sys.path.insert(0,'.')
import svet72 as S
from scipy import ndimage as ndi
D=sys.argv[1].rstrip('/')+'/'; SC=.37
# jméno: (list, řada, sloupec, x dveří v předloze, obrys střechy v předloze)
H=dict(dosek=(1,0,0,145,[(43,250),(60,150),(105,90),(145,68),(190,105),(280,106),(345,108),(372,240),(355,248),(235,252),(215,240),(145,180),(70,248)]),
 rybar=(1,0,1,580,[(488,218),(505,125),(610,58),(625,58),(735,130),(774,232),(735,222),(615,155),(500,224)]),
 vodmlyn=(1,1,0,163,[(56,655),(65,555),(165,460),(268,555),(268,650),(165,548),(62,658)]),
 kramek=(1,1,1,573,[(500,540),(512,506),(732,506),(744,540)]), srub=(1,1,2,981,None),
 chyse=(2,0,0,157,[(41,230),(95,92),(205,52),(320,92),(375,218),(300,228),(100,230)]),
 kovarna=(2,0,1,563,[(471,236),(480,116),(768,116),(778,236)]), vynalez=(2,0,2,991,[(893,266),(912,126),(1168,126),(1185,266)]),
 bungalov=(2,1,0,160,[(63,622),(90,528),(205,468),(330,528),(354,618)]), vez=(2,1,1,625,[(503,562),(622,440),(744,562),(720,602),(622,610),(530,600)]),
 stary=(2,1,2,1031,[(878,652),(903,501),(1175,501),(1200,652)]))
def poly(sh,P): m=np.zeros(sh,np.uint8); cv2.fillPoly(m,[np.array(P,np.int32)],1); return m
def obdobi(b,st,seed):
    h,w=b.shape[:2]; a=b[...,3]>0; r=np.random.RandomState(seed); st=st&a; O=[]
    for s in range(4):
        q=b.copy()
        if s in(0,2):
            z=st&ndi.binary_erosion(a,iterations=2); Y,X=np.where(z); C=[(255,176,204),(255,255,255)] if s==0 else [(240,160,48),(216,92,40),(248,208,80)]
            if len(Y):
                for j in r.randint(0,len(Y),12 if s==0 else 22): q[Y[j],X[j]:min(w,X[j]+2),:3]=C[r.randint(len(C))]
        if s==3:
            nn=ndi.gaussian_filter1d(3.4+np.interp(np.arange(w),np.arange(w//7+2)*7,r.rand(w//7+2))*6,1.)
            for x in range(w):
                yy=np.where(st[:,x])[0]
                if not len(yy): continue
                t=yy[0]; m=int(round(nn[x])); e=min(t+1+m,yy[-1]); q[t+1:e,x,:3]=(242,247,255); q[e:e+1,x,:3]=(188,208,236)
            # sníh i na komíně, parapetech a schodech: hrany, které míří nahoru
            g=b[...,:3].astype(float).mean(2); up=np.zeros((h,w),bool); up[3:]=(g[3:]-g[1:-2]>40)&(g[3:]>g[2:-1]+8); up&=a&~st; L,c=ndi.label(up,np.ones((3,3)))
            for i,o in enumerate(ndi.find_objects(L),1):
                if o[1].stop-o[1].start>=6: m=L[o]==i; q[o][m]=(240,246,255,255)
            for x in range(w):
                yy=np.where(a[:,x])[0]
                if len(yy) and not st[yy[0]:yy[0]+3,x].any() and yy[0]<h*.8: q[yy[0]+1:yy[0]+3,x,:3]=(242,247,255)
            e=a&~ndi.binary_erosion(a); q[e,:3]=(34,26,40)
        q[~a]=0; O.append(q)
    return O
LI={i:S.rd(f'svet72/s{i:02d}.jpg') for i in(1,2)}; out={}
def dum(n,i,ry,sl,dx,st,uprava=None):
    I,a=LI[i]; I=I.copy(); a=a.copy()
    if uprava: uprava(I,a)
    HH,W=a.shape; y0,y1=ry*HH//2,(ry+1)*HH//2; x0,x1=sl*W//3,(sl+1)*W//3; A=S.cista(a[y0:y1,x0:x1],60); ys,xs=np.where(A>.5); Y0,Y1,X0,X1=y0+ys.min(),y0+ys.max()+1,x0+xs.min(),x0+xs.max()+1
    c=np.dstack([I[Y0:Y1,X0:X1],A[Y0-y0:Y1-y0,X0-x0:X1-x0]]); h=round((Y1-Y0)*SC); b=S.prevod(c,h,34); k=b.shape[1]/(X1-X0)
    # trochu živější barvy, ať domky ladí s těmi dosavadními
    p=b[...,:3].astype(float); L=p.mean(2,keepdims=True); b[...,:3]=np.where(b[...,3:]>0,(L+(p-L)*1.1).clip(0,255),0).astype(np.uint8)
    m=np.zeros(b.shape[:2],bool)
    if st: m=cv2.resize(poly(a.shape,st)[Y0:Y1,X0:X1],(b.shape[1],b.shape[0]),interpolation=cv2.INTER_AREA)>0
    out[n]=(b,m,round((dx-X0)*k)); return X0,Y0,k
def kour(I,a): a[40:92,640:760]=0                       # kouř nad kovárnou kreslí hra sama
for n,(i,ry,sl,dx,st) in H.items(): dum(n,i,ry,sl,dx,st,kour if n=='kovarna' else None)
# ---------- větrný mlýn: tělo bez lopatek (co bylo pod nimi, se domaluje) a lopatky zvlášť, natočené dopředu
HX,HY=1040,146
def ruky(sh,s=0):
    m=np.zeros(sh,np.uint8)
    for (x0,y0),(x1,y1),t in [((1012,118),(934,24),24),((1066,118),(1164,38),24),((1012,172),(916,258),24),((1068,176),(1148,270),24)]: cv2.line(m,(x0,y0),(x1,y1),1,t*2+s)
    for (x,y) in [(934,24),(1164,38),(916,258),(1148,270)]: cv2.line(m,(HX,HY),(x,y),1,13+s)
    cv2.circle(m,(HX,HY),15+s//2,1,-1); return m>0
def telo(I,a):
    R=ruky(a.shape,6); P=np.zeros(a.shape,np.uint8)
    cv2.fillPoly(P,[np.array([(1040,60),(1062,72),(1090,100),(1116,138),(1108,152),(1090,158),(1104,262),(1138,284),(1138,292),(942,292),(942,284),(976,262),(990,158),(972,152),(964,138),(990,100),(1018,72)],np.int32)],1); P=P>0
    v=P&R; dira=(v|(a<.5)&P).astype(np.uint8); J=I.clip(0,255).astype(np.uint8).copy(); Z=J.copy()
    # doškový klobouk: svislé stébla ze stejných barev, prkna: barva ze stejné řady
    sl=np.where(P&~R&(a>.5),1,0); r=np.random.RandomState(5); dos=J[95:110,1022:1058].reshape(-1,3); dos=dos[np.argsort(dos.sum(1))]
    y,x=np.where(dira>0)
    for yy,xx in zip(y,x):
        if yy<157:
            u=(np.sin(xx*.9+np.sin(yy*.11)*2)*.5+.5)*.6+(1-(yy-60)/97)*.25+(.15 if (yy//11+xx//9)%3 else 0); Z[yy,xx]=dos[int(np.clip(u,0,.99)*len(dos))]
        else:
            c=np.where(sl[yy,942:1139])[0]
            if len(c): Z[yy,xx]=J[yy,942+c[np.abs(c+942-xx).argmin()]]
    I[...]=np.where((dira>0)[...,None],Z,I); a[R]=0; a[P]=1
    cv2.circle(a,(HX,HY),0,1,-1)
X0,Y0,k=dum('vetrak',1,0,2,1040,[(960,152),(1010,72),(1040,56),(1070,72),(1120,152),(1040,166)],telo)
I,a=LI[1]; RM=[(596,549),(690,453),(1035,90),(1068,112),(1062,140),(1138,214),(788,550),(712,480),(620,573)]; M=poly(a.shape,[(x/4+895,y/4) for x,y in RM]).astype(np.float32)
# jedna čistá lopatka (vpravo nahoře) se otočí na všechny čtyři strany, uprostřed je náboj
L0=130; q0=np.dstack([I,a*M]).astype(np.float32)[HY-L0:HY+L0+1,HX-L0:HX+L0+1]; q0[...,:3]*=q0[...,3:]; c=q0.copy()
for t in(1,2,3): z=np.rot90(q0,t); c=np.where(z[...,3:]>c[...,3:],z,c)
M=np.zeros(c.shape[:2],np.uint8); cv2.circle(M,(L0,L0),12,1,-1); n0=np.dstack([I,a]).astype(np.float32)[HY-L0:HY+L0+1,HX-L0:HX+L0+1]; c=np.where((M>0)[...,None],n0,c); al=np.maximum(c[...,3:],1e-3); c[...,:3]=np.where((M>0)[...,None],c[...,:3],c[...,:3]/al)
NV=12; F=[]; N=2*int(np.ceil(178*SC))+2
P=c[c[...,3]>.6][:,:3]; pal=S.km(P,14); tm=pal[(pal@np.array([.3,.59,.11],np.float32)).argmin()]*.6
for q in range(NV):
    C,A=S.stred(np.pad(c,((60,60),(60,60),(0,0))),0,L0+60,L0+60,SC,N,90*q/NV); F.append(S.obrys(C,A,pal,tm))
hub=(round((HX-X0)*k),round((HY-Y0)*k))
# ---------- 7.4: líheň: doškový domek s obřím vejcem v hnízdě na střeše
import lihen74 as LH
out['lihen']=LH.budova(*out['dosek'],S)
# ---------- arch: řádky = období
HM=max(b.shape[0] for b,_,_ in out.values()); W=sum(b.shape[1]+2 for b,_,_ in out.values()); im=np.zeros((HM*4+N+2,max(W,N*NV),4),np.uint8); x=0; pos={}
for n,(b,m,dv) in out.items():
    h,w=b.shape[:2]
    for s,q in enumerate(LH.cepice(n,obdobi(b,m,len(n)*7+w))): im[s*HM:s*HM+h,x:x+w]=q
    pos[n]=[x,w,h,dv]; x+=w+2
for q,f in enumerate(F): im[HM*4+2:HM*4+2+N,q*N:q*N+N]=f
cv2.imwrite(D+'assets/domky.png',cv2.cvtColor(im,cv2.COLOR_RGBA2BGRA))
open(D+'domkykusy.js','w').write("'use strict';\n/* domky krajů, dělá je src/domky72.py: [x, šířka, výška, střed dveří] */\nFILES.push('domky');\nconst DMV="+str(HM)+",DMK="+json.dumps(pos,separators=(',',':'))+f",VRT={{n:{NV},v:{N},y:{HM*4+2},hx:{hub[0]},hy:{hub[1]}}};\n"); print(HM,W,pos,hub,im.shape)
v=np.zeros((im.shape[0],im.shape[1],3),np.uint8); v[:]=(110,170,96); m=im[...,3]>0; v[m]=im[m][:,:3]; Z=2; v=cv2.resize(v,None,fx=Z,fy=Z,interpolation=cv2.INTER_NEAREST); cv2.imwrite('t/domky72.png',cv2.cvtColor(v,cv2.COLOR_RGB2BGR))
