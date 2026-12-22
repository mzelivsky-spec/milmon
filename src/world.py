import numpy as np, cv2, json
from scipy import ndimage as ndi
from PIL import Image
from objs import *
T=28; W,H=62,66
g=[['.']*W for _ in range(H)]
def R(x0,y0,x1,y1,c,only=None):
    for y in range(y0,y1+1):
        for x in range(x0,x1+1):
            if only is None or g[y][x] in only: g[y][x]=c
trees=[]
def tr(x0,y0,x1,y1):
    for y in range(y0,y1,2):
        for x in range(x0,x1,2):
            if all(g[y+b][x+a]=='.' for a in(0,1) for b in(0,1)):
                trees.append((x,y)); 
                for a in(0,1):
                    for b in(0,1): g[y+b][x+a]='T'
bl=[]; doors={}
def build(img,x,y,w,h,door=None,name=None):
    R(x,y,x+w-1,y+h-1,'B'); bl.append(dict(img=img,x=x,y=y,w=w,h=h))
    if door is not None: g[y+h-1][x+door]='D'; doors[f'{x+door},{y+h-1}']=name
# ---- roads
R(19,17,20,61,'#')
R(19,25,20,46,'.')                         # route has its own winding road
R(6,52,33,53,'#'); 
R(19,42,20,47,'#'); R(9,42,20,43,'#'); R(9,35,10,43,'#'); R(9,35,27,36,'#'); R(26,28,27,36,'#'); R(19,28,27,29,'#'); R(19,22,20,29,'#')
R(7,18,61,19,'#'); R(13,24,18,25,'#'); R(46,9,47,33,'#')
R(7,53,8,59,'#')
# ---- buildings
build('house',9,47,4,3,1,'home'); R(10,50,10,51,'#')
build('house2',26,47,4,3,1,'rival'); R(27,50,27,51,'#')
build('lab',9,56,7,3,1,'lab'); R(10,59,10,60,'#'); R(8,60,20,60,'#'); R(7,60,8,60,'#')
build('center',8,13,7,3,1,'center'); R(9,16,9,17,'#')
build('gym',25,12,7,3,1,'gym'); R(26,15,26,17,'#')
build('house',12,21,4,3,1,'house3'); R(13,20,13,20,'#') if False else None
# ---- water with island
R(25,56,35,62,'w'); R(29,58,31,60,'.'); R(24,56,24,57,'.')
R(51,24,57,30,'w')
# ---- tall grass
for r in [(12,38,18,40),(22,38,29,42),(12,31,17,33),(28,31,32,34),(20,31,24,33),(4,37,7,42),(22,24,31,26),(49,8,56,14),(39,8,44,15),(39,22,44,31),(49,21,56,22),(49,31,57,33)]: R(*r,'g','.')
for (x,y) in [(12,38),(18,40),(22,38),(29,42),(12,31),(17,33),(28,34),(32,31),(20,33),(4,42),(22,26),(31,24),(39,8),(44,15),(56,14),(49,14),(39,31),(44,22)]: g[y][x]='.'
# ---- ledges (jump south)
for x in list(range(11,19))+list(range(21,34)): 
    if g[41][x]=='.' and x<19: g[41][x]='L'
for x in range(11,26):
    if g[34][x] in '.g': g[34][x]='L'
for x in range(28,34):
    if g[30][x] in '.': g[30][x]='L'
for x in list(range(4,9)): 
    if g[34][x]=='.': g[34][x]='L'
# ---- fences, bushes, decor
def F(x0,y,x1):
    for x in range(x0,x1+1):
        if g[y][x]=='.': g[y][x]='f'
F(5,50,8); F(14,50,17); F(22,50,25); F(31,50,34); F(17,57,18); F(22,45,34); F(4,45,17)
F(21,21,24); F(33,16,36)
for x,y in [(13,49),(14,49),(30,49),(8,49),(16,58),(17,58),(24,55),(23,55),(15,15),(16,15),(24,14),(32,14),(7,15),(16,23),(11,23),(37,17),(37,20)]:
    if g[y][x]=='.': g[y][x]='b'
