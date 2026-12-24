"""Tři rodiny z 24. 12. v 19:34 (Milan je upravoval sám, šedé pozadí 1344×756): Mornie, Reaperaph, Mortangel, Miralet, Phantoma, Illusior, Voltpup, Sparkblitz, Voltastrike.
Předem srovná záda s předkem (ocasy, hůl, plamen) a odstraní zem pod nohama. Výsledek src/gem60.npz. python3 gem60.py [id…]"""
import numpy as np, sys, cv2
from PIL import Image
from scipy import ndimage as nd
import gemb3 as G3
from gemvel import bunka
F='05303abd'; POZ=np.array([149,160,171],np.float32)
# druh: (předek x0,x1,y0,y1), (záda …), výška, práh pozadí
FA={239:((66,190,112,236),(258,380,112,236),96,.045),240:((28,222,298,460),(230,420,298,460),138,.05),241:((12,226,518,724),(227,434,518,724),160,.05),
    242:((505,650,116,236),(700,840,116,236),96,.06),243:((486,660,298,460),(694,858,298,460),134,.055),244:((474,670,516,722),(676,872,516,722),160,.05),
    245:((960,1086,118,236),(1160,1292,118,236),94,.06),246:((950,1104,298,460),(1140,1302,298,460),134,.06),247:((912,1118,522,722),(1124,1320,522,722),160,.055)}
def pl(P,z,o,sh): m=np.zeros(sh,np.uint8); cv2.fillPoly(m,[np.round(np.array(P,float)/z+np.array(o)).astype(np.int32)],1); return m>0
def lab_d(I): L=G3.lab(I); B=G3.lab(np.array([[[149,160,171]]],np.float32))[0,0]; return L,np.sqrt((((L-B)*np.array([1,1.6,1.6]))**2).sum(2))
def uprav(I):
    """malířské úpravy v původním rozlišení"""
    sh=I.shape[:2]; L,D=lab_d(I); zv=(950,112); zs=(945,298)
    def ocas(P,z,o,dx,dy,maz):   # smaž blesk a vlož chlupatý ocas z předku
        m=pl(P,z,o,sh)&(D>.07); src=I.copy(); modra=(src[...,2]>src[...,0]+14)&(src.max(2)>150); m&=~modra; m=nd.binary_opening(m,np.ones((2,2)))
        I[pl(maz,z,o,sh)]=POZ; ys,xs=np.where(m); I[ys+dy,xs+dx]=src[ys,xs]
    ocas([(505,345),(520,300),(520,250),(512,125),(560,125),(630,200),(625,290),(590,325),(545,346)],5,zv,192,0,[(1438,92),(1650,80),(1650,300),(1545,306),(1500,318),(1470,290),(1430,240)])
    ocas([(550,560),(600,520),(645,470),(655,430),(690,355),(752,345),(742,440),(745,530),(700,600),(625,618),(565,606)],5,zs,190,-1,[(1548,335),(1760,335),(1760,610),(1600,602),(1545,600),(1530,560),(1560,500)])
    # čenich navíc a zelené oko Voltpupa zezadu
    q=pl([(1284,236),(1316,224),(1346,240),(1346,310),(1296,306)],5,zv,sh)&(I[...,0]>I[...,2]+4); I[q]=np.array([62,66,82])*(.75+I[q].mean(1,keepdims=True)/420)
    q=pl([(1100,232),(1128,232),(1128,284),(1100,284)],5,zv,sh)&(I[...,1]>I[...,0]+10); I[q]=(40,42,54)
    # Miralet zezadu: světlá špička ocasu jako zepředu
    q=pl([(1050,100),(1230,100),(1240,170),(1180,205),(1130,190),(1090,230),(1050,190)],5,(495,112),sh)&(D>.06)&(I.max(2)>95); w=np.clip((112+225/5-np.mgrid[:sh[0],:sh[1]][0])/14,0,1)[...,None]; l=I.max(2,keepdims=True)/190; I[q]=(I*(1-w*.85)+np.clip(np.array([246,236,196])*l,0,255)*w*.85)[q]
    # Illusior: plamen hole zezadu zelený jako zepředu
    r=np.zeros(sh,bool); r[526:582,816:872]=1; q=r&(I[...,2]>I[...,1]+20)&(I[...,0]>I[...,1]-3)&(L[...,0]>.52); v=I[q]; I[q]=np.stack([v[:,1]*.86,np.maximum(v[:,0],v[:,2])*.98,v[:,1]*.55+v[:,2]*.42],1)
    # Phantoma zezadu: rovná hůlka s koulí místo zahnuté hole
    z,o=11,(690,298); I[pl([(1395,560),(1720,560),(1720,850),(1540,850),(1500,900),(1470,985),(1400,985),(1410,850)],z,o,sh)]=POZ
    for w_,c in((6,(38,26,30)),(4,(104,72,70)),(1,(150,108,98))): cv2.line(I,(int(690+1444/11),int(298+1005/11)),(830,367),c,w_,cv2.LINE_AA)
    k=I[322:363,494:537].copy(); d=np.clip((D[322:363,494:537]-.03)/.05,0,1); hul=(k[...,0]>k[...,2]+8)&(k.max(2)<170); hul[:22]=0; d[nd.binary_dilation(hul)]=0; d[34:]=0; k,d=k[:,::-1],d[:,::-1,None]; y0,x0=330,809; I[y0:y0+41,x0:x0+43]=I[y0:y0+41,x0:x0+43]*(1-d)+k*d
    # Voltastrike zezadu: svítící pěsti ztlumené do zlata a oceli jako zepředu
    r=np.zeros(sh,bool); r[606:680,1136:1190]=1; r[604:674,1270:1312]=1; y=r&(I[...,0]>150)&(I[...,0]>I[...,2]+30); t=np.clip((I[y].mean(1,keepdims=True)-112)/108,0,1); I[y]=np.array([104,72,40])*(1-t)+np.array([236,202,128])*t
    # Mortangel: světlejší tmavé tělo, ať na malém obrazu nesplyne
    a=I[518:724,12:434]; m=a.max(2,keepdims=True); a[:]=np.clip(np.where(m<150,a*(1+.42*(1-m/150))+np.array([7,4,13])*(1-m/150),a),0,255)
    return I
