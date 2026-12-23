"""Jednotný styl všech Milmonů: společná paleta, tónování, barevný obrys, čisté plochy.
Zdroj src/mons_raw.png (buňky 232×136) → game/assets/mons.png (buňky 236×140) + ikony"""
import sys,json,numpy as np
from PIL import Image
from scipy import ndimage as ndi
from scipy.cluster.vq import kmeans2
CW,CH,NW,NH,NC,NR0,NR=232,136,236,140,10,10,17; N=168
X4=np.array([[0,1,0],[1,1,1],[0,1,0]],bool); X8=np.ones((3,3),bool)
def lab(c):
    c=np.asarray(c,float)/255; c=np.where(c<=.04045,c/12.92,((c+.055)/1.055)**2.4); M=np.array([[.4122214708,.5363325363,.0514459929],[.2119034982,.6806995451,.1073969566],[.0883024619,.2817188376,.6299787005]]); q=np.cbrt(c@M.T)
    return q@np.array([[.2104542553,.7936177850,-.0040720468],[1.9779984951,-2.4285922050,.4505937099],[.0259040371,.7827717662,-.8086757660]]).T
def rgb(l):
    q=(np.asarray(l)@np.array([[1,.3963377774,.2158037573],[1,-.1055613458,-.0638541728],[1,-.0894841775,-1.2914855480]]).T)**3
    c=q@np.array([[4.0767416621,-3.3077115913,.2309699292],[-1.2684380046,2.6097574011,-.3413193965],[-.0041960863,-.7034186147,1.7076147010]]).T; c=np.clip(c,0,1); return np.clip(np.where(c<=.0031308,c*12.92,1.055*c**(1/2.4)-.055)*255+.5,0,255).astype(np.uint8)
def edge(m): return m&~ndi.binary_erosion(m,X4,border_value=0)
def nearmean(L,src,m,r=2):
    """průměrná barva okolí (jen z src)"""
    k=np.ones((2*r+1,2*r+1)); w=ndi.convolve(src.astype(float),k,mode='constant'); o=np.stack([ndi.convolve(L[...,i]*src,k,mode='constant') for i in range(3)],2)/np.maximum(w,1e-6)[...,None]; return o,w>0
def ink(q):
    """barva obrysu podle barvy vedle něj: tmavá, v odstínu plochy, tažená do fialova"""
    o=np.empty_like(q); L=q[...,0]; C=np.hypot(q[...,1],q[...,2]); o[...,0]=.235+.10*np.clip((L-.45)/.45,0,1); s=np.minimum(1,.075/np.maximum(C,1e-6)); s=np.minimum(s,.62)
    o[...,1]=q[...,1]*s+.006; o[...,2]=q[...,2]*s-.014; return o
def tone(L,m,flat=0):
    """sjednocení kontrastu, sytosti a nádechu světla a stínu"""
    q=L.copy(); v=L[m]; a,b,c=np.percentile(v[:,0],[6,50,95]); A,Bm,C=.6*a+.4*.31,.55*b+.45*np.clip(b,.52,.74),.45*c+.55*.93
    q[...,0]=np.interp(L[...,0],[0,a,b,c,1],[.0,A,Bm,C,1.]); ch=np.hypot(v[:,1],v[:,2]); p=np.percentile(ch,70); k=np.clip((.6*p+.4*.118)/max(p,.01),.93,1.38); q[...,1:]*=k; w=np.clip(np.hypot(L[...,1],L[...,2])/.17-.35,0,.75); q[...,0]=q[...,0]*(1-w)+L[...,0]*w
    t=np.clip((.50-q[...,0])/.25,0,1); q[...,1]+=.010*t; q[...,2]-=.022*t; t=np.clip((q[...,0]-.80)/.15,0,1); q[...,2]+=.010*t; return q
