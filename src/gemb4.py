"""Další várky z Gemini (listy): stejný převod jako gemb3.py, obecná pravidla pro pozadí. Výsledek src/gem3.npz. python3 gemb4.py [id...]"""
import numpy as np, sys
from PIL import Image
from scipy import ndimage as nd
import gemb3 as G3
D='src/gem_predlohy/'
SH={'f37c2b79':(67,68,59),'c3bc13a2':(74,78,80),'09cc30b2':(69,70,71),'5ce01a15':(60,61,62),'bb346218':(54,55,56),'cb39234f':(51,52,53),
'fdb0fec8':(105,139,140),'55b86e92':(135,136,154),'b6d4ee65':(133,134,148),'30a21441':(131,132,150),'99a5c068':(128,129,130),'4595aa26':(137,138,107),
'cb20a2a6':(126,127,168),'76e147be':(124,125,145),'d8ee0bae':(121,122,123),'2d73f0d4':(118,119,120),'ab0a17d3':(114,115,167),'08bd7f0c':(164,165,166),
'31d8c642':(103,104,13),'c5e860f7':(97,98,99),'2916434c':(100,101,102),
'360f779d':(None,None,141)}   # None = už je z jiného obrázku
OBR={(128,1),(129,1),(130,1),(166,1),(100,1),(101,1),(102,1)}   # záda, která v Gemini koukala doleva, se otočí k soupeři
KRAJ={'08bd7f0c':(0,858,1660,2576),'2916434c':(0,858,1700,2576)}   # hranice sloupců, když něco přečnívá k sousedovi
MAG={'5ce01a15','d8ee0bae','2d73f0d4','08bd7f0c','31d8c642','2916434c'}
HH={67:(100,124),68:(104,122),59:(128,134),74:(126,132),78:(96,122),80:(130,134),69:(76,106),70:(102,126),71:(116,132),60:(80,108),61:(98,126),62:(132,136),54:(74,104),55:(104,126),56:(118,134),51:(76,106),52:(104,126),53:(126,132),
105:(94,122),139:(98,120),140:(134,136),135:(94,122),136:(116,128),154:(112,128),133:(92,122),134:(132,136),148:(112,122),131:(84,100),132:(124,132),150:(126,130),128:(66,96),129:(102,126),130:(130,136),137:(84,114),138:(130,136),107:(112,126),
164:(80,108),165:(110,130),166:(134,136),114:(84,110),115:(124,132),167:(134,136),118:(74,100),119:(104,126),120:(130,134),121:(80,108),122:(112,130),123:(134,136),124:(84,110),125:(124,132),145:(130,134),126:(86,112),127:(124,132),168:(134,136),
100:(80,108),101:(118,130),102:(134,136),97:(82,110),98:(108,128),99:(126,132),103:(82,110),104:(122,132),13:(112,124),141:(84,110),143:(78,104),144:(128,134),169:(132,136)}
def maska(I,bg,k,b=0):
    if bg=='t':   # výřez z tmavě modré tabulky: vše, co není pozadí, bez obláčků větru
        dv=np.sqrt(((I-np.array([32,59.5,87.5]))**2).sum(2)); m=dv>34
        if k==169: return I.copy(),nd.binary_opening((dv>46)|((I[...,0]-I[...,1]>-9)&(dv>17)),np.ones((2,2)))
        lb,n=nd.label(m,np.ones((3,3)))
        for i,q in enumerate(nd.find_objects(lb)):
            z=lb[q]==i+1; c=I[q][z]; L=c.max(1)
            if z.sum()<70 or (z.sum()<9000 and np.percentile(L,90)<218 and c[:,2].mean()>c[:,0].mean()+25): m[q][z]=False
        return I.copy(),m
    I=I.copy(); r,g,b_=I[...,0].copy(),I[...,1].copy(),I[...,2].copy()
    if bg=='m':
        q=np.minimum(r,b_)-g; m=(q<62)|((q<135)&(g>92)&(r>190)); kr=nd.distance_transform_edt(m)<4; z=m&(q>26)&kr&(g<92); I[z,0]=g[z]*.8+14; I[z,2]=g[z]*.7+14
    else:
        q=g-np.maximum(r,b_); t=b_>=.62*g; m=(q<34)|(t&(q<(110 if k in(78,80) else 92))); I[...,1]=np.where(q>0,np.maximum(r,b_)+np.where(t,q*.3,0),g)
    dal=nd.distance_transform_edt(q<170)>7; m|=dal&(q<140)&(True if bg=='m' else b_>=.62*g)   # barva podobná pozadí uvnitř těla (fialový klobouk, světélka)
    if k==141: z=m&(q>0)&(b_>r*.8); I[z,1]=np.minimum(g,np.maximum(r,b_)*.97)[z]; I[z,0]=np.maximum(r,b_*.72)[z]   # cípy bez zelené
    if k==99: z=m&(q>0)&(b_>r*.8); I[z,1]=(r[z]+b_[z])*.5   # konce závojů bez zelené
    if k==148: z=(np.maximum(r,b_)<150)&(b_>=r); I[...,1]=np.where(z,np.minimum(I[...,1],(r+b_)*.42),I[...,1])   # mlhovina bez zeleného lemu
    if k in(121,122,123): z=m&(q>5)&(b_>g); I[z,0]=g[z]+14; I[z,2]=g[z]+8   # kouř bez fialové
    m=nd.binary_opening(m,np.ones((2,2))); lb,n=nd.label(m,np.ones((3,3))); sz=nd.sum(m,lb,range(1,n+1)); m=np.isin(lb,[i+1 for i,s in enumerate(sz) if s>60]); return I,m
