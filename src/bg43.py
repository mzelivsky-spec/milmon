"""pozadí soubojů 15 (měsíční jezero) a 16 (nad hvězdami), měsíční studánka do Kvítkova a tři ikony předmětů"""
import numpy as np, math, json
from PIL import Image,ImageDraw
from scipy import ndimage as ndi
W,H=240,160; yy,xx=np.mgrid[:H,:W].astype(float); hx=lambda s:np.array([int(s[i:i+2],16) for i in(1,3,5)],float)
B4=np.array([[0,8,2,10],[12,4,14,6],[3,11,1,9],[15,7,13,5]])/16.-.47; DI=np.tile(B4,(40,60))
def grad(t,cols,n=None,di=.8):
    C=np.array([hx(c) for c in cols]); m=len(C)-1; v=np.clip(t,0,1)*m
    if n: v=np.round(v*n/m+DI*di)*m/n
    v=np.clip(v,0,m); i=np.minimum(v.astype(int),m-1); f=(v-i)[...,None]; return C[i]*(1-f)+C[i+1]*f
def noise(seed,sy,sx,h=H,w=W): n=ndi.gaussian_filter(np.random.RandomState(seed).rand(h,w),(sy,sx),mode='wrap'); return (n-n.min())/(n.max()-n.min())
def ell(cx,cy,rx,ry): return ((xx-cx)/rx)**2+((yy-cy)/ry)**2
def moonlake():
    o=grad(yy/66,['#0a0e30','#141c50','#24386c','#3c6090','#6498b0'],16); rn=np.random.RandomState(3); st=(rn.rand(H,W)<.010)&(yy<48); o[st]=hx('#dfe9ff'); st=(rn.rand(H,W)<.0025)&(yy<44); o[st]=hx('#fff4c0')
    d=np.hypot(xx-112,yy-29)
    for R,a in((58,.08),(46,.10),(36,.16),(30,.26)): o=np.where((d+DI*5<R)[...,None],o*(1-a)+hx('#cfe6ff')*a,o)
    mo=grad(np.clip((xx-94)/40+(yy-10)/90+noise(5,3,3)*.35-.2,0,1),['#ffffff','#f6fbff','#dceafc','#b8cdec','#98b0dc'],8,.5); o[d<23]=mo[d<23]
    for x,y,r in((104,22,4),(119,36,5),(121,20,2.6),(100,37,3),(111,30,2)): q=np.hypot(xx-x,yy-y); k=(q<r)&(d<22); o[k]=hx('#b4c8ea'); k=(q<r)&(np.hypot(xx-x-1,yy-y-1)<r-.6)&(d<22); o[k]=hx('#cddcf4')
    n=noise(8,2.2,16)
    for y0,t,c in((20,.62,'#4c6c9c'),(38,.60,'#6c94b4'),(50,.62,'#88b4c4')): k=(n+DI*.06>t)&(np.abs(yy-y0)<6); o[k]=o[k]*.45+hx(c)*.55
    # hory a les v dálce
    r=noise(11,.1,9,1,W)[0]; r2=noise(12,.1,5,1,W)[0]
    for hgt,c,c2 in((61-15*r-6*r2,'#243c68','#34548a'),(64-7*r2-3*r[::-1],'#16284e','#1e3862')): k=(yy>hgt)&(yy<68); o[k]=hx(c); e=k&(yy<hgt+1.6); o[e]=hx(c2)
    for x in range(0,W,5): t=58+int(4*r2[(x*3)%W])+(x*7%5); 
    for x in range(-2,W,6):
        h_=7+(x*37%6)
        for j in range(h_): w=j*.42; k=(np.abs(xx-x)<=w)&(np.abs(yy-(67-h_+j))<.6); o[k]=hx('#0e1c3c')
    # voda s odleskem měsíce
    k=yy>=67; wt=grad((yy-67)/93,['#3c6c94','#28507c','#1a3864','#12284e','#0c1c3c'],14); o[k]=wt[k]; w=noise(21,.7,9)
    for y in range(68,H):
        a=(y-68)/92; half=5+a*30+5*math.sin(y*1.3)+3*math.sin(y*.47); l=(np.abs(xx[y]-112)<half*(.45+w[y]*1.1)); br=.80-.42*a; o[y][l&(w[y]>.42)]=o[y][l&(w[y]>.42)]*(1-br)+hx('#e8f6ff')*br
        s=(w[y]>.70); o[y][s]=o[y][s]*.7+hx('#7cb4d4')*.3; s=(w[y]<.27); o[y][s]*=.84
    # kamenný kruh soupeře a břeh hráče
    def stone(cx,cy,rx,ry,seed):
        nonlocal o; e=ell(cx,cy,rx,ry); sh=ell(cx,cy+4,rx+2,ry+2); o[(sh<1)]=o[(sh<1)]*.45; k=ell(cx,cy+3,rx,ry)<1; o[k]=hx('#1c2a48'); k=e<1; o[k]=grad((yy-cy+ry)/(2*ry)*.7+noise(seed,1.4,2.4)*.5-.1,['#a4bcd4','#7c98b8','#5c7898','#445c80','#324668'],7)[k]; k=(e<1)&(e>.86); o[k]=hx('#b8d0e4')*.8
        for q in(.62,.36): k=np.abs(np.sqrt(e)-q)<.030; o[k]=hx('#7cf0e0')*.85
        for i in range(12):
            a=i*math.pi/6; x,y=cx+rx*.74*math.cos(a),cy+ry*.74*math.sin(a); k=(np.abs(xx-x)<1.4)&(np.abs(yy-y)<.9); o[k]=hx('#c8fff4')
    stone(180,69,55,11,31)
    g=noise(41,1.2,2.2); k=(ell(34,176,122,72)<1)|(ell(56,122,62,16)<1); o[k]=grad((yy-104)/60+g*.35-.15,['#2c6c5c','#1c4c4c','#143a40','#0c2430'],8)[k]; e=k&~np.roll(k,1,0); o[e]=hx('#58b494'); o[np.roll(e,1,0)&k]=hx('#3c8c78')
    rn=np.random.RandomState(9)
    for i in range(70):
        x,y=rn.randint(0,150),rn.randint(112,158)
        if k[y,x]: o[y-rn.randint(1,4):y+1,x]=hx('#4ca888') if i%3 else hx('#2c7464')
    for x,y in((12,121),(30,150),(92,132),(118,146),(70,154),(6,142),(104,121)): 
        if k[y,x]: [o.__setitem__((y+b,x+a),hx('#c8f8ff')) for a,b in((1,0),(-1,0),(0,1),(0,-1))]; o[y,x]=255; o[y+2:y+5,x]=hx('#3c8c78')
    k=ell(56,118,50,10)<1; o[k]=o[k]*.80+hx('#a8fff0')*.07; k=np.abs(np.sqrt(ell(56,118,50,10))-.97)<.018; o[k]=hx('#6cd8c0')
    m=noise(51,2,22); k=(m+DI*.12>.66)&(yy>60)&(yy<104); o[k]=o[k]*.72+hx('#cfe8f4')*.28; return o
