"""18 svitků podle typu a 12 nových itemů z Milanových obrázků, ve velikosti ostatních ikon (24x24)
řady 8-9 v assets/items.png svitky (pořadí typů SVP), řady 10-11 nové itemy (pořadí ITP)"""
import sys,cv2,numpy as np
from mice68 import stred,km,dopix
S='src/gem_predlohy/itemy68/'; OUT=sys.argv[1] if len(sys.argv)>1 else 'g69/assets/'
SVP='F W L E I A K D G S H M P C O B T N'.split(); ITP='tycinka cinka kachna termoska destnik kompas mapa2 kost pistalka budik listekz klubko'.split()
def rd(i):
    I=cv2.cvtColor(cv2.imread(S+f'{i}.jpg'),cv2.COLOR_BGR2RGB).astype(np.float32); d=np.abs(I-np.array([255,0,255],np.float32)).sum(2); a=np.clip((d-130)/90,0,1)
    m=np.minimum(I[...,0],I[...,2])-I[...,1]; e=cv2.erode((a>.5).astype(np.uint8),np.ones((7,7),np.uint8)); kr=(a>0)&(e<1); sp=np.where(kr,np.clip(m-8,0,None)*.85,0); I[...,0]-=sp; I[...,2]-=sp; return I,a
def ikona(I,a,box,N,npal,ob=.6):
    x0,x1,y0,y1=box; A=a[y0:y1,x0:x1]; ys,xs=np.where(A>.5); c=np.dstack([I[y0:y1,x0:x1],A])[ys.min():ys.max()+1,xs.min():xs.max()+1]; H,W=c.shape[:2]; sc=(N-1.2)/max(H,W)
    C,al=stred(np.pad(c,((60,60),(60,60),(0,0))),0,W/2+60,H/2+60,sc,N); l=C@np.array([.3,.59,.11],np.float32); C=np.clip(l[...,None]+(C-l[...,None])*1.12,0,255); C=np.clip((C-128)*1.1+128,0,255); pal=km(C[al],npal); lu=pal@np.array([.3,.59,.11],np.float32); tm=pal[lu.argmin()]*ob+np.array([6,5,10]); return dopix(C,al,pal,tm)
def sada(N):
    O=np.zeros((4*N,10*N,4),np.uint8); L=[]
    for i in(1,2):
        I,a=rd(i); H,W=a.shape
        for k in range(9): L.append(ikona(I,a,(k%3*W//3,(k%3+1)*W//3,k//3*H//3,(k//3+1)*H//3),N,14))
    P={k:Z for k,Z in zip('F W L E I A K D G'.split()+'S H M P C O B T N'.split(),L)}
    for j,k in enumerate(SVP): O[j//10*N:(j//10+1)*N,j%10*N:(j%10+1)*N]=P[k]
    I,a=rd(3); H,W=a.shape
    for k in range(12): O[(2+k//10)*N:(3+k//10)*N,k%10*N:(k%10+1)*N]=ikona(I,a,(k%4*W//4,(k%4+1)*W//4,k//4*H//3,(k//4+1)*H//3),N,14)
    return O
if __name__=='__main__':
    # svitky a nové itemy se připojí za osm dosavadních řad v items.png (index 80 a dál)
    A=cv2.cvtColor(cv2.imread(OUT+'items.png',-1),cv2.COLOR_BGRA2RGBA)[:192]; cv2.imwrite(OUT+'items.png',cv2.cvtColor(np.vstack([A,sada(24)]),cv2.COLOR_RGBA2BGRA))
