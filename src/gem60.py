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
    r=np.zeros(sh,bool); r[526:582,816:872]=1; q=r&(I[...,2]>I[...,1]+8)&(I[...,0]>I[...,1]-3)&(L[...,0]>.46); v=I[q]; I[q]=np.stack([v[:,1]*.86,np.maximum(v[:,0],v[:,2])*.98,v[:,1]*.55+v[:,2]*.42],1)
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
NOHY={(246,0):(425,5,(945,298),[[(188,752),(190,706),(238,690),(250,640),(385,636),(385,705),(310,760),(250,762)],[(515,796),(518,712),(545,640),(580,615),(605,640),(604,700),(634,745),(636,796)]]),
      (247,0):(668,4,(915,520),[[(192,745),(196,692),(240,668),(240,590),(362,590),(358,724),(286,744)],[(522,775),(522,692),(500,650),(495,590),(616,590),(616,684),(660,744),(652,768),(600,780)]]),
      (247,1):(678,4,(915,520),[[(1018,762),(1026,732),(1082,704),(1078,610),(1196,610),(1196,662),(1218,664),(1190,762)],[(1335,630),(1450,600),(1476,744),(1440,752),(1360,748),(1370,690)]])}
def cells(jen=None):
    I0=uprav(np.array(Image.open(f'src/gem_predlohy/{F}-image.jpg').convert('RGB')).astype(np.float32)); L0,D0=lab_d(I0); sh=D0.shape; X0=np.mgrid[:sh[0],:sh[1]]
    for k,(p,z,H,pr) in FA.items():
        if jen and k not in jen: continue
        c=None
        for b,(x0,x1,y0,y1) in enumerate((p,z)):
            D=D0.copy()
            if (k,b) in NOHY: yr,zz,oo,PP=NOHY[k,b]; q=np.zeros(sh,bool)
            if (k,b) in NOHY:
                for P in PP: q|=pl(P,zz,oo,sh)
                D[(X0[0]>=yr)&~q]=0; R_,B_=I0[...,0],I0[...,2]; D[(X0[0]>=yr)&(R_>B_+11)&(R_<B_+66)&(R_>84)&(R_<206)&(nd.uniform_filter(((R_>B_+72)|(R_>210)).astype(np.float32),5)<.14)]=0
            J=I0[y0:y1,x0:x1]; L=L0[y0:y1,x0:x1]; d=cv2.GaussianBlur(D[y0:y1,x0:x1],(0,0),.6); m0=d>=pr
            if k==247 and b==0:   # žluté jiskry kolem pěstí a nohou
                ob=np.zeros(sh,bool)
                for a0,b0,a1,b1 in((15,285,72,470),(20,575,120,660),(100,585,222,725),(732,280,790,400),(540,425,598,490),(622,585,770,725),(425,640,492,720)): ob[520+b0//4:520+b1//4,915+a0//4:915+a1//4]=1
                m0&=~(ob[y0:y1,x0:x1]&(J[...,0]>J[...,2]+4)&(J[...,0]>168))
            bg=~m0; lb,n=nd.label(bg); sz=nd.sum(bg,lb,range(1,n+1)); okr=set(np.unique(np.concatenate([lb[0],lb[-1],lb[:,0],lb[:,-1]])))-{0}
            m=~np.isin(lb,[j+1 for j in range(n) if (j+1) in okr or sz[j]>(26 if k<245 else 40)]); m=nd.binary_opening(m,np.ones((2,2))); l2,n2=nd.label(m,np.ones((3,3))); s2=nd.sum(m,l2,range(1,n2+1)); m=np.isin(l2,[j+1 for j in range(n2) if s2[j]>(44 if k<245 else 300)])
            h=np.ptp(np.where(m)[0])+1; c=c or h/H; yield k,b,J.copy(),m,min(160,round(h/c))
if __name__=='__main__':
    jen=[int(a) for a in sys.argv[1:]] or None
    try: R=dict(np.load('src/gem60.npz')) if jen else {}
    except FileNotFoundError: R={}
    for k,b,I,m,h in cells(jen):
        G3.maska=lambda *a,**q:(I.copy(),m); G3.HH={k:(h-2,h-2)}; G3.GP={}; r=G3.prevod(k,b,I,'t')
        if r.shape[1]>228: print('MOC ŠIROKÉ',k,b,r.shape); G3.HH={k:(int(h*226/r.shape[1]),)*2}; r=G3.prevod(k,b,I,'t')
        R[f'{k}_{b}']=bunka(r); print(k,b,r.shape[:2],end='  ',flush=True)
    np.savez_compressed('src/gem60.npz',**R); print()
