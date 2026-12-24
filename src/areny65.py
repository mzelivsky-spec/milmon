"""Verze 6.5: šest arén z Milanových obrázků z Gemini. python3 areny65.py složka [vnitrek|ven|kusy]"""
import numpy as np, cv2, sys, json
from PIL import Image, ImageDraw
from scipy import ndimage as ndi
import mcenter as mc
D=sys.argv[1]; T=28
KL={1:'g',2:'m',3:'g',4:'m',5:'g',6:'g'}
def klic(I,k):
    r,g,b=I[...,0],I[...,1],I[...,2]
    return (g-np.maximum(r,b)>70)&(g>140) if k=='g' else (r-g>90)&(b-g>90)&(np.abs(r-b)<80)
# počet políček přes celý obrázek, výřez (sloupec, řádek, šířka, výška), barva mimo
VN={1:(20,24,(1,1,18,23),'#101420'),2:(25,30,(1,1,23,28),'#0c1c30'),3:(25,30,(1,2,23,26),None),4:(20,24,(1,1,18,23),'#0e1a14'),5:(25,30,(1,1,23,29),'#120c10'),6:(25,30,(2,2,21,27),'#0c0c18')}
JM={1:'gym',2:'gym2',3:'gym3',4:'gym4',5:'gym5',6:'gym6'}
def uprav(n,p):
    # kulaté díry po plošinách pryč: podlaha o kousek vedle (dlaždice se opakují)
    if n==3:
        for cx in(2.23,5.23,17.7,20.7):
            for cy in(3.73,6.24,11.75,14.24,20.25,22.75): zal(p,cx,cy,.30,.24,.665 if cx in(2.23,17.7) else -.665,0)
        for cx in(9.73,13.23):
            for cy in(3.27,5.74,20.25,23.25): zal(p,cx,cy,.30,.24,.665 if cx<10 else -.665,0)
        for cx in(3.75,19.23):
            for cy in(5.0,13.0,21.5): zal(p,cx,cy,.40,.34,0,None)
    if n==6:
        for cx,cy in((8.48,6.48),(12.5,6.48),(3.48,9.48),(17.5,9.48),(3.48,17.5),(17.5,17.5),(10.49,21.48)): zal(p,cx,cy,.47,.47,1.0,0)
    return p
def zal(p,cx,cy,rx,ry,dx,dy):
    yy,xx=np.mgrid[:p.shape[0],:p.shape[1]]; m=((xx/T-cx)/rx)**2+((yy/T-cy)/ry)**2<=1; Y,X=np.where(m)
    if dy is None: c=np.median(p[int((cy-.1)*T):int((cy+.1)*T)+1,int((cx+rx+.06)*T):int((cx+rx+.14)*T)+1].reshape(-1,3),0) if False else np.array([44,72,112]); p[m]=c; return   # doprostřed přijde plošina
    p[Y,X]=p[Y+int(round(dy*T)),X+int(round(dx*T))].copy()
