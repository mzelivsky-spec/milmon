"""Čtvrté podoby podle druhé Milanovy předlohy: Tayanova (hůl, měsíční kruh) a Kimigeddon (zbroj, sekera, řetěz)"""
import cv2, math, numpy as np, sys
from scipy import ndimage as ndi
from PIL import Image
import mons, mons3, mons4
im=cv2.imread('/mnt/user-data/uploads/d7d0adc5-image.jpg'); im=cv2.resize(im,None,fx=2,fy=2,interpolation=cv2.INTER_CUBIC); lab=cv2.cvtColor(im.astype(np.float32)/255,cv2.COLOR_BGR2LAB); RGB=im[...,::-1].copy()
# souřadnice výřezů v17 (4x, počátek 890,10) a v18 (3.892x, počátek 880,400) -> zvětšený obrázek 2x
T=lambda x,y:(2*(890+x/4),2*(10+y/4)); K=lambda x,y:(2*(880+x/3.892),2*(400+y/3.892))
BT=(1806,40,2494,696); BK=(1772,806,2482,1498)
def flood(box,seeds,t,bil=(7,7,3)):
    x0,y0,x1,y1=box; L=cv2.bilateralFilter(lab[y0:y1,x0:x1].astype(np.float32),*bil); h,w=L.shape[:2]; fm=np.zeros((h+2,w+2),np.uint8); Lc=L.copy(); fl=4|cv2.FLOODFILL_MASK_ONLY|(255<<8)
    for x,y in seeds:
        x,y=int(x-x0),int(y-y0)
        if 0<=x<w and 0<=y<h and not fm[y+1,x+1]: cv2.floodFill(Lc,fm,(x,y),0,(t,)*3,(t,)*3,fl)
    return fm[1:-1,1:-1]>0
def show(box,q,path):
    x0,y0,x1,y1=box; o=RGB[y0:y1,x0:x1].copy(); o[~q]=(90,200,90); Image.fromarray(o).save(path)
def keepbig(fg,mn):
    lb,n=ndi.label(fg,np.ones((3,3))); sz=ndi.sum(fg,lb,range(1,n+1)); return np.isin(lb,[i for i,s in enumerate(sz,1) if s>mn])
MOON=[(460,185),(727,112),(994,185),(1188,363),(1262,630),(190,630),(260,895)]
def mask_t():
    x0,y0,x1,y1=BT; L=cv2.bilateralFilter(lab[y0:y1,x0:x1].astype(np.float32),7,8,3); h,w=L.shape[:2]; Y,X=np.mgrid[0:h,0:w]; X=X+x0; Y=Y+y0
    v=(Y/2-10)*4; l,a,b=L[...,0],L[...,1],L[...,2]
    th=np.interp(v,(0,560,900,1000,1330),(50,54,58,63,68)); fg=(l>th)|((b>2)&(l>34))|((a>24)&(b>-6)&(l>30))
    return fg,X,Y,v,L
def poly(shape,box,P,f):
    q=np.zeros(shape,np.uint8); cv2.fillPoly(q,[np.array([[round((f(*p)[0]-box[0])*16),round((f(*p)[1]-box[1])*16)] for p in P],np.int32)],1,shift=4); return q>0
def fillholes(fg,mx):
    lb,n=ndi.label(~fg); sz=ndi.sum(~fg,lb,range(1,n+1)); return fg|np.isin(lb,[i for i,s in enumerate(sz,1) if s<mx])
def mask_taya():
    fg,X,Y,v,L=mask_t(); u=(X/2-890)*4; l=L[...,0]
    st=np.hypot(u-328,v-328); fg&=~((st<178)&(v<470)&(l<(64)))&~((st>=100)&(st<190)&(v<420)&(l<74))          # záře kolem hvězdy na holi
    for x,y in MOON: fg&=~(np.hypot(u-x,v-y)<66)
    fg=fillholes(fg,700); el=cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(5,5)); o=cv2.morphologyEx(fg.astype(np.uint8),cv2.MORPH_OPEN,el)>0
    fg=fg&ndi.binary_dilation(o,iterations=2); ring=(np.hypot(u-727,v-635)>395)&(v<900)&(u>200)&(st>150)&~((u>930)&(v>540))&~((u<190)|(u>1290)); fg&=~ring
    fg[(u>870)&(u<990)&(v>590)&(v<705)&(l<70)]=False; fg[(u>1125)&(u<1205)&(v>580)&(v<690)]=False; fg[(u>1228)&(u<1285)&(v>560)&(v<818)]=False
    fg[(st<205)&(v<395)]=False; fg[(u>240)&(u<460)&(v>=380)&(v<505)]=False                         # hlavici hole kreslím ručně
    return keepbig(fillholes(fg,500),150)
