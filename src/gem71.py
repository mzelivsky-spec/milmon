"""Druhá várka evolucí šutrem (7.1): Milanovy obrázky z Gemini podle mých návrhů. Postup je v gem70.py, tady jsou jen výřezy a drobné opravy. python3 gem71.py [jméno…]"""
import numpy as np, cv2, sys
from scipy import ndimage as nd
import gem70 as Q, gem60 as Z
from prevod2 import dokonci,bunka,hladce
def v(i,c,b,x0,x1,y0,y1): return (x0-6,x1+7,max(0,y0-6),min(832,y1+7))
# jméno: list, výřez předku, výřez zad, výška předku, výška zad, počet barev, strop růžové (nižší = víc maže záři na pozadí)
FA={'Pavobloom':('n1.jpg',(47,371,64,395),(48,367,453,810),146,157,72,.60),'Eclipavo':('n1.jpg',(439,809,146,398),(439,808,522,810),136,154,72,.60),'Helianthorn':('n1.jpg',(883,1191,112,400),(890,1192,516,814),148,152,88,.60),
    'Nimbasp':('n2.jpg',(39,377,36,398),(44,378,455,813),156,156,72,.50),'Toasterrier':('n2.jpg',(457,808,146,389),(449,794,555,812),118,126,64,.50),'Mantaloon':('n2.jpg',(847,1233,156,395),(844,1235,579,801),128,120,64,.50),
    'Crystalibur':('n3.jpg',(29,362,15,402),(54,388,430,817),158,158,72,.42),'Krystruhl':('n3.jpg',(465,774,60,409),(472,783,482,817),146,142,72,.60),'Origrus':('n3.jpg',(844,1234,40,361),(843,1239,449,803),152,158,56,.60),
    'Cactorch':('n4.jpg',(30,396,14,407),(34,386,434,818),154,152,72,.60),'Ballerosa':('n4.jpg',(468,782,16,411),(466,775,438,817),158,152,64,.60),'Pharocrab':('n4.jpg',(858,1207,14,404),(877,1218,435,818),156,154,72,.60),
    'Yetiklaus':('n5.jpg',(28,374,68,397),(34,386,502,803),152,140,80,.24),'Shroudmare':('n5.jpg',(437,812,14,394),(436,811,429,804),156,156,64,.60),'Midnice':('n5.jpg',(907,1174,135,394),(923,1156,569,810),130,122,64,.60)}
def bunky(n,ladit=0):
    f,A,B,ha,hb,k,pm=FA[n]; I0,_=Q.nacti(f); L=[]
    for b,(x0,x1,y0,y1) in enumerate((A,B)):
        B_[0]=b; I=UP.get(n,lambda i,b:i)(I0.copy(),b); I=I[y0:y1,x0:x1]; p=np.clip((np.minimum(I[...,0],I[...,2])-I[...,1])/255,0,1)
        d=np.sqrt(((I-np.array([255,0,255]))**2).sum(2)); ruz=(I[...,0]>150)&(I[...,2]>150)&(p>pm); m=(d>DM.get(n,120))&(p<PM.get(n,.62))&~ruz
        kr=m&~nd.binary_erosion(m,iterations=2); q=np.clip(p-.12,0,.7)[...,None]; c=np.where(kr[...,None],np.clip((I-q*np.array([255,0,255]))/(1-q),0,255),I); c=OPR.get(n,lambda c,m:c)(c,m)
        i=nd.distance_transform_edt(~nd.binary_erosion(m),return_distances=False,return_indices=True); c=np.where(m[...,None],c,c[tuple(i)]*.55)
        H,W=m.shape; J4=hladce(cv2.resize(c.astype(np.float32),(W*4,H*4),interpolation=cv2.INTER_LANCZOS4)); m4=cv2.GaussianBlur(cv2.resize(m.astype(np.float32),(W*4,H*4),interpolation=cv2.INTER_LINEAR),(0,0),2)>.5
        ys=np.where(m.any(1))[0]; xs=np.where(m.any(0))[0]; h=min([ha,hb][b],int(228*np.ptp(ys)/np.ptp(xs)))
        C,t,_,_=Z.zmensi(J4,m4,np.zeros(m4.shape,np.float32),h); lb,nn=nd.label(t,np.ones((3,3))); s=nd.sum(t,lb,range(1,nn+1)); t&=np.isin(lb,[i+1 for i in range(nn) if s[i]>SM.get(n,4)]); L.append((Z.obrys(Z.ostre(C,t),t),t,None,None)); print(n,b,t.shape,h)
    out,g=dokonci(L,k,n); print('sytost',round(g,2)); return out