def vnitrek(n):
    I=mc.rd(f'a{n}_in'); nx,ny,(cx,cy,cw,ch),bg=VN[n]; k=klic(I,KL[n]); k=ndi.binary_dilation(k,iterations=2); W,H=nx*T,ny*T; al=~k
    p,a=mc.zmens(I,al,W,H,.7); p[~a]=mc.hx(bg) if bg and hasattr(mc,'hx') else np.array([int((bg or '#10142c')[i:i+2],16) for i in(1,3,5)])
    g={1:.96,2:1.0,3:.84,4:.90,5:.80,6:.82}[n]; p=np.power(np.clip(p/255,0,1),g)*255; L=p.mean(2,keepdims=True); p=L+(p-L)*{1:1.12,2:1.12,3:1.2,4:1.2,5:1.2,6:1.25}[n]
    if n==3:   # vesmír i za okrajem
        r=np.random.RandomState(3); m=~a; p[m]=np.median(p[int(80/928*W)+2:int(90/928*W),W//3:W//2].reshape(-1,3),0) if False else np.array([24,28,58])
    p=p[cy*T:(cy+ch)*T,cx*T:(cx+cw)*T].clip(0,255).astype(np.uint8); return uprav(n,p)
def uloz(n,p):
    C=mc.paleta(p,250,8); im=Image.fromarray(mc.prirad(p,C).reshape(p.shape[:2]).astype(np.uint8),'P'); im.putpalette(C.tobytes()); im.save(f'{D}/assets/{JM[n]}.png')
def sit(n,p,z=2):
    im=Image.fromarray(p).resize((p.shape[1]*z,p.shape[0]*z),0); d=ImageDraw.Draw(im,'RGBA')
    for x in range(0,p.shape[1]+1,T): d.line((x*z,0,x*z,im.height),fill=(255,255,0,110))
    for y in range(0,p.shape[0]+1,T): d.line((0,y*z,im.width,y*z),fill=(255,255,0,110))
    for x in range(p.shape[1]//T):
        for y in range(p.shape[0]//T): d.text((x*T*z+3,y*T*z+2),f'{x},{y}',fill=(255,255,255,230),stroke_width=1,stroke_fill=(0,0,0,255))
    im.save(f't/sit{n}.png'); print(n,im.size)

import kusy65 as K
SKL={1:[[(400,110),(850,110),(850,365),(400,365)],[(130,300),(380,300),(380,480),(130,480)],[(870,300),(1118,300),(1118,480),(870,480)]],}
# co z listů beru: jméno: (list, číslo, šířka[, ořez shora])
KS={'a1':{**{f'pec{i}{"ab"[j]}':(i*2+j,50) for i in range(4) for j in(0,1)},'hraz0':(8,122),'hraz1':(9,122),**{f'socha{i}':(11+i,[27,28.5,29.6,26.2][i]) for i in range(4)}},
 'a2':{'kam0':(0,42),'kam1':(1,38),'kam2':(2,40),'led':(3,33),'led2':(4,37),'mus0':(5,29),'mus1':(6,29),'boje':(7,27),'koral':(8,34),'kas0':(10,54),'kas1':(11,54),'vaza':(16,22)},
 'a3':{**{f'tel{i}a':([0,2,6,8,14,15][i],30) for i in range(6)},**{f'tel{i}b':([1,3,7,9,10,11][i],33) for i in range(6)},'dalek':(4,34),'globus':(5,36),'hvez0':(12,20),'hvez1':(13,22)},
 'a4':{'kv0a':(0,33),'kv0b':(1,37),'kv1a':(2,33),'kv1b':(3,37),'idol':(5,34),**{f'br{i}':([6,9][i],64) for i in(0,1)},**{f'sl{i}':([7,8,10,11][i],[16,17,16,17][i]) for i in range(4)},'palma':(4,44),'kost':(22,34)},
 'a5':{'balv':(0,29),'balvl':(1,38),'ret0':(2,13),'ret1':(3,13),'kovad':(4,32),'pec':(5,38),'cedic':(6,33),'stoj':(7,38),'poch':(9,13),'rost':(17,28),'dira':(18,31),'pilir':(15,20)},
 'a6':{**{f'plo{i}a':([0,2,4,6,8,10][i],30) for i in range(6)},**{f'plo{i}b':([1,3,5,7,9,11][i],30) for i in range(6)},'sl0':(12,9),'sl1':(13,9),'jis':(14,60),'gen':(16,52),'pak0':(17,18),'pak1':(18,18),'cewka':(15,22),'civka':(19,34),'pult':(26,34)}}
def odbarvi(p,a,k,pr=26,zel=0):   # zbytky klíčové barvy na okraji
    r,g,b=p[...,0],p[...,1],p[...,2]
    if k=='g': m=a&(g>np.maximum(r,b)+(110 if zel else pr))&(g>(150 if zel else 95 if pr>20 else 60)); 
    else: m=a&(r>g+45)&(b>g+45)&(np.abs(r-b)<70)
    e=a if pr<20 else a&~ndi.binary_erosion(a,iterations=2); m&=e; p[m]=(p[m].min(1)*.75)[:,None]; return p
def kus(I,lb,o,k,w,cut=0,zel=0,pr=26):
    x,y,W0,H0,i=o; y+=cut; H0-=cut; q=I[y:y+H0,x:x+W0]; al=lb[y:y+H0,x:x+W0]==i; al=ndi.binary_fill_holes(al)&~K.klic(q,k)|ndi.binary_erosion(al); al=al&~K.klic(q,k)
    if zel: al=ndi.binary_fill_holes((lb[y:y+H0,x:x+W0]==i)|((np.abs(q-np.array([0,255,0])).sum(2)>150)&ndi.binary_erosion(np.ones(q.shape[:2],bool),iterations=3)&ndi.binary_fill_holes(lb[y:y+H0,x:x+W0]==i)))
    z=w/W0; h=max(1,round(H0*z)); w=round(w); p,a=mc.zmens(q,al,w,h,.8); p=odbarvi(p,a,k,pr,zel); return np.dstack([p,np.where(a,255,0)]).clip(0,255).astype(np.uint8)
def rad(n):   # kousky v pořadí jako na obrázku s čísly
    k=KL[int(n[1])]; return (*K.najdi(n+'_ks',k),k)
def kusy():
    out={}
    for n,L in KS.items():
        I,al,lb,O,k=rad(n)
        for j,(i,w) in L.items():
            cut=0
            if n=='a3' and j[0]=='t' and j[-1]=='b': cut=O[i][3]-117
            s=kus(I,lb,O[i],k,w,cut,j[:4] in('tel2','plo2'),8 if j in('ret0','ret1','stoj','pak0','pak1','jis','dalek','globus','civka','sl0','sl1','cewka','poch') else 26)
            if j=='hraz1': q=s[...,:3].astype(int); yy,xx=np.mgrid[:s.shape[0],:s.shape[1]]; s[(xx>10)&(xx<s.shape[1]-10)&(yy<s.shape[0]-7),3]=0
            out[j]=mc.kvant(s,44) if (s[...,3]>0).sum()>60 else s
    # balvan, který jde tlačit, musí být na první pohled světlejší než čedičové sloupy
    q=out['balv']; c=q[...,:3].astype(float); c=c*1.55+np.array([26,16,8]); q[...,:3]=np.where(q[...,3:]>0,c.clip(0,255),0); q=out['cedic']; q[...,:3]=(q[...,:3]*.88).astype(np.uint8)
    # zelená plošina z modré (na zeleném podkladu se ztratila)
    for z in 'ab':
        q=out['plo1'+z].copy(); c=q[...,:3].astype(int); m=(c[...,2]>c[...,0]+24); q[m,1],q[m,2]=c[m][:,2],(c[m][:,0]*.6+c[m][:,1]*.4).astype(np.uint8); out['plo2'+z]=q
    # sochy rozsvícené svou sezónou
    for i,c in enumerate(['#ff9cc0','#ffd040','#f08838','#8cd8ff']):
        s=out[f'socha{i}'].copy(); f=s[...,:3].astype(float); v=f.mean(2,keepdims=True)/255; C=np.array([int(c[a:a+2],16) for a in(1,3,5)],float); s[...,:3]=np.clip(np.where(v<.5,C*v*1.5,C+(255-C)*(v-.5)*1.7)*.8+f*.2,0,255); out[f'socha{i}b']=s
    # utuhlá láva: schody ve stejném tvaru, jaký má lávový proud
    P=np.array(Image.open(f'{D}/assets/gym5.png').convert('RGB')).astype(float)
    for j,(y0,y1) in enumerate(((284,365),(508,589))):
        q=P[y0:y1,262:384]; m=(q[...,0]>150)&(q[...,0]-q[...,2]>85)&(q[...,0]>q[...,1]+18); m=ndi.binary_opening(m,iterations=1); l,c=ndi.label(m); m=l==(np.argmax(ndi.sum(m,l,range(1,c+1)))+1); m=ndi.binary_fill_holes(ndi.binary_dilation(m)); yy,xx=np.mgrid[:q.shape[0],:q.shape[1]]; b=(yy+y0)%7; r=np.random.RandomState(5+j).rand(40,40)[yy//7,xx//11]; v=np.where(b==0,150,np.where(b==1,128,np.where(b<6,92+r*18,46))); v=np.where((xx+((yy//7)%2)*5)%11==0,v*.72,v)
        # mimo koryto (rozlitá láva) jen ztuhlá kůra
        s=np.dstack([v*1.06,v*.97,v*.96]); w=(yy+y0>y1-16)&(np.abs(xx-61)>19); s[w]=np.stack([70+r*26,60+r*22,60+r*22],-1)[w]; e=m&~ndi.binary_erosion(m); s[e]=[34,26,30]; ys,xs=np.where(m); a=np.dstack([s,np.where(m,255,0)]).clip(0,255).astype(np.uint8); out[f'schod{j}']=a
    # složit do jednoho obrázku
    N=sorted(out,key=lambda k:-out[k].shape[0]); W=512; x=y=rh=0; pos={}
    for k in N:
        h,w=out[k].shape[:2]
        if x+w+1>W: x=0; y+=rh+1; rh=0
        pos[k]=[x,y,w,h]; x+=w+1; rh=max(rh,h)
    im=np.zeros((y+rh,W,4),np.uint8)
    for k,(x,y,w,h) in pos.items(): im[y:y+h,x:x+w]=out[k]
    Image.fromarray(im).save(f'{D}/assets/arena.png'); open(f'{D}/arenakusy.js','w').write("'use strict';\n/* výřezy z arena.png, dělá areny65.py */\nconst ARK="+json.dumps(pos,separators=(',',':'))+';\n'); print(im.shape); v=Image.new('RGB',(W*3,im.shape[0]*3),(96,110,120)); t=Image.fromarray(im).resize((W*3,im.shape[0]*3),0); v.paste(t,(0,0),t); v.save('t/kusy.png')
def ven():
    """šest budov 196 bodů širokých, čtyři roční období; v zimě sníh na všem, co míří nahoru"""
    A=[]; pos={}; Y=0
    for n in range(1,7):
        k=KL[n]; I=mc.rd(f'a{n}_ven'); al=~K.klic(I,k); al=ndi.binary_opening(al); lb,c=ndi.label(al); al=lb==(np.argmax(ndi.sum(al,lb,range(1,c+1)))+1); hol=ndi.binary_fill_holes(al)&~al; al=ndi.binary_erosion(al); ys,xs=np.where(al); I,al=I[ys.min():ys.max()+1,xs.min():xs.max()+1],al[ys.min():ys.max()+1,xs.min():xs.max()+1]; w=196; h=round(I.shape[0]*w/I.shape[1]); p,a=mc.zmens(I,al,w,h,.9); p=odbarvi(p,a,k)
        gm,sa={1:(.95,1.15),2:(1,1.12),3:(.80,1.2),4:(.86,1.2),5:(.82,1.2),6:(.82,1.2)}[n]; p=np.power(np.clip(p/255,0,1),gm)*255; L=p.mean(2,keepdims=True); p=L+(p-L)*sa; e=a&~ndi.binary_erosion(a); p[e]=p[e]*.35+np.array([26,18,30])*.65; b=mc.kvant(np.dstack([p,np.where(a,255,0)]).clip(0,255).astype(np.uint8),120); r=np.random.RandomState(n)
        T=[['#ffb0cc','#ffffff'],[],['#f0a030','#d85c28','#f8d050'],[]]; g=b[...,:3].astype(float).mean(2); H=lambda s:np.array([int(s[i:i+2],16) for i in(1,3,5)])
        # vodorovné hrany: světlý bod, nad kterým je výrazně tmavší (římsa, cimbuří, schod)
        up=np.zeros((h,w),bool); up[3:]=(g[3:]-g[1:-2]>34)&(g[3:]>g[2:-1]+6); hr=np.zeros_like(up); lab,c=ndi.label(up,np.array([[1,1,1],[1,1,1],[1,1,1]])); 
        for i,o in enumerate(ndi.find_objects(lab),1): hr[o]|=(lab[o]==i)&(o[1].stop-o[1].start>=5)
        for s in range(4):
            q=b.copy()
            if s==3:
                nn=ndi.gaussian_filter1d(2.6+np.interp(np.arange(w),np.arange(0,w+9,9),r.rand(w//9+2))*5,1.2); sn=np.zeros((h,w))
                for x in range(w):
                    yy=np.where(a[:,x])[0]
                    if not len(yy): continue
                    t=yy[0]; m=int(round(nn[x])); m=min(m,8); sn[t+1:t+1+m,x]=1; sn[t+m:t+1+m,x]=2
                sn[hr&(np.arange(h)[:,None]<h*.80)&a]=1; z=sn==1; q[z,:3]=H('#f2f7ff'); q[sn==2,:3]=H('#bcd2ec'); e=a&~ndi.binary_erosion(a); q[e,:3]=[34,26,40]
            elif T[s]:
                Yy,Xx=np.where(hr&(np.arange(h)[:,None]<h*.8)&ndi.binary_erosion(a,iterations=2))
                if len(Yy):
                    for j in r.randint(0,len(Yy),[12,0,20][s]): q[Yy[j],Xx[j]:Xx[j]+2,:3]=H(T[s][r.randint(len(T[s]))])
            A.append(q)
        pos[JM[n]]=[w,h]; print(JM[n],w,h)
    # každá aréna má svůj sloupec, období pod sebou
    MH=max(h for _,h in pos.values()); im=np.zeros((MH*4,196*6,4),np.uint8)
    for i in range(6):
        for s in range(4): q=A[i*4+s]; im[s*MH:s*MH+q.shape[0],i*196:i*196+196]=q
    Image.fromarray(im).save(f'{D}/assets/arenyven.png'); print('ARV',MH,json.dumps(pos)); v=Image.new('RGB',(196*6,MH*4),(104,164,88)); t=Image.fromarray(im); v.paste(t,(0,0),t); v.save('t/arv.png')
if __name__=='__main__':
    c=sys.argv[2:] or ['vnitrky','kusy','ven']
    if 'vnitrky' in c:
        for n in range(1,7): p=vnitrek(n); uloz(n,p); sit(n,p)
    if 'kusy' in c: kusy()
    if 'ven' in c: ven()
