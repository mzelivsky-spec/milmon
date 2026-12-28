"""Dvanáct čtvrtých podob z Gemini (7.8). Pozadí je na každém obrázku jiné (fialové, zelené, modré). Výsledek src/gem78.npz, klíče jméno_0 předek, jméno_1 záda.
python3 gem78.py [jméno…]"""
import numpy as np, cv2, sys
from scipy import ndimage as nd
import gem60 as Z
from prevod2 import dokonci,bunka,hladce
MG,GR,BL=[np.array(k,np.float32) for k in((255,0,255),(0,255,0),(0,0,255))]
# soubor, pozadí, sloupec (0 vlevo, 1 vpravo), výška předku, výška zad, počet barev
FA={'Infernodon':('q1',BL,0,158,157,80),'Verdantyr':('q1',BL,1,159,158,88),'Abyssalor':('q2',MG,0,157,156,72),'Tempestrion':('q2',MG,1,146,150,72),
    'Cerbermist':('q3',GR,0,159,159,96),'Pandemort':('q3',GR,1,160,160,72),'Volcadrake':('q4',MG,0,157,156,80),'Borealisk':('q4',MG,1,158,158,80),
    'Selenarch':('q5',GR,0,141,146,72),'Mortangel':('q5',GR,1,160,160,80),'Voltastrike':('q6',MG,0,158,157,88),'Cryofernus':('q6',MG,1,157,155,72)}
lum=lambda c:c@np.array([.3,.59,.11],np.float32)
def podil(I,K):
    """kolik pozadí je v bodu"""
    a=K>128; return np.clip((I[...,a].min(-1)-I[...,~a].max(-1))/255,0,1)
def bez_lemu(c,m,K):
    """nádech pozadí na krajích a v obrysových linkách pryč; zelená hlava, máta duchů a růžové květy zůstanou"""
    kr=m&~nd.binary_erosion(m,iterations=6); R,G,B=c[...,0].copy(),c[...,1].copy(),c[...,2].copy(); l=lum(c); o=c.copy()
    if K[1]>200 and K[0]<50:
        mata=(G>150)&(B>G*.62)&(B<G*.92)&(R<G*.75); mlha=kr&(B>90)&(B>R*1.02)&~((R<G*.72)&(l>120)&(c[...,0]<140)&(nd.uniform_filter(mata.astype(np.float32),9)>.5)); o[...,1]=np.where(mlha,np.minimum(G,B*.93),G); tm=m&(l<78)&(G>np.maximum(R,B)); o[...,1]=np.where(tm&~((R>B*1.5)&(R>34)),np.minimum(G,(R+B)*.5),o[...,1])
    elif K[2]>200 and K[0]<50: q=kr&(B>np.maximum(R,G)*.92); o[...,2]=np.where(q,np.minimum(B,np.maximum(R,G)*.80),B)
    else: tm=m&(l<80)&(np.minimum(R,B)>G*1.25)&kr; o[...,0]=np.where(tm,np.minimum(R,G*1.15),R); o[...,2]=np.where(tm,np.minimum(B,G*1.45),B)
    return o
def nacti(f,K):
    I=cv2.cvtColor(cv2.imread(f'src/gem_predlohy/{f}.jpg'),cv2.COLOR_BGR2RGB).astype(np.float32); p=podil(I,K); d=np.sqrt(((I-K)**2).sum(2)); m=(d>118)&(p<.60)
    kr=~nd.binary_erosion(m,iterations=2); q=np.clip(p-.10,0,.75)[...,None]; c=np.where((kr&m)[...,None],np.clip((I-q*K)/(1-q),0,255),I); return bez_lemu(c,m,K),m