NOTA=['..####','..#..#','..#..#','..#..#','.##.##','###.##','##....']
NOT1=['..##','..#.#','..#.#','..#','.##','###','##.']
def uklid(r,k,b):
    """notové řady: útržky linek pryč, celé noty zůstanou"""
    if k not in(126,127,141,168): return r
    m=r[...,3]>0; lb,n=nd.label(m,np.ones((3,3))); 
    for i,s in enumerate(nd.find_objects(lb)):
        z=lb[s]==i+1; h,w=z.shape
        if z.sum()<(14 if k!=126 else 30) or (w<=4 and h>9): r[s][z]=0
    if k==126:
        H,W=r.shape[:2]; r=np.pad(r,((0,0),(9,9),(0,0))); W+=18
        for (x,y),B in ((((W-9,14),NOTA),((W-8,34),NOT1),((W-19,2),NOT1)) if b else (((2,8),NOTA),((3,26),NOT1),((W-22,6),NOT1))):
            for j,l in enumerate(B):
                for i,c in enumerate(l):
                    if c=='#' and 0<=x+i<W: r[y+j,x+i]=(44,38,64,255)
    return r
def tvar(c,k,b):
    """Symphoniel: obličej domalovaný ručně, při zmenšení splynul s vlasy"""
    if (k,b)!=(168,0): return c
    h=lambda s:[int(s[i:i+2],16) for i in(1,3,5)]+[255]
    for y in range(34,48):
        for x in range(101,112):
            v=int(c[y,x,:3].max())
            if v>205 and not(y>45 and(x<103 or x>109)): c[y,x]=h('#b4dcf4') if x<108 else h('#98c8ec')
    for x,y in((100,37),(100,38),(101,38),(102,38),(109,38),(110,38),(111,38),(112,37)): c[y,x]=h('#a8c4e8')
    for q,p in(('#343c68',((101,38),(102,39),(103,39),(104,38),(107,38),(108,39),(109,39),(110,38))),('#f4b8c8',((102,41),(103,41),(109,41),(110,41))),('#342850',((104,42),(105,42),(106,42),(107,42),(104,43),(105,43),(106,43),(107,43),(105,44),(106,44))),('#d8708c',((105,44),(106,44)))):
        for x,y in p: c[y,x]=h(q)
    return c
VYREZ={143:('901bcd61',(440,340,930,650)),144:('901bcd61',(1540,220,2250,672)),169:('901bcd61',(1565,800,2235,1262))}   # stojí bokem: záda = zrcadlený předek
OBR|={(143,1),(144,1),(169,1)}   # 169: záda zatím chybí, čeká se na obrázek z Gemini
def cells():
    for k,(f,(x0,y0,x1,y1)) in VYREZ.items():
        I=np.array(Image.open(D+f+'-image.jpg').convert('RGB')).astype(float)[y0:y1,x0:x1]
        for b in(0,1): yield k,b,I,'t'
    for f,ks in SH.items():
        I=np.array(Image.open(D+f+'-image.jpg').convert('RGB')).astype(float); H,W=I.shape[:2]; n=len(ks)
        x=KRAJ.get(f) or [i*W//n for i in range(n+1)]
        for i,k in enumerate(ks):
            if k is None: continue
            for b in(0,1): yield k,b,I[b*H//2:(b+1)*H//2,x[i]:x[i+1]],'m' if f in MAG else 'g'
if __name__=='__main__':
    ks=[int(a) for a in sys.argv[1:]]; G3.maska=maska; G3.HH=HH; G3.GP={}
    try: R=dict(np.load('src/gem3.npz'))
    except FileNotFoundError: R={}
    for k,b,I,bg in cells():
        if not ks and f'{k}_{b}' in R: continue
        if ks and k not in ks: continue
        r=G3.prevod(k,b,I,bg); r=r[:,::-1] if (k,b) in OBR else r; r=uklid(r,k,b); R[f'{k}_{b}']=tvar(G3.bunka(r),k,b); print(k,b,r.shape[:2],end=' ')
    np.savez_compressed('src/gem3.npz',**R)
