"""7.4: líheň. budova() a cepice() používá domky72.py (doškový domek s obřím vejcem v hnízdě na střeše).
Samostatně: assets/lihen.png + lihenkusy.js (LIH): plot ohrady, branka, hnízdo bez vejce, prázdný inkubátor, police, prosvěcovačka, pult, kameny. python3 lihen74.py <složka hry>"""
import sys,re,cv2,json,numpy as np
from scipy import ndimage as ndi
hx=lambda s:np.array([int(s[i:i+2],16) for i in(1,3,5)],np.uint8)
def vejce(w,h,zak,vz,ob='#3a2430',dr=1):
    """stínované vejce: zak = 5 odstínů základu od světlého, vz(x,y,u,v) vrátí None nebo 3 odstíny vzoru"""
    A=np.zeros((h,w,4),np.uint8); Z=[hx(c) for c in zak]
    f=lambda u:np.sqrt(max(0,1-u*u))*(1+.17*u); mx=max(f(i/200-1) for i in range(401))
    M=np.zeros((h,w),bool)
    for y in range(h):
        u=(y+.5)/h*2-1; q=f(u)/mx*w/2
        for x in range(w): M[y,x]=abs(x+.5-w/2)<q
    kr=M&~ndi.binary_erosion(M)
    for y,x in zip(*np.where(M)):
        u=(y+.5)/h*2-1; v=(x+.5)/w*2-1; nz=np.sqrt(max(0,1-u*u*.9-v*v*.9)); L=-.42*v-.5*u+.62*nz; k=0 if L>.82 else 1 if L>.58 else 2 if L>.26 else 3 if L>-.08 else 4
        c=Z[k]; p=vz(x,y,u,v) if vz else None
        if p: c=hx(p[0 if k<2 else 1 if k<4 else 2])
        A[y,x,:3]=c; A[y,x,3]=255
    A[kr,:3]=hx(ob); return A
def pres(D,Q,x,y):
    """přilepí Q na D (místo musí stačit)"""
    h,w=Q.shape[:2]; m=Q[...,3]>0; D[y:y+h,x:x+w][m]=Q[m]
def odstin(a,m,nh,sat=1.,val=1.):
    c=cv2.cvtColor(a[...,:3],cv2.COLOR_RGB2HSV).astype(int); m=m&(a[...,3]>0); c[m,0]=nh; c[m,1]=np.clip(c[m,1]*sat,0,255); c[m,2]=np.clip(c[m,2]*val,0,255); o=cv2.cvtColor(c.astype(np.uint8),cv2.COLOR_HSV2RGB); a[m,:3]=o[m]
def hnizdo(S,w):
    I,a=S.rd('svet72/s04.jpg'); q=S.kus(I,a,1,2); q=q[:int(q.shape[0]*.60)].copy()
    # spodní kraj hnízda je oblouk, kameny pryč
    H,W=q.shape[:2]; yy,xx=np.mgrid[:H,:W]; e=((xx-W/2)/(W*.40))**2+((yy-H*.50)/(H*.50))**2; q[...,3]=np.where(e<1.06,q[...,3],0); return S.prevod(q,round(H*w/W),14)
SKV=[(-.42,-.35,.24),(.3,-.55,.18),(.42,.12,.27),(-.12,.18,.2),(-.55,.42,.2),(.1,.62,.24),(-.05,-.8,.13)]
def skvrny(cs):
    def f(x,y,u,v):
        for i,(a,b,r) in enumerate(SKV):
            if (v-a)**2+((u-b)*1.25)**2<r*r: return cs[i%len(cs)]
    return f