ROCK=[[(145,575),(235,515),(300,535),(383,590),(330,640),(270,662),(170,620)],[(1150,590),(1215,525),(1290,515),(1350,535),(1387,575),(1340,625),(1250,655),(1170,625)],[(310,182),(345,185),(440,235),(487,310),(487,383),(435,378),(340,335),(305,240)],[(1220,168),(1222,240),(1190,300),(1120,375),(1040,378),(1035,310),(1060,250),(1120,185)],[(757,28),(800,70),(828,140),(815,200),(765,258),(715,215),(692,160),(700,85)]]
def mask_kimi():
    s=[(BK[0]+i,BK[1]+2) for i in range(0,700,9)]+[(BK[0]+2,BK[1]+i) for i in range(0,690,9)]+[(BK[2]-3,BK[1]+i) for i in range(0,690,9)]+[(BK[0]+i,BK[3]-3) for i in range(0,700,9)]
    s+=[K(*p) for p in [(600,250),(500,320),(400,450),(420,560),(330,700),(430,650),(950,330),(1000,240),(1080,450),(1150,560),(1180,700),(620,300),(672,1150),(830,1150),(830,1085),(400,1050),(300,1000),(520,760),(930,780),(1150,820),(1060,1050),(1100,1180),(440,1010),(420,1120)]]
    fg=~flood(BK,s,1.6); h,w=fg.shape; Y,X=np.mgrid[0:h,0:w]; u=((X+BK[0])/2-880)*3.892; v=((Y+BK[1])/2-400)*3.892; L=lab[BK[1]:BK[3],BK[0]:BK[2]]
    for P in ROCK: fg|=poly(fg.shape,BK,P,K)
    fg[(u<88)&(v>370)&(v<690)]=False
    for x,y in((447,125),(1378,230),(5,655),(42,260),(120,25)): fg[(np.abs(u-x)<16)&(np.abs(v-y)<16)]=False
    fg[(u>1225)&(v>1030)&(v<1235)&(L[...,2]<20)]=False; fg[(v>1352)]=False
    fg=ndi.binary_opening(fg,np.ones((3,3))); return keepbig(fillholes(fg,60),120)
ORG={}
def pixel(k,box,fg,F,ncol,g):
    m=dict(b=box,F=F); mons3.lab=lab; mons3.RGB=RGB; mons3.M[k]=m; mons3.mask=lambda a,b:fg; mons4.M[k]=dict(m,g=g); ys,xs=np.where(fg); ORG[k]=(xs.min()+box[0],ys.min()+box[1],F)
    r=mons3.extract(k,F,ncol); a=r[...,3]>0; yy,xx=np.where(a); ORG[k]=(ORG[k][0]+xx.min()*F,ORG[k][1]+yy.min()*F,F); return mons4.fin(k,r)
hx=lambda c:tuple(int(c[i:i+2],16) for i in(1,3,5))+(255,)
def art(I,x,y,rows,C):
    for j,r in enumerate(rows):
        for i,c in enumerate(r):
            if c in C and 0<=y+j<I.shape[0] and 0<=x+i<I.shape[1]: I[y+j,x+i]=hx(C[c])
