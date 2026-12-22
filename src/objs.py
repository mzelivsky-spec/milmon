import numpy as np, cv2
from scipy import ndimage as ndi
from PIL import Image
m=np.load('mapn.npy').astype(np.uint8)
G=np.array([153,196,123])
def rgba(x0,y0,x1,y1,mask=None):
    c=m[y0:y1,x0:x1]; a=np.full(c.shape[:2],255,np.uint8) if mask is None else (mask*255).astype(np.uint8)
    return np.dstack([c,a])
def dist(c,col): return np.linalg.norm(c.astype(float)-np.array(col),axis=2)
def largest(b):
    l,n=ndi.label(b,np.ones((3,3))); s=ndi.sum(b,l,range(1,n+1)); return l==np.argmax(s)+1
def quant(o,k=28):
    a=o[...,3]>0; px=o[a][:,:3].astype(np.float32)
    k=min(k,len(np.unique(px,axis=0))); cv2.setRNGSeed(2)
    _,l,c=cv2.kmeans(px,k,None,(3,30,.5),2,cv2.KMEANS_PP_CENTERS); o=o.copy(); o[a,:3]=c[l.ravel()].round().astype(np.uint8); return o
def hsv(o): return cv2.cvtColor(o[...,:3],cv2.COLOR_RGB2HSV).astype(np.float32)
def unhsv(h,o):
    r=o.copy(); h[...,0]%=180; r[...,:3]=cv2.cvtColor(h.clip(0,255).astype(np.uint8),cv2.COLOR_HSV2RGB); r[o[...,3]==0]=0; return r
# tree ---------------------------------------------------------------
def tree():
    c=m[72:146,0:53].copy(); R,Gc,B=[c[...,i].astype(int) for i in range(3)]; yy,xx=np.mgrid[0:c.shape[0],0:c.shape[1]]
    lum=c.mean(2)
    crown=((Gc>R+4)&(Gc>B))|(lum<58); crown&=(dist(c,G)>20)&(dist(c,(106,149,103))>16)&(dist(c,(125,170,110))>12)
    crown&=yy<59
    # silhouette envelope measured from the reference
    env={3:(23,29),6:(20,32),10:(17,36),14:(13,40),18:(10,43),22:(10,44),26:(7,46),30:(6,48),34:(3,49),38:(2,51),42:(0,52),46:(0,52),50:(2,51),54:(6,46),58:(12,41)}
    ks=sorted(env); l=np.interp(yy[:,0],ks,[env[k][0]-1 for k in ks]); r=np.interp(yy[:,0],ks,[env[k][1]+1 for k in ks])
    crown&=(xx>=l[:,None])&(xx<=r[:,None])&(yy>=2)
    crown=ndi.binary_fill_holes(largest(ndi.binary_closing(crown,np.ones((2,2)))))
    trunk=((R>Gc+2)|(lum<62))&(yy>=54)&(yy<70)&(xx>13)&(xx<40); trunk=largest(trunk)
    a=(crown|trunk); return quant(np.dstack([c,(a*255).astype(np.uint8)]),22)
def bush():
    c=m[174:201,370:399]; mk=(dist(c,G)>22)&(dist(c,(120,160,110))>14); return quant(np.dstack([c,(ndi.binary_fill_holes(largest(mk))*255).astype(np.uint8)]),20)
def fern():
    c=m[65:93,141:165]; mk=(dist(c,G)>24); return quant(np.dstack([c,(largest(mk)*255).astype(np.uint8)]),14)
def sign():
    c=m[233:266,110:137]; mk=(dist(c,G)>24)&(dist(c,(106,149,103))>18)
    yy,xx=np.mgrid[0:33,0:27]; mk&=~((xx>25)&(yy>3)); mk=ndi.binary_fill_holes(largest(ndi.binary_opening(mk))); return quant(np.dstack([c,(mk*255).astype(np.uint8)]),14)
def flower():
    c=m[0:10,166:180]; mk=dist(c,G)>16; return np.dstack([c,(largest(mk)*255).astype(np.uint8)])