SIGNS={'21,48':'KVÍTKOV\nMěstečko, kde začínají legendy. A mizí pantofle.','16,59':'LABORATOŘ\nprofesorky Jasany. Prosíme, neklepejte na Milmony.','21,44':'CESTA 1\nNa sever: Hvozdín. V trávě žijí divocí Milmoni! Tráva za to nemůže.','21,20':'HVOZDÍN\nMěsto pod Hromovou plání. Deštník raději nechte doma.','24,16':'ARÉNA HVOZDÍN\nVedoucí: Aurelia','38,20':'HROMOVÁ PLÁŇ\nPozor, silní Milmoni! Slabé nervy odložte u cedule.','56,20':'CESTA 2\nNa východ: pobřeží a město Perlov','22,34':'TIP: Přes srázy se dá skákat dolů. Nahoru musíš oklikou. Stížnosti posílejte gravitaci.'}
SIGNS={k:v for k,v in SIGNS.items()}
for k in list(SIGNS):
    x,y=map(int,k.split(','))
    if g[y][x] not in '.fLg': print('sign clash',k,g[y][x])
    g[y][x]='S'
g[51][23]='M'   # season stone
# items
ITEMS={'28,43':['potion',2],'5,41':['ball',3],'32,33':['super',2],'43,9':['candy',3],'56,32':['super',3],'57,9':['hyper',2],'33,55':['ball',5],'30,25':['potion',2]}
for k in ITEMS:
    x,y=map(int,k.split(','))
    if g[y][x] not in '.g': print('item clash',k,g[y][x])
# ---- forest border & filling
tr(0,0,W,4); tr(0,64,W,66); tr(0,4,4,64); tr(58,4,62,64); 
tr(34,34,58,64) ; tr(36,54,58,64)
tr(4,4,8,12); tr(8,4,18,10); tr(22,4,38,10); tr(16,10,18,16) ;tr(32,10,36,16)
tr(4,26,18,30); tr(4,20,10,26); tr(10,24,12,26); tr(16,20,18,22); tr(32,22,38,46); tr(28,20,38,24)
tr(4,54,6,64); tr(22,62,36,64); tr(8,62,18,64)
tr(48,4,58,8); tr(38,4,46,8)
tr(28,42,34,44); tr(4,43,8,45); tr(18,4,22,12); tr(18,14,22,16)
import random; random.seed(5)
for _ in range(46):
    x,y=random.randrange(4,57),random.randrange(8,62)
    if g[y][x]=='.' and all(g[y+b][x+a] in '.' for a,b in((1,0),(-1,0),(0,1),(0,-1))): g[y][x]='F' if random.random()<.75 else 'n'
