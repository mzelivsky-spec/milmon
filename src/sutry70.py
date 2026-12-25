"""Devět evolučních šutrů podle Milanova obrázku z Gemini -> pás 36x36 (jaro, léto, podzim, zima, moře, bouře, měsíc, krystal, vítr)"""
import sys,cv2,numpy as np
from mice68 import stred,km,ul
I=cv2.cvtColor(cv2.imread('src/gem_predlohy/sutry70/stones.jpg'),cv2.COLOR_BGR2RGB).astype(np.float32); d=np.abs(I-np.array([255,0,255],np.float32)).sum(2); a=np.clip((d-120)/90,0,1)
e=cv2.erode(a,np.ones((7,7),np.uint8)); kr=(a>0)&(e<1); m=np.minimum(I[...,0],I[...,2])-I[...,1]; sp=np.where(kr,np.clip(m,0,None)*.75,0); sp[660:, :]*=.45; I[...,0]-=sp; I[...,2]-=sp
N=36; O=np.zeros((N,9*N,4),np.uint8); H,W=a.shape
for i in range(9):
    x0,x1=W*(i%3)//3,W*(i%3+1)//3; y0,y1=[0,340,680,1024][i//3],[0,340,680,1024][i//3+1]; A=(a[y0:y1,x0:x1]>.5).astype(np.uint8); n,L,st,_=cv2.connectedComponentsWithStats(A); k=1+st[1:,4].argmax(); x,y,w,h=st[k,:4]
    c=np.dstack([I[y0:y1,x0:x1],a[y0:y1,x0:x1]*cv2.dilate((L==k).astype(np.uint8),np.ones((3,3),np.uint8))]); sc=33/max(w,h); C,al=stred(c,0,x+w/2,y+h/2,sc,N); pal=km(C[al],18)
    o=np.zeros((N,N,4),np.uint8); P=C[al]; o[al,:3]=np.clip(pal[((P[:,None]-pal[None])**2).sum(2).argmin(1)],0,255); o[al,3]=255
    b=np.pad(al,1); kk=al&~(b[:-2,1:-1]&b[2:,1:-1]&b[1:-1,:-2]&b[1:-1,2:]); lum=pal@np.array([.3,.59,.11],np.float32); t=pal[lum.argmin()]*.62+np.array([8,6,14]); o[kk,:3]=np.clip(t,0,255); O[:,i*N:(i+1)*N]=o; print(i,w,h,round(sc,3))
ul(sys.argv[1] if len(sys.argv)>1 else 'gem/sutry2/stones9.png',O)
