import numpy as np, json, sys, unify as U
from PIL import Image,ImageDraw,ImageFont
"""python3 gemsheet.py výstup zoom sloupce id... : nahoře dnešní, dole nové (už v paletě hry)"""
G={}
for f_ in('gem2','gem3'): G.update(np.load(f'src/{f_}.npz')); N=json.load(open('t/names.json')); nm=lambda k:(N[str(k)] if isinstance(N,dict) else N[k])['n']
from scipy.cluster.vq import kmeans2
from scipy import ndimage as nd
import os
PA,PO=(np.load('src/pal3.npz')[q] for q in('PA','PO')); P2=np.load('src/pal42.npz')['P2']; P3=np.load('src/pal45.npz')['P']; PD=np.concatenate([PA,P2,P3]); SW=np.array([1,2.2,2.2])
def P4():
    """36 odstínů navíc pro Milmony z Gemini"""
    if os.path.exists('src/pal48.npz'): return np.load('src/pal48.npz')['P']
    R=[]
    for f in('src/gem.npz','src/gem2.npz'):
        g=np.load(f)
        for s in g.files:
            c=g[s]; v=U.lab(c[c[...,3]>0][:,:3]); v=v[np.random.RandomState(1).choice(len(v),1200)]; d=(((v[:,None]-PD[None])*SW)**2).sum(2).min(1); R.append(v[d>.0004])
    P=kmeans2(np.concatenate(R)*SW,36,iter=40,minit='++',seed=5)[0]/SW; np.savez('src/pal48.npz',P=P); return P
def hra(c,b):
    """obrázek má vlastní obrys: jen zarovnat na paletu hry, zalít dírky a smazat osamocené tečky"""
    o=U.grow(c); m=o[...,3]>127; hl,hn=nd.label(~m)
    if hn: hs=nd.sum(~m,hl,range(1,hn+1)); sm=np.isin(hl,[i+1 for i,q in enumerate(hs) if q<=3]); ix=nd.distance_transform_edt(~m,return_distances=False,return_indices=True); o[sm]=o[ix[0],ix[1]][sm]; m|=sm
    dl,dn=nd.label(m,U.X8); ds=nd.sum(m,dl,range(1,dn+1)); m&=~np.isin(dl,[i+1 for i,q in enumerate(ds) if q<=3]); L=U.lab(o[...,:3]); ed=U.edge(m); tel=nd.binary_dilation(nd.binary_opening(m,np.ones((5,5))),U.X8)   # blesky, jiskry a plamínky zůstanou bez obrysu
    e=ed&(L[...,0]<.42); z=ed&tel&~e; nb,ok=U.nearmean(L,m&~ed,m,1); nb=np.where(ok[...,None],nb,L); L[z]=U.ink(nb)[z]; e|=z
    PF=np.concatenate([PD,P4()]); r,_=U.quant(L,m,e,PF,np.concatenate([PO,PF[PF[:,0]<.45]]),50); r[~m]=0; return r
if __name__=='__main__':
    O=[np.array(Image.open(f'game_v491/assets/mons{b}.png').convert('RGBA')) for b in('','b')]; O=[np.concatenate([a,np.zeros((280,a.shape[1],4),np.uint8)]) for a in O]; z,c=int(sys.argv[2]),int(sys.argv[3]); ks=[int(a) for a in sys.argv[4:]]; w=190
    f=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf',18); W,H=2*w*z,2*140*z+8; S=Image.new('RGB',(W*c,H*((len(ks)+c-1)//c)),(150,182,150)); d=ImageDraw.Draw(S)
    for i,k in enumerate(ks):
        x,y=i%c*W,i//c*H
        for b in(0,1):
            for j,a in enumerate((O[b][k//10*140:k//10*140+140,k%10*236:k%10*236+236],hra(G[f'{k}_{b}'],b))): q=Image.fromarray(a[:,23:213]).resize((w*z,140*z),0); S.paste(q,(x+b*w*z,y+j*140*z+4),q)
        d.text((x+6,y+4),nm(k),font=f,fill=(20,34,24)); d.rectangle((x,y,x+W-1,y+H-1),outline=(80,110,84),width=2); d.line((x,y+140*z+4,x+W,y+140*z+4),fill=(110,140,112))
    S.save(sys.argv[1]); print(S.size)
