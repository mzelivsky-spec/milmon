"""Ruční dočištění výřezů (6.2) nad hotovými políčky 236×164: zbytky pozadí a zemí, díry, kouř useknutý krajem předlohy, fialový nádech od pozadí, příliš tmaví Milmoni.
Volá ho gemapp53.py; samostatně jen náhled: python3 opravy62.py vstup.npz výstup.npz"""
import numpy as np, sys
from scipy import ndimage as nd
from unify import lab, rgb
Y,X=np.mgrid[:164,:236]
def box(x0,x1,y0,y1): return (X>=x0)&(X<=x1)&(Y>=y0)&(Y<=y1)
def ch(a): c=a[...,:3].astype(int); return c[...,0],c[...,1],c[...,2]
def pryc(a,m): a[m]=0
def seda(a,lo=118,hi=196,t=26): r,g,b=ch(a); m=np.stack([r,g,b]); return (a[...,3]>0)&(m.max(0)-m.min(0)<t)&(m.mean(0)>lo)&(m.mean(0)<hi)
def zalij(a,m):
    """díra dostane barvu nejbližších bodů těla"""
    lb,n=nd.label(np.pad(a[...,3]==0,1,constant_values=True)); d=m&(a[...,3]==0)&(lb!=lb[0,0])[1:-1,1:-1]; ix=nd.distance_transform_edt(a[...,3]<255,return_distances=False,return_indices=True); a[d]=a[ix[0],ix[1]][d]
def puf(a,strana,od,do,h=5,sir=(11,8,13,9)):
    """rovně useknutý kouř dostane obláčkový okraj"""
    m=a[...,3]>0; t=od; i=0
    while t<=do:
        w=sir[i%4]; i+=1
        for q in range(t,min(do,t+w-1)+1):
            f=((q-t+.5)/w-.5)*2; d=int(round(h*(1-np.sqrt(max(0,1-f*f)))))+(i%2)
            if strana=='n': s=np.where(m[:,q])[0]; s=s[:1]; 
            elif strana=='p': s=np.where(m[q])[0][-1:]
            else: s=np.where(m[q])[0][:1]
            if not len(s): continue
            s=int(s[0])
            if strana=='n': a[s:s+d,q]=0
            elif strana=='p': a[q,s-d+1:s+1]=0
            else: a[q,s:s+d]=0
        t+=w
def ledova(a,m,k=.90):
    """fialový nádech od růžového pozadí → ledově modrá"""
    r,g,b=ch(a); z=m&(a[...,3]>0)&(b>=r)&(r>g*k); a[...,0][z]=np.clip(g[z]*k,0,255).astype(np.uint8)
def svit(a,cx,cy,r,barva=(255,232,164)):
    """šedá výplň kolem svítícího žezla → průhledná teplá záře"""
    R,G,B=ch(a); m=(np.hypot(X-cx,Y-cy)<=r)&(a[...,3]>0); mx,mn=np.maximum(np.maximum(R,G),B),np.minimum(np.minimum(R,G),B); z=m&(mx-mn<78)&(mn>96)&(mx<238)&~nd.binary_opening(m&(mx-mn>=78),np.ones((2,2)))
    d=np.hypot(X-cx,Y-cy)/r; al=np.where(mx>208,185,np.where(d<.55,130,np.where(d<.8,95,60))); a[z]=np.concatenate([np.tile(np.uint8(barva),(int(z.sum()),1)),al[z][:,None].astype(np.uint8)],1)
def kus(a,m):
    """samostatné kousky, které celé leží v m"""
    lb,n=nd.label(a[...,3]>0,np.ones((3,3))); ok=nd.minimum(m.astype(int),lb,range(1,n+1)) if n else []; return np.isin(lb,[i+1 for i,v in enumerate(ok) if v])
def noty(a,L):
    from gemb4 import NOTA,NOT1
    for x,y,B in L:
        for j,l in enumerate((NOT1,NOTA)[B]):
            for i,c in enumerate(l):
                if c=='#': a[y+j,x+i]=(44,38,64,255)
SVETLO={}; MIN=.445
def zesvetli(A):
    """předek i záda stejně: tmaví dostanou víc světla ve stínech, linka zůstane"""
    v=[]; 
    for a in A: L=lab(a[...,:3].astype(np.float32)); v.append((a,L,a[...,3]>127))
    s=np.mean([L[m][:,0].mean() for _,L,m in v]); 
    if s>=MIN: return 0
    f=lambda L,k: L+k*np.clip((L-.19)/.16,0,1)*np.clip(1-L,0,1)**1.5
    lo,hi=0,.6
    for _ in range(18):
        k=(lo+hi)/2
        if np.mean([f(L[m][:,0],k).mean() for _,L,m in v])<MIN: lo=k
        else: hi=k
    for a,L,m in v: n=f(L[...,0],k); q=(n/np.maximum(L[...,0],.05))[...,None]; L=np.concatenate([n[...,None],L[...,1:]*np.minimum(q,1.35)],-1); a[m,:3]=np.clip(rgb(L[m]),0,255)
    return k