def prebarvi(c,m,vz,mv):
    """body m dostanou barvu bodů vz[mv] podle pořadí jasu"""
    v=vz[mv]; o=np.argsort(lum(v)); v=nd.uniform_filter1d(v[o].astype(np.float32),max(3,len(v)//60),axis=0); l=lum(c[m]); r=np.argsort(np.argsort(l))/max(1,len(l)-1); c[m]=v[(r*(len(v)-1)).astype(int)]
def okno(s,x0,x1,y0,y1): a=np.zeros(s,bool); a[y0:y1,x0:x1]=1; return a
def cerbermist(c,m,b):   # zezadu mají hlavy barvy prohozené proti předku, zelené navíc přibyla tlapa
    if not b:
        d=okno(m.shape,18,98,195,262)&m&(c[...,1]>c[...,2]*1.4)&(c[...,1]>c[...,0]*.62); l=(lum(c)/165)[...,None]; c[d]=np.clip(l*np.array([255,150,46.]),0,255)[d]; return
    s=m.shape; R,G,B=c[...,0],c[...,1],c[...,2]; tl=np.zeros(s,np.uint8); cv2.fillPoly(tl,[np.array([(463,652),(570,652),(570,735),(431,699),(440,680)])],1); m&=~(tl>0)
    ce=okno(s,225,335,478,628)&m&(R>G*1.35)&(R>B*1.3); ze=okno(s,385,565,500,712)&m&((G>B*1.22)|(R>B*1.25)); ran=ze&(R>G*1.08); f=c.copy()
    vc=okno(s,40,172,118,268)&m&(R>G*1.35)&(R>B*1.3); vz=okno(s,205,352,88,238)&m&(G>B*1.25)&(G>R*.98)
    prebarvi(c,ce,f,vz); prebarvi(c,ze&~ran,f,vc); l=(lum(f)/150)[...,None]; c[ran]=np.clip(l*np.array([255,150,40.]),0,255)[ran]
def verdantyr(c,m,b):   # růžový strom má zezadu být na druhé straně
    if not b: return
    s=m.shape; R,G,B=c[...,0],c[...,1],c[...,2]; f=c.copy(); ru=okno(s,712,934,448,640)&m&(B>G*1.0)&(R>G*1.04)&(R>95); sat=1-c.min(2)/np.maximum(c.max(2),1); or_=okno(s,930,1145,452,672)&m&(R>G*1.35)&(sat>.55)&(R>70)&~okno(s,930,1032,560,700)
    prebarvi(c,ru,f,or_); prebarvi(c,or_,f,ru)
def modra(c,m,b):   # fialový lem do modra
    R,G,B=c[...,0],c[...,1],c[...,2]; q=m&(B>R*.96)&(R>G*.92)&(B>90); l=c.mean(2); c[...,0]=np.where(q,np.minimum(R,l*.66),R); c[...,1]=np.where(q,np.maximum(G,l*.98),G)
def ohen(c,m,b):   # růžový lem do oranžova, kouř do šeda
    R,G,B=c[...,0],c[...,1],c[...,2]; kr=~nd.binary_erosion(m,iterations=4); q=m&kr&(R>110)&(B>G*.8)&(R>G*1.25); s=m&(B>G*1.02)&(R>G*1.02)&~q; l=c.mean(2); G1=np.where(q,np.maximum(G,R*.42),G); B1=np.where(q,np.minimum(B,R*.16),B)
    c[...,0]=np.where(s,l*1.02,R); c[...,1]=np.where(s,l*.97,G1); c[...,2]=np.where(s,l*.95,B1)
def infernodon(c,m,b):   # modrofialový lem plamenů do rudooranžova
    R,G,B=c[...,0],c[...,1],c[...,2]; q=m&~nd.binary_erosion(m,iterations=5)&(R>G*1.35)&(B>G*.75); c[...,1]=np.where(q,np.maximum(G,R*.30),G); c[...,2]=np.where(q,np.minimum(B,R*.12),B)
def volcadrake(c,m,b):
    ohen(c,m,b); s=m.shape
    for w in (((245,312,108,166),(478,562,190,262)),((262,314,540,592),(8,98,618,684)))[b]:
        a=okno(s,*w)&m; l=lum(c); hor=nd.binary_dilation(a&(c[...,0]>205)&(c[...,1]>90),iterations=1); q=a&~hor; c[q]=(l[...,None]*np.array([1.03,.98,.96]))[q]
def mortangel(c,m,b):   # zelenošedý lem fialových plamenů
    s=m.shape; kr=m&~nd.binary_erosion(m,iterations=5); R,G,B=c[...,0],c[...,1],c[...,2]; l=lum(c); q=kr&okno(s,862,1152,0 if not b else 440,440 if not b else 864)&(G>(R+B)*.5*.80)&(l>26)&(R<B*1.12)
    for w in ((1000,1092,140,292),) if not b else ((1015,1112,570,724),): q&=~(okno(s,*w)&(np.ptp(c,axis=2)<26)&(l<120))
    n=np.clip(l[...,None]*np.array([1.05,.46,1.75]),0,255); c[q]=n[q]
def voltastrike(c,m,b):   # karmínový lem zlaté hřívy
    R,G,B=c[...,0],c[...,1],c[...,2]; w=((222,392,22,118),(220,362,452,552))[b]; q=okno(m.shape,*w)&m&(R>G*1.25)&(B>G*.55); c[...,1]=np.where(q,np.maximum(G,R*.52),G); c[...,2]=np.where(q,np.minimum(B,R*.16),B)
def tempestrion(c,m,b):
    R,G,B=c[...,0],c[...,1],c[...,2]; q=m&(R>G*1.06)&(B>G*.98)&(lum(c)>70); w=okno(m.shape,700,790,200,280)&(b==0); q&=~w; c[...,1]=np.where(q,np.maximum(G,R*.84),G); c[...,2]=np.where(q,np.minimum(B,R*.62),B)
UP={'Infernodon':infernodon,'Mortangel':mortangel,'Voltastrike':voltastrike,'Tempestrion':tempestrion,'Cerbermist':cerbermist,'Verdantyr':verdantyr,'Abyssalor':modra,'Borealisk':modra,'Cryofernus':modra,'Volcadrake':volcadrake}
SYT={'Cerbermist':1.15,'Tempestrion':1.1,'Pandemort':1.1,'Selenarch':1.2}
FLIP={('Mortangel',1)}
def bunky(n):
    f,K,s,ha,hb,k=FA[n]; I,M=nacti(f,K); L=[]
    for b in(0,1):
        c,m=I.copy(),M.copy(); 
        if n in UP: UP[n](c,m,b)
        x0,x1=((0,580),(580,1152))[s]; y0,y1=((0,436),(436,864))[b]; c,m=c[y0:y1,x0:x1],m[y0:y1,x0:x1]
        if (n,b) in FLIP: c,m=c[:,::-1].copy(),m[:,::-1].copy()
        m=nd.binary_opening(m,np.ones((2,2)))
        i=nd.distance_transform_edt(~nd.binary_erosion(m),return_distances=False,return_indices=True); c=np.where(m[...,None],c,c[tuple(i)]*.55)
        H,W=m.shape; J4=hladce(cv2.resize(c.astype(np.float32),(W*4,H*4),interpolation=cv2.INTER_LANCZOS4)); m4=cv2.GaussianBlur(cv2.resize(m.astype(np.float32),(W*4,H*4),interpolation=cv2.INTER_LINEAR),(0,0),2)>.5
        ys=np.where(m.any(1))[0]; xs=np.where(m.any(0))[0]; h=min([ha,hb][b],int(228*np.ptp(ys)/np.ptp(xs)))
        C,t,_,_=Z.zmensi(J4,m4,np.zeros(m4.shape,np.float32),h); lb,nn=nd.label(t,np.ones((3,3))); z=nd.sum(t,lb,range(1,nn+1)); t&=np.isin(lb,[i+1 for i in range(nn) if z[i]>5]); L.append((Z.obrys(Z.ostre(C,t),t),t,None,None)); xs=np.where(t.any(0))[0]; print(n,b,'výška',h,'šířka',np.ptp(xs)+1)
    out,g=dokonci(L,k,n,SYT.get(n)); print('sytost',round(g,2)); return out
if __name__=='__main__':
    try: R=dict(np.load('src/gem78.npz'))
    except FileNotFoundError: R={}
    for n in sys.argv[1:] or FA:
        for b,o in enumerate(bunky(n)): R[f'{n}_{b}']=bunka(o)
    np.savez_compressed('src/gem78.npz',**R)