# zem a prach pod nohama: pod hranicí zůstává jen to, co je uvnitř obrysu nohou
NOHY={(246,0):(425,5,(945,298),[[(188,751),(192,706),(238,690),(228,600),(405,600),(385,700),(320,712),(306,748),(250,756)],[(517,795),(520,714),(436,636),(436,600),(618,600),(606,690),(630,745),(632,795)]]),
      (247,0):(668,4,(915,520),[[(187,745),(191,688),(232,666),(240,590),(360,590),(358,719),(332,725),(292,732),(286,747)],[(523,773),(526,694),(504,650),(495,590),(616,590),(614,684),(641,704),(657,740),(653,766),(600,779)]]),
      (247,1):(678,4,(915,520),[[(1020,763),(1028,730),(1080,704),(1078,610),(1196,610),(1196,664),(1217,664),(1193,722),(1189,763)],[(1335,630),(1450,600),(1475,743),(1440,751),(1362,747),(1370,690)]])}
BGL=G3.lab(np.array([[[149,160,171]]],np.float32))[0,0]; S4=4
# kde svítí lucerny, plameny a kouzla: tělo začíná až u jasného jádra, zbytek je průhledná záře  (x0,x1,y0,y1,práh)
ZARE=[(66,80,176,236,.15),(80,98,222,236,.15),(97,104,206,236,.13),(338,380,176,236,.17),(66,96,146,178,.10),(148,182,372,428,.13),(64,80,372,394,.10),(80,97,406,430,.10),(168,191,406,441,.10),(186,203,310,336,.10),(171,183,360,382,.10),(267,294,376,426,.13),(258,281,406,431,.10),(349,369,406,430,.10),
      (478,526,520,592,.17),(816,872,520,592,.13,.58),(1136,1192,640,684,.12),(1268,1314,640,684,.12),(613,645,558,592,.13),(626,653,618,666,.14),(482,522,634,670,.12),(498,534,320,364,.085),(600,648,322,372,.14),(805,856,326,372,.085),(505,552,176,212,.12)]
