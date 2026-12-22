"""Taya a Kimi podle Milanovy předlohy „Shiba Deities“ (6 podob) do pixel artu"""
import cv2, math, numpy as np, sys
from scipy import ndimage as ndi
from PIL import Image
import mons, mons3, mons4
im=cv2.imread('/mnt/user-data/uploads/578b7025-image.jpg'); lab=cv2.cvtColor(im.astype(np.float32)/255,cv2.COLOR_BGR2LAB); RGB=im[...,::-1]
def pz(o,s,L): return [(o[0]+x/s,o[1]+y/s) for x,y in L]
Z=lambda L: pz((1875,1190),3,L)
LEGS=[Z([(120,0),(125,85),(160,110),(163,185),(110,188),(75,210),(50,240),(33,285),(60,302),(85,285),(105,280),(115,318),(130,320),(165,292),(230,290),(285,262),(305,225),(325,180),(385,130),(465,90),(530,50),(480,0)]),
Z([(700,0),(700,100),(675,200),(640,262),(580,268),(555,310),(533,350),(533,388),(552,388),(585,365),(602,375),(608,412),(622,410),(650,375),(700,380),(715,413),(728,412),(748,378),(780,370),(790,320),(795,270),(830,220),(865,190),(850,170),(900,110),(935,75),(930,0)]),
Z([(935,20),(975,60),(975,110),(940,155),(880,165),(855,185),(870,215),(895,230),(900,250),(915,245),(925,232),(1000,232),(1020,210),(1035,160),(1070,110),(1115,70),(1140,0)]),
Z([(1170,0),(1200,30),(1345,65),(1375,110),(1380,195),(1340,205),(1320,250),(1318,295),(1335,300),(1350,285),(1375,285),(1382,320),(1395,322),(1415,285),(1455,285),(1472,315),(1488,315),(1500,270),(1520,260),(1515,220),(1500,180),(1500,110),(1525,30),(1520,0)])]
V=lambda L: pz((950,390),2,L); W_=lambda L: pz((1000,960),2.5,L); T=lambda L: pz((1860,300),2,L); X_=lambda L: pz((1860,850),2,L)
M={
'ta1':dict(b=(258,474,528,768),F=3.95,t=2.2),
'ta2':dict(b=(1004,410,1372,776),F=3.45,t=1.6,bl=V([(0,0),(290,48)]),seeds=V([(200,380),(480,300),(350,600),(470,620),(640,320)])+[(1270,712),(1270,725),(1266,738),(1262,746),(1045,595),(1048,592)]),
'ta3':dict(b=(1880,306,2456,782),F=3.5,t=1.5,bl=[(1800,300),(1951,416)],seeds=T([(325,100),(376,690),(376,715),(520,680),(534,660),(540,690),(505,645),(520,705),(665,665),(668,690)])+[(2196,640),(2205,652),(2188,642),(2252,606),(2255,622)]),
'ki1':dict(b=(232,1034,548,1316),F=3.85,t=2.0,seeds=[(344,1270),(344,1285),(350,1278),(442,1255),(442,1266),(446,1274),(430,1262),(410,1280)]),
'ki2':dict(b=(1012,972,1386,1326),F=3.35,t=2.0,seeds=W_([(680,310),(320,700),(500,690),(640,700)])),
'ki3':dict(b=(1886,858,2482,1330),F=3.45,t=2.0,gy=1231,bl=[(1800,800),(1907,972)],seeds=X_([(430,740),(430,725),(400,745),(818,706),(840,730),(650,745),(860,745),(220,240),(728,384),(740,380)])),
}
def mask(k):
    m=M[k]; x0,y0,x1,y1=m['b']; L=cv2.bilateralFilter(lab[y0:y1,x0:x1].astype(np.float32),5,5,2); h,w=L.shape[:2]; bgc=np.median(np.concatenate([L[:4].reshape(-1,3),L[:,:4].reshape(-1,3),L[:,-4:].reshape(-1,3)]),0)
    fm=np.zeros((h+2,w+2),np.uint8); t=m['t']; fl=4|cv2.FLOODFILL_MASK_ONLY|(255<<8); Lc=L.copy()
    S=[(x,0) for x in range(0,w,6)]+[(0,y) for y in range(0,h,6)]+[(w-1,y) for y in range(0,h,6)]+([(x,h-1) for x in range(0,w,6)] if 'gy' not in m else [])
    for x,y in S:
        if np.linalg.norm(L[y,x]-bgc)<16 and not fm[y+1,x+1]: cv2.floodFill(Lc,fm,(x,y),0,(t,)*3,(t,)*3,fl)
    for x,y in m.get('seeds',[]):
        x,y=int(x-x0),int(y-y0)
        if 0<=x<w and 0<=y<h and not fm[y+1,x+1]: cv2.floodFill(Lc,fm,(x,y),0,(t,)*3,(t,)*3,fl)
    bg=fm[1:-1,1:-1]>0
    # stín na zemi: tmavší pozadí se stejným odstínem
    Y,X=np.mgrid[0:h,0:w]; dL=bgc[0]-L[...,0]; dc=np.hypot(L[...,1]-bgc[1],L[...,2]-bgc[2]); sh=(dL>3)&(dL<30)&(dc<8.5)&(Y>h*.80) if k in('ta1','ta2','ki1','ki2') else np.zeros_like(bg)
    sh=ndi.binary_opening(sh,np.ones((3,3))); bg|=sh
    if 'bl' in m: (a,b),(c,d)=m['bl']; bg[(X+x0>=a)&(X+x0<c)&(Y+y0>=b)&(Y+y0<d)]=True
    fg=~bg
    if 'gy' in m:
        g=m['gy']-y0; q=np.zeros((h,w),np.uint8)
        for P in LEGS: cv2.fillPoly(q,[np.array([[round((x-x0)*16),round((y-y0)*16)] for x,y in P],np.int32)],1,shift=4)
        fg[g:]=q[g:]>0; fg[(X+x0>2386)&(Y+y0>1150)]=False
    fg=ndi.binary_opening(fg,np.ones((2,2))); lb,n=ndi.label(~fg); sz=ndi.sum(~fg,lb,range(1,n+1))
    for i,s in enumerate(sz,1):
        if s<40: fg[lb==i]=True
    if k in('ta2','ta3'):
        L0=lab[y0:y1,x0:x1]; bei=(np.abs(L0[...,1])<8)&(L0[...,2]>8)&(L0[...,2]<36)&(L0[...,0]>58)&(L0[...,0]<(82 if k=='ta3' else 72))
        for _ in range(4 if k=='ta3' else 2): fg&=~(mons3.border(fg)&bei)
    if k=='ta3': fg[(np.hypot(X+x0-2021,Y+y0-351)<47)&(Y+y0<388)&((np.abs(X+x0-2021)<20)|(Y+y0<366))]=False   # svatozář se kreslí ručně
    if k=='ta2': fg[(X+x0>1326)&(Y+y0>560)&(Y+y0<660)]=False
    if k=='ki3': L0=lab[y0:y1,x0:x1]; fg[(X+x0>2118)&(X+x0<2200)&(Y+y0>945)&(Y+y0<1022)&(L0[...,0]>57)&(np.hypot(L0[...,1],L0[...,2])<24)]=False; fg[(X+x0>2180)&(X+x0<2252)&(Y+y0>1030)&(Y+y0<1058)&(L0[...,0]>58)&(np.hypot(L0[...,1],L0[...,2])<26)]=False
    fg=ndi.binary_opening(fg,np.ones((2,2)))
    lb,n=ndi.label(fg,np.ones((3,3))); sz=ndi.sum(fg,lb,range(1,n+1)); keep=np.zeros_like(fg)
    for i,s in enumerate(sz,1):
        if s>m.get('mn',40): keep|=lb==i
    return keep