DM={'Krystruhl':78,'Crystalibur':84}; PM={'Krystruhl':.68,'Crystalibur':.66}; SM={'Crystalibur':7,'Shroudmare':12,'Yetiklaus':5}
MG=np.array([255,0,255],np.float32)
def krytí(I):
    """průhlednost a barva bez růžového pozadí"""
    p=np.clip((np.minimum(I[...,0],I[...,2])-I[...,1])/255,0,1); d=np.sqrt(((I-MG)**2).sum(2)); a=np.clip((d-70)/70,0,1)*np.clip((.75-p)/.3,0,1); q=np.clip(p-.10,0,.8)[...,None]; return a[...,None],np.clip((I-q*MG)/(1-q),0,255)
def nimbasp(I,b):
    if b==0:   # bouřkový mrak i zepředu, za kápí
        y0,y1,x0,x1=508,676,82,326; K=I[y0:y1,x0:x1].copy(); y,x=np.mgrid[y0:y1,x0:x1]; a,c=krytí(K); e=((x-204)/118.)**2+((y-590)/80.)**2; tm=(c.max(2)<190)&(np.ptp(c,axis=2)<95); a=(a[...,0]*(e<1)*tm).astype(np.float32); a=cv2.morphologyEx(a,cv2.MORPH_CLOSE,np.ones((9,9)))*(e<1.02); f=1.16
        i=nd.distance_transform_edt(~tm,return_distances=False,return_indices=True); c=c[tuple(i)]; W,H=int(K.shape[1]*f),int(K.shape[0]*f); c=cv2.resize(c.astype(np.float32),(W,H),interpolation=cv2.INTER_LANCZOS4); a=(cv2.resize(a,(W,H))>.5)[...,None]; X,Y=int(224-W/2),int(158-H/2)
        S=I[Y:Y+H,X:X+W].copy(); fa,fc=krytí(S); I[Y:Y+H,X:X+W]=np.where(a,fc*fa+np.clip(c,0,255)*(1-fa),S)
    return I
def crystalibur(I,b):
    if b==1:   # štít je i zezadu: vnitřní strana, za rukou
        y0,y1,x0,x1=192,378,222,344; K=I[y0:y1,x0:x1].copy(); a,c=krytí(K); P=np.array([(226,232),(262,226),(290,196),(318,228),(338,232),(326,330),(290,376),(246,336),(230,300)])-[x0,y0]; m=np.zeros(K.shape[:2],np.uint8); cv2.fillPoly(m,[P.astype(np.int32)],1); K=c[:,::-1]; a=((a[...,0]>.5)&(m>0))[:,::-1]
        zl=(K[...,0]>K[...,2]+12); vn=nd.binary_erosion(a,iterations=5)&~zl; l=K.mean(2,keepdims=True)/255; K=np.where(vn[...,None],np.array([30,58,104])+l*np.array([44,92,116]),K*.80); X,Y=64,606; H,W=a.shape
        S=I[Y:Y+H,X:X+W].copy(); fa,fc=krytí(S); I[Y:Y+H,X:X+W]=np.where(a[...,None],fc*fa+K*(1-fa),S)
    return I
def shroudmare(I,b):
    if b==0:   # měsíček na cípu kápě jako zezadu
        y0,y1,x0,x1=602,652,556,604; K=I[y0:y1,x0:x1].copy(); m=nd.binary_dilation((K[...,0]>150)&(K[...,0]>K[...,2]+25)|(K.min(2)>190),iterations=1); K=K[:,::-1]; m=m[:,::-1]; X,Y=652,214; S=I[Y:Y+50,X:X+48]; I[Y:Y+50,X:X+48]=np.where(m[...,None],K,S)
    return I
