import numpy as np, cv2, json, sys
from PIL import Image, ImageDraw, ImageFont
from fontTools.ttLib import TTFont
from epx import epx
from objs import hsv, unhsv, quant
import mons, clean
S='/home/claude/mpw_src/'; O='game/assets/'
meta={}
# ---- monsters: fronts, icons, followers
SP=[('s1','s'),('s2','s'),('s3','s'),('e1','e'),('e2','e'),('e3','e'),('f1','f'),('f2','f'),('f3','f')]
sprites=[]; small=[]
for i,(k,_) in enumerate(SP):
    sprites.append(clean.clean(k,mons.extract(k,mons.M[k],F={'1':3.4,'2':3.05,'3':2.7}[k[1]],ncol=30)))
    small.append(clean.clean(k,mons.extract(k,mons.M[k],F={'1':7.6,'2':7.6,'3':8.4}[k[1]],ncol=16)))
def trim(o): 
    ys,xs=np.where(o[...,3]>0); return o[ys.min():ys.max()+1,xs.min():xs.max()+1]
WILD=[4,5,10,11,16,6]   # Capybo Plumfinch Nebulap Voltasp Thornbeetle Frostelle
backs=[clean.clean(k,mons.extract(k,mons.M[k],F={'1':2.35,'2':2.3,'3':2.12}[k[1]],ncol=32))[:,::-1] for k,_ in SP]; backs=[b_[:int(b_.shape[0]*.93)] for b_ in backs]
for n in WILD:
    f=np.array(Image.open(f'{S}sprites/sprite{n}.png').convert('RGBA')); a,b=f[:96,:96],f[:96,96:192]
    sprites.append(trim(epx(a))); backs.append(trim(epx(b)))
    small.append(trim(np.array(Image.open(f'{S}menu sprites/menusprite{n}.png').convert('RGBA'))))