lab2=lab.copy()
q=np.zeros(lab.shape[:2],np.uint8); cv2.fillPoly(q,[np.array(X_([(372,160),(396,60),(560,10),(670,16),(660,60),(604,170),(592,262),(560,268),(500,240),(478,205),(466,184),(440,165),(410,155)]),np.int32)],1)
w_=(q>0)&(lab[...,0]>40)&(np.hypot(lab[...,1],lab[...,2])<24); RGB2=RGB.astype(np.float32).copy(); g_=lab[...,0][w_]; g_=np.clip((g_-46)/22,0,1)[:,None]   # druhé křídlo: ze stínu na skutečné, jen tmavší
RGB2[w_]=np.array([58,46,66])*(1-g_)+np.array([112,72,66])*g_; RGB2=RGB2.astype(np.uint8); lab2[w_]=cv2.cvtColor(RGB2[w_][None].astype(np.float32)/255,cv2.COLOR_RGB2LAB)[0]
ORG={}
hx=lambda c:tuple(int(c[i:i+2],16) for i in(1,3,5))+(255,)
# ruční dočištění pixelů: (x,y,řádky,barvy)
FIX={
'ta1':[(9,18,["W.","W."],dict(W='#ffffff')),(10,21,["b"],dict(b='#7a4c34')),(23,18,["W.","W."],dict(W='#ffffff')),(25,21,["b"],dict(b='#7a4c34')),(14,23,["gg"],dict(g='#7c6a6c'))],
'ta2':[(26,27,[".KKKK.","KWWKKK","KWKKKb","KKKKbK",".KKKK."],dict(K='#2c160e',W='#ffffff',b='#7a4c34')),(13,27,[".KKK.","KWKKK","KKKbK",".KKK."],dict(K='#2c160e',W='#ffffff',b='#7a4c34')),(17,34,["gg"],dict(g='#8c7470')),(14,38,["K..K.......K","K..K......KK",".KK.KKKKKK.."],dict(K='#4a2818'))],
'ta3':[(37,34,["..KKKK.K",".KKKKKK.","KKvVWK..",".KvvVK..","..KKK..."],dict(K='#3c1c34',v='#7a48b0',V='#b98cf0',W='#ffffff')),(25,34,[".KKK.","KKKKK",".WVvK",".KvvK","..KK."],dict(K='#3c1c34',v='#7a48b0',V='#b98cf0',W='#ffffff')),(28,47,["KKKKKKKK"],dict(K='#5c3040')),(36,45,[".KK","KK."],dict(K='#5c3040')),(28,43,["ll"],dict(l='#b088a0'))],
'ki1':[(22,17,[".....KK",".KKKKK.","KKWKKK.","KWKKrK.","KKKrrK.",".KKKK.."],dict(K='#3c1608',W='#ffffff',r='#a8602c')),(9,17,["KK....",".KKKK.",".KWKKK",".KKKrK",".KKrKK","..KKK."],dict(K='#3c1608',W='#ffffff',r='#a8602c'))],
'ki2':[(25,26,[".oy","oyo"],dict(o='#ff9020',y='#ffe470')),(11,26,["y","o"],dict(o='#ff9020',y='#ffe470')),(13,34,["gg"],dict(g='#786468'))],
'ki3':[(29,45,["..oo.","orYYo","rYWYr",".rrr."],dict(o='#ff8a30',r='#e82c14',Y='#ffd050',W='#fff8d8')),(15,46,["oYo","rWY",".rr"],dict(o='#ff8a30',r='#e82c14',Y='#ffd050',W='#fff8d8')),(23,61,["WW","WW",".W",".W"],dict(W='#fff4e0')),(17,62,["W","W"],dict(W='#fff4e0')),(28,64,["W","W"],dict(W='#fff4e0'))],
}
def polish(k,o):
    if k=='ta2': r=o[38:43,14:28]; r[(r[...,:3].sum(-1)<430)&(r[...,3]>0)]=hx('#fff0cc')
    for x,y,R,C in FIX.get(k,[]):
        for j,r in enumerate(R):
            for i,c in enumerate(r):
                if c!='.': o[y+j,x+i]=hx(C[c])
    if k=='ta3':
        q=np.linalg.norm(o[...,:3].astype(int)-(170,124,66),axis=2)<26; q&=o[...,3]>0; yy,xx=np.where(q)
        for y,x in zip(yy,xx):
            if 48<y<84 and x<66: o[y,x]=hx('#b06c1c') if (x*2+y)%4==0 else hx('#ffd868') if (x*2+y)%4==1 else hx('#eeb23c')
        # svatozář: slunce nad hlavou
        cx,cy=38,10; up=4; P=np.zeros((o.shape[0]+up,o.shape[1],4),np.uint8); P[up:]=o; o=P; cy+=up
        for y in range(cy-17,cy+18):
            for x in range(cx-17,cx+18):
                d=np.hypot(x-cx,(y-cy)); 
                if 4.7<=d<6.9: c='#fff2b0' if (y-cy)+(x-cx)*.4<-1.5 else '#f6c84c'
                elif 3.9<=d<4.7 or 6.9<=d<7.7: c='#c4842c'
                else: continue
                if o[y,x,3]==0 or y<cy+9: o[y,x]=hx(c)
        for a in range(8):
            t=a*math.pi/4+math.pi/8*0
            for r_ in range(9,11 if a%2 else 13):
                x,y=round(cx+math.cos(t)*r_),round(cy+math.sin(t)*r_)
                if 0<=y and (o[y,x,3]==0): o[y,x]=hx('#ffe27a' if r_<11 else '#e0a840')
        ys=np.where(o[...,3].any(1))[0]; o=o[ys.min():]
    return o