RUZ=('#f8a0b8','#e87898','#b85070'); MAT=('#90dcc0','#5cbc9c','#3c8c78'); KREM=('#fffdf2','#fdf2d8','#f2dfba','#dcc096','#b8946c')
NAH=25
def budova(b,m,dv,S):
    h,w=b.shape[:2]; B=np.zeros((h+NAH,w,4),np.uint8); B[NAH:]=b; K=np.zeros((h+NAH,w),bool); K[NAH:]=m
    # dveře, okenice a trámy ve štítu: mátová barva, ať se pozná od doškového domku v Kvítkově
    c=cv2.cvtColor(B[...,:3],cv2.COLOR_RGB2HSV).astype(int); dr=(c[...,1]>70)&(c[...,0]<24)&(c[...,2]>50)
    P=np.zeros(K.shape,bool); P[NAH+71:NAH+99,28:48]=1; P[NAH+69:NAH+84,76:82]=1; P[NAH+69:NAH+84,97:104]=1; odstin(B,P&dr,82,.78,1.22)
    # omítka do růžova
    P=np.zeros(K.shape,bool); P[NAH+36:NAH+97,8:112]=1; om=P&(c[...,1]<95)&(c[...,2]>170)&(c[...,0]>8)&(c[...,0]<32); odstin(B,om,8,.72,1.06)
    # vejce ve štítu na mátovém terči
    for y in range(21):
        for x in range(19):
            q=((x-9)/9.6)**2+((y-10)/10.6)**2
            if q<1: B[NAH+38+y,28+x]=[*hx('#3a2430' if q>.80 else '#6cc4a8' if y+x<21 else '#54a890'),255]
    pres(B,vejce(10,13,KREM,skvrny([RUZ,RUZ])),32,NAH+42)
    # hnízdo na hřebeni a v něm obří vejce
    N=hnizdo(S,46); nh,nw=N.shape[:2]; X=66-nw//2; Y=NAH+27-nh; pres(B,N,X,Y); E=vejce(26,33,KREM,skvrny([RUZ,MAT,RUZ,MAT,RUZ])); ey=Y+nh-13-33+2; pres(B,E,66-13,ey)
    pr=N.copy(); hr=round(nh*.42)
    yy,xx=np.mgrid[:nh,:nw]; pr[(yy<hr+np.round(5.5*np.sqrt(np.clip(1-((xx-nw/2)/(nw*.42))**2,0,1))))]=0; pres(B,pr,X,Y)
    K[Y:NAH+27,X:X+nw]&=B[Y:NAH+27,X:X+nw,3]==0; K[:,X:X+nw]=0; B[...,3]=np.where(B[...,3]>0,255,0)
    global VEJ; VEJ=(66-13,ey); print('hnízdo',N.shape,'vejce',VEJ,B.shape); return B,K,dv
def cepice(n,O):
    """v zimě má vejce na střeše pletenou čepici"""
    if n!='lihen': return O
    q=O[3]; x0,y0=VEJ; E=vejce(26,33,KREM,skvrny([RUZ,MAT,RUZ,MAT,RUZ])); m=E[...,3]>0; m[14:]=0; q[y0:y0+33,x0:x0+26][m]=E[m]
    C=['#f06868','#d84850','#a83040']
    for y in range(0,12):
        r=np.where(E[max(y,2),:,3]>0)[0]; a,b=r.min()-(y>8),r.max()+(y>8)
        for x in range(a,b+1):
            if x0+x<0: continue
            k=(x-a)/(b-a+.01); c=C[0 if k<.35 else 1 if k<.8 else 2]
            if y>8: c=['#ffffff','#e8ecf4','#c0c8dc'][0 if k<.4 else 1 if k<.8 else 2]
            elif (x+y)%4==0: c='#f8b0a8' if k<.6 else '#d86068'
            if x in(a,b) or y==11: c='#3a2430'
            q[y0+y-1,x0+x]=[*hx(c),255]
    for y in range(7):
        for x in range(8):
            d=((x-3.5)/4)**2+((y-3)/3.6)**2
            if d<1.05: q[max(0,y0-6+y),x0+9+x]=[*hx('#3a2430' if d>.72 else '#ffffff' if x+y<6 else '#d4dcec'),255]
    return O