def tuft(x0,y0,x1,y1,t=11):
    c=m[y0:y1,x0:x1]; mk=dist(c,G)>t; return np.dstack([c,(mk*255).astype(np.uint8)])
def fence_h():
    p=rgba(18,187,27,212); r=rgba(28,187,33,212); o=np.concatenate([p,r,p,r],1)
    mk=(dist(o[...,:3],G)>26)&(dist(o[...,:3],(108,156,102))>20); o[...,3]=mk*255; return quant(o,14)
def fence_v():
    o=rgba(97,200,106,228); return quant(o,12)
def post():
    o=rgba(97,187,106,214); mk=(dist(o[...,:3],G)>26); o[...,3]=mk*255; return quant(o,12)
def tall():
    c=m[139:174,340:368].copy(); mk=(dist(c,G)>30)&(dist(c,(120,163,108))>16); mk=ndi.binary_closing(mk)
    lum=c.astype(int).sum(2); yy=np.mgrid[0:35,0:28][0]; mk&=~((yy<7)&(lum<330))&~(yy<5)
    o=np.dstack([c,(mk*255).astype(np.uint8)])
    return quant(o,10)
# house ----------------------------------------------------------------
def house(window_only=False):
    W,H=101,120; o=np.zeros((H,W,4),np.uint8); ox,oy=400,107
    src=m[124:226,400:480]; o[124-oy:226-oy,:80]=np.dstack([src,np.full(src.shape[:2],255,np.uint8)])
    top=lambda x: 133-(x-400)*.5 if x<=448 else 109+(x-448)*.5
    bot=lambda x: 185-(x-400)*.58 if x<=448 else 157+(x-448)*.58
    # right wall columns: mirrored window half, wall, pillar
    def put(x,sx,y0,y1,f=1.):
        for y in range(y0,y1): o[y-oy,x-ox]=[*(m[y,sx]*f).astype(np.uint8),255]
    for x in range(457,488): 
        for y in range(214,226): o[y-oy,x-ox,:3]=m[y,413+(x-413)%8]
    for x in range(480,487): put(x,947-x,179,226) if x<487 else None
    for x in range(480,488):
        for y in range(214,226): o[y-oy,x-ox]=[*m[y,413+(x-413)%8],255]
    for x in range(487,496): put(x,405+(495-x),179,226)
    # roof right part, continued with the existing dark-red texture
    for x in range(480,501):
        for y in range(120,192):
            if y<=bot(x)+4 and y>=124: 
                sx=x-24; sy=y-14
                if sy>=125 and sy<bot(sx): c=m[sy,sx]
                else: c=m[min(max(sy+15,125),170),sx]
                o[y-oy,x-ox]=[*c,255]
    # upper roof hidden behind the minimap: repeat tile texture
    P=15
    for x in range(400,501):
        for y in range(123,106,-1):
            if y>=top(x): o[y-oy,x-ox]=o[y+P-oy,x-ox] if o[y+P-oy,x-ox,3] else [160,60,50,255]
    # trims
    dk=np.array([92,30,34]); rim=np.array([140,52,46])
    for x in range(400,501):
        t=int(round(top(x))); 
        for y in range(107,t): o[y-oy,x-ox]=0
        o[t-oy,x-ox]=[*dk,255]
        if x>=478:
            b=int(round(bot(x)))
            for k in range(0,4): o[b+k-oy,x-ox]=[*(rim if k<3 else dk),255]
            for y in range(b+4,192): 
                if x>=496: o[y-oy,x-ox]=0
    for y in range(int(top(400)),189):
        o[y-oy,0]=[*dk,255]
        if o[y-oy,100,3]: o[y-oy,100]=[*dk,255]
    # left ground beside pillar
    for y in range(107,226):
        for x in range(400,405):
            if y>bot(x)+3: o[y-oy,x-ox]=0
        for x in range(496,501):
            if y>bot(x)+3: o[y-oy,x-ox]=0
    o[225-oy]=0; o=o[:118]
    if window_only:
        # replace door by wall + second window
        for x in range(422,457):
            for y in range(187,226): 
                if y-oy<118: o[y-oy,x-ox,:3]=m[y,413+(x-413)%8]
        for k,x in enumerate(range(426,453)):
            for y in range(191,212): o[y-oy,x-ox,:3]=o[y-oy,461+k-ox,:3]
    return quant(o,34)
