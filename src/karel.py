"""Kapr Karel (6.3): vlastní pixelová kresba počítaná z tvaru, pro každý úhel zvlášť. python3 karel.py složka_hry → assets/karel.png (políčka 128×96: 9 úhlů skoku, 4 fáze plavání) a káď v deco.png"""
import numpy as np, sys, json, re
from PIL import Image
from scipy import ndimage as nd
H=lambda s:tuple(int(s[i:i+2],16) for i in(1,3,5))
PAL=[None]+[H(c) for c in('#2a160e','#4c2c14','#7a4a1c','#a86c28','#d09438','#ecb850','#fbdc88','#fff3c4','#fff9e4',   # 1–9 obrys, hřbet → břicho
 '#8c3818','#c85c24','#f08838','#ffc070',  # 10–13 ploutve
 '#ffffff','#c8d4e8','#3a2418','#7c4a1c', # 14–17 oko
 '#f08078','#8c1424','#cc2434','#f05058','#f8f4f0','#c4ccdc')]  # 18 tvář, 19–21 čepice, 22–23 bílá
U=np.array([0,.05,.13,.26,.42,.58,.74,.89,1.]); UP=np.array([.022,.068,.118,.168,.186,.168,.118,.070,.056]); LO=np.array([.026,.064,.100,.138,.150,.130,.090,.052,.044])
B4=np.array([[0,8,2,10],[12,4,14,6],[3,11,1,9],[15,7,13,5]])/16+.03
def ryba(ang,S=106,W=128,Hh=120,fz=0.,cx=None,cy=None,ohyb=.05,cep=True,Q=4,oko=0):
    n=Q; yy,xx=np.mgrid[0:Hh*n,0:W*n]; X=((xx+.5)/n-(W/2 if cx is None else cx))/S; Y=((yy+.5)/n-(Hh/2 if cy is None else cy))/S; c,s=np.cos(ang),np.sin(ang); x=X*c+Y*s; y=-X*s+Y*c
    t=np.clip(.5-x,0,1.2); y=y-ohyb*np.sin(fz-t*3.4)*t**1.4*1.5
    I=np.zeros(x.shape,np.uint8); D=np.repeat(np.repeat(np.tile(B4,(Hh//4+1,W//4+1))[:Hh,:W],n,0),n,1)
    def ton(l,a,b): v=np.clip(np.floor(l)+((l-np.floor(l))>.28+.44*D),0,b-a); return (a+v).astype(np.uint8)
    u=(.5-x)/.84; up,lo=np.interp(u,U,UP),np.interp(u,U,LO)
    # ocas
    q=(-.325-x)/.215; hh=.045+.20*np.clip(q,0,1)**.85; zar=.90-.36*(1-np.clip(np.abs(y)/np.maximum(hh,1e-3),0,1))**1.2; m=(q>0)&(q<zar)&(np.abs(y)<hh); pr=np.sin(np.arctan2(y,-.27-x)*30); I[m]=ton(1.5+pr*.9+(-y/hh)*.5-q*.3,10,13)[m]
    # hřbetní, řitní a břišní ploutev
    a=(.17-x)/.40; hb=np.where((a>0)&(a<1),(.125*np.clip(a*7,0,1)**.6*(1-a*.62)+.012*np.sin(a*34)),0); d=-y-up*.93; m=(a>0)&(a<1)&(d>-.02)&(d<hb); I[m]=ton(1.7+np.sin(a*62)*.8-d*6,10,13)[m]
    for x0,w,l in((-.10,.10,.085),(.10,.09,.085)):
        a=(x0-x)/w; d=y-lo*.9; m=(a>-.15)&(a<1)&(d>-.02)&(d<l*(1-np.clip(a,0,1)*.55)-np.clip(-a,0,1)*.3); I[m]=ton(1.6+np.sin((a*6+d*20))*.8,10,13)[m]
    # tělo
    v=np.where(y<0,y/up,y/lo); te=(u>=0)&(u<=1.02)&(np.abs(v)<1); l=.9+(v+1)*2.45+np.exp(-((v+.40)/.15)**2)*1.1-np.clip(np.abs(v)-.8,0,1)*6*(v<0)-np.clip(v-.82,0,1)*7
    # šupiny
    PX,PY=x*S,y*S; j=np.floor(PY/6.); i=np.floor(PX/7.6-.5*(j%2)); dx=PX-(i+.5+.5*(j%2))*7.6; dy=PY-(j+.5)*6.; e=np.hypot(dx/4.2,dy/3.5); sup=(u>.275)&(np.abs(v)<.93); l=l-1.7*(sup&(e>.88)&(dx<1.6))+.9*(sup&(e<.62)&(dx>.4)&(dy<.2))
    I[te]=ton(l,2,9)[te]
    # skřele, tvář
    zb=.232+.028*np.cos(np.clip(v,-1,1)*1.5); I[te&(np.abs(u-zb)<.0085)&(np.abs(v)<.82)]=3; I[te&(np.abs(u-zb-.017)<.009)&(np.abs(v)<.74)]=8
    I[te&(np.hypot((x-.372)/.034,(y-.052)/.018)<1)]=18
    # prsní ploutev
    a,bb=(.255-x)*.86+(y-.062)*.5,-(.255-x)*.5+(y-.062)*.86; m=(a>0)&(a<.165)&(np.abs(bb)<.052*np.sin(np.clip(a/.165,0,1)*2.6+.25)); I[m]=ton(1.9+np.sin(np.arctan2(bb,a+.02)*26)*.9-a*4,10,13)[m]; I[(a>-.004)&(a<.17)&(np.abs(np.abs(bb)-.052*np.sin(np.clip(a/.165,0,1)*2.6+.25))<.006)]=2
    # úsměv a pysk
    sm=(x>.398)&(x<.50)&(np.abs(y-(.012+.050*np.sin(np.clip((.50-x)/.102,0,1)*2.5)))<.0066); I[te&(x>.468)&(y>-.012)&(y<.018)]=13; I[te&sm]=1
    # vousky
    for x0,y0,kx,k in((.486,.020,.075,.055),(.452,.066,.050,.060)): tt=(x-x0)/kx; m=(tt>0)&(tt<1)&(np.abs(y-(y0+k*tt**1.6+.006*np.sin(tt*5+fz)))<.0058); I[m]=3
    # oko
    ex,ey,er=.385,-.040,.052; R=np.hypot(x-ex,y-ey); I[R<er+.010]=2; I[R<er]=14; I[(R<er)&(y>ey+.030)]=15; r2=np.hypot(x-ex-.012,y-ey-.002); I[r2<.035]=17; I[r2<.025]=16; I[np.hypot(x-ex-.024,y-ey+.014)<.0125]=14; I[np.hypot(x-ex-.002,y-ey-.016)<.0068]=14
    if oko: I[(R<er)&(y<ey+.016)]=4; I[(R<er)&(np.abs(y-ey-.018)<.008)]=2
    if cep:
        # čepice: lem, kužel přepadlý dozadu, bambule
        hx,hy=.262,-.158; A=-.30; ca,sa=np.cos(A),np.sin(A); a=(x-hx)*ca+(y-hy)*sa; b=-(x-hx)*sa+(y-hy)*ca
        tt=np.clip(-(b)/.155,0,1); xc=-.075*tt**1.7; wd=.082*(1-tt)**.72+.012; m=(b<.006)&(b>-.155)&(np.abs(a-xc)<wd); I[m]=ton(1.4-(a-xc)/wd*-1.0+.4*np.sin(tt*9),19,21)[m]
        bx,by=-.098,-.135; R=np.hypot(a-bx,b-by); I[R<.036]=22; I[(R<.036)&((a-bx)-(b-by)<-.018)]=23
        m=(np.abs(b-.006)<.021)&(np.abs(a)<.098); I[m]=22; I[m&(b>.014)]=23; I[m&(np.abs(a)>.09)]=23
    # většina z Q×Q bodů, pak obrys
    P=I.reshape(Hh,n,W,n).transpose(0,2,1,3).reshape(Hh,W,n*n); cnt=np.stack([(P==k).sum(2) for k in range(len(PAL))],-1).astype(float); plno=(P>0).sum(2)>=n*n*.5; cnt[...,0]=0; cnt[...,[2,16,14]]*=1.35; o=cnt.argmax(-1); o[~plno]=0
    m=o>0; lb,k=nd.label(m,np.ones((3,3))); 
    if k>1: sz=nd.sum(m,lb,range(1,k+1)); m&=np.isin(lb,[i+1 for i in range(k) if sz[i]>5]); o[~m]=0
    ob=nd.binary_dilation(m)&~m; r=np.zeros((Hh,W,4),np.uint8)
    for k in range(1,len(PAL)): r[o==k]=PAL[k]+(255,)
    r[ob]=PAL[1]+(255,); return r
if __name__=='__main__':
    D=sys.argv[1]; A=np.radians([-52,-38,-24,-10,4,18,32,46,60]); R=[ryba(a,fz=i*.9) for i,a in enumerate(A)]+[ryba(np.radians(-20),fz=i*np.pi/2,ohyb=.08) for i in range(4)]
    R+=[ryba(np.radians(-58),S=54,fz=i*1.6,ohyb=.02,Q=6,oko=i==1) for i in range(2)]; o=np.concatenate([np.concatenate(R[k:k+5],1) for k in(0,5,10)],0); Image.fromarray(o).save(D+'/assets/karel.png'); print(o.shape)
    Image.fromarray(o).resize((o.shape[1]*2,o.shape[0]*2),0).save('t/karel.png')