# ---------- samostatné kusy
def hlavni():
    import svet72 as S
    D=sys.argv[1].rstrip('/')+'/'; S.OUT=D; R={}
    A=lambda w,h:np.zeros((h,w,4),np.uint8)
    def B(q,x,y,w,h,c): q[max(0,y):y+h,max(0,x):x+w]=[*hx(c),255]
    O_,D1,D2,D3,D4='#38201a','#5c3828','#8a5436','#b0764a','#d49c66'
    def sloup(q,x,y,h):
        """kulatina 8 široká"""
        B(q,x,y+1,8,h-1,O_); B(q,x+1,y,6,1,O_); B(q,x+1,y+1,6,h-2,D2); B(q,x+1,y+1,2,h-2,D3); B(q,x+5,y+1,2,h-2,D1); B(q,x+1,y+1,6,2,D4); B(q,x+2,y+1,3,1,'#ecc48c')
        for i in range(y+6,y+h-3,7): B(q,x+3,i,1,3,D1)
    def tyc(q,x,y,w):
        B(q,x,y,w,5,O_); B(q,x,y+1,w,3,D3); B(q,x,y+1,w,1,D4); B(q,x,y+3,w,1,D2)
        for i in range(x+5,x+w-3,9): B(q,i,y+2,3,1,D2)
    # vodorovný díl 28 × 28, sloupek uprostřed
    q=A(28,28); tyc(q,0,5,28); tyc(q,0,14,28); sloup(q,10,0,27); R['plv']=q
    # svislý díl: tyč jde dozadu, 28 políčko + sloupek vepředu
    def svis(q,x,y,h): B(q,x,y,6,h,O_); B(q,x+1,y,4,h,D3); B(q,x+1,y,1,h,D4); B(q,x+4,y,1,h,D2); [B(q,x+2,i,1,4,D2) for i in range(y+3,y+h-3,9)]
    q=A(28,56); svis(q,11,5,30); sloup(q,10,28,27); R['pls']=q
    # rohy: horní levý/pravý (tyče do strany, dolů jde další díl), spodní levý/pravý
    for n,x in(('phl',14),('php',0)): q=A(28,28); tyc(q,x,5,14); tyc(q,x,14,14); sloup(q,10,0,27); R[n]=q
    for n,x in(('pdl',14),('pdp',0)): q=A(28,56); svis(q,11,5,30); tyc(q,x,33,14); tyc(q,x,42,14); sloup(q,10,28,27); R[n]=q
    # branka z Milanova listu, stejně vysoká jako plot
    I,a=S.rd('svet72/s12.jpg'); v=S.prevod(S.kus(I,a,0,2),34,14); R['branka']=v
    # hnízdo a inkubátor bez vejce
    N=cv2.cvtColor(cv2.imread(D+'assets/nabytek.png',-1),cv2.COLOR_BGRA2RGBA); nb=json.loads(re.search(r'NAB=(\{.*?\});',open(D+'nabytekkusy.js').read(),re.S).group(1)); kus=lambda n:N[nb[n][1]:nb[n][1]+nb[n][3],nb[n][0]:nb[n][0]+nb[n][2]].copy()
    h=kus('hnizdo'); print('hnizdo',h.shape)
    # vejce: světle zelenkavé body nahoře uprostřed
    H_,W_=h.shape[:2]; yy,xx=np.mgrid[:H_,:W_]; e=((xx-20.5)/8.4)**2+((yy-7.5)/10.4)**2<1.0
    dno=h[14:17,12:14].reshape(-1,4); r=np.random.RandomState(4); z=h.copy(); z[e]=0
    # zadní okraj a dutina se domalují z okolí
    for x in range(12,30):
        for y in range(0,20):
            if not e[y,x]: continue
            k=1+round(((x-20.5)/9)**2*2.2)
            if y<k: continue
            z[y,x]=[*hx(O_),255] if y==k else [*(hx('#d8a868' if (x*3+y)%5<2 else '#c08c50') if y<k+3 else hx('#8c5c38') if y==k+3 else hx(['#5c3a28','#6c4630','#4a2c20'][r.randint(3)])),255]
    R['hnizdo']=z
    c=kus('inkub0'); print('inkub',c.shape); z=c.copy(); ch=cv2.cvtColor(c[...,:3],cv2.COLOR_RGB2HSV).astype(int); yy,xx=np.mgrid[:c.shape[0],:c.shape[1]]; W_=c.shape[1]
    ev=((xx-14.2)/7.6)**2+((yy-19.5)/9.2)**2<1.0
    for y,x in zip(*np.where(ev)): z[y,x]=c[y,5 if x<14 else 23] if c[y,5 if x<14 else 23,3] else c[y,x]
    R['inkub']=z
    # pult s poduškou a váhou
    q=A(60,40); B(q,0,8,60,32,O_); B(q,1,9,58,6,D4); B(q,1,9,58,1,'#ecc48c'); B(q,1,14,58,2,D2); B(q,2,16,56,23,D3)
    for i in range(4): B(q,3+i*14,18,12,19,D1); B(q,4+i*14,19,10,17,D2); B(q,4+i*14,19,10,1,D3); E=vejce(6,8,KREM,None); pres(q,E,6+i*14,23)
    B(q,6,5,20,6,'#3a2430'); B(q,7,6,18,4,'#e87898'); B(q,7,6,18,1,'#f8b0c4'); pres(q,vejce(11,14,KREM,skvrny([MAT,MAT])),11,0-0)
    B(q,38,2,14,9,'#2c3440'); B(q,39,3,12,7,'#8c98a8'); B(q,39,3,12,1,'#c8d4e0'); B(q,41,5,8,3,'#20303c'); B(q,43,6,2,1,'#78f0a0'); B(q,46,6,2,1,'#78f0a0'); R['pult']=q
    # police s vejci
    q=A(56,60); B(q,0,0,56,60,O_); B(q,1,1,54,3,D4); B(q,1,4,54,55,D1); B(q,1,1,2,58,D3); B(q,53,1,2,58,D2)
    V=[(RUZ,),(MAT,),(('#f8d870','#e0b040','#a87c28'),),(('#90c0f0','#6098d8','#4070a8'),),(('#c8a0e8','#a078c8','#785098'),),(('#f0a070','#d87848','#a05430'),)]
    for j in range(3):
        y=4+j*18; B(q,3,y,50,1,'#3a2018'); B(q,3,y+15,50,3,D3); B(q,3,y+15,50,1,D4)
        for i in range(4):
            if (i+j*3)%7==5: continue
            c0=V[(i*2+j*3+i*j)%6]; pres(q,vejce(9,12,KREM,skvrny(c0)),5+i*12,y+4)
    R['police']=q
    # prosvěcovačka: stojánek na vejce a lampa na kloubu
    q=A(32,46); B(q,4,34,24,12,O_); B(q,5,35,22,4,D4); B(q,5,39,22,6,D2); B(q,12,28,8,7,O_); B(q,13,29,6,5,'#8c98a8'); B(q,13,29,6,1,'#c8d4e0'); B(q,25,12,3,24,'#2c3440'); B(q,26,13,1,22,'#8c98a8'); B(q,14,9,13,3,'#2c3440'); B(q,15,10,11,1,'#8c98a8')
    for y in range(9):
        B(q,9-y//3,8+y-4,10+2*(y//3)+2,1,'#2c3440'); B(q,10-y//3,8+y-4,10+2*(y//3),1,'#e8485c' if y<8 else '#fff4b0')
    B(q,11,4,2,7,'#f88898'); R['lampa']=q
    # nášlapné kameny
    for i,(w,h_) in enumerate(((17,10),(14,9),(19,11))):
        q=A(w,h_); r=np.random.RandomState(i+3)
        for y in range(h_):
            for x in range(w):
                d=((x-(w-1)/2)/(w/2))**2+((y-(h_-1)/2)/(h_/2))**2
                if d<1: q[y,x]=[*hx('#6c6a70' if d>.78 and y>h_/2 else '#8c8a90' if d>.78 else '#d8d6d4' if x+y*1.6<w*.62 else '#aeacb0' if r.rand()>.12 else '#c4c2c4'),255]
        R[f'kamen{i}']=q
    # cedule s vejcem
    q=A(30,34); B(q,12,16,6,18,O_); B(q,13,17,4,16,D2); B(q,13,17,1,16,D4); B(q,0,0,30,20,O_); B(q,1,1,28,18,D3); B(q,1,1,28,2,D4); B(q,3,4,24,12,'#fdf2d8'); pres(q,vejce(8,11,KREM,skvrny([RUZ,RUZ])),11,4); B(q,5,8,4,1,'#8a5436'); B(q,5,10,4,1,'#8a5436'); B(q,21,8,4,1,'#8a5436'); B(q,21,10,4,1,'#8a5436'); R['cedule']=q
    P=S.sbal(R,256,'lihen','lihenkusy.js','LIH','líheň a ohrada, dělá je src/lihen74.py'); W=900; v=np.zeros((900,W,3),np.uint8); v[:]=(96,170,110); x=y=8; rh=0
    for n,q in R.items():
        q=cv2.resize(q,None,fx=4,fy=4,interpolation=0); hh,ww=q.shape[:2]
        if x+ww>W-8: x=8; y+=rh+8; rh=0
        m=q[...,3]>0; v[y:y+hh,x:x+ww][m]=q[m][:,:3][:,::-1]; x+=ww+8; rh=max(rh,hh)
    cv2.imwrite('t/lihen74.png',v[:y+rh+8])
if __name__=='__main__': hlavni()