def stars():
    a=(xx*.62+yy*1.05); nb=noise(61,9,12); nb2=noise(62,4,6); band=np.exp(-((a-112)/34)**2)*(.35+.95*nb)
    o=grad(yy/110,['#080420','#140a3c','#24125c','#3c1c7c','#5a2c98'],14); c1=grad(np.clip(band*1.1,0,1),['#24125c','#5a2ca0','#b044b8','#f078c0','#ffd0e8'],12); t=np.clip(band*1.5-.25,0,1)[...,None]; o=o*(1-t)+c1*t
    c2=grad(np.clip(nb2*1.1-.1,0,1),['#101850','#2048a0','#3c8cd8','#90e0ff'],9); t=(np.clip((nb2-.52)*2.4,0,1)*np.exp(-((a-70)/40)**2)*.75)[...,None]; o=o*(1-t)+c2*t
    rn=np.random.RandomState(6)
    for p,c in((.022,'#b8a8f0'),(.010,'#ffffff'),(.003,'#fff0a8')): o[rn.rand(H,W)<p]=hx(c)
    for i in range(16): x,y=rn.randint(4,236),rn.randint(4,72); [o.__setitem__((y+b,x+q),hx('#e8e0ff')*.9) for q,b in((1,0),(-1,0),(0,1),(0,-1))]; o[y,x]=255
    # planeta s prstencem a souhvězdí
    d=np.hypot(xx-38,yy-30); pl=grad(np.clip((xx-26+yy-18)/38,0,1)+np.sin(yy*.9+xx*.12)*.07,['#ffe8c8','#f8b088','#d86c88','#8c3c80','#401c58'],9); o[d<15]=pl[d<15]; q=np.abs(np.sqrt(((xx-38)/28)**2+((yy-30-(xx-38)*-.22)/5.4)**2)-1)<.085; k=q&~((d<15)&(yy<30-(xx-38)*.22)); o[k]=hx('#ffe0a8'); 
    im=Image.fromarray(np.clip(o,0,255).astype(np.uint8)); dr=ImageDraw.Draw(im); P=[(92,14),(108,30),(128,24),(143,40),(164,31),(181,14),(143,40),(138,57)]
    for u,v in zip(P,P[1:]): dr.line((*u,*v),fill=(150,150,226))
    o=np.array(im).astype(float)
    for x,y in P: k=np.abs(xx-x)+np.abs(yy-y)<2.4; o[k]=hx('#fff4c8')
    # skleněná podlaha s mřížkou, odráží hvězdy
    f=yy>=76; dp=(yy-72)/88; fl=grad(1-dp*.9+noise(71,2,7)*.2,['#1c0c48','#2c1868','#48288c','#6c44b0','#9c78d8'],12); r_=o[np.clip(152-yy,0,H-1).astype(int),xx.astype(int)]; o[f]=(fl*.74+r_*.26)[f]; u=(xx-120)/np.maximum(.08,dp); 
    k=f&(np.abs((u/46)%1-.5)>.5-.020/np.maximum(.10,dp)); o[k]=o[k]*.62+hx('#a890ff')*.38
    for i in range(1,11): y=int(76+84*(i/11)**1.9); o[y]=o[y]*.62+hx('#a890ff')*.38
    o[76]=hx('#e8c8ff'); o[77]=hx('#a878e8')
    for cx,cy,rx,ry in((180,69,55,11),(56,119,54,11)):
        e=np.sqrt(ell(cx,cy,rx,ry)); k=e<1; o[k]=o[k]*.5+hx('#2c1470')*.5; 
        for q,c,w in((1,'#fff0b0',.035),(.78,'#ff98e0',.026),(.5,'#80d8ff',.030)): k=np.abs(e-q)<w; o[k]=hx(c)
        for i in range(16): a_=i*math.pi/8; x,y=cx+rx*.89*math.cos(a_),cy+ry*.89*math.sin(a_); k=(np.abs(xx-x)<1.1)&(np.abs(yy-y)<.8); o[k]=255
    return o