def clean(q,m,thr=.055):
    """osamělé pixely a šum pryč, oči a jiskry zůstanou"""
    import warnings; warnings.simplefilter('ignore')
    for _ in range(2):
        n=np.stack([np.where(np.roll(m,s,(0,1))[...,None],np.roll(q,s,(0,1)),np.nan) for s in((1,0),(-1,0),(0,1),(0,-1))],0)
        with np.errstate(all='ignore'): md=np.nanmedian(n,0)
        ok=~np.isnan(md[...,0]); d=np.sqrt((((q-md)*[1,2,2])**2).sum(2)); sp=np.nanmax(np.sqrt((((n-md)*[1,2,2])**2).sum(3)),0); z=m&ok&(d>.018)&(d<.17)&(sp<np.maximum(thr,d*.75)); q=np.where(z[...,None],md,q)
    return q
def grow(o):
    """původní buňka → větší buňka"""
    r=np.zeros((NH,NW,4),np.uint8); r[3:3+CH,2:2+CW]=o; return r
def work(o,back,det=0):
    o=grow(o); m=o[...,3]>127
    # drobné dírky uvnitř těla se zalijí barvou okolí, osamocené tečky zmizí
    hl,hn=ndi.label(~m)
    if hn:
        hs=ndi.sum(~m,hl,range(1,hn+1)); small=np.isin(hl,[i+1 for i,q in enumerate(hs) if q<=6]); small[0]=small[-1]=False; small[:,0]=small[:,-1]=False
        if small.any(): ix=ndi.distance_transform_edt(~m,return_distances=False,return_indices=True); o=o.copy(); o[small]=o[ix[0],ix[1]][small]; o[small,3]=255; m=m|small
    dl,dn=ndi.label(m,X8)
    if dn>1:
        ds=ndi.sum(m,dl,range(1,dn+1)); dot=np.isin(dl,[i+1 for i,q in enumerate(ds) if q<=3])
        if dot.any(): o=o.copy(); o[dot]=0; m=m&~dot
    L=lab(o[...,:3]); lb,n=ndi.label(m,X8); sz=ndi.sum(m,lb,range(1,n+1)) if n else []; tiny=np.isin(lb,[i+1 for i,s in enumerate(sz) if s<14]); e=edge(m)
    if back: e[2+CH,:]=False; e[2+CH,:]|=m[2+CH,:]&~(np.roll(m,1,1)&np.roll(m,-1,1))[2+CH,:]
    dark=L[...,0]<.40; body=m&~e; q=L.copy() if det==2 else tone(L,m); q=q if det else np.where(body[...,None],clean(q,body),q)
    core=m&~(e&(dark|(det==2))); nb,ok=nearmean(q,core,m,2); nb=np.where(ok[...,None],nb,q); r=q.copy(); z=e&(dark|(det==2))&~tiny; r[z]=ink(nb)[z]
    # světlé okraje dostanou obrys zvenku
    lite=e&~dark&~tiny&(det!=2); lite&=~(bool(det)&(L[...,0]<.80)&(np.hypot(L[...,1],L[...,2])>.085)); g=ndi.binary_dilation(lite,X4)&~m
    if back: g[3+CH:]=False
    nb,ok=nearmean(q,lite,m,1); r[g]=ink(nb)[g]; mm=m|g
    # díra 1px mezi dvěma obrysy se zalije
    h=~mm&(ndi.convolve(mm.astype(int),X4.astype(int),mode='constant')>=4); r[h]=ink(nearmean(r,mm,mm,1)[0])[h]; mm|=h
    # zbylé dírky do 6 px (vznikly mezi obrysy)
    hl,hn=ndi.label(~mm); k=np.zeros_like(mm)
    if hn>1:
        hs=ndi.sum(~mm,hl,range(1,hn+1)); k=np.isin(hl,[i+1 for i,q in enumerate(hs) if q<=6]); k[0]=k[-1]=False; k[:,0]=k[:,-1]=False
        if k.any(): r[k]=ink(nearmean(r,mm,mm,1)[0])[k]; mm=mm|k
    return r,mm,(z|g|h|k)
def master(cells,n=150,no=26):
    P,W,O=[],[],[]
    for r,m,e in cells:
        v=r[m&~e]; P.append(v[np.random.RandomState(1).choice(len(v),1200)]); v=r[e]; O.append(v[np.random.RandomState(2).choice(len(v),200)])
    S=np.array([1,2.2,2.2]); P=np.concatenate(P)*S; O=np.concatenate(O)*S
    a,_=kmeans2(P,n,iter=40,minit='++',seed=7); b,_=kmeans2(O,no,iter=40,minit='++',seed=7); return a/S,b/S