# lucerny jsou světlé skoro jako pozadí, proto napevno; PLNE = záda bez děr
LUC={(239,0):[(79,194),(84,187),(92,187),(97,194),(96,218),(92,222),(84,222),(79,218)],(240,0):[(158,393),(163,389),(168,389),(174,393),(173,412),(170,415),(161,415),(158,412)],(240,1):[(277,391),(282,386),(289,386),(294,391),(293,410),(290,414),(281,414),(278,410)]}
PLNE={(239,0):60,(244,1):150,(242,0):60,(242,1):60,(243,1):60,(239,1):60,(240,0):26,(240,1):30}
def telo(I,k,b,x0,x1,y0,y1,pr):
    """maska těla a záře ve čtyřnásobném rozlišení"""
    J=I[y0:y1,x0:x1]; H,W=J.shape[:2]; J4=np.clip(cv2.resize(J,(W*S4,H*S4),interpolation=cv2.INTER_LANCZOS4),0,255); L4=G3.lab(J4); D=np.sqrt((((L4-BGL)*np.array([1,1.6,1.6]))**2).sum(2)); D=cv2.GaussianBlur(D,(0,0),1.1)
    P=np.full(D.shape,pr,np.float32)
    for u0,u1,v0,v1,q,*tm in ZARE: a=np.s_[max(0,v0-y0)*S4:max(0,v1-y0)*S4,max(0,u0-x0)*S4:max(0,u1-x0)*S4]; P[a]=np.where(L4[a][...,0]<(tm[0] if tm else .47),pr,q)   # tmavá linka je vždycky tělo
    pryc=np.zeros((H,W),bool); Y,X=np.mgrid[y0:y1,x0:x1]
    if (k,b) in NOHY:
        yr,zz,oo,PP=NOHY[k,b]; q=np.zeros(I.shape[:2],bool)
        for p in PP: q|=pl(p,zz,oo,I.shape[:2])
        pryc|=(Y>=yr)&~q[y0:y1,x0:x1]
    if k==247 and b==0:
        ob=np.zeros(I.shape[:2],bool)
        for a0,b0,a1,b1 in((15,285,72,470),(20,575,120,660),(100,585,222,682),(100,682,184,725),(732,280,790,400),(540,425,598,490),(622,585,770,725),(425,640,492,720),(362,650,425,735)): ob[520+b0//4:520+b1//4,915+a0//4:915+a1//4]=1
        pryc|=ob[y0:y1,x0:x1]&(J[...,0]>J[...,2]+4)&(J[...,0]>168)
    pr4=cv2.resize(pryc.astype(np.uint8),(W*S4,H*S4),interpolation=cv2.INTER_NEAREST)>0
    luc=np.zeros(I.shape[:2],bool)
    for (kk,bb),pp in LUC.items():
        if (kk,bb)==(k,b): luc|=pl(pp,1,(0,0),I.shape[:2])
    luc=cv2.resize(luc[y0:y1,x0:x1].astype(np.uint8),(W*S4,H*S4),interpolation=cv2.INTER_NEAREST)>0
    m=((D>=P)|luc)&~pr4; ob=np.pad(~m,8,constant_values=True); uz=nd.binary_opening(ob,np.ones((6,6))); lb,n=nd.label(uz); ven=lb==lb[0,0]   # venku je jen to, kam se dá dojít širokou cestou; škvírou v lince se dovnitř neteče
    sz=nd.sum(uz,lb,range(1,n+1)); Dp=np.pad(D,8); ci=nd.mean((Dp<pr*.8).astype(np.float32),lb,range(1,n+1)); di=[j+1 for j in range(n) if sz[j]>PLNE.get((k,b),12)*16 and ci[j]>.4]
    ven|=np.isin(lb,di)&(lb>0); ven=nd.binary_dilation(ven,np.ones((3,3)),iterations=5,mask=ob); m=(~ven&~np.pad(pr4,8))[8:-8,8:-8]
    # šedý lem, kde se tmavá linka míchá s pozadím, pryč: ubírá se jen zvenku a nejvýš o bod předlohy, dovnitř těla se nedostane
    lm=nd.maximum_filter(np.where(L4[...,0]<.50,D,0),13); kr=nd.distance_transform_edt(m); m&=~((kr<=4.6)&~luc&(D<.46*np.minimum(lm,.55)))
    m=nd.binary_opening(m,np.ones((3,3))); l2,n2=nd.label(m,np.ones((3,3))); s2=nd.sum(m,l2,range(1,n2+1)); mx=s2.max(); m=np.isin(l2,[j+1 for j in range(n2) if s2[j]>(20 if k<245 else 200)*16])
    # záře: co je světlejší nebo barevnější než pozadí, leží u těla a není to stín ani prach
    v=L4-BGL; ch=np.sqrt((v[...,1:]**2).sum(2)); zz=(v[...,0]>-.015)&(ch>.040)&~pr4&~((J4[...,0]>J4[...,2]+4)&(k>=245)); za=np.where(zz&~m,np.clip((D-.035)/.17,0,.9),0); za=cv2.GaussianBlur(za.astype(np.float32),(0,0),2.2)
    return J4,m,za
def zmensi(J4,m,za,h,W0=None):
    """zmenšení bez zákalu: barva jen z těla, okraj zůstane ostrý"""
    ys,xs=np.where(m); y1=ys.max()+1; c=(y1-ys.min())/h; H=int(np.ceil(y1/c)); W=int(np.ceil(m.shape[1]/c)); M=np.float32([[1/c,0,(W-m.shape[1]/c)/2],[0,1/c,H-y1/c]])
    F=lambda a: cv2.warpAffine(cv2.GaussianBlur(a.astype(np.float32),(0,0),c*.36),M,(W,H),flags=cv2.INTER_LINEAR)
    w=F(m); C=F(J4*m[...,None])/np.maximum(w,1e-4)[...,None]; t=w>=.5
    # záře pod tělem: odečtené šedé pozadí, aby na louce svítila svou barvou
    a=F(za); wz=F((za>0)*1.); G=F(J4*(za>0)[...,None])/np.maximum(wz,1e-4)[...,None]; a=np.clip(a,0,.9); Cg=np.clip(POZ+(G-POZ)/np.maximum(a,.22)[...,None],0,255)
    return C,t,Cg,a
def ostre(C,t):
    L=G3.lab(np.clip(C,0,255)); w=cv2.GaussianBlur(t.astype(np.float32),(0,0),1.0); b=cv2.GaussianBlur(L*t[...,None],(0,0),1.0)/np.maximum(w,1e-4)[...,None]; L=L+(L-b)*np.array([.85,.45,.45]); L[...,0]=np.clip(L[...,0],0,1); return L
def obrys(L,t):
    """okraj převezme tmavou linku z předlohy (u okraje se míchala se šedým pozadím)"""
    e=t&~nd.binary_erosion(t,np.ones((3,3))); X=np.where(t,L[...,0],9); mi=nd.minimum_filter(X,3); ix=np.zeros(t.shape+(3,),np.float32); H,W=t.shape; best=np.full(t.shape,9.); 
    for dy in(-1,0,1):
        for dx in(-1,0,1):
            Q=np.roll(np.roll(L,dy,0),dx,1); x=np.roll(np.roll(X,dy,0),dx,1); z=x<best; best[z]=x[z]; ix[z]=Q[z]
    z=e&(L[...,0]>best+.03)&(best<.46)&(L[...,0]<.74); o=L.copy(); o[z]=L[z]*.22+ix[z]*.78; return o
def prevod(I,k,n=84):
    from scipy.cluster.vq import kmeans2
    p,z,H,pr=FA[k]; T=[telo(I,k,b,*bx,pr) for b,bx in enumerate((p,z))]; hs=[np.ptp(np.where(t[1])[0])+1 for t in T]; c=hs[0]/(H-2); R=[]; SW=np.array([1,2.6,2.6])
    for b,t in enumerate(T):
        h=min(159,round(hs[b]/c)); C,m,Cg,a=zmensi(*t,h); L=obrys(ostre(C,m),m); R.append((L,m,Cg,a))
    v=np.concatenate([L[m] for L,m,_,_ in R])*SW; K,_=kmeans2(v[np.random.RandomState(2).choice(len(v),min(26000,len(v)),replace=False)],n,iter=40,minit='++',seed=7); out=[]
    for L,m,Cg,a in R:
        d=np.full(m.shape,-1); vv=L[m]*SW; d[m]=((vv[:,None]-K[None])**2).sum(2).argmin(1)
        # osamocené skoro stejné tečky splynou s okolím, výrazné detaily zůstanou
        for _ in range(2):
            Q=np.stack([np.roll(np.roll(d,dy,0),dx,1) for dy,dx in((0,1),(0,-1),(1,0),(-1,0))],-1); sam=m&~(Q==d[...,None]).any(-1); ys,xs=np.where(sam)
            for y,x in zip(ys,xs):
                q=[i for i in Q[y,x] if i>=0]
                if q: j=min(q,key=lambda i:((K[i]-K[d[y,x]])**2).sum()); d[y,x]=j if ((K[j]-K[d[y,x]])**2).sum()<.0042 else d[y,x]
        o=np.zeros(m.shape+(4,),np.uint8); al=np.array([0,60,105,150,195])[np.digitize(a,[.10,.24,.42,.62])]; al[m]=0; o[...,:3]=np.clip(np.round(Cg/10)*10,0,255); o[...,3]=al; o[al==0]=0; o[m,:3]=np.clip(G3.rgb(K[d[m]]/SW),0,255); o[m,3]=255; out.append(o)
    return out
if __name__=='__main__':
    jen=[int(a) for a in sys.argv[1:]] or list(FA); I=uprav(np.array(Image.open(f'src/gem_predlohy/{F}-image.jpg').convert('RGB')).astype(np.float32))
    try: R=dict(np.load('src/gem60.npz')) if len(jen)<9 else {}
    except FileNotFoundError: R={}
    for k in jen:
        for b,o in enumerate(prevod(I,k)):
            ys,xs=np.where(o[...,3]==255); y1=ys.max()+1; h=min(163,y1); w=o.shape[1]; q=np.zeros((164,236,4),np.uint8); cx=(xs.min()+xs.max()+1)//2; x0=118-cx
            a0,a1=max(0,-x0),min(w,236-x0); q[163-h:163,x0+a0:x0+a1]=o[y1-h:y1,a0:a1]; R[f'{k}_{b}']=q; print(k,b,xs.max()-xs.min()+1,y1-ys.min(),end='  ',flush=True)
    np.savez_compressed('src/gem60.npz',**R); print()
