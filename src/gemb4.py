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
'360f779d':(None,None,141),
'940c07af':(1,2,17),'f48d62ff':(4,5,20),'593923f2':(7,8,23),'1e67f6d7':(75,77,169),'99e60b77':(66,None,73),'dfbf0019':(10,11,63),'c3f944ab':(27,28,29),'05601c3b':(30,31,32),'933484d5':(151,152,153),'4a6db690':(158,159,160),'6ee3d63d':(155,156,157),'e50f14de':(161,162,163),
'5733b5e4':(24,25,26),'7664c6e0':(108,109,110),'4fccbfbc':(111,112,113),'2886ede3':(81,82,83),'95d4c4c1':(84,85,14),'9a592e69':(170,171,172),'440f0584':(106,9,12),'d4a512a8':(173,174,175),'f817519d':(176,177,178),
'a76e7ac3':(34,35,36),'ba6c8035':(37,38,39),'2af3ef9d':(45,46,47),'76d4d07a':(41,42,43),'e95fc3a3':(48,49,50),'8b336e0d':(40,44,22),
'bb21ab5b':(179,180,181,182),'0da70c3e':(183,184,185,186),'93d24ebd':(187,188,189,190),'58a52fe4':(191,192,193,194),'35ce17e5':(195,None,196,197),'e09cca2f':(198,199,200,201)}   # None = už je z jiného obrázku
OBR={(128,1),(129,1),(130,1),(166,1),(100,1),(101,1),(102,1)}   # záda, která v Gemini koukala doleva, se otočí k soupeři
KRAJ={'a76e7ac3':(0,725,1572,2576),'2af3ef9d':(0,717,1517,2576),'76d4d07a':(0,795,1690,2576),'8b336e0d':(0,842,1765,2576),'08bd7f0c':(0,858,1660,2576),'2916434c':(0,858,1700,2576),'4a6db690':(0,705,1578,2576),'4fccbfbc':(0,620,1430,2576)}   # hranice sloupců, když něco přečnívá k sousedovi
MAG={'5ce01a15','d8ee0bae','2d73f0d4','08bd7f0c','31d8c642','2916434c','940c07af','99e60b77','dfbf0019','6ee3d63d','7664c6e0','4fccbfbc','95d4c4c1','ba6c8035','e95fc3a3','8b336e0d','bb21ab5b','0da70c3e','e09cca2f'}
HH={67:(100,124),68:(104,122),59:(128,134),74:(126,132),78:(96,122),80:(130,134),69:(76,106),70:(102,126),71:(116,132),60:(80,108),61:(98,126),62:(132,136),54:(74,104),55:(104,126),56:(118,134),51:(76,106),52:(104,126),53:(126,132),
105:(94,122),139:(98,120),140:(134,136),135:(94,122),136:(116,128),154:(112,128),133:(92,122),134:(132,136),148:(112,122),131:(84,100),132:(124,132),150:(126,130),128:(66,96),129:(102,126),130:(130,136),137:(84,114),138:(130,136),107:(112,126),
164:(80,108),165:(110,130),166:(134,136),114:(84,110),115:(124,132),167:(134,136),118:(74,100),119:(104,126),120:(130,134),121:(80,108),122:(112,130),123:(134,136),124:(84,110),125:(124,132),145:(130,134),126:(86,112),127:(124,132),168:(134,136),
100:(80,108),101:(118,130),102:(134,136),97:(82,110),98:(108,128),99:(126,132),103:(82,110),104:(122,132),13:(112,124),141:(84,110),143:(78,104),144:(128,134),169:(134,136),
1:(100,114),2:(122,128),17:(130,134),4:(100,114),5:(118,124),20:(128,132),7:(98,112),8:(118,126),23:(132,132),75:(96,112),77:(132,134),66:(118,126),73:(130,134),10:(104,118),11:(98,114),63:(112,126),27:(74,100),28:(100,118),29:(128,130),30:(82,110),31:(124,132),32:(134,136),
151:(86,108),152:(126,132),153:(130,134),158:(82,106),159:(120,126),160:(132,134),155:(84,108),156:(122,132),157:(134,136),161:(108,122),162:(126,134),163:(134,136),24:(78,104),25:(108,122),26:(130,134),108:(88,108),109:(102,118),110:(134,136),111:(94,114),112:(112,126),113:(126,128),81:(82,108),82:(110,122),83:(128,134),84:(106,120),85:(122,130),14:(128,134),170:(80,106),171:(116,128),172:(134,136),106:(126,126),9:(98,112),12:(130,134),173:(118,88),174:(122,126),175:(136,136),176:(104,104),177:(128,130),178:(136,136),
34:(98,110),35:(126,132),36:(136,136),37:(96,112),38:(120,130),39:(134,136),40:(136,136),41:(92,108),42:(124,132),43:(136,136),44:(136,136),45:(90,108),46:(124,132),47:(132,128),48:(76,92),49:(112,124),50:(134,136),22:(108,122),
179:(92,112),180:(116,128),181:(132,136),182:(136,136),183:(94,112),184:(120,130),185:(132,136),186:(136,136),187:(96,112),188:(124,132),189:(134,136),190:(136,136),191:(88,102),192:(124,132),193:(134,136),194:(136,136),195:(88,106),196:(130,136),197:(136,136),198:(94,106),199:(116,124),200:(134,136),201:(136,136)}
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
        q=np.minimum(r,b_)-g; m=(q<(112 if k==50 else 62))|((q<135)&(g>92)&(r>190)&(k not in(11,63)))|((k==63)&(q<118)&(r<222));  kr=nd.distance_transform_edt(m)<4; z=m&(q>26)&kr&(g<92); I[z,0]=g[z]*.8+14; I[z,2]=g[z]*.7+14
    else:
        q=g-np.maximum(r,b_); t=b_>=.62*g; m=(q<34)|(t&(q<(110 if k in(78,80) else 92))); I[...,1]=np.where(q>0,np.maximum(r,b_)+np.where(t,q*.3,0),g)
    dal=nd.distance_transform_edt(q<170)>7; m|=dal&(q<140)&(True if bg=='m' else b_>=.62*g)   # barva podobná pozadí uvnitř těla (fialový klobouk, světélka)
    if k==141: z=m&(q>0)&(b_>r*.8); I[z,1]=np.minimum(g,np.maximum(r,b_)*.97)[z]; I[z,0]=np.maximum(r,b_*.72)[z]   # cípy bez zelené
    if k==99: z=m&(q>0)&(b_>r*.8); I[z,1]=(r[z]+b_[z])*.5   # konce závojů bez zelené
    if k==148: z=(np.maximum(r,b_)<150)&(b_>=r); I[...,1]=np.where(z,np.minimum(I[...,1],(r+b_)*.42),I[...,1])   # mlhovina bez zeleného lemu
    if k in(11,63): m&=~((r>205)&(b_>120)&(g<128)&(q>40))   # růžová zář kolem hvězdy a luceren pryč
    if k in(108,109,110,66): z=m&(q>(30 if k==109 else 5))&(b_>g); I[z,0]=g[z]*.94+16; I[z,2]=g[z]*.94+22   # pára a kouř bez fialové
    if k==66: m&=q<44
    if k==9: li=(g<178)&(q>16)&(q<125); m=(m|li)&~((g>182)&(q>12)&(r<235)); I[li,1]=g[li]*.92; I[li,0]=r[li]*1.05   # lístek a mech zelené, pára se kreslí živě
    if (k,b)==(173,0): m[:int(.20*len(q))]=False
    if k==178: m&=~((np.arange(len(q))[:,None]<.172*len(q))&(q>-60)&(g>160)&(b_>70)&(r<252)&(np.abs(np.arange(q.shape[1])-(.475 if not b else .435)*q.shape[1])>.05*q.shape[1]))
    if k==178:   # komíny bez kouře, ten stoupá živě
        H_,W_=q.shape
        for x0,x1,y1 in (((.33,.415,.198),(.57,.64,.184),(.64,.785,.232)) if not b else ((.20,.35,.228),(.545,.585,.182),(.585,.69,.227))): w=(slice(0,int(y1*H_)),slice(int(x0*W_),int(x1*W_))); m[w]&=(I[w].max(2)<232)|(r[w]>b_[w]*2.0)
    if k in(173,174,175): z=m&(q>3); I[z,1]=(r[z]+b_[z])*.5+3; I[z,2]=np.maximum(b_,r)[z]   # vlákna a závoj bez zelené
    if k==175: te=nd.binary_dilation(nd.binary_opening(m,np.ones((9,9))),np.ones((3,3)),iterations=2); m&=te|(r>b_*1.12)|(np.maximum(np.maximum(r,g),b_)<96)   # potrhaná pavučina pryč, živá se přede ve hře
    if 179<=k<=186:   # blesky a zář bez růžového lemu
        m&=~((r>185)&(b_>140)&(g<150)&(q>28)); z=m&(q>-30)&(r>=b_)&(r>150)&(b_>g*.55); I[z,1]=np.maximum(g,r*.90)[z]; I[z,2]=np.minimum(b_,g*.72)[z]; z=m&(q>4)&(b_>r); I[z,0]=np.minimum(r,g*.82)[z]; I[z,1]=np.maximum(g,b_*.74)[z]
    if k==191:   # bublina: uvnitř fialový sen místo průsvitné zelené
        yy,xx=np.mgrid[:q.shape[0],:q.shape[1]]; d=np.hypot(xx-(322 if not b else 319),yy-(377 if not b else 379)); u=d<141; m|=u; z=u&(d<134)&(g>r*.945)&~((r>232)&(g>232)&(b_>105)); z=nd.binary_opening(z,np.ones((6,6))); f=np.clip(d/134.,0,1)**2; I[z,0]=(140-52*f)[z]; I[z,1]=(98-42*f)[z]; I[z,2]=(170-46*f)[z]
    if k==195:   # místo rohu stejný krystal jako na ocase
        w=(slice(300,388),slice(180,230)) if not b else (slice(300,364),slice(424,468)); z=m[w]&(r[w]>b_[w]*1.22)&(r[w]>95); f=r[w]/205.; J=I[w]; J[z]=np.clip(np.stack([f*262+8,f*190-6,f*f*104],-1),0,255)[z]; I[w]=J
    if 198<=k<=201: z=m&(q>6)&(b_>=r*.9)&(np.abs(r-b_)<46)&(g>70); I[z,0]=g[z]*.95+12; I[z,2]=g[z]*.95+20; z=m&(q>8)&(r>205)&(r>b_*1.1); I[z,2]=np.minimum(b_,g*.62)[z]
    if k in(22,39,44): z=m&(q>8)&(b_>g); I[z,0]=np.minimum(r,g*.96)[z]   # voda bez fialové
    if k in(14,85): z=m&(q>14)&(np.arange(len(q))[:,None]>(0 if k==14 else .5*len(q))); I[z,0]=g[z]+(r-g)[z]*.12; I[z,2]=np.minimum(255,g[z]*.6+118)   # ledový vánek modrý, ne fialový
    if k in(24,25,26): z=m&(q>4)&(b_>r); I[z,1]=(r[z]+b_[z])*.5+4; I[z,2]=np.minimum(b_,r+26)[z]
    if k==31: z=m&(q>6)&(b_>r*.9); I[z,1]=(r[z]+b_[z])*.44
    if (k,b)==(2,1): z=m&(g>=r*.98)&(r>g*.70)&(g>b_*1.35)&(g<190); f=g/150.; I[z,0]=(148*f)[z]+12; I[z,1]=(100*f)[z]+8; I[z,2]=(58*f)[z]+6   # srst hnědá jako zepředu
    if (k,b)==(4,1): z=m&(r>g*2.3)&(r>b_*2.1)&(r<205); f=r/160.; I[z,0]=(112*f)[z]; I[z,1]=(68*f)[z]; I[z,2]=(58*f)[z]   # srst tmavá jako zepředu
    if k in(121,122,123): z=m&(q>5)&(b_>g); I[z,0]=g[z]+14; I[z,2]=g[z]+8   # kouř bez fialové
    m=nd.binary_opening(m,np.ones((2,2))); lb,n=nd.label(m,np.ones((3,3))); sz=nd.sum(m,lb,range(1,n+1)); m=np.isin(lb,[i+1 for i,s in enumerate(sz) if s>60])
    if k==175:
        lb,n=nd.label(m,np.ones((3,3))); o=nd.sum(m,lb,range(1,n+1)); d=nd.mean(r-b_,lb,range(1,n+1)); m&=~np.isin(lb,[i+1 for i in range(n) if o[i]<1500 and d[i]<20])
    return I,m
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
VYREZ={143:('901bcd61',(440,340,930,650)),144:('901bcd61',(1540,220,2250,672))}   # stojí bokem: záda = zrcadlený předek
OBR|={(143,1),(144,1)}|{(k,1) for k in(171,172,1,2,17,4,5,20,7,8,23,27,28,29,151,152,153,158,160,24,25,26,113,82,83)}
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