def go(k,F=None,ncol=72):
    m=M[k]; pol=F is None; F=F or m['F']; mons3.lab=lab2; mons3.RGB=RGB2; mons3.M[k]=m; q=mask(k); mons3.mask=lambda mm,kk:q; mons4.M[k]=dict(m,g=0 if k[0]=='k' else 1); ys,xs=np.where(q); ORG[k]=(xs.min()+m['b'][0],ys.min()+m['b'][1],F)
    r=mons3.extract(k,F,ncol); o=mons4.fin(k,r.copy()); a=r[...,3]>0; yy,xx=np.where(a); r=r[yy.min():yy.max()+1,xx.min():xx.max()+1]
    if r.shape!=o.shape: print('posun',k,r.shape,o.shape); return o
    lb,n=ndi.label(o[...,3]>0,np.ones((3,3))); sz=ndi.sum(o[...,3]>0,lb,range(1,n+1))
    for i,s_ in enumerate(sz,1):
        if s_<22: p=lb==i; o[p,:3]=np.clip(r[p,:3]*1.12+14,0,255)
    return polish(k,o) if pol else o
if __name__=='__main__' and len(sys.argv)<2:
    for k in M:
        x0,y0,x1,y1=M[k]['b']; q=mask(k); o=RGB[y0:y1,x0:x1].copy(); o[~q]=(90,200,90); Image.fromarray(o).resize(((x1-x0)*2,(y1-y0)*2)).save(f't/m_{k}.png'); print(k,q.mean())
    ims=[Image.open(f't/m_{k}.png') for k in M]; I=Image.new('RGB',(2000,1900),(90,200,90)); x=y=0
    for i,q in enumerate(ims):
        q=q.resize((q.width*2//3*(1),q.height*2//3)); 
        if i==3: x=0;y=650
        I.paste(q,(x,y)); x+=q.width+10
    I.crop((0,0,x,1300)).save('t/mk.png'); print(I.size)

if __name__=='__main__' and len(sys.argv)>1:
    S=4; o=[go(k) for k in M]; print({k:q.shape for k,q in zip(M,o)}); w=[max(o[i].shape[1],o[i+3].shape[1])+6 for i in range(3)]; h=[max(q.shape[0] for q in o[:3])+6,max(q.shape[0] for q in o[3:])+6]
    I=Image.new('RGBA',(sum(w)*S,sum(h)*S),(168,208,140,255))
    for i,q in enumerate(o): p=Image.fromarray(q); p=p.resize((p.width*S,p.height*S),0); I.alpha_composite(p,(sum(w[:i%3])*S+8,(sum(h[:i//3+1])-3)*S-p.height))
    I.convert('RGB').save('t/m5.png')
