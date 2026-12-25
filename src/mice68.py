"""Milbally podle Milanových předloh z Gemini, převedené do pixelů stejně velkých jako Milmoni.
assets/mic.png  44x44: řádek = míček (ITEMS[k].k), sloupce 0-7 točení, 8 pootevřený, 9 otevřený
assets/balls.png 24x24: malé do seznamů a na mapu (sloupce 0-7 točení)"""
import sys,cv2,numpy as np
S='src/gem_predlohy/mic/'; OUT=sys.argv[1] if len(sys.argv)>1 else 'g69/assets/'
PLAN={1:['ball','super','uball','season'],2:['cball','royal','rychl','noc'],3:['sit','cas','tez'],4:['leci','srdce','mist']}
RAD=['ball','super','season','uball','royal','cball','rychl','noc','sit','leci','srdce','cas','tez','mist']
KLID={'cas':(9,34),'leci':(7,26),'ball':(8,24),'mist':(7,26),'cball':(6,20)}  # drobná kresba by se v malém slila do šumu
def rd(i):
    I=cv2.cvtColor(cv2.imread(S+f'{i}.jpg'),cv2.COLOR_BGR2RGB).astype(np.float32)
    d=np.abs(I-np.array([255,0,255],np.float32)).sum(2); a=np.clip((d-110)/90,0,1)
    # růžový nádech pozadí pryč z krajů
    e=cv2.erode(a,np.ones((5,5),np.uint8)); kr=(a>0)&(e<1); m=np.minimum(I[...,0],I[...,2])-I[...,1]; sp=np.where(kr,np.clip(m,0,None)*.8,0)
    I[...,0]-=sp; I[...,2]-=sp; return I,a
def kus(I,a,x0,x1,y0,y1):
    A=(a[y0:y1,x0:x1]>.5).astype(np.uint8); n,L,st,_=cv2.connectedComponentsWithStats(A,connectivity=8); k=1+np.argmax(st[1:,4]); x,y,w,h=st[k,:4]
    M=cv2.dilate((L==k).astype(np.uint8),np.ones((3,3),np.uint8)); c=np.dstack([I[y0:y1,x0:x1],a[y0:y1,x0:x1]*M]); return c,(x,y,w,h)
def km(P,k,it=14,seed=3):
    P=P.astype(np.float32); _,l,c=cv2.kmeans(P,min(k,len(np.unique(P,axis=0))),None,(3,it,.5),3,cv2.KMEANS_PP_CENTERS); return c
cv2.setRNGSeed(7)
def stred(c,mal,cx,cy,sc,N,rot=0,ss=5):
    """výřez kolem středu: pro každý výsledný pixel vezme převládající barvu, ne průměr (jinak se kresba rozmaže)"""
    W=N*ss; M=cv2.getRotationMatrix2D((float(cx),float(cy)),-float(rot),float(sc*ss)); M[0,2]+=W/2-cx; M[1,2]+=W/2-cy
    q=c.copy(); q[...,:3]*=q[...,3:]; q=cv2.GaussianBlur(q,(0,0),max(.3,.22/sc)); w=cv2.warpAffine(q,M,(W,W),flags=cv2.INTER_LINEAR); al=w[...,3]; rgb=w[...,:3]/np.maximum(al,1e-3)[...,None]
    B=rgb.reshape(N,ss,N,ss,3).transpose(0,2,1,3,4).reshape(N*N,ss*ss,3); A=al.reshape(N,ss,N,ss).transpose(0,2,1,3).reshape(N*N,ss*ss)
    lum=B@np.array([.3,.59,.11],np.float32); lo=lum+(1-A)*999; hi=lum-(1-A)*999; i0=lo.argmin(1); i1=hi.argmax(1); r=np.arange(N*N); C0=B[r,i0].copy(); C1=B[r,i1].copy()
    for _ in range(6):
        d0=((B-C0[:,None])**2).sum(2); d1=((B-C1[:,None])**2).sum(2); z=(d1<d0); w1=A*z; w0=A*~z
        C0=(B*w0[...,None]).sum(1)/np.maximum(w0.sum(1),1e-3)[:,None]; C1=(B*w1[...,None]).sum(1)/np.maximum(w1.sum(1),1e-3)[:,None]
    n0=w0.sum(1); n1=w1.sum(1); C=np.where((n1>n0)[:,None],C1,C0).reshape(N,N,3); return C,A.mean(1).reshape(N,N)>.5