grid=[''.join(r) for r in g]
# =================== rendering
rs=np.random.RandomState(7)
def vnoise(h,w,c,seed):
    r=np.random.RandomState(seed).rand(h//c+3,w//c+3).astype(np.float32); return cv2.resize(r,None,fx=c,fy=c,interpolation=cv2.INTER_CUBIC)[:h,:w]*2-1
def sd(ch,margin,rough,seed):
    a=np.array([[c in ch for c in r] for r in grid],np.uint8); p=np.kron(a,np.ones((T,T),np.uint8)).astype(np.float32)
    p=cv2.GaussianBlur(p,(0,0),7); b=p>.5
    d=ndi.distance_transform_edt(b)-ndi.distance_transform_edt(~b)
    return d-margin+rough*(vnoise(*d.shape,5,seed)*.8+vnoise(*d.shape,9,seed+1)*.7)
PH,PW=H*T,W*T
SDP=sd('#D',3.0,1.7,3); SDW=sd('w',1.0,1.6,11)
PAL=[ # ground, dark fringe, tuft dark, tuft light, sand, sand2, sand3, water, water light, water dark, shadow
 dict(g=(153,196,123),f=(120,163,105),td=(116,164,100),tl=(176,212,124),s=(232,207,143),s2=(214,182,118),s3=(204,168,106),w=(82,160,214),wl=(150,208,238),wd=(58,126,186),sh=(106,149,103)),
 dict(g=(126,188,92),f=(88,150,74),td=(86,152,66),tl=(164,212,98),s=(238,212,136),s2=(220,186,108),s3=(206,166,92),w=(58,150,222),wl=(136,206,244),wd=(38,112,190),sh=(80,138,72)),
 dict(g=(226,172,88),f=(190,128,58),td=(196,132,54),tl=(244,204,116),s=(236,208,150),s2=(214,176,116),s3=(198,154,96),w=(84,142,190),wl=(148,192,220),wd=(60,108,158),sh=(178,124,62)),
 dict(g=(236,243,250),f=(196,214,232),td=(200,218,236),tl=(255,255,255),s=(214,212,216),s2=(190,190,202),s3=(172,174,190),w=(178,222,242),wl=(232,248,255),wd=(140,190,222),sh=(186,204,226))]
def recol(o,s,kind='leaf'):
    if s==0: return o
    h=hsv(o); hu,sa,va=h[...,0],h[...,1],h[...,2]; gm=(hu>28)&(hu<95)&(sa>30)
    if s==1: h[...,0]=np.where(gm,hu+3,hu); h[...,1]=np.where(gm,sa*1.12,sa); h[...,2]=np.where(gm,va*.93,va)
    if s==2:
        t={'leaf':-26,'gold':-20,'red':-36,'grass':-22}[kind] if kind in('leaf','gold','red','grass') else -24
        h[...,0]=np.where(gm,np.maximum(hu+t-np.clip((hu-40)*.45,0,40),4),hu); h[...,1]=np.where(gm,np.clip(sa*1.28,0,225),sa); h[...,2]=np.where(gm,np.clip(va*1.22+12,0,255),va)
    if s==3:
        h[...,0]=np.where(gm,98,hu); h[...,1]=np.where(gm,sa*.38,sa); h[...,2]=np.where(gm,np.clip(va*1.05+26,0,255),va)
    return unhsv(h,o)
def pink(o):
    h=hsv(o); gm=(h[...,0]>28)&(h[...,0]<95)&(h[...,1]>30); h[...,0]=np.where(gm,168+(h[...,0]-40)*.1,h[...,0]); h[...,1]=np.where(gm,h[...,1]*.62,h[...,1]); h[...,2]=np.where(gm,np.clip(h[...,2]*1.18+30,0,255),h[...,2]); return unhsv(h,o)
def snowtree(o):
    r=recol(o,3); h=hsv(o); lab=o[...,:3].astype(int).sum(2); yy=np.mgrid[0:o.shape[0],0:o.shape[1]][0]; a=o[...,3]>0
    mk=a&(lab>395)&(yy<58)|(a&(lab>330)&(yy<34)); r[...,:3][mk]=(248,252,255); mk2=a&~mk&(lab>300)&(yy<58); r[...,:3][mk2]=(206,224,242)
    return r
def ledge(s):
    c=m[36:62,139:195].copy(); 
    if s==3: pass
    return c
def ground(s):
    P=PAL[s]; o=np.zeros((PH,PW,3),np.uint8); o[:]=P['g']
    n=vnoise(PH,PW,40,21); n2=vnoise(PH,PW,7,22); lt=tuple(min(255,int(v*1.03)+1) for v in P['g']); o[(n+n2*.35)>.75]=lt
    def stamp(src,x,y,col=None):
        h,w=src.shape[:2]
        if x<0 or y<0 or x+w>PW or y+h>PH: return
        a=src[...,3]>0; d=o[y:y+h,x:x+w]; d[a]=src[a][:,:3] if col is None else col
    r=np.random.RandomState(4); td,tl=tuft(54,120,66,129,8),tuft(64,130,75,140,8)
    for y in range(H):
        for x in range(W):
            c=g[y][x]
            if c in '.FnSbg' and r.rand()<.42:
                d=r.rand()<.55; stamp(td if d else tl,x*T+r.randint(0,16),y*T+r.randint(2,18),P['td'] if d else P['tl'])
    # path
    d=SDP; o[(d>-2.2)&(d<=0)]=P['f']; o[(d>0)&(d<=2.4)]=P['s2']; o[d>2.4]=P['s']; o[(d>2.4)&(d<4.2)&(vnoise(PH,PW,4,31)>.1)]=P['s2']
    for y in range(H):
        for x in range(W):
            if g[y][x]=='#':
                for _ in range(2):
                    if r.rand()<.6:
                        a,b=x*T+r.randint(2,22),y*T+r.randint(3,24)
                        if d[b,a]>8:
                            for dx,dy in [(0,0),(1,0),(4,1),(5,1),(2,3),(3,3)][:r.randint(2,7)]: o[b+dy,a+dx]=P['s2']
    # water
    d=SDW; o[(d>-5)&(d<=-2.5)]=P['f']; o[(d>-2.5)&(d<=0)]=P['s3']; o[d>0]=P['wd']; o[d>2.2]=P['wl']; o[d>4]=P['w']
    if s==3:
        cr=np.abs(vnoise(PH,PW,22,51))<.035; o[(d>6)&cr]=P['wl']; o[(d>6)&(vnoise(PH,PW,30,52)>.45)]=(196,232,248)
    # ledges
    base=m[37:62,139:195].copy(); fr=m[33:41,139:195]
    for y in range(H):
        for x in range(W):
            if g[y][x]=='L':
                X,Y=x*T,y*T; off=(x%2)*28; c=base[:,off:off+28]; cc=c.copy()
                if s==3: cc=(cc*.55+np.array([120,130,150])*.45).astype(np.uint8)
                o[Y+3:Y+3+22,X:X+28]=cc[3:25]
                L=x>0 and g[y][x-1]=='L'; Rr=x<W-1 and g[y][x+1]=='L'
                for k in range(22):
                    cut=max(0,k-15)
                    if not L: o[Y+3+k,X:X+1+cut]=(P['g'] if cut else (92,60,50)); o[Y+3+k,X+cut:X+cut+2]=(92,60,50)
                    if not Rr: o[Y+3+k,X+27-cut:X+28]=(P['g'] if cut else (92,60,50)); o[Y+3+k,X+26-cut:X+28-cut]=(92,60,50)
                o[Y+25:Y+27,X:X+28]=P['sh']
                nn=[int(2+2.4*abs(np.sin((X+i)*.62))+1.6*abs(np.sin((X+i)*1.37))) for i in range(28)]
                for i in range(28):
                    o[Y:Y+3+nn[i],X+i]=P['g']; o[Y+2+nn[i]:Y+4+nn[i],X+i]=P['f']
    # soft shadows under trees / houses / decor
    def ell(cx,cy,rx,ry):
        yy,xx=np.ogrid[max(0,cy-ry):cy+ry+1,max(0,cx-rx):cx+rx+1]; q=((xx-cx)/rx)**2+((yy-cy)/ry)**2<=1; o[max(0,cy-ry):cy+ry+1,max(0,cx-rx):cx+rx+1][q[:PH,:PW]]=P['sh']
    for x,y in trees: 
        if (y+2)*T<PH: ell(x*T+27,(y+2)*T-8,22,8)
    for b in bl:
        X=b['x']*T; Y=(b['y']+b['h'])*T; wpx=196 if b['w']==7 else 100
        o[Y-4:Y+3,X+3:X+3+wpx]=P['sh']; o[Y-60:Y+1,X+wpx-6:X+wpx+3]=P['sh']
    fl=flower()
    for y in range(H):
        for x in range(W):
            c=g[y][x]
            if c in 'FfSbM': 
                if c=='S': ell(x*T+14,y*T+25,11,3)
                if c=='b': ell(x*T+14,y*T+25,13,3)
                if c=='M': ell(x*T+14,y*T+24,12,4)
                if c=='f': o[y*T+21:y*T+25,x*T:x*T+28]=P['sh']
            if c=='F' and s!=3:
                f2=fl.copy()
                if (x*7+y*3)%3==0 and s<2: f2[...,:3]=np.where((f2[...,:3].astype(int).sum(2)>560)[...,None],np.array([246,190,214],np.uint8) if s==0 else np.array([252,226,110],np.uint8),f2[...,:3])
                stamp(f2,x*T+7,y*T+10)
    return o
def objects():
    """atlas of everything that sorts with characters; 4 seasons in rows"""
    base=dict(tree=tree(),tree2=tree(),bush=bush(),fern=fern(),sign=sign(),tall=tall(),fence=fence_h(),house=house(),house2=rooftint(house(),52,.8,.92),lab=big(98,'flask',.85),center=big(0,'heart',1.0,1.08),gym=big(128,'star',.6,.92))
    names=list(base); pos={}; x=0; rowh=122
    for n in names: pos[n]=[x,0,base[n].shape[1],base[n].shape[0]]; x+=base[n].shape[1]+2
    A=np.zeros((rowh*4,x,4),np.uint8)
    for s in range(4):
        for n in names:
            o=base[n]
            if n in('tree','tree2'):
                o=snowtree(o) if s==3 else (pink(o) if (s==0 and n=='tree2') else recol(o,s,'red' if n=='tree2' else 'gold') if s==2 else recol(o,s))
            elif n in('bush','fern'): o=recol(o,s,'leaf')
            elif n=='tall': o=recol(o,s,'grass')
            elif n in('house','house2','lab','center','gym') and s==3: o=snowroof(o)
            h,w=o.shape[:2]; A[s*rowh:s*rowh+h,pos[n][0]:pos[n][0]+w]=o
    return A,pos,rowh
if __name__=='__main__':
    import os; os.makedirs('game/assets',exist_ok=True)
    A,pos,rowh=objects(); Image.fromarray(A).save('game/assets/objects.png')
    gs=[ground(s) for s in range(4)]
    for s in range(4): Image.fromarray(gs[s]).quantize(48,dither=0).save(f'game/assets/ground{s}.png')
    json.dump(dict(T=T,W=W,H=H,grid=grid,trees=trees,buildings=bl,doors=doors,signs=SIGNS,items=ITEMS,atlas=pos,rowh=rowh),open('game/world.json','w'),ensure_ascii=False)
    # preview
    def prev(s):
        im=Image.fromarray(gs[s]).convert('RGBA'); L=[]
        def sp(n): x,y,w,h=pos[n]; return Image.fromarray(A[s*rowh:s*rowh+h,x:x+w])
        for x,y in trees: L.append(((y+2)*T,sp('tree2' if (x*5+y*3)%7==0 else 'tree'),x*T+2,(y+2)*T-74-2))
        for b in bl: i=sp(b['img']); L.append(((b['y']+b['h'])*T,i,b['x']*T+3,(b['y']+b['h'])*T-i.height))
        for y in range(H):
            for x in range(W):
                c=g[y][x]; n={'b':'bush','n':'fern','S':'sign','g':'tall','f':'fence'}.get(c)
                if n: i=sp(n); L.append(((y+1)*T,i,x*T+(28-i.width)//2,(y+1)*T-i.height+(1 if n=='tall' else -2)))
        for _,i,x,y in sorted(L,key=lambda q:q[0]): im.alpha_composite(i,(max(0,x),max(0,y)))
        return im.convert('RGB')
    P=[prev(s) for s in range(4)]
    P[0].resize((PW*2//3,PH*2//3),Image.LANCZOS).save('map0.png')
    sh=Image.new('RGB',(980,980)); 
    for s in range(4): sh.paste(P[s].crop((390,1240,390+480,1240+480)),((s%2)*490,(s//2)*490))
    sh.save('map4.png'); print(PW,PH,os.listdir('game/assets'))