def rooftint(o,dh,ks=1.,kv=1.):
    h=hsv(o); yy,xx=np.mgrid[0:o.shape[0],0:o.shape[1]]; mk=((h[...,0]<9)|(h[...,0]>170))&(h[...,1]>105)|((abs(xx-48)<5)&(yy<51)&(h[...,0]<16)&(h[...,1]>90)); mk&=yy<84
    h[...,0][mk]+=dh; h[...,1][mk]*=ks; h[...,2][mk]*=kv; return unhsv(h,o)
def emblem(kind):
    S={'heart':["..11111111111111..",".1222222222222221.","122222222222222221","122233222233322221","122333322333332221","122333333333332221","122333333333332221","122233333333322221","122223333333222221","122222333332222221","122222233322222221","122222223222222221",".1222222222222221.","..11111111111111.."],
       'flask':["..11111111111111..",".1222222222222221.","122222444442222221","122222242422222221","122222242422222221","122222242422222221","122222433342222221","122224333334222221","122243333333422221","122433533333342221","122433333533342221","122244444444422221",".1222222222222221.","..11111111111111.."],
       'star':["..11111111111111..",".1222222222222221.","122222223222222221","122222223222222221","122222233322222221","122333333333332221","122233333333322221","122223333333222221","122223333333222221","122233322333222221","122233222233222221","122222222222222221",".1222222222222221.","..11111111111111.."]}[kind]
    pal={'heart':{'1':(70,50,60),'2':(252,250,240),'3':(230,70,90)},'flask':{'1':(40,56,84),'2':(240,248,252),'3':(80,200,190),'4':(60,80,110),'5':(230,255,250)},'star':{'1':(60,40,80),'2':(252,246,230),'3':(240,176,40)}}[kind]
    o=np.zeros((len(S),18,4),np.uint8)
    for y,r in enumerate(S):
        for x,c in enumerate(r):
            if c in pal: o[y,x]=[*pal[c],255]
    return o
def over(dst,src,x,y):
    h,w=src.shape[:2]; y0,x0=max(0,-y),max(0,-x); h=min(h,dst.shape[0]-y); w=min(w,dst.shape[1]-x)
    s=src[y0:h,x0:w]; d=dst[y+y0:y+h,x+x0:x+w]; a=s[...,3]>0; d[a]=s[a]
def big(dh,kind,ks=1.,kv=1.):
    a=rooftint(house(),dh,ks,kv); b=rooftint(house(True),dh,ks,kv); o=np.zeros((118,196,4),np.uint8); over(o,b,95,0); over(o,a,0,0)
    e=emblem(kind); over(o,e,48-9,26); over(o,e,95+48-9,26); return o
def snowroof(o):
    o=o.copy(); a=o[...,3]>0; h=hsv(o)
    for x in range(o.shape[1]):
        ys=np.where(a[:,x])[0]
        if len(ys)==0: continue
        t=ys[0]; n=16+int(3*np.sin(x*.55)+2*np.sin(x*.23+1))
        for y in range(t+1,min(t+n,o.shape[0])): o[y,x,:3]=(244,250,255) if y<t+n-3 else (196,216,236)
    return o
if __name__=='__main__':
    items=[tree(),bush(),fern(),sign(),flower(),tall(),fence_h(),fence_v(),post(),tuft(54,120,66,129,8),tuft(64,130,75,140,8),house(),house(True),rooftint(house(),95),big(98,'flask',.9)]
    S=4; im=Image.new('RGBA',(1500,1050),(153,196,123,255)); x=y=8; rh=0
    for o in items:
        p=Image.fromarray(o); p=p.resize((p.width*S,p.height*S),0)
        if x+p.width>1490: x=8;y+=rh+10;rh=0
        im.alpha_composite(p,(x,y)); x+=p.width+12; rh=max(rh,p.height)
    im.convert('RGB').save('v5.png')