GC=dict(K='#6a3e10',y='#ecb63c',Y='#ffe07a',W='#fffbe0',d='#b4781c')
def moongate(I,cx,cy,k=1.,pal=None):
    """noční obloha, dvojitý kruh a sedm měsíčních fází; k = zvětšení"""
    H,W=I.shape[:2]; Y,X=np.mgrid[0:H,0:W]; r=np.hypot(X-cx,Y-cy)/k; put=lambda q,c: I.__setitem__(q,hx(c)); rn=np.random.RandomState(11)
    n=cv2.GaussianBlur(rn.rand(H,W).astype(np.float32),(0,0),7*k); n=(n-n.min())/(n.max()-n.min()); g=(Y-cy)/(57*k)*.34+.40+(n-.5)*.62+((X+Y)%2)*.085; D=r<58.4
    put(D,'#0e0a30'); D=r<57.4; put(D,'#1c1850'); put(D&(g>.34),'#262468'); put(D&(g>.54),'#3a2c84'); put(D&(g>.74),'#5a3c9c'); put(D&(g>.95),'#8452b0'); put(D&(r>47.5),'#221a56'); put(D&(r>47.5)&(g>.60),'#36246c')
    for _ in range(70):
        a,d=rn.uniform(0,6.283),57*math.sqrt(rn.rand())*k; I[int(cy+d*math.sin(a)),int(cx+d*math.cos(a))]=hx(('#ffffff','#fff0b8','#c8ccff','#a898e8')[rn.randint(4)])
    for r0,w,c in((56.4,.75,'#f8e4a0'),(52.2,.55,'#c8a45c'),(47.6,.75,'#f4d888'),(44.0,.55,'#c49c50')): put(np.abs(r-r0)<w/k**.5*(1 if k<=1 else 1),c)
    # souhvězdí a čtyřcípé hvězdy
    P=lambda u,v:(round(cx+(u-727)*.1068*k),round(cy+(v-635)*.1068*k))
    for a,b in(((907,342),(980,360)),((980,360),(930,398)),((930,398),(995,440))): cv2.line(I,P(*a),P(*b),(140,132,208,255),1)
    for u,v,s_ in((533,340,2),(475,390,1),(570,420,1),(432,500,1),(450,590,2),(725,275,2),(907,342,1),(980,360,2),(930,398,1),(1045,455,3),(880,520,1),(365,690,1),(1090,650,1),(350,800,2)):
        x,y=P(u,v)
        for q in range(-s_,s_+1):
            for i,j in((q,0),(0,q)):
                if 0<=y+j<H and 0<=x+i<W: I[y+j,x+i]=hx('#ffffff' if abs(q)<s_ else '#f0d890')
    for i,(u,v) in enumerate(MOON):
        x,y=P(u,v); rr=np.hypot(X-x,Y-y)/k; put(rr<6.9,'#0e0a30'); put(rr<6.1,'#fce8a4'); put(rr<5.0,'#241c58'); full=i==1; lit=rr<(4.6 if not full else 5.2); side=-1 if u>727 else 1
        put(lit&((np.hypot(X-x+side*2.6*k,Y-y)/k>4.0) if not full else lit),'#ffe38c'); put(lit&((np.hypot(X-x+side*3.6*k,Y-y-1)/k>5.2) if not full else (X-x+Y-y>1.5*k)),'#f0c05c')
        a=math.atan2(v-635,u-727); dx,dy=round(cx+45.8*k*math.cos(a)),round(cy+45.8*k*math.sin(a)); art(I,dx-1,dy-2,[".y.",".Y.","YWY",".Y.",".y."],GC)
def staff(I,x,y,tip,hand=None,keep=None):
    """hvězdná hůl: x,y střed hvězdy, tip = spodní konec"""
    x0,y0=x+3.2,y+20; n=int(tip[1]-y0); 
    for j in range(n+1):
        xx=x0+(tip[0]-x0)*j/n; yy=int(y0+j)
        if hand and hand[0]<=yy<=hand[1]: continue
        c=round(xx); art(I,c-2,yy,[("KYyK" if j%9 not in(0,1) else "KyyK")],dict(GC,y='#d89c30'))
    for t in(.05,.12,.93): art(I,round(x0+(tip[0]-x0)*t)-3,round(y0+n*t),[".KKKK.","KYYyyK",".KKKK."],GC)
    art(I,round(tip[0])-2,round(tip[1])-1,["KYyK","KYyK",".KK."],GC)
    art(I,x-5,y+11,[".KKK.....KKK.","KYyyK...KyyYK","KyKYyK.KyyKyK",".KKKYyKyyKKK.","....KYyyK....","...KYYYyyK...","....KYyyK...."],GC)
    Y_,X_=np.mgrid[0:I.shape[0],0:I.shape[1]]; r=np.hypot(X_-x,Y_-y); I[(r>=8.4)&(r<11.6)]=hx('#6a3e10'); I[(r>=9.3)&(r<10.7)]=hx('#f0bc44'); I[(r>=9.3)&(r<10.7)&(X_+Y_<x+y-4)]=hx('#ffe88c')
    for a,L,w in((0,15,2.7),(90,17,2.9),(180,15,2.7),(270,13,2.7),(45,8,2.2),(135,8,2.2),(225,8,2.2),(315,8,2.2)):
        t=math.radians(a-7); ux,uy=math.cos(t),-math.sin(t); p=(X_-x)*ux+(Y_-y)*uy; q=np.abs(-(X_-x)*uy+(Y_-y)*ux); ww=w*(1-p/L); m=(p>-1)&(p<L)&(q<ww+.75); I[m]=hx('#ffd45c'); I[(p>-1)&(p<L*.86)&(q<ww-.1)]=hx('#fff3a8'); I[(p>-1)&(p<L*.55)&(q<ww-.9)]=hx('#ffffff')
