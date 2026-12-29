"""8.4: vyřízne z obrázků místností nábytek, aby se ve 3D mohl postavit, a domaluje pod ním čistou podlahu a stěnu.
   python3 dum84.py [místnost …]  →  gem/m3/m3_<místnost>.png (nahoře čistá podlaha a stěna, dole mapa kusů) a src/m3kusy.js; náhled /tmp/k_<místnost>.png
   Kus = K(pata, tvary…, volby). Tvar: (x0,y0,x1,y1) obdélník, ('e',cx,cy,rx,ry) elipsa, [(x,y),…] mnohoúhelník.
   Volby: v = výška, ve které stojí, h = do jaké hloubky od kraje se smí odloupnout pozadí, t = nejtmavší barva pozadí, d = tolerance barvy, p = [obdélníky s barvou pozadí], m = [obdélníky pryč], b = nezprůhledňovat
   Místnost: st = řádek paty zadní stěny, p = kde je barva pozadí, z = odkud se smí brát čistá podlaha, zo = koberce (doplní se samy ze sebe), zs = [oblast stěny, x od, x do] odkud se opakuje stěna"""
import sys,json,os
import numpy as np
from PIL import Image,ImageDraw
from scipy import ndimage as nd
A='/home/claude/m3/game/assets/'
def K(f,*s,**o): return dict(f=f,s=list(s),o=o)
def tv(s,fn):
    if isinstance(s,list): return [fn(x,y) for x,y in s]
    if s[0]=='e': c=fn(s[1],s[2]); return ('e',c[0],c[1],s[3],s[4])
    a,b=fn(s[0],s[1]),fn(s[2],s[3]); return (min(a[0],b[0]),min(a[1],b[1]),max(a[0],b[0]),max(a[1],b[1]))
def pohyb(L,fn,df=0): 
    R=[]
    for k in L:
        o=dict(k['o']); 
        for j in('p','m','zel'):
            if j in o: o[j]=[tv(r,fn) for r in o[j]]
        R.append(dict(f=k['f']+df,s=[tv(s,fn) for s in k['s']],o=o))
    return R
zr=lambda L,w=504: pohyb(L,lambda x,y:(w-x,y)); po=lambda L,dx,dy: pohyb(L,lambda x,y:(x+dx,y+dy),dy); zrr=lambda L,w=504:[tv(r,lambda x,y:(w-x,y)) for r in L]
_z=[(53,228),(60,217),(67,218),(68,237),(83,239),(83,250),(81,254),(81,268),(72,268),(70,265),(62,265),(57,267),(56,250)]
ZID=[K(267,_z),K(267,[(227-x,y) for x,y in _z])]
DUM=[K(146,(29,98,84,147),(34,91,56,100),(84,98,194,144),(88,86,102,100),(101,92,109,100),(117,88,139,100),(179,86,189,100)),K(139,[(200,104),(221,104),(225,112),(225,130),(221,139),(201,139),(196,130),(196,112)]),K(189,('e',42,167,12,8),(30,166,54,182),('e',42,181,12,8)),K(135,(378,99,410,136),(387,88,403,101)),
 K(178,(412,88,475,179),h=5),K(268,(360,222,399,269),(372,191,387,226)),K(267,(324,241,356,268)),K(267,(403,191,475,268),(440,186,468,194),(412,189,433,194)),K(282,(448,247,475,284),zel=[[(453,268),(469,268),(467,282),(456,282)]]),K(319,[(449,291),(454,285),(469,285),(474,291),(474,320),(449,320)]),*ZID,K(277,(84,216,143,278))]
DO=dict(st=112,k=DUM,p=[(200,150,310,330),(50,226,180,290),(326,270,440,320),(225,86,318,112)],z=[(180,112,320,322)],zo=[(48,226,178,288),(330,272,440,319)],zs=[[(0,0,504,112),290,316]])
def zrm(q,w=504):
    r=dict(q); r['k']=zr(q['k'],w)
    for j in('p','z','zo'): r[j]=zrr(q.get(j,[]),w)
    r['zs']=[[tv(a,lambda x,y:(w-x,y)),w-c,w-b] for a,b,c in q['zs']]; return r
