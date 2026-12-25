"""nabídka START podle Milanových obrázků: ikony 34x34, medailonky typů 26x26, čtyři rámy a čtyři tapety, vše v herních bodech
assets/menu.png + menukusy.js (MNK = výřezy)"""
import sys,cv2,json,numpy as np
from mice68 import stred,km,dopix
S='src/gem_predlohy/menu/'; OUT=sys.argv[1] if len(sys.argv)>1 else 'g69/'
IK=['dex','tym','batoh','mapa','denik','kamarad','vypravy','kde','udalosti','trofeje','odznaky','karta','nastaveni','pruvodce','ulozit','zaloha','mince','hodiny','zvon','zavrit','lupa','slunce','mesic','srdce']; TYP='N L F W E I G A S H D P K M B C O T'.split()
def rd(i,klic=True):
    I=cv2.cvtColor(cv2.imread(S+f'{i}.jpg'),cv2.COLOR_BGR2RGB).astype(np.float32)
    if not klic: return I,np.ones(I.shape[:2],np.float32)
    d=np.abs(I-np.array([255,0,255],np.float32)).sum(2); a=np.clip((d-140)/90,0,1); m=np.minimum(I[...,0],I[...,2])-I[...,1]; e=cv2.erode((a>.5).astype(np.uint8),np.ones((7,7),np.uint8)); kr=(a>0)&(e<1); sp=np.where(kr,np.clip(m-8,0,None)*.9,0); I[...,0]-=sp; I[...,2]-=sp; return I,a
def zive(C,s=1.08,k=1.08):
    l=C@np.array([.3,.59,.11],np.float32); C=l[...,None]+(C-l[...,None])*s; return np.clip((C-128)*k+128,0,255)
def ikona(I,a,box,N,npal,vel,ob=.55):
    x0,x1,y0,y1=box; A=a[y0:y1,x0:x1]; ys,xs=np.where(A>.5); c=np.dstack([I[y0:y1,x0:x1],A])[ys.min():ys.max()+1,xs.min():xs.max()+1]; H,W=c.shape[:2]; sc=vel/max(H,W)
    C,al=stred(np.pad(c,((90,90),(90,90),(0,0))),0,W/2+90,H/2+90,sc,N); C=zive(C); pal=km(C[al],npal); lu=pal@np.array([.3,.59,.11],np.float32); tm=pal[lu.argmin()]*ob+np.array([6,5,10]); return dopix(C,al,pal,tm)
R={}
for i in(1,2):
    I,a=rd(i); H,W=a.shape
    for k in range(12): R['i_'+IK[(i-1)*12+k]]=ikona(I,a,(k%4*W//4,(k%4+1)*W//4,k//4*H//3,(k//4+1)*H//3),36,16,34)
for i in(3,4):
    I,a=rd(i); n,L,st,_=cv2.connectedComponentsWithStats((a>.5).astype(np.uint8)); B=[s for s in st[1:] if s[4]>9000]; B.sort(key=lambda s:(round(s[1]/200),s[0])); assert len(B)==9,len(B)
    for k,s in enumerate(B): R['t_'+TYP[(i-3)*9+k]]=ikona(I,a,(s[0],s[0]+s[2],s[1],s[1]+s[3]),28,14,27,.7)
# rámy: jeden kus, na strany se rozebere až ve hře
I,a=rd(5); n,L,st,_=cv2.connectedComponentsWithStats((a>.5).astype(np.uint8)); B=[s for s in st[1:] if s[4]>30000]; B.sort(key=lambda s:(s[1]//300,s[0]))
RAM=[]
for k,s in enumerate(B):
    x,y,w,h=s[:4]; c=np.dstack([I,a])[y:y+h,x:x+w]; sc=.37; N=int(max(w,h)*sc)+8; C,al=stred(np.pad(c,((40,40),(40,40),(0,0))),0,w/2+40,h/2+40,sc,N); C=zive(C,1.02,1.06); pal=km(C[al],22); lu=pal@np.array([.3,.59,.11],np.float32); Z=dopix(C,al,pal,pal[lu.argmin()]*.75); ys,xs=np.where(Z[...,3]>0); Z=Z[ys.min():ys.max()+1,xs.min():xs.max()+1]
    # vnitřek pryč, ten vyplní hra
    g=Z[...,:3].astype(int); kr=(np.abs(g-np.array([246,240,222])).sum(2)<44).astype(np.uint8); n2,L2,s2,_=cv2.connectedComponentsWithStats(kr,connectivity=4); j=1+np.argmax(s2[1:,4]); Z[L2==j]=0; R[f'r{k}']=Z; bx=s2[j]; RAM.append([int(bx[0]),int(bx[1]),int(Z.shape[1]-bx[0]-bx[2]),int(Z.shape[0]-bx[1]-bx[3])])
# tapety: přesná perioda vzoru, zjemněné, ať na nich jde číst
I,_=rd(6,False); Q=[(4,506,4,378),(520,1020,4,378),(4,506,392,764),(520,1020,392,764)]
def perioda(G,ax,lo,hi):
    f=G-G.mean(); b=None
    for p in range(lo,hi):
        A,B=(f[:,:-p],f[:,p:]) if ax else (f[:-p],f[p:]); v=(A*B).mean()/np.sqrt((A*A).mean()*(B*B).mean())
        if b is None or v>b[0]: b=(v,p)
    return b
for k,(x0,x1,y0,y1) in enumerate(Q):
    q=I[y0:y1,x0:x1]; G=q@np.array([.3,.59,.11],np.float32); px,py=perioda(G,1,150,190),perioda(G,0,80,210); tw,th=80,int(round(80*py[1]/px[1])); sc=tw/px[1]
    c=np.dstack([q,np.ones(q.shape[:2],np.float32)]); M=np.array([[sc*5,0,0],[0,th/py[1]*5,0]],np.float32); T=cv2.warpAffine(cv2.GaussianBlur(c[...,:3],(0,0),.8),M,(tw*5,th*5),flags=cv2.INTER_LINEAR,borderMode=cv2.BORDER_REFLECT); B=T.reshape(th,5,tw,5,3).transpose(0,2,1,3,4).reshape(th*tw,25,3); C=np.median(B,1).reshape(th,tw,3); m=C.reshape(-1,3).mean(0); C=m+(C-m)*.72; pal=km(C.reshape(-1,3),6); Z=pal[((C.reshape(-1,1,3)-pal[None])**2).sum(2).argmin(1)].reshape(th,tw,3); R[f'w{k}']=np.dstack([np.clip(Z,0,255),np.full((th,tw),255)]).astype(np.uint8); print('tapeta',k,px,py,tw,th)
W=512; x=y=rh=0; P={}
for n in sorted(R,key=lambda n:-R[n].shape[0]):
    h,w=R[n].shape[:2]
    if x+w+2>W: x=0; y+=rh+2; rh=0
    P[n]=[x,y,w,h]; x+=w+2; rh=max(rh,h)
A=np.zeros((y+rh+2,W,4),np.uint8)
for n,(x,y,w,h) in P.items(): A[y:y+h,x:x+w]=R[n]
cv2.imwrite(OUT+'assets/menu.png',cv2.cvtColor(A,cv2.COLOR_RGBA2BGRA)); open(OUT+'menukusy.js','w').write("'use strict';\nFILES.push('menu');\n/* výřezy nabídky, dělá je skript src/menu69.py. MNR = šířka okraje rámu vlevo, nahoře, vpravo, dole */\nconst MNK="+json.dumps(P,separators=(',',':'))+",MNR="+json.dumps(RAM,separators=(',',':'))+";\n"); print(A.shape,RAM)