def quant(r,m,e,PA,PO,nc=26):
    S=np.array([1,2.2,2.2]); o=np.zeros((*m.shape,4),np.uint8); i=m&~e; v=r[i]*S; d=((v[:,None]-PA[None]*S)**2).sum(2); a=d.argmin(1); cnt=np.bincount(a,minlength=len(PA)); keep=list(np.argsort(-cnt)[:nc]); keep=[k for k in keep if cnt[k]]
    # vzácné, ale výrazné barvy (oči, drahokamy) se zachovají
    for _ in range(6):
        dm=d[:,keep].min(1); far=dm>.012
        if far.sum()<3: break
        k=np.bincount(a[far],minlength=len(PA)).argmax()
        if k in keep: break
        keep.append(k)
    keep=np.array(keep); a=keep[d[:,keep].argmin(1)]; o[i,:3]=rgb(PA[a]); v=r[e]*S; a=((v[:,None]-PO[None]*S)**2).sum(2).argmin(1); o[e,:3]=rgb(PO[a]); o[m,3]=255; return o,len(keep)
def P3(cs,Z,PD):
    """24 odstínů navíc pro záda vymodelovaná ve verzi 4.5"""
    import os
    if os.path.exists('src/pal45.npz'): return np.load('src/pal45.npz')['P']
    S=np.array([1,2.2,2.2]); R=[]
    for k in sorted(Z): r,m,e=cs[k,1]; v=r[m&~e]; v=v[np.random.RandomState(k).choice(len(v),900)]; d=(((v[:,None]-PD[None])*S)**2).sum(2).min(1); R.append(v[d>.0006])
    P=kmeans2(np.concatenate(R)*S,24,iter=40,minit='++',seed=5)[0]/S; np.savez('src/pal45.npz',P=P); return P
