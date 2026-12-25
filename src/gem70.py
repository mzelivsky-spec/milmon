"""Evoluce šutrem z Milanových obrázků (7.0), pozadí #FF00FF. Výsledek src/gem70.npz, klíče jméno_0 předek, jméno_1 záda."""
import numpy as np, cv2, sys
from scipy import ndimage as nd
import gemb3 as G3, gem60 as Z
from gem60 import ostre
from prevod2 import dokonci,bunka,hladce
S='src/gem_predlohy/sutry70/'
# jméno: soubor, výřez předku (x0,x1,y0,y1), výřez zad, výška předku, výška zad, počet barev
FA={'Lunapir':('e1.jpg',(690,1015,105,372),(690,1005,405,668),134,138,64),
    'Capytide':('k1.jpg',(40,605,70,430),(40,565,460,815),120,126,56),'Capyshroom':('k1.jpg',(665,1215,70,430),(645,1180,460,815),122,128,56)}
def nacti(f):
    I=cv2.cvtColor(cv2.imread(S+f),cv2.COLOR_BGR2RGB).astype(np.float32); I=I[:,:,:]; M=np.array([255,0,255],np.float32)
    # podíl růžového pozadí v bodu: kolik červené a modré je navíc proti zelené
    p=np.clip((np.minimum(I[...,0],I[...,2])-I[...,1])/255,0,1); return I,p
def lunapir(I,b):
    if b==1:   # půlměsíc na hlavě zezadu zlatý jako zepředu
        y,x=np.mgrid[:I.shape[0],:I.shape[1]]; r=(x>885)&(x<968)&(y>412)&(y<487); q=r&(I.min(2)>95)&(np.ptp(I,axis=2)<62); q=nd.binary_dilation(q,iterations=1)&r&(I[...,1]>70)&(np.ptp(I,axis=2)<90)
        t=np.clip((I[q].mean(1,keepdims=True)-70)/175,0,1); a=np.array([120,72,34.]); m=np.array([232,176,72.]); v=np.array([255,240,176.]); I[q]=np.where(t<.55,a+(m-a)*t/.55,m+(v-m)*(t-.55)/.45)
    return I
UP={'Lunapir':lunapir}
def jantar(c):
    w=np.clip((c[...,0]-c[...,2]-4)/40,0,1)*np.clip((c[...,0]-140)/50,0,1)*np.clip((.74*c[...,0]-c[...,1])/30,0,1); w=w[...,None]; return c*(1-w)+w*np.stack([c[...,0],np.maximum(c[...,1],c[...,0]*.60),np.minimum(c[...,2],c[...,0]*.34)],-1)
def voda(c):   # fialový nádech na krajích vody pryč
    q=(c[...,2]>c[...,0]-6)&(c[...,0]>c[...,1]*.86); o=c.copy(); o[...,0]=np.where(q&(c[...,1]<205),np.minimum(c[...,0],c[...,1]*.78),c[...,0]); return o
def list_(c):   # růžový nádech na krajích listí a srsti
    q=(c[...,0]>c[...,1]+30)&(c[...,2]>c[...,1]*1.0); o=c.copy(); o[...,2]=np.where(q,np.minimum(c[...,2],c[...,1]*.9),c[...,2]); return o
OPR={'Lunapir':jantar,'Capytide':voda,'Capyshroom':list_}
def bunky(n):
    f,A,B,ha,hb,k=FA[n]; I0,_=nacti(f); L=[]
    for b,(x0,x1,y0,y1) in enumerate((A,B)):
        I=UP.get(n,lambda i,b:i)(I0.copy(),b); p=np.clip((np.minimum(I[...,0],I[...,2])-I[...,1])/255,0,1); c=I[y0:y1,x0:x1]; p=p[y0:y1,x0:x1]
        d=np.sqrt(((c-np.array([255,0,255]))**2).sum(2)); m=(d>120)&(p<.62)
        # odmíchat pozadí na kraji
        kr=m&~nd.binary_erosion(m,iterations=2); q=np.clip(p-.12,0,.7)[...,None]; c=np.where(kr[...,None],np.clip((c-q*np.array([255,0,255]))/(1-q),0,255),c)
        # růžový nádech pozadí v záři a na krajích ohně zpátky do jantarové
        c=OPR.get(n,lambda c:c)(c)
        # barva těla rozlitá do pozadí, ať se při zmenšení nemíchá růžová
        i=nd.distance_transform_edt(~nd.binary_erosion(m),return_distances=False,return_indices=True); c=np.where(m[...,None],c,c[tuple(i)]*.55)
        H,W=m.shape; J4=hladce(cv2.resize(c.astype(np.float32),(W*4,H*4),interpolation=cv2.INTER_LANCZOS4)); m4=cv2.GaussianBlur(cv2.resize(m.astype(np.float32),(W*4,H*4),interpolation=cv2.INTER_LINEAR),(0,0),2)>.5
        lb,nn=nd.label(m); st=nd.sum(m,lb,range(1,nn+1)); telo=lb==1+int(np.argmax(st)); ys=np.where(telo.any(1))[0]; h=[ha,hb][b]; Ys=np.where(m.any(1))[0]; hh=round(h*np.ptp(Ys)/np.ptp(ys))
        C,t,_,_=Z.zmensi(J4,m4,np.zeros(m4.shape,np.float32),hh); lb,nn=nd.label(t,np.ones((3,3))); s=nd.sum(t,lb,range(1,nn+1)); t&=np.isin(lb,[i+1 for i in range(nn) if s[i]>4]); L.append((Z.obrys(ostre(C,t),t),t,None,None)); print(n,b,t.shape,np.ptp(ys),hh)
    out,g=dokonci(L,k,n); print('sytost',round(g,2)); return out
if __name__=='__main__':
    R={}
    try: R=dict(np.load('src/gem70.npz'))
    except FileNotFoundError: pass
    for n in sys.argv[1:] or FA:
        for b,o in enumerate(bunky(n)): R[f'{n}_{b}']=bunka(o)
    np.savez_compressed('src/gem70.npz',**R)