def dopix(C,a,pal,tm):
    P=C[a]; o=C.copy()
    if len(P): o[a]=pal[((P[:,None]-pal[None])**2*np.array([.9,1.2,.7],np.float32)).sum(2).argmin(1)]
    # tmavý obrys jako u Milmonů
    b=np.pad(a,1); kr=a&~(b[:-2,1:-1]&b[2:,1:-1]&b[1:-1,:-2]&b[1:-1,2:]); o[kr]=tm
    o[~a]=0; return np.dstack([np.clip(o,0,255),a*255]).astype(np.uint8)
def zivs(C,s=1.22,k=1.16):
    m=C@np.array([.3,.59,.11],np.float32); C=m[...,None]+(C-m[...,None])*s; return np.clip((C-128)*k+130,0,255)
def ul(p,A): cv2.imwrite(p,cv2.cvtColor(A,cv2.COLOR_RGBA2BGRA))
if __name__=='__main__':
    N1,N2=44,24
    A1=np.zeros((14*N1,10*N1,4),np.uint8); A2=np.zeros((14*N2,8*N2,4),np.uint8)
    for i,L in PLAN.items():
        I,a=rd(i); H,W=a.shape; n=len(L); py=int(H*.47)
        for j,k in enumerate(L):
            r=RAD.index(k); x0,x1=W*j//n,W*(j+1)//n; c,b=kus(I,a,x0,x1,0,py); o,bo=kus(I,a,x0,x1,py,H)
            D={1:186,2:192,3:264,4:264}[i]; cx=b[0]+b[2]/2; cy={'cball':b[1]+b[3]-98,'royal':b[1]+b[3]-98,'rychl':b[1]+b[3]-98,'noc':b[1]+b[3]-98}.get(k,b[1]+b[3]/2)
            if k in KLID:
                for z in(c,o): z[...,:3]=cv2.cvtColor(cv2.pyrMeanShiftFiltering(cv2.cvtColor(np.clip(z[...,:3],0,255).astype(np.uint8),cv2.COLOR_RGB2BGR),KLID[k][0],KLID[k][1]),cv2.COLOR_BGR2RGB)
            c[...,:3]=zivs(c[...,:3]); o[...,:3]=zivs(o[...,:3])
            for Nn,Dn,At,npal in((N1,31,A1,15),(N2,20.4,A2,11)):
                sc=Dn/D; F=[stred(c,0,cx,cy,sc,Nn,45*q) for q in range(8)]; vz=np.concatenate([F[0][0][F[0][1]],F[1][0][F[1][1]]]); pal=km(vz,npal); lum=pal@np.array([.3,.59,.11],np.float32); tm=pal[lum.argmin()]*.42+np.array([10,8,16])
                for q,(C,al) in enumerate(F): At[r*Nn:(r+1)*Nn,q*Nn:(q+1)*Nn]=dopix(C,al,pal,tm)
                if Nn==N1:
                    ox=bo[0]+bo[2]/2; oy=bo[1]+bo[3]/2; C,al=stred(o,0,ox,oy,sc,Nn); po=km(np.concatenate([C[al],vz]),20); Z=dopix(C,al,po,tm); At[r*Nn:(r+1)*Nn,9*Nn:]=Z
                    # pootevřený: horní a dolní půlka z otevřeného o kus blíž k sobě
                    m=Nn//2-1; h=Z[:m].copy(); d=Z[m:].copy(); P=np.zeros_like(Z); s=4; P[s:m+s]=h; dd=np.zeros_like(Z); dd[m-s+0:m-s+len(d)]=d; u=dd[...,3]>0; P[u]=dd[u]; At[r*Nn:(r+1)*Nn,8*Nn:9*Nn]=P
    ul(OUT+'mic.png',A1); ul(OUT+'balls.png',A2)