CW=184; CH=136
A=np.zeros((CH*2,CW*len(sprites),4),np.uint8); I=np.zeros((48,56*len(sprites),4),np.uint8); info=[]
for i,o in enumerate(sprites):
    h,w=o.shape[:2]; h=min(h,CH); o=o[-h:]
    A[CH-h:CH,i*CW+(CW-w)//2:i*CW+(CW-w)//2+w]=o
    bk=backs[i] if backs[i] is not None else o[:,::-1]
    bh,bw=bk.shape[:2]; bk=bk[:min(bh,CH)]; bh=bk.shape[0]; A[CH*2-bh:CH*2,i*CW+(CW-bw)//2:i*CW+(CW-bw)//2+bw]=bk
    s=small[i]; sh,sw=s.shape[:2]; I[48-sh:48,i*56+(56-sw)//2:i*56+(56-sw)//2+sw]=s
    info.append([w,h,bw,bh,sw,sh])
Image.fromarray(A).save(O+'mons.png'); Image.fromarray(I).save(O+'icons.png'); meta['mons']=info
print(info)
# ---- characters 64x64 cells: rows=dir(down,right?...) as in pack
C=np.zeros((256,2560//1,4),np.uint8)
def coat(a): # professor: white lab coat
    h=hsv(a); yy=np.mgrid[0:a.shape[0],0:a.shape[1]][0]%32; m=(a[...,3]>0)&(yy>19)&(yy<28)&(h[...,1]>60)&(h[...,2]>70)&~((h[...,0]>4)&(h[...,0]<18)); h[...,1][m]*=.12; h[...,2][m]=np.clip(h[...,2][m]*1.1+95,0,250); return unhsv(h,a)
P=[]
for i in range(10): P.append(np.array(Image.open(f'{S}character overworld/ow{i+1}.png').convert('RGBA'))[:128,:128])
P[2]=coat(P[2])
for i,a in enumerate(P): C[:256,i*256:i*256+256]=epx(a)
Image.fromarray(C).save(O+'chars.png')
# ---- fx
FX=np.zeros((7*192,768,4),np.uint8)
for i in range(7): FX[i*192:i*192+192]=epx(np.array(Image.open(f'{S}attack effects/attack{i+1}.png').convert('RGBA'))[:96,:384])
Image.fromarray(FX).save(O+'fx.png')
# ---- battle background rebuilt from the reference scene (240x160 native, drawn 2x)
b=np.array(Image.open('battlen.png')).astype(np.int32); H0=116
bg=np.zeros((160,240,3),np.int32)
top=b[:48,120:240].copy()
for x in range(36,82):      # hide creature behind the hills
    top[30:48,x]=top[30:48,34-(x-36)%14]
for y in range(14,48):      # sparkle clean-up
    for x in range(0,40):
        nb=np.median(top[y,max(0,x-9):x+10],axis=0)
        if abs(top[y,x]-nb).sum()>70: top[y,x]=nb
bg[:48,120:]=top; bg[:48,:120]=top[:,::-1]
stops=[(48,(172,214,124)),(58,(168,212,122)),(70,(178,220,130)),(84,(160,208,120)),(100,(150,202,118)),(116,(136,192,112)),(160,(116,172,100))]
rng=np.random.RandomState(3)
def rowcol(y): return np.array([np.interp(y,[q[0] for q in stops],[q[1][k] for q in stops]) for k in range(3)])
for y in range(48,160):
    yb=48+(y-48)//7*7; c=rowcol(yb); c2=rowcol(yb+7)
    for x in range(240):
        f=(y-yb)/7; wob=np.sin(x*.043+yb)+np.sin(x*.017-yb*.3)
        bg[y,x]=c2 if ((x+y)%2==0 and f>.55+wob*.12) or f>.9 else c
bg=bg.clip(0,255).astype(np.uint8)
def plat(bg,cx,cy,rx,ry,s):
    col={0:((116,190,120),(86,160,104),(196,170,96),(110,110,60)),1:((96,172,84),(66,140,70),(206,178,96),(90,100,50)),2:((222,160,80),(190,124,60),(150,104,60),(110,70,40)),3:((232,242,250),(200,220,238),(160,184,210),(110,134,164)),4:((90,110,170),(66,84,140),(200,180,110),(40,48,84))}[s]
    for y in range(cy-ry-4,cy+ry+3):
        for x in range(cx-rx-2,cx+rx+3):
            if not(0<=x<240 and 0<=y<160): continue
            q=((x-cx)/rx)**2+((y-cy)/ry)**2; q2=((x-cx)/(rx+1.5))**2+((y-cy-1)/(ry+1.6))**2
            if q<=1: bg[y,x]=col[0] if ((x-cx)/(rx*.72))**2+((y-cy-1)/(ry*.6))**2>1 else col[1]
            elif q2<=1: bg[y,x]=col[2]
    if s!=4:
        for k in range(26):      # grass blades on the rim
            a=k/26*2*np.pi+.1; x=int(cx+np.cos(a)*rx*.97); y=int(cy+np.sin(a)*ry*.95); h=2+k%3
            for j in range(h):
                for dx in(-1,1):
                    X,Y=x+dx*j//2,y-j
                    if 0<=X<240 and 0<=Y<160: bg[Y,X]=col[3] if j==h-1 else col[0]
def season(bg,s):
    o=np.dstack([bg,np.full(bg.shape[:2],255,np.uint8)]); h=hsv(o); g=(h[...,0]>30)&(h[...,0]<88)&(h[...,1]>25)
    if s==1: h[...,1]=np.where(g,np.clip(h[...,1]*1.18,0,255),h[...,1]); h[...,2]=np.where(g,h[...,2]*.95,h[...,2])
    if s==2: h[...,0]=np.where(g,np.clip(22-(h[...,0]-40)*.18,6,24),h[...,0]); h[...,1]=np.where(g,np.clip(h[...,1]*1.15,0,200),h[...,1]); h[...,2]=np.where(g,np.clip(h[...,2]*1.05,0,250),h[...,2])
    if s==3: h[...,1]=np.where(g,h[...,1]*.16,h[...,1]*.8); h[...,0]=np.where(g,104,h[...,0]); h[...,2]=np.where(g,np.clip(h[...,2]*.7+88,0,255),h[...,2])
    return unhsv(h,o)[...,:3]
BG=np.zeros((160,240*5,3),np.uint8)
for s in range(4): q=season(bg,s).copy(); plat(q,182,66,48,11,s); plat(q,58,114,58,12,s); BG[:,s*240:s*240+240]=q
ar=np.zeros((160,240,3),np.uint8)
for y in range(160):
    for x in range(240):
        if y<44: ar[y,x]=(38,46,84) if (x//24)%2 else (46,56,98)
        else:
            t=(y-44)/116; ar[y,x]=np.array([70,86,140])*(1-t*.25) if ((int((x-120)/(1+t*2.2)/14)+int(((y-44)**.72)/3))%2) else np.array([84,102,160])*(1-t*.2)
    if y in(43,44): ar[y]=(210,176,90)
for x in range(12,240,48): ar[8:43,x:x+6]=(98,112,164); ar[8:43,x+4:x+6]=(70,82,130); ar[4:9,x-2:x+8]=(210,176,90)
plat(ar,182,66,48,11,4); plat(ar,58,114,58,12,4); BG[:,960:]=ar
Image.fromarray(BG).quantize(200,dither=0).save(O+'battle.png')
Image.fromarray(BG).resize((1200,160)).save('v9.png')
# ---- Milball (own design): 4 kinds x 8 rotations, 24px
def ball(top,band=(44,48,72)):
    n=24; o=np.zeros((n,n,4),np.uint8)
    for y in range(n):
        for x in range(n):
            dx,dy=x-11.5,y-11.5; r=np.hypot(dx,dy)
            if r>10.6: continue
            if r>9.5: c=(34,36,56)
            else:
                l=-(dx*.5+dy*.72)/9.5; T_=np.array(top); f=1.3 if l>.62 else 1.08 if l>.2 else .92 if l>-.25 else .74 if l>-.65 else .6; c=(T_*f).clip(0,255)
                rg=dy-1.2+(dx*dx)*-.035+2.6
                if abs(rg)<1.5: c=(248,206,96) if l>-.15 else (190,132,44)
                elif abs(rg)<2.4: c=T_*.45
                if abs(dx)+abs(dy-.5)<6.4: c=(60,40,40)
                if abs(dx)+abs(dy-.5)<5.2: c=(252,214,110) if dx+dy<1 else (206,148,50)
                if abs(dx)+abs(dy-.5)<2.6: c=(255,250,226)
                if -6<dx<-3 and -7.5<dy<-4.5: c=(T_*.3+178).clip(0,255)
            o[y,x]=[*np.array(c,int),255]
    return o
kinds=[(38,176,160),(56,110,214),(236,120,160),(128,84,196)]
K=np.zeros((24*4,24*8,4),np.uint8)
for i,t in enumerate(kinds):
    B=Image.fromarray(ball(t)).resize((192,192),0)
    for r in range(8): K[i*24:i*24+24,r*24:r*24+24]=np.array(B.rotate(-45*r,Image.NEAREST).resize((24,24),Image.NEAREST))
Image.fromarray(K).save(O+'balls.png')
# ---- bitmap fonts
CHARS=''.join(chr(c) for c in range(33,127))+'ěščřžýáíéúůďťňóĚŠČŘŽÝÁÍÉÚŮĎŤŇÓäöüÄÖÜ×…„“–·°'
def font(n,size,name):
    fa,fb=ImageFont.truetype(f'fonts/{n}.ttf',size),ImageFont.truetype(f'fonts/{n}-ext.ttf',size); ca=TTFont(f'fonts/{n}.ttf').getBestCmap()
    gl={}; x=1; H=size+10; im=Image.new('L',(4096,H),0); d=ImageDraw.Draw(im); d.fontmode='1'
    for c in CHARS:
        f=fa if ord(c) in ca else fb; bb=f.getbbox(c); w=bb[2]-min(0,bb[0])+1; q=Image.new('1',(w+4,H)); e=ImageDraw.Draw(q); e.fontmode='1'; e.text((2,4),c,fill=1,font=f)
        im.paste(q.convert('L'),(x,0)); gl[c]=[x,w+4,round(f.getlength(c))]; x+=w+5
    im=im.crop((0,0,x,H)); a=np.array(im); Image.fromarray(np.dstack([np.full_like(a,255)]*3+[a])).save(O+name+'.png'); meta[name]=dict(h=H,g=gl,sp=round(fa.getlength(' ')))
font('jersey-10',20,'font'); font('jersey-15',15,'fonts')
json.dump(meta,open('game/meta.json','w'),ensure_ascii=False)