DZ=zrm(DO)
SKL=lambda x:K(262,('e',x,222,17,25),(x-7,198,x+8,212),('e',x+1,236,23,15),(x-17,234,x+19,257),(x-22,245,x-10,259),(x+12,245,x+24,259),(x-5,250,x+8,265),h=3)
BAG=K(175,(28,107,68,118),[(31,117),(49,117),(31,136)],[(55,108),(62,108),(68,136),(48,136)],(49,133,69,169),h=3,t=90)
ZDL=K(178,(453,161,469,172),(464,150,473,166),(454,170,470,180),h=3); ZDP=K(178,(510,161,526,172),(521,150,530,166),(511,170,527,180),h=3)
PIL=K(279,(152,165,178,181),(153,179,177,200),(157,198,174,263),(153,260,176,280),h=3); SLO=K(248,(28,154,51,168),(29,166,50,188),(31,186,48,234),(28,232,51,249),h=2)
VYK=K(363,(28,256,126,281),(50,279,131,364),h=3)
M={
 'home':DO,'h1':DO,'h3':DO,'h2':DZ,'h4':DZ,
 'lab':dict(st=126,p=[(90,150,280,195),(190,200,228,330),(276,190,312,330),(100,150,140,300),(305,88,338,125),(80,86,86,126),(420,150,448,180)],z=[(84,154,140,196),(100,196,144,290),(192,266,310,322),(190,154,222,290),(270,182,312,290)],zo=[],
  zs=[[(0,0,504,88),330,338],[(28,88,476,126),0,0]],k=[
  K(150,[(36,103),(56,92),(68,97),(72,117),(80,124),(80,129),(74,133),(74,142),(54,151),(50,151),(36,141)]),K(138,(82,104,132,140),(84,89,107,108),(109,95,130,108)),K(137,(142,93,167,138)),K(137,(169,75,196,138)),
  K(141,(199,61,222,106),(222,52,281,98),(279,61,306,106),(199,96,306,129),(199,124,221,143),(284,124,305,142),(220,126,285,136)),
  K(138,(337,101,363,141),(337,101,420,139),(341,90,362,103),(367,87,386,103),(388,95,414,103)),K(179,(280,141,364,181),(284,129,303,143),m=[(337,120,364,141)]),K(137,(421,98,447,139),(427,92,440,100)),
  K(137,(447,83,476,139),zel=[[(451,120),(470,120),(467,138),(455,138)]]),SKL(168),SKL(252),SKL(336),
  K(228,(393,190,451,230),(399,178,423,192),(424,195,433,205),(432,183,445,192)),K(236,[(28,158),(53,158),(63,168),(63,184),(70,184),(80,197),(80,238),(28,238)]),K(255,(28,222,55,257)),K(318,(20,254,70,320),zel=[[(34,299),(54,299),(51,319),(38,319)]]),
  K(321,(62,302,96,323)),K(321,(365,290,446,323),(369,276,389,292),(391,285,406,292),(409,285,442,292)),K(318,(447,281,476,320),zel=[[(453,306),(469,306),(466,319),(456,319)]])]),
 'center':dict(st=113,p=[(110,140,400,370),(140,60,160,135),(380,90,420,135),(530,120,531,380),(29,140,48,250),(140,112,300,135),(505,130,531,250)],z=[(84,140,196,366),(364,140,420,366),(140,114,320,140)],zo=[],zs=[[(0,0,560,113),381,389]],k=[
  K(127,(83,58,136,128),(85,42,105,60),(106,43,115,60),(115,47,129,60)),K(143,(324,102,379,140),(328,98,341,104),(351,95,378,104)),K(127,(424,85,481,128),(429,78,446,87),(450,81,476,88)),BAG,*po([BAG],0,71),
  K(297,(37,256,98,298)),K(179,(421,145,450,180)),K(179,(478,145,507,180)),ZDL,ZDP,*po([K(179,(421,145,450,180)),K(179,(478,145,507,180)),ZDL,ZDP],0,43),K(301,(479,245,529,303),(483,238,501,247),(503,240,524,247)),K(332,(493,303,528,334)),K(388,(506,336,530,390))]),
 'obs':dict(st=128,p=[(145,180,175,320),(330,180,362,320),(160,60,230,128),(355,40,402,128),(28,180,56,232)],z=[(56,182,174,212),(142,212,174,322),(332,182,364,292),(170,296,330,322)],zo=[],
  zs=[[(296,20,352,96),342,349],[(0,0,504,128),357,365]],k=[
  K(175,('e',122,120,33,32),('e',121,121,34,14),(103,84,113,96),(111,140,133,160),('e',122,167,17,12)),
  K(177,[(309,50),(326,47),(338,60),(339,76),(320,88),(262,131),(264,139),(252,141),(238,122),(246,115),(284,82)],[(251,98),(276,74),(284,81),(260,105)],[(283,108),(300,91),(316,96),(316,119),(331,122),(332,138),(324,148),(338,149),(342,156),(334,164),(333,174),(318,178),(278,178),(264,173),(264,161),(255,155),(271,145),(280,140)]),
  K(139,(366,116,402,140),(369,99,401,118)),K(175,[(411,127),(420,120),(462,142),(462,171),(449,178),(411,156)]),
  K(255,(59,214,139,256),('e',72,208,13,15),(111,198,137,216),m=[(67,243,113,257)]),K(271,(74,245,103,273),h=9),K(321,(64,289,163,323),('e',80,288,13,13),(97,286,107,296),(132,285,159,293)),
  K(254,(365,195,411,256),(372,190,406,197)),K(254,(411,195,457,256),(418,187,451,197)),K(289,(457,213,477,291)),K(321,(341,294,418,323),[(344,290),(370,275),(375,280),(351,295)],(353,288,366,300),(371,283,391,296),[(387,275),(394,270),(418,284),(415,290),(392,283)],(397,284,413,300)),K(320,(421,292,449,322),(424,284,447,294)),K(318,(449,281,477,320),(450,274,476,284))]),
 'gym':dict(st=54,cis=[(222,552,284,571)],zc=[[(218,548,288,575),186,214]],p=[(130,170,350,320),(86,60,140,95),(30,86,46,100),(60,108,84,118),(362,110,390,126),(84,226,112,250),(60,262,86,290),(392,262,420,300),(180,4,215,50)],z=[(125,170,350,320)],zo=[(28,56,143,130),(28,130,114,158),(361,56,476,130),(390,130,476,158),(28,224,114,252),(28,250,143,325),(390,224,476,252),(361,250,476,325)],zs=[[(0,0,504,54),184,200]],k=[
  K(104,('e',57,63,30,26),(47,82,67,106),t=70,d=26),K(104,('e',387,43,9,9),('e',409,47,9,9),('e',370,55,9,9),('e',395,60,9,9),('e',380,72,9,9),(363,62,377,92),(369,60,372,104),(375,78,387,104),(390,66,401,96),(405,55,415,86),c=1),K(108,('e',447,69,28,27),(437,92,459,110),t=50),K(156,('e',461,143,14,15),t=50),
  K(259,('e',57,221,28,26),(45,244,69,261),t=60),K(294,('e',43,281,15,15),t=60),K(319,('e',43,308,14,12),t=60),K(322,('e',70,308,14,15),t=60),
  K(258,[(448,191),(454,204),(467,216),(466,226),(472,238),(475,248),(457,251),(457,261),(440,261),(440,251),(419,244),(426,234),(425,224),(436,214),(442,204)],t=70),K(294,('e',461,281,14,15),t=70),K(322,('e',434,309,14,14),t=70),K(319,('e',461,308,14,12),t=70),
  K(362,(33,318,52,337),(35,337,50,353),(31,353,53,363),c=1),K(362,(453,318,472,337),(455,337,470,353),(452,353,473,363),c=1)]),
 'gym2':dict(st=140,p=[(228,662,276,696)],z=[],zo=[(224,658,420,728)],zs=[],k=[],cis=[(279,700,366,727)]),
 'gym4':dict(st=62,p=[(140,535,200,555)],z=[(140,530,336,556)],zo=[],zs=[],k=[],cis=[(218,556,287,573),(233,573,271,582)]),
 'gym6':dict(poz=1),
 'gym5':dict(st=112,cis=[(278,705,367,727),(297,727,348,738)],p=[(212,50,250,110),(230,115,250,145),(385,115,410,145)],z=[(232,112,252,148),(84,616,560,700)],zo=[(228,112,416,150)],zs=[[(0,0,644,112),212,250]],k=[
  K(137,(302,3,342,50),[(280,74),(300,44),(344,44),(363,74),(365,110),(358,128),(322,139),(286,128),(279,110)],(260,18,278,64),(262,60,288,81),(256,90,285,131),(354,3,380,60),(348,44,378,66),(357,90,388,131),v=150,t=50)]),
 'kolo':dict(st=148,T=21,p=[(56,240,150,256),(180,280,236,540),(330,280,380,540),(60,492,150,540),(52,30,220,146)],z=[(180,226,236,548),(324,226,380,548)],zo=[(217,146,238,184),(322,146,343,184),(239,146,321,216)],zs=[[(0,0,560,148),134,140]],k=[
  PIL,*po([PIL],0,126),*po([PIL],0,252),*po([PIL],232,0),*po([PIL],232,126),*po([PIL],232,252),
  SLO,*po([SLO],0,126),*po([SLO],0,252),*zr([SLO],560),*zr(po([SLO],0,126),560),*zr(po([SLO],0,252),560),
  VYK,*po([VYK],0,126),*zr([VYK],560),*zr(po([VYK],0,126),560),
  K(238,('e',81,204,22,23),(60,216,105,240),h=3),K(238,('e',478,204,22,23),(456,216,501,240),h=3),
  K(168,[(262,108),(270,104),(280,99),(290,104),(299,108),(299,170),(261,170)],v=20),K(153,(102,129,125,143),(107,142,119,155)),K(153,(436,129,459,143),(441,142,453,155)),K(154,('e',228,128,7,8),(217,129,239,143),(222,142,234,156),v=20,h=2),K(154,('e',332,128,7,8),(321,129,344,143),(326,142,338,156),v=20,h=2),K(543,('e',42,516,8,11),(31,519,54,534),(36,533,49,545),h=2),K(543,('e',518,516,8,11),(506,519,530,534),(511,533,524,545),h=2)]),
}
def tvar(s,W,H):
    i=Image.new('1',(W,H)); d=ImageDraw.Draw(i)
    if isinstance(s,list): d.polygon(s,fill=1)
    elif s[0]=='e': d.ellipse((s[1]-s[3],s[2]-s[4],s[1]+s[3],s[2]+s[4]),fill=1)
    else: d.rectangle((s[0],s[1],s[2]-1,s[3]-1),fill=1)
    return np.array(i)