def tayanova():
    F=4.76; o=pixel('tn',BT,mask_taya(),F,76,1); ax,ay,_=ORG['tn']; Q=lambda u,v:((T(u,v)[0]-ax)/F,(T(u,v)[1]-ay)/F); px,py=12,24; I=np.zeros((o.shape[0]+py+4,o.shape[1]+2*px,4),np.uint8)
    cx,cy=Q(727,635); moongate(I,round(cx)+px,round(cy)+py,4.68/F); a=o[...,3]>0; I[py:py+o.shape[0],px:px+o.shape[1]][a]=o[a]
    x,y=Q(328,328); tx,ty=Q(514,1196); staff(I,round(x)+px,round(y)+py,(tx+px,ty+py),(round(Q(0,636)[1])+py,round(Q(0,706)[1])+py)); ys,xs=np.where(I[...,3]>0); I=I[ys.min():ys.max()+1,xs.min():xs.max()+1]
    # obličej: oči s odleskem, čumák, úsměv, květinové znamení
    C=dict(K='#3a1a10',W='#ffffff',b='#8a4a2c',h='#a08078',c='#fff4dc',f='#fff8e0',g='#ffe6a8')
    C['m']='#7c4632'; C['l']='#ffe0a8'; art(I,61,46,["ccccccccc"]*3+[".cccccc."],C); art(I,60,40,["K...","KWK.",".KbK"],C); art(I,67,40,["..KKK","KKWK.",".KbK."],C); art(I,61,44,[".KKK","KhKK",".KK."],C); art(I,61,47,["m........m","mm......m.","..mmmmmm.."],C); art(I,64,35,["..f..","f.g.f",".f.f."],C); return I
def kimigeddon():
    o=pixel('kg',BK,mask_kimi(),5.02,76,0); C=dict(K='#180608',R='#d8200c',o='#ff7a1c',Y='#ffd040',W='#fffbe0',B='#f6cc90',M='#3a0a0c',r='#e85030',q='#a82014',h='#9a8a90',n='#120a10')
    art(o,57,42,["KK....","KRKK..","KRYoKK",".KoRRK","..KKK."],C); art(o,65,42,[".....KKK","...KKoRK",".KRoYWRK",".KKRooK.","...KKK.."],C); art(o,58,40,["B...","BBB.","..BB"],C); art(o,65,40,["...BB",".BBB.","BB..."],C); art(o,59,47,[".nnnn.","nhhnnn","nnnnn."],C)
    art(o,60,47,["..........KK",".........KWK","........KWMK",".KKKKKKKWMWK",".KWWKWWWMqWK",".KWMMWMMqqWK",".KMMqqqqqMK.",".KMqrrrrqWK.",".KWqrrrqWK..",".KWWMqMWWK..","..KWWWWWK...","...KKKKK...."],dict(C,W='#fff6e0')); return o
if __name__=='__main__':
    o=[tayanova(),kimigeddon()]; print([q.shape for q in o])
    for q,n in zip(o,('tay4','kim4')): Image.fromarray(q).save(f'out/{n}.png')
    S=6; I=Image.new('RGBA',(sum(q.shape[1] for q in o)*S+30,max(q.shape[0] for q in o)*S+10),(168,208,140,255)); x=5
    for q in o: p=Image.fromarray(q).resize((q.shape[1]*S,q.shape[0]*S),0); I.alpha_composite(p,(x,I.height-p.height-5)); x+=p.width+15
    I.convert('RGB').save('t/n6.png')