if __name__=='__main__':
    A=np.array(Image.open('src/mons_raw.png').convert('RGBA')); cell=lambda k,b:A[(k//NC+b*NR0)*CH:(k//NC+b*NR0+1)*CH,k%NC*CW:k%NC*CW+CW]
    try: over=dict(np.load('src/over.npz'))
    except FileNotFoundError: over={}
    DET=lambda k:f'{k}_0' in over
    Z3={32,34,35,36,72}; DEB=lambda k,b:2 if b and k in Z3 else int(DET(k))   # vymodelovaná záda mají bohatší paletu
    cs={(k,b):work(over[f'{k}_{b}'] if f'{k}_{b}' in over else cell(k,b),b,DEB(k,b)) for k in range(N) for b in(0,1)}
    import os
    if os.path.exists('src/pal3.npz'): PA,PO=(np.load('src/pal3.npz')[q] for q in('PA','PO'))
    else: PA,PO=master([cs[k,0] for k in range(N)])
    # propracovaní Milmoni mají k základní paletě ještě 70 vlastních odstínů
    if os.path.exists('src/pal42.npz'): P2=np.load('src/pal42.npz')['P2']
    else:
        S=np.array([1,2.2,2.2]); R=[]
        for k in range(N):
            if DET(k): r,m,e=cs[k,0]; v=r[m]; v=v[np.random.RandomState(k).choice(len(v),900)]; d=(((v[:,None]-PA[None])*S)**2).sum(2).min(1); R.append(v[d>.0012])
        R=np.concatenate(R); print('zbytek',len(R)); P2=kmeans2(R*S,70,iter=40,minit='++',seed=5)[0]/S; np.savez('src/pal42.npz',P2=P2)
    PD,PE=np.concatenate([PA,P2]),np.concatenate([PO,P2]); PF=np.concatenate([PD,P3(cs,Z3,PD)])
    B=np.zeros((NH*NR*2,NW*NC,4),np.uint8); meta=[]; nk=[]
    for k in range(N):
        t=[]
        for b in(0,1):
            o,c=quant(*cs[k,b],PF,PE,44) if DEB(k,b)==2 else quant(*cs[k,b],PD,PE,40) if DEB(k,b) else quant(*cs[k,b],PA,PO); nk.append(c); y,x=(k//NC+b*NR)*NH,k%NC*NW; B[y:y+NH,x:x+NW]=o; ys,xs=np.where(o[...,3]>0); t+=[int(xs.max()-xs.min()+1),int(NH-ys.min())]
        meta.append(t)
    # 4.7.1: tihle mají zezadu přesně obrázek z verze 4.6 (Milanovi se malované hlavy ve 4.7 nelíbily)
    A46=np.array(Image.open('src/monsb_46.png').convert('RGBA'))
    for k in (0,3,6,15,16,18,19,21,32,33,38,39,46,57,58,59,61,62,64,65,74,76,79,86,87,88,89,90,91,129):
        y,x=k//NC*NH,k%NC*NW; o=A46[y:y+NH,x:x+NW]; B[y+NR*NH:y+NR*NH+NH,x:x+NW]=o; ys,xs=np.where(o[...,3]>0); meta[k][2:4]=[int(xs.max()-xs.min()+1),int(NH-ys.min())]
    Image.fromarray(B[:NH*NR]).save('game/assets/mons.png'); Image.fromarray(B[NH*NR:]).save('game/assets/monsb.png'); np.savez('src/pal3.npz',PA=PA,PO=PO); json.dump(meta,open('src/mons_meta.json','w')); print('barev',len(np.unique(B[B[...,3]>0][:,:3],axis=0)),'na druh',np.mean(nk),max(nk))
    raise SystemExit   # ikony od verze 4.0 kreslí hra sama z plné grafiky
    # ---- ikony: stejná paleta i obrys, šest nových z čerstvých modelů
    from assets8_icon import icon
    I=np.array(Image.open('src/icons_raw.png').convert('RGBA')); m0=json.loads(open('game_v26/meta.js').read().split('META=')[1].split('\nWORLDS')[0].split(',\nATLAS')[0])['mons']; J=np.zeros((48*NR,560,4),np.uint8)
    ISC={9:.40,10:.42,11:.42,12:.36,13:.36,14:.30,94:.55,95:.42,96:.34,97:.62,98:.46,99:.32,100:.58,101:.40,102:.335,103:.60,104:.38,105:.46,106:.46,107:.47}
    D=(34,20,24); EYE={9:{(21,26):D,(22,26):D,(21,25):D,(13,24):D,(14,24):D},10:{(19,24):D,(20,24):D,(19,25):D,(20,25):(255,255,255),(15,24):D},11:{(17,26):(178,164,236),(18,27):(178,164,236),(19,27):(178,164,236),(20,26):(178,164,236)},12:{(23,18):D,(24,18):D,(25,18):D,(24,19):(255,216,64),(25,19):D,(20,19):D},13:{(17,33):(255,255,255)},14:{(18,24):(24,40,96),(18,25):(24,40,96),(20,24):(24,40,96)}}
    for k in range(N):
        y,x=k//NC*48,k%NC*56; c=I[y:y+48,x:x+56].copy() if y+48<=I.shape[0] else np.zeros((48,56,4),np.uint8)
        if k in ISC:
            o=over[f'{k}_0']; ys,xs=np.where(o[...,3]>0); o=o[ys.min():ys.max()+1,xs.min():xs.max()+1]; ic=icon(o,ISC[k]); c[:]=0; w=ic.shape[1]; c[48-ic.shape[0]:,(56-w)//2:(56-w)//2+w]=ic
        m=c[...,3]>127; L=lab(c[...,:3]); e=edge(m); q=tone(L,m); core=m&~e; nb,ok=nearmean(q,core,m,1); nb=np.where(ok[...,None],nb,q); z=e&(ok|(L[...,0]<.4)); q[z]=ink(nb)[z]; o,_=quant(q,m,z,PA,PO,18)
        for (ex,ey),ec in EYE.get(k,{}).items(): o[ey,ex]=(*ec,255)
        J[y:y+48,x:x+56]=o; ys,xs=np.where(m); meta[k]+=[int(xs.max()-xs.min()+1),int(48-ys.min())]
    Image.fromarray(J).save('game/assets/icons.png'); json.dump(meta,open('src/mons_meta.json','w'))