def pozadi(n):
    I=np.array(Image.open(A+n+'.png').convert('RGB')); C=I.copy(); H,W=I.shape[:2]
    for x0,x1,y0,y1,s0,s1 in[(14,181,198,360,100,178),(14,181,376,580,100,178),(407,574,198,360,100,178),(407,574,376,580,100,178),(195,394,60,254,262,330),(195,394,536,756,380,528),(0,588,0,99,100,178),(0,588,642,756,584,640)]:
        for y in range(y0,y1): C[y,x0:x1]=C[s0+(y-y0)%(s1-s0),x0:x1] if s0<y0 or s0>=y1 else C[y,x0:x1]
    C[:,:14]=C[:,14:28][:,::-1]; C[:,574:]=C[:,560:574][:,::-1]; C=(C*.86).astype(np.uint8)
    O=np.zeros((2*H,W,4),np.uint8); O[:H]=np.concatenate([C,np.full((H,W,1),255,np.uint8)],2); O[H+640:H+662,250:338,:3]=I[640:662,160:248]; O[H+640:H+662,250:338,3]=255; Image.fromarray(O).quantize(160,method=Image.Quantize.FASTOCTREE).save(f'gem/m3/m3_{n}.png',optimize=True); Image.fromarray(C).save(f'/tmp/k_{n}.png'); print(n,'pozadí',os.path.getsize(f'gem/m3/m3_{n}.png')//1024,'kB'); return []
def udelej(n):
    if M[n].get('poz'): return pozadi(n)
    q=M[n]; I=np.array(Image.open(A+n+'.png').convert('RGB')).astype(int); H,W=I.shape[:2]; L=I@np.array([.3,.59,.11]); own=np.zeros((H,W),int); dalsi=np.zeros((H,W),int); ks=[]; cel=np.zeros((H,W),bool)
    for t in q.get('cis',[]): cel|=tvar(t,W,H)
    pal=lambda PP:np.unique(np.concatenate([I[b:d,a:c].reshape(-1,3) for a,b,c,d in PP])//5*5+2,axis=0)
    P0=pal(q['p'])
    for i,k in enumerate(q['k']):
        o=k['o']; s=np.zeros((H,W),bool)
        for t in k['s']: s|=tvar(t,W,H)
        for a,b,c,d in o.get('m',[]): s[b:d,a:c]=False
        Y,X=np.nonzero(s); x0,y0,x1,y1=X.min(),Y.min(),X.max()+1,Y.max()+1; z=(slice(y0,y1),slice(x0,x1)); R=I[z]; sh=s[z]; P=pal(o['p']) if 'p' in o else P0
        D=np.abs(R[:,:,None,:]-P[None,None]).sum(3).min(2); ps=(D<=o.get('d',20))&(L[z]>=o.get('t',84))
        hl=nd.distance_transform_edt(np.pad(sh,1))[1:-1,1:-1]; ps&=hl<=o.get('h',2); ps|=~sh
        if 'zel' in o:  # rostlina: zelené body a květináč
            r_,g_,b_=R[...,0],R[...,1],R[...,2]; ok=sh&(g_>r_*1.02)&(g_>b_*1.12); ok=nd.binary_dilation(ok)&sh&(ok|(L[z]<92))
            for t in o['zel']: ok|=tvar(t,W,H)[z]
        elif o.get('c'): ok=sh.copy()
        else: lab,_=nd.label(np.pad(ps,1,constant_values=True)); ok=~(lab==lab[0,0])[1:-1,1:-1]
        lab,c=nd.label(ok,np.ones((3,3)))
        if c: v=np.bincount(lab.ravel()); v[0]=0; ok=np.isin(lab,np.nonzero(v>=max(10,v.max()*.03))[0])
        if o.get('h',2)<99 and 'zel' not in o:  # co je mezi obrysy, patří k věci
            for _ in range(2):
                a=np.maximum.accumulate(ok,1)&np.maximum.accumulate(ok[:,::-1],1)[:,::-1]&np.maximum.accumulate(ok,0)&np.maximum.accumulate(ok[::-1],0)[::-1]; ok=ok|(a&sh)
        cel[z]|=nd.binary_dilation(ok,np.ones((3,3))) if 'zel' in o else sh
        ks.append((x0,y0,x1,y1,k['f'],o.get('v',0),o,ok))
    for i in sorted(range(len(ks)),key=lambda i:-(ks[i][4]+ks[i][5])):
        x0,y0,x1,y1,f,v,o,ok=ks[i]; a=own[y0:y1,x0:x1]; b=dalsi[y0:y1,x0:x1]; b[ok&(a>0)&(b==0)]=i+1; a[ok&(a==0)]=i+1
    msk=nd.binary_dilation((own>0)|cel,np.ones((5,5))); C=I.copy(); st=q['st']; T=q.get('T',28); J=q.get('j',0); vol=~msk; hot=~msk
    zdr=np.zeros((H,W),bool)
    for a,b,c,d in q['z']: zdr[b:d,a:c]=True
    zdr&=vol; zon=np.zeros((H,W),int)
    for j,(a,b,c,d) in enumerate(q['zo']): zon[b:d,a:c]=j+1
    for (a,b,c,d),xa,xb in q.get('zc',[]):
        for x in range(a,c): t=msk[b:d,x]; C[b:d,x][t]=I[b:d,xa+(x-a)%(xb-xa)][t]; hot[b:d,x]|=t
    # koberce a záhony: posunem uvnitř sebe
    for j,(a,b,c,d) in enumerate(q['zo']):
        t=msk[b:d,a:c]&(zon[b:d,a:c]==j+1)
        lab,nn=nd.label(t)
        for e in range(1,nn+1):
            Y,X=np.nonzero(lab==e); Y+=b; X+=a; tt=np.zeros((H,W),bool); tt[Y,X]=True; kr=nd.binary_dilation(tt,np.ones((5,5)))&vol&(zon==j+1); KY,KX=np.nonzero(kr); best=None
            for dy in range(-(d-b),d-b,3):
                for dx in range(-(c-a),c-a,3):
                    if abs(dx)+abs(dy)<6: continue
                    yy,xx=Y+dy,X+dx; g=(yy>=b)&(yy<d)&(xx>=a)&(xx<c); 
                    if g.mean()<.8: continue
                    vv=g.copy(); vv[g]=vol[yy[g],xx[g]]; bad=1-vv.mean()
                    if bad>.3: continue
                    ky,kx=KY+dy,KX+dx; g2=(ky>=b)&(ky<d)&(kx>=a)&(kx<c); er=(np.abs(I[ky[g2],kx[g2]]-I[KY[g2],KX[g2]]).sum()/max(1,g2.sum()) if g2.any() else 90)+bad*200
                    if best is None or er<best[0]: best=(er,dy,dx,vv)
            if best: _,dy,dx,vv=best; C[Y[vv],X[vv]]=I[Y[vv]+dy,X[vv]+dx]; hot[Y[vv],X[vv]]=True
    # podlaha po políčkách
    for cy in range(st//T,H//T+1):
        for cx in range(0,W//T+1):
            a,b=cx*T,cy*T; ya,yb,xa,xb=max(b,st),min(b+T,H),a,min(a+T,W)
            if ya>=yb or xa>=xb: continue
            t=msk[ya:yb,xa:xb]&~hot[ya:yb,xa:xb]&(zon[ya:yb,xa:xb]==0)
            if not t.any(): continue
            okr=vol[ya:yb,xa:xb]&(zon[ya:yb,xa:xb]==0); best=None
            for sy in range(-20,21):
                for sx in range(-20,21):
                    ey,ex=ya+sy*T,xa+sx*T
                    if ey<0 or ex<0 or ey+yb-ya>H or ex+xb-xa>W: continue
                    z=zdr[ey:ey+yb-ya,ex:ex+xb-xa]; bad=1-z[t].mean()
                    if bad>.15: continue
                    sp=okr&z; e=np.abs(I[ey:ey+yb-ya,ex:ex+xb-xa][sp]-I[ya:yb,xa:xb][sp]).sum()/(sp.sum()+1) if sp.sum()>12 else 60
                    e+=abs(sx)*1.5+abs(sy)*1.8+bad*200
                    if best is None or e<best[0]: best=(e,ey,ex)
            if best: _,ey,ex=best; t2=t&zdr[ey:ey+yb-ya,ex:ex+xb-xa]; C[ya:yb,xa:xb][t2]=I[ey:ey+yb-ya,ex:ex+xb-xa][t2]; hot[ya:yb,xa:xb][t2]=True
    for (a,b,c,d),xa,xb in q['zs']:
        if xb==0:
            for y in range(b,d):
                g=np.nonzero(vol[y,a:c])[0]+a; u,n_=np.unique(I[y,g]//3,axis=0,return_counts=True); m=(I[y,g]//3==u[n_.argmax()]).all(1); t=msk[y,a:c]&~hot[y,a:c]; C[y,a:c][t]=I[y,g[m][0]]; hot[y,a:c]|=t
            continue
        Y,X=np.nonzero(msk[b:d,a:c]&~hot[b:d,a:c]); Y+=b; X+=a; C[Y,X]=I[Y,xa+(X-xa)%(xb-xa)]; hot[Y,X]=True
    zb=(msk&~hot).sum()
    if zb: Y,X=np.nonzero(msk&~hot); ix=nd.distance_transform_edt(~hot,return_distances=False,return_indices=True); C[Y,X]=C[ix[0][Y,X],ix[1][Y,X]]
    O=np.zeros((2*H,W,4),np.uint8); O[:H][msk]=np.concatenate([C[msk],np.full((msk.sum(),1),255)],1)
    P=np.zeros((H,W,4),np.uint8); P[own>0,0]=own[own>0]*4; P[own>0,1]=dalsi[own>0]*4; P[own>0,3]=255; O[H:]=P
    os.makedirs('gem/m3',exist_ok=True); Image.fromarray(O).save(f'gem/m3/m3_{n}.png',optimize=True)
    V=np.zeros((H,W*2+8,3),np.uint8)+255; V[:,:W]=C; B=np.zeros((H,W,3),int)+np.array([255,0,200]); B[(np.add.outer(np.arange(H)//8,np.arange(W)//8)%2)>0]=[225,0,175]; B[own>0]=I[own>0]; V[:,W+8:]=B
    Image.fromarray(V).resize((V.shape[1]*2,H*2),0).save(f'/tmp/k_{n}.png')
    print(n,len(ks),'kusů, dopočteno z okolí',int(zb),os.path.getsize(f'gem/m3/m3_{n}.png')//1024,'kB')
    return [[int(z) for z in(x0,y0,x1,y1,f)]+([v]+([{'b':1}] if o.get('b') else []) if v or o.get('b') else []) for x0,y0,x1,y1,f,v,o,_ in ks]
if __name__=='__main__':
    J='/tmp/m3kusy.json'; D=json.load(open(J)) if os.path.exists(J) else {}
    for n in sys.argv[1:] or M: D[n]=udelej(n)
    json.dump(D,open(J,'w')); D={k:D[k] for k in M if k in D}
    open('src/m3kusy.js','w').write("'use strict';\n/* výřezy nábytku pro pohled 3D: [x0,y0,x1,y1,pata,výška,volby]. Dělá dum84.py */\nconst M3K="+json.dumps(D,separators=(',',':')).replace('"b"','b')+";\n")