def quant(o,n=64): im=Image.fromarray(np.clip(o,0,255).astype(np.uint8)); return im.quantize(n,method=Image.Quantize.MEDIANCUT,dither=0).convert('RGB')
b=Image.open('game_v42/assets/battle.png').convert('RGB'); N=Image.new('RGB',(240*17,160)); N.paste(b,(0,0)); N.paste(quant(moonlake()),(3600,0)); N.paste(quant(stars()),(3840,0)); N.save('game/assets/battle.png')
N.crop((3600,0,4080,160)).resize((1440,480),0).save('t/bg43.png')
# ---- ikony: úlomek hvězdy, měsíční střep, světelná stopa
def poly(P,cols,size=24):
    S=8; im=Image.new('RGBA',(size*S,size*S)); d=ImageDraw.Draw(im)
    for p,c in zip(P,cols): d.polygon([(x*S,y*S) for x,y in p],fill=tuple(hx(c).astype(int))+(255,))
    a=np.array(im.resize((size,size),Image.BOX)).astype(float); m=a[...,3]>110; o=np.zeros((size,size,4),np.uint8); q=np.array(im)[S//2::S,S//2::S]; o[m]=q[m]; k=m&(o[...,3]==0); o[k,:3]=a[k,:3]; o[m,3]=255; return o
def outl(o,c): m=o[...,3]>0; e=ndi.binary_dilation(m)&~m; o=o.copy(); o[e]=tuple(hx(c).astype(int))+(255,); return o
def ic_star():
    P=[(12+(9.4 if i%2==0 else 3.9)*math.sin(i*math.pi/5+.2),12.4-(9.4 if i%2==0 else 3.9)*math.cos(i*math.pi/5+.2)) for i in range(10)]; c=(12,12.4); L=[]; C=[]
    for i in range(10): L.append([c,P[i],P[(i+1)%10]]); C.append(['#fff8d0','#ffd8f4','#ffa8e8','#c878f0','#8c9cff','#80d0ff','#b0ecff','#e8fbff','#ffffff','#fff0b0'][i])
    o=outl(poly(L,C),'#3c2478'); o[11:14,11:14]=(255,255,255,255); o[4,18]=o[19,4]=(255,240,170,255); return o
def ic_moon():
    yy_,xx_=np.mgrid[:24,:24]; d=np.hypot(xx_-11.5,yy_-12); d2=np.hypot(xx_-16.4,yy_-9.4); m=(d<9)&(d2>7.2); o=np.zeros((24,24,4),np.uint8); t=(xx_-3+yy_-3)/30.; C=[hx(c) for c in('#ffffff','#e4f2ff','#b4d4f8','#7ca4e0','#4c70bc')]; 
    for i in range(24):
        for j in range(24):
            if m[i,j]: o[i,j]=tuple(C[min(4,int(max(0,t[i,j])*6))].astype(int))+(255,)
    o=outl(o,'#1c2c60'); 
    for y,x in((8,6),(15,7),(18,12)): o[y:y+2,x:x+2]=(124,164,224,255)
    for y,x in((5,18),(12,20),(17,18)): o[y,x-1:x+2]=(120,240,220,255); o[y-1:y+2,x]=(120,240,220,255); o[y,x]=(255,255,255,255)
    return o
def ic_stopa():
    yy_,xx_=np.mgrid[:24,:24]; o=np.zeros((24,24,4),np.uint8)
    for cx,cy,rx,ry in((12,15,5.4,4.6),(5.4,9.6,2.3,3),(10,5.8,2.3,3.1),(15.4,6,2.3,3.1),(19,10.6,2.2,2.9)):
        e=((xx_-cx)/rx)**2+((yy_-cy)/ry)**2; k=e<1; o[k]=(150,170,255,255); k=((xx_-cx+.5)/rx)**2+((yy_-cy+.7)/ry)**2<.62; o[k]=(214,226,255,255); k=((xx_-cx+.8)/rx)**2+((yy_-cy+1)/ry)**2<.2; o[k]=(255,255,255,255)
    return outl(o,'#38307c')
I=Image.open('game_v42/assets/items.png').convert('RGBA'); A=np.array(I); ks=json.load(open('src/items.json'))
for i,c in enumerate((ic_star(),ic_moon(),ic_stopa())): j=67+i; A[j//10*24:j//10*24+24,j%10*24:j%10*24+24]=c
Image.fromarray(A).save('game/assets/items.png'); V=Image.new('RGB',(72*8,24*8),(120,150,120)); [V.paste(Image.fromarray(c).resize((192,192),0),(i*192,0),Image.fromarray(c).resize((192,192),0)) for i,c in enumerate((ic_star(),ic_moon(),ic_stopa()))]; V.save('t/ic43.png')