def oprav(k,b,a):
    r,g,b_=ch(a); vid=a[...,3]>0
    if k==14: ledova(a,vid)
    if k==22: ledova(a,vid)
    if k==39: ledova(a,box(0,235,140,163))
    if k==85: ledova(a,box(0,235,112,163))
    if k==113: z=box(110,150,40,62)&vid&(r>200)&(b_>200)&(g<190); a[z]=np.stack([np.full(z.sum(),226),np.full(z.sum(),206),np.full(z.sum(),226),np.full(z.sum(),170)],1).astype(np.uint8)
    if k==120: z=vid&(np.minimum(r,b_)-g>70); a[...,0][z]=(g+(r-g)*.52).astype(int)[z].clip(0,255); a[...,2][z]=np.minimum(255,b_[z])
    if k==123 and b==0: puf(a,'n',112,166); puf(a,'p',38,66,4)
    if k==123 and b==1: puf(a,'n',54,108); puf(a,'l',42,64,4)
    if k==232 and b==0: puf(a,'n',112,150,4)
    if k==124: pryc(a,kus(a,box(0,235,0,86 if b==0 else 70)))
    if k==126:
        lb,n=nd.label(vid,np.ones((3,3))); s=nd.sum(vid,lb,range(1,n+1)); pryc(a,np.isin(lb,[i+1 for i in range(n) if s[i]<120])); noty(a,((62,84,1),(66,104,0),(146,80,0)) if not b else ((156,50,0),(163,64,1),(160,84,0)))
    if k==127: pryc(a,((box(50,63,66,108)) if not b else (box(162,182,72,104)|box(50,58,56,74)))&vid&(r>150)&(r>=g)&(g>b_+18))
    if k==178: pryc(a,((box(86,97,28,35)|box(143,163,28,42)) if not b else (box(60,83,28,42)|box(129,150,28,41)))&vid&(r>170)&(g>150))
    if k in(183,184): z=vid&(Y>140)&(b_>=r-4)&(b_>g*.92); a[z,:3]=np.clip(np.stack([g*.98+34,g*1.02+34,g*.62+10],-1),0,255)[z]
    if k==205 and b==1: zalij(a,box(100,125,138,158))
    if k==211: pryc(a,(box(80,150,140,163))&vid&(np.minimum(g,b_)>150)&(b_>r-18)&(g>r-10)&~nd.binary_dilation(box(98,118,120,150) if not b else np.zeros_like(vid),np.ones((1,1))))
    if k==215 and b==0: zalij(a,box(112,128,112,124))
    if k==226 and b==0:
        z=vid&(r>110)&(b_>r-6)&(b_>120)&(np.maximum(b_,r)-g<74)&(g>104); t=(box(60,78,30,54)|box(131,153,2,30)|box(174,190,56,92)|box(86,97,80,90))&z; pryc(a,t|box(166,188,8,42)|(box(158,166,24,42)&z)); lb,n=nd.label(a[...,3]>0,np.ones((3,3))); s=nd.sum(a[...,3]>0,lb,range(1,n+1)); pryc(a,np.isin(lb,[i+1 for i in range(n) if s[i]<16]))
    if k==238: svit(a,*((68,30,26) if not b else (167,31,26)))
    if k==241 and b==1: pryc(a,box(92,106,36,62)&seda(a))
    if k==242 and b==1: pryc(a,box(128,146,134,150)&seda(a))
    if k==243 and b==0: pryc(a,box(144,172,54,82)&seda(a))
    if k==244 and b==0: pryc(a,box(148,176,34,60)&seda(a))
    if k==247:
        tan=vid&(r>g+6)&(g>b_+6)&(r-b_<95)&(r>120); sv=vid&(np.minimum(r,g)>150)&(np.abs(r-b_)<40)&(r>=b_-6)
        pryc(a,(box(66,77,132,144)|box(78,84,132,141)|box(66,96,154,163)|box(136,170,160,163)|box(40,55,62,82)|box(182,192,60,72))&(tan|sv) if not b else box(164,175,142,163)&(tan|sv))
    # osamocené zbytky do čtyř bodů pryč, dírky do dvou bodů zacelit
    v=a[...,3]>0; lb,n=nd.label(v,np.ones((3,3))); s=nd.sum(v,lb,range(1,n+1)); pryc(a,np.isin(lb,[i+1 for i in range(n) if s[i]<4])); v=a[...,3]>0; lb,n=nd.label(~v); s=nd.sum(~v,lb,range(1,n+1)); zalij(a,np.isin(lb,[i+1 for i in range(n) if s[i]<=2])); return a
# zrcadlově otočená záda: v souboji má hráčův Milmon stát čelem k soupeři, tedy doprava
ZRC=(22,31,32,35,41,124,232,245,246)
def fjord(a):
    """Fjordrake zezadu: tělo stálo doleva a hlava koukala doprava; tělo otočit, hlavu s parohy nechat"""
    y,x=np.mgrid[:a.shape[0],:a.shape[1]]; h=(a[...,3]>0)&(x<=139)&(((y<65)&(x>=85))|((y>=65)&(y<85)&(x>=96))|((y>=85)&(y<=95)&(x>=100)))
    t=a.copy(); t[h]=0; o=t[:,::-1].copy(); yy,xx=np.where(h); lb,n=nd.label(o[...,3]>0,np.ones((3,3))); sz=nd.sum(o[...,3]>0,lb,range(1,n+1)); o[np.isin(lb,[i+1 for i in range(n) if sz[i]<12])]=0; o[yy,xx+7]=a[yy,xx]; return o
def vse(R):
    """R: slovník 'druh_strana' → políčko; upraví na místě"""
    o={}
    for s in list(R): k,b=map(int,s.split('_')); R[s]=oprav(k,b,R[s].copy())
    for k in sorted({int(s.split('_')[0]) for s in R}):
        if 86<=k<=93 or f'{k}_1' not in R: continue
        q=zesvetli([R[f'{k}_{b}'] for b in(0,1)])
        if q: o[k]=round(q,2)
    print('zesvětlení',o)
    for k in ZRC:   # záda, která koukala od soupeře (6.7.1)
        R[f'{k}_1']=R[f'{k}_1'][:,::-1].copy()
    R['159_1']=fjord(R['159_1'])
    return R
if __name__=='__main__': np.savez_compressed(sys.argv[2],**vse(dict(np.load(sys.argv[1]))))
