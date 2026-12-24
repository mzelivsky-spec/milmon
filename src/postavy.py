"""Milan, DomiDick a Barča z obrázků z 24. 12. večer (mřížka 5,24 bodu) → tři řady v chars.png (25, 26, 27). python3 postavy.py složka_hry"""
import numpy as np, sys, cv2
from PIL import Image
from scipy.cluster.vq import kmeans2
P=5.24; SL=((250,480),(590,790),(860,1080)); RD=((38,362),(410,734))
def mriz(I,m,x0,y0,w,h):
    """najde posun mřížky tak, aby uvnitř políček byly co nejstejnější barvy, a vezme střed každého políčka"""
    best=None
    for dy in np.arange(-3,3.1,.5):
        for dx in np.arange(-3,3.1,.5):
            cx=np.round(x0+dx+(np.arange(w)+.5)*P).astype(int); cy=np.round(y0+dy+(np.arange(h)+.5)*P).astype(int); q=np.stack([I[np.clip(cy+a,0,I.shape[0]-1)][:,np.clip(cx+b,0,I.shape[1]-1)] for a in(-1.0,0,1) for b in(-1,0,1)] if False else [I[np.clip(cy+a,0,I.shape[0]-1)][:,np.clip(cx+b,0,I.shape[1]-1)] for a in(-2,0,2) for b in(-2,0,2)])
            s=q.std(0).mean()
            if best is None or s<best[0]: best=(s,np.median(q,0))
    return best[1]
def postava(f):
    I=np.array(Image.open(f'src/gem_predlohy/{f}-image.jpg').convert('RGB')).astype(np.float32); m=~((I[...,0]>205)&(I[...,2]>190)&(I[...,1]<85)&(np.abs(I[...,0]-I[...,2])<62)); O={}
    for c,(a,b) in enumerate(SL):
        for r,(u,v) in enumerate(RD):
            ys,xs=np.where(m[u:v,a:b]); x0,y0=xs.min()+a,ys.min()+u; w=int(round((xs.max()+a+1-x0)/P))+2; h=int(round((ys.max()+u+1-y0)/P))+2
            q=mriz(I,m,x0-P,y0-P,w,h); r_,g_,b_=q[...,0],q[...,1],q[...,2]; k=~((r_>205)&(b_>190)&(g_<85)&(np.abs(r_-b_)<62))
            # nádech od růžového pozadí: R i B stejně vysoko nad G (fialová mikina má B výrazně nad R, růžová bunda R nad B)
            t=np.minimum(r_,b_)-g_; pr=(np.abs(r_-b_)<48)&k; vz=np.zeros(k.shape,int); vz[1:]+=~k[:-1]; vz[:-1]+=~k[1:]; vz[:,1:]+=~k[:,:-1]; vz[:,:-1]+=~k[:,1:]
            k&=~(pr&(t>95)&(vz>=1)); j=pr&k&(t>14); q=q.copy(); f_=np.maximum(g_,30); q[j,0]=(f_*1.12)[j]; q[j,2]=(f_*1.10)[j]; q[j,1]=f_[j]
            vz=np.zeros(k.shape,int); vz[1:]+=~k[:-1]; vz[:-1]+=~k[1:]; vz[:,1:]+=~k[:,:-1]; vz[:,:-1]+=~k[:,1:]; e=k&(vz>=1)&(q[...,0]>100)&(q[...,0]<225)&(q[...,2]>q[...,1]+12)&(q[...,0]>q[...,2]+25); q[e,2]=(q[...,1]+(q[...,2]-q[...,1])*.2)[e]; q[e,0]*=.92   # obrys kůže a vlasů do hněda, ne do růžova
            O[c,r]=(q,k,x0-P,y0-P)
    v=np.concatenate([q[k] for q,k,_,_ in O.values()]); C,_=kmeans2(v,34,iter=40,minit='++',seed=3); R={}
    for s,(q,k,x0,y0) in O.items():
        o=np.zeros(k.shape+(4,),np.uint8); o[k,:3]=np.clip(C[((q[k][:,None]-C[None])**2).sum(2).argmin(1)],0,255); o[k,3]=255; R[s]=(o,x0,y0)
    return R
def vloz(c,o,x,y):
    for j in range(o.shape[0]):
        for i in range(o.shape[1]):
            if o[j,i,3] and 0<=y+j<64 and 0<=x+i<64: c[y+j,x+i]=o[j,i]
def stin(y0,y1,x0=20,x1=46):
    c=np.zeros((64,64,4),np.uint8); Y,X=np.mgrid[0:64,0:64]; c[((X+.5-(x0+x1)/2)/((x1-x0)/2))**2+((Y+.5-(y0+y1)/2)/((y1-y0)/2))**2<=1]=(0,0,0,64); return c
def osa(o):
    """střed těla: dolní půlka postavy"""
    ys,xs=np.where(o[int(o.shape[0]*.62):,:,3]>0); return (xs.min()+xs.max()+1)/2
def rada(f,pul):
    R=postava(f); A=np.zeros((256,256,4),np.uint8)
    for c,row in ((0,0),(1,1),(2,3)):
        S,sx,sy=R[c,0]; T,tx,ty=R[c,1]; ax=osa(S); X=int(round(32.5-ax)); hs=np.where(S[...,3].any(1))[0]; ht=np.where(T[...,3].any(1))[0]
        dno=62 if c==1 else 60; Y=dno-(hs.max()+1); Yt=Y+hs.min()+2-ht.min(); Xt=X+int(round((tx-sx)/P))
        s=stin(52,62) if c==0 else stin(54,64) if c==2 else stin(54,64,20,44); a=s.copy(); vloz(a,S,X,Y); b=s.copy(); vloz(b,T,Xt,Yt)
        if c==1: d=b.copy()
        else:
            # druhý krok: nohy a ruce zrcadlově, hlava a trup zůstanou
            e=np.zeros((64,64,4),np.uint8); vloz(e,T,Xt,Yt); z=e[:,::-1]; z=np.roll(z,1,1); d=s.copy(); hip=Yt+ht.min()+int((ht.max()-ht.min())*.74); krk=Yt+ht.min()+int((ht.max()-ht.min())*.50)
            for y in range(64):
                for x in range(64):
                    q=z[y,x] if y>=hip or (y>=krk and abs(x+.5-32.5)>pul) else e[y,x]
                    if q[3]: d[y,x]=q
        for i,fr in enumerate((a,b,a,d)): A[row*64:row*64+64,i*64:i*64+64]=fr
        if c==1:
            for i in range(4): A[128:192,i*64:i*64+64]=A[64:128,i*64:i*64+64][:,::-1]
    return A
if __name__=='__main__':
    D=sys.argv[1]; Z=np.array(Image.open('game_v58/assets/chars.png').convert('RGBA')); L=[rada('451fddd6',10),rada('b37c0988',10),rada('e6a4a6ec',11)]
    o=np.concatenate([Z]+L,1); Image.fromarray(o).save(D+'/assets/chars.png'); print(o.shape)
    v=Image.new('RGB',(3*256*2,512),'#6c9c78')
    for i,a in enumerate(L): q=Image.fromarray(a).resize((512,512),0); v.paste(q,(i*512,0),q)
    v.save('t/postavy.png')