B_=[0]
UP={'Nimbasp':nimbasp,'Crystalibur':crystalibur,'Shroudmare':shroudmare}
def ledova(c,m):   # fialové a růžové okraje blesků, větru a záře do modra
    q=(c[...,0]>c[...,1]*.92)&(c[...,2]>c[...,0]*.98)&(c[...,2]>120); l=c.mean(2); o=c.copy(); o[...,0]=np.where(q,np.minimum(c[...,0],l*.72),c[...,0]); o[...,1]=np.where(q,np.maximum(c[...,1],l*1.0),c[...,1]); return o
def blesk(c,m):
    c=ledova(c,m); q=(c[...,0]>205)&(c[...,2]>c[...,1]-8)&(c[...,1]<215); o=c.copy(); o[...,1]=np.where(q,np.maximum(c[...,1],c[...,0]*.90),c[...,1]); o[...,2]=np.where(q,np.minimum(c[...,2],150),c[...,2]); return o
def ohen(c,m):   # růžový lem plamenů do oranžova
    q=(c[...,0]>120)&(c[...,2]>c[...,1]*.62)&(c[...,0]>c[...,1]*1.5); o=c.copy(); o[...,1]=np.where(q,np.maximum(c[...,1],c[...,0]*.40),c[...,1]); o[...,2]=np.where(q,np.minimum(c[...,2],c[...,0]*.14),c[...,2]); return o
def zlato(c,m):   # růžový lem měsíčku, boty a motýlek zůstanou červené
    y=np.arange(c.shape[0])[:,None]; kr=~nd.binary_erosion(m,iterations=3); ys=np.where(m.any(1))[0]; h=(y-ys.min())/np.ptp(ys)
    q=(c[...,0]>120)&(c[...,0]>c[...,1]*1.12)&(h<.66)&nd.binary_dilation((c[...,0]>225)&(c[...,1]>190)&(c[...,2]<190),iterations=5)&kr; o=c.copy(); o[...,1]=np.where(q,c[...,0]*.66,c[...,1]); o[...,2]=np.where(q,c[...,0]*.30,c[...,2]); return o
def snehulak(c,m):
    q=(c[...,0]>c[...,1]*1.05)&(c[...,2]>c[...,1]*1.10)&(c[...,2]>c[...,0]*1.0); l=c.mean(2); return np.where(q[...,None],np.stack([l*.74,l*1.0,l*1.2],-1).clip(0,255),c)
def brouk(c,m):   # fialové nohy ve stínu do tmavě hnědé
    q=(c[...,2]>c[...,1]*1.05)&(c[...,0]>c[...,1]*1.05)&(c.max(2)<120); l=c.mean(2)[...,None]; o=np.where(q[...,None],l*np.array([1.30,.96,.62]),c); return o
def stin(c,m):   # purpurový stín do fialova, oči a pusa zůstanou rudé
    H,W=m.shape; y,x=np.mgrid[:H,:W]; oci=(c[...,0]>150)&(c[...,0]>c[...,2]*1.25); oci=nd.binary_dilation(oci,iterations=3)&(c[...,0]>c[...,2]*1.05)&(y>H*.15)&(y<H*.40)&(abs(x-W*.45)<W*.16)&(B_[0]==0)
    q=(c[...,0]>c[...,1]*1.22)&(c[...,2]>c[...,1]*1.05)&~oci; l=(c.max(2)/255)[...,None]; n=np.clip(np.array([14,8,30])+l*np.array([150,70,250]),0,255); return np.where(q[...,None],n,c)
OPR={'Nimbasp':blesk,'Toasterrier':ledova,'Mantaloon':ledova,'Yetiklaus':snehulak,'Cactorch':ohen,'Midnice':zlato,'Helianthorn':brouk,'Shroudmare':stin}
if __name__=='__main__':
    R=dict(np.load('src/gem70.npz'))
    for n in sys.argv[1:] or FA:
        for b,o in enumerate(bunky(n)): R[f'{n}_{b}']=bunka(o)
    np.savez_compressed('src/gem70.npz',**R)
