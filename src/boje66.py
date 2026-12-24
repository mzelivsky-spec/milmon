"""Verze 6.6: pozadí soubojů z Milanových obrázků z Gemini + plošiny pro Milmony. python3 boje66.py složka → přepíše políčka v assets/battle.png"""
import numpy as np, cv2, sys
from PIL import Image
from scipy import ndimage as ndi
import mcenter as mc
D=sys.argv[1]; W,H=480,320; yy,xx=np.mgrid[:H,:W].astype(np.float32)
def sum_(c,seed): r=np.random.RandomState(seed).rand(H//c+4,W//c+4).astype(np.float32); return np.clip(cv2.resize(r,None,fx=c,fy=c,interpolation=cv2.INTER_CUBIC)[:H,:W],0,1)
def nacti(n,gm=1.,sa=1.1,dx=0):
    I=mc.rd(n); h,w=I.shape[:2]; s=H/h; x0=(w-W/s)/2+dx; p=cv2.resize(I[:,int(x0):int(x0+W/s)],(W,H),interpolation=cv2.INTER_AREA); p=p+(p-cv2.GaussianBlur(p,(0,0),1.0))*.7; p=np.power(np.clip(p/255,0,1),gm)*255; L=p.mean(2,keepdims=True); return (L+(p-L)*sa).clip(0,255)
def hsv(p,f):
    h=cv2.cvtColor(p.clip(0,255).astype(np.uint8),cv2.COLOR_RGB2HSV).astype(np.float32); f(h); h[...,0]%=180; h[...,1:]=h[...,1:].clip(0,255); return cv2.cvtColor(h.astype(np.uint8),cv2.COLOR_HSV2RGB).astype(np.float32)
def kvety(p):   # rozkvetlé stromy: růžové i bílé květy, ne obloha
    r,g,b=p[...,0],p[...,1],p[...,2]; z=np.zeros((H,W),bool)
    for cx,cy,rx,ry in((36,84,31,27),(106,98,15,14),(413,97,15,14),(461,82,31,28),(12,133,30,22),(130,146,24,20),(376,132,20,16),(462,126,34,24)): z|=((xx-cx)/rx)**2+((yy-cy)/ry)**2<=1
    m=z&(r>b-3)&(r>g-6)&((r-np.minimum(g,b)>8)|(r>205)); return ndi.binary_closing(m,iterations=1)&z&(r>b-12)&~((g>r+6)&(g>b+10))
def leto(p):
    k=kvety(p)
    def f(h): h[k,0]=50; h[k,1]=150-(h[k,2]-150)*.35; h[k,2]=np.minimum(h[k,2]*.72+(sum_(5,3)[k]-.5)*50,196); g=(h[...,0]>28)&(h[...,0]<80)&~k; h[g,0]+=6; h[g,1]*=1.12; h[g,2]*=.93
    return hsv(p,f)
def podzim(p):
    k=kvety(p)
    def f(h): h[k,0]=11; h[k,1]=205-(h[k,2]-150)*.3; h[k,2]=h[k,2]*.90; g=(h[...,0]>24)&(h[...,0]<86)&~k; t=(h[...,0]-24)/62; h[g,0]=(23-t*9)[g]; h[g,1]=np.minimum(h[g,1]*.86+12,165); h[g,2]=np.minimum(h[g,2]*1.03,240); s=(h[...,0]>88)&(h[...,0]<125)&(yy<120); h[s,1]*=.62
    q=hsv(p,f); s=np.clip(1-yy/118,0,1)[...,None]; return q+np.array([26,8,-22])*(1-s)*(yy<118)[...,None]
def noc(p,c=(.46,.56,.92),v=1.0):
    L=p@np.array([.3,.59,.11]); L=(L/255)**1.75*255*1.04; q=L[...,None]*np.array(c)*v+p*np.array([.10,.14,.22]); r=np.random.RandomState(5)
    m=np.zeros((H,W)); 
    for _ in range(120): x,y=r.randint(0,W),int(r.rand()**1.4*82); m[y,x]=r.rand()*.8+.2
    t=(yy<78)&(L>70); q=np.where((m>0)[...,None]&t[...,None],255*m[...,None]*np.array([1,.98,.9])+q*(1-m[...,None]),q); return q.clip(0,255)
def plosiny(p,top,bok,lem,seed,hrub=1.,kruh=None):
    """dvě plošiny, na kterých Milmoni stojí (stejná místa jako dřív)"""
    top,bok,lem=[np.array(c,np.float32) for c in(top,bok,lem)]; n=(sum_(11,seed)-.5)*.6+(sum_(4,seed+1)-.5)*.3+(np.random.RandomState(seed).rand(H,W)-.5)*.16
    for cx,cy,rx,ry,hl in((364.5,138.5,111.5,21.5,9),(118,238.5,126.5,25,13)):
        sh=((xx-cx-9)/(rx+3))**2+((yy-cy-hl-3)/(ry+2))**2<=1; p[sh]=p[sh]*.58
        d0=((xx-cx)/rx)**2+((yy-cy)/ry)**2; low=cy+np.sqrt(np.clip(1-((xx-cx)/rx)**2,0,1))*ry; side=(np.abs(xx-cx)<=rx)&(yy>cy)&(yy<=low+hl)&(d0>1); t=np.clip((yy-low)/hl,0,1); v=(1.06-t*.42+n*.5*hrub-np.abs((xx-cx)/rx+.25)*.18)[...,None]; q=bok*v; p[side]=q[side]
        m=d0<=1; v=(1+n*.34*hrub+(-(xx-cx)/rx*.06-(yy-cy)/ry*.07))[...,None]; q=top*v; p[m]=q[m]
        rim=m&(((xx-cx)/(rx-3))**2+((yy-cy)/(ry-1.7))**2>1); p[rim]=lem*(1-.10*((xx-cx)/rx)[rim][:,None]); ed=side&~ndi.binary_erosion(side|m,iterations=1); p[ed]=p[ed]*.55
        if kruh is not None:
            for a in(.72,.40): k=(((xx-cx)/(rx*a))**2+((yy-cy)/(ry*a))**2<=1)&~(((xx-cx)/(rx*a-2.4))**2+((yy-cy)/(ry*a-1.3))**2<=1); p[k]=p[k]*.35+np.array(kruh)*.65
    return p
def main():
    A=np.array(Image.open('game_v65/assets/battle.png').convert('RGB')); S={}
    L=nacti('b1_louka',1.04,1.14); S[0]=plosiny(L.copy(),(150,206,92),(126,92,52),(214,240,146),1); S[1]=plosiny(leto(L.copy()),(122,190,82),(118,84,48),(196,232,128),2); S[2]=plosiny(podzim(L.copy()),(222,160,84),(128,78,44),(250,212,136),3)
    Z=nacti('b4_vrchol',1.10,1.18); S[3]=plosiny(Z.copy(),(236,244,252),(150,174,208),(255,255,255),4,.6); S[8]=plosiny(noc(Z.copy()),(150,170,222),(74,88,140),(214,226,255),5,.7,(196,214,255))
    S[5]=plosiny(nacti('b3_jeskyne',.92,1.18),(150,128,148),(84,64,88),(206,186,214),6,1.2); S[6]=plosiny(nacti('b2_plaz',1.04,1.12),(250,226,166),(196,146,90),(255,248,220),7,.8); S[9]=plosiny(nacti('b6_sopka',.86,1.22),(120,84,80),(66,42,44),(255,150,70),8,1.3); S[10]=plosiny(nacti('b5_prales',.95,1.14),(134,172,92),(112,92,60),(204,222,142),9,1.1); S[11]=plosiny(nacti('b7_elektrarna',.82,1.16),(124,132,152),(66,70,88),(238,202,84),10,.8)
    S[17]=plosiny(nacti('b8_hvezdarna',.84,1.16),(112,118,142),(62,60,82),(226,182,92),11,.7,(226,182,92)); S[18]=plosiny(nacti('b9_sin',1.10,1.12),(196,62,58),(196,150,70),(255,224,136),12,.45,(255,214,120))
    for i,p in S.items():
        p=p.clip(0,255).astype(np.uint8); C=mc.paleta(p,150,6); x,y=i%4*480,i//4*320; A[y:y+320,x:x+480]=C[mc.prirad(p,C)].reshape(320,480,3)
    Image.fromarray(A).save(f'{D}/assets/battle.png'); Image.fromarray(A).resize((1440,1200)).save('t/bgs.png')
main()
