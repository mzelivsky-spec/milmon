"""Verze 6.4: odznaky a Milmoncenter z Milanových obrázků z Gemini (src/gem_predlohy). python3 mcenter.py složka"""
import numpy as np, cv2, sys, math
from PIL import Image
from scipy import ndimage as ndi
D=sys.argv[1]; S='src/gem_predlohy/'; rd=lambda n:cv2.cvtColor(cv2.imread(S+n+'.jpg'),cv2.COLOR_BGR2RGB).astype(np.float32)
def mriz(I,P):   # posun mřížky a střed každého políčka
    H,W=I.shape[:2]; best=None
    for dy in np.arange(-P/2,P/2,.4):
        for dx in np.arange(-P/2,P/2,.4):
            w,h=int((W-4)/P),int((H-4)/P); cx=np.clip(np.round(dx+(np.arange(w)+.5)*P).astype(int),0,W-1); cy=np.clip(np.round(dy+(np.arange(h)+.5)*P).astype(int),0,H-1); q=np.stack([I[np.clip(cy+a,0,H-1)][:,np.clip(cx+b,0,W-1)] for a in(-1,0,1) for b in(-1,0,1)]); s=q.std(0).mean()
            if best is None or s<best[0]: best=(s,np.median(q,0),dx,dy)
    print('mřížka',round(best[0],2),best[2:]); return best[1]
def paleta(px,n,it=14):
    """paleta, ve které přežijí i vzácné barvy (zlatá, červená): vážené k-means přes různé barvy"""
    px=px.reshape(-1,3); u,c=np.unique((px//6).astype(np.int32)@np.array([4096,64,1]),return_counts=True); X=np.stack([u//4096,u//64%64,u%64],1)*6.+3; w=c**.40; r=np.random.RandomState(1); C=[X[np.argmax(w)]]; d=((X-C[0])**2).sum(1)
    for _ in range(min(n,len(X))-1): i=np.argmax(d*w); C.append(X[i]); d=np.minimum(d,((X-X[i])**2).sum(1))
    C=np.array(C)
    for _ in range(it):
        l=np.argmin(((X[:,None]-C[None])**2).sum(2),1)
        for k in range(len(C)):
            m=l==k
            if m.any(): C[k]=(X[m]*w[m][:,None]).sum(0)/w[m].sum()
    return C.round().clip(0,255).astype(np.uint8)
def prirad(px,C): px=px.reshape(-1,3).astype(int); return np.concatenate([np.argmin(((px[i:i+20000,None]-C[None].astype(int))**2).sum(2),1) for i in range(0,len(px),20000)])
def kvant(a,n):   # paleta jen z neprůhledných bodů
    m=a[...,3]>0; C=paleta(a[m][:,:3],n); a[m,:3]=C[prirad(a[m][:,:3],C)]; return a
def odznaky():
    n=mriz(rd('odznaky'),5.2); bg=np.median(np.concatenate([n[0],n[-1]]),0); d=np.abs(n-bg).sum(2); m=d>42; lb,k=ndi.label(ndi.binary_dilation(m,iterations=2)); ob=[(o,i+1) for i,o in enumerate(ndi.find_objects(lb)) if (o[0].stop-o[0].start)>30]; ob.sort(key=lambda q:(q[0][0].start>n.shape[0]*.45,q[0][1].start)); print([(o[1].start,o[0].start,o[1].stop-o[1].start,o[0].stop-o[0].start) for o,_ in ob])
    out=Image.new('RGBA',(432,72)); de=Image.open(f'{D}/assets/deco.png').convert('RGBA')
    for q,(o,i) in enumerate(ob):
        a=n[o]; mm=m[o]&(lb[o]==i); fl=ndi.binary_fill_holes(mm)
        # šedé pozadí uvnitř okrasného rámu je díra
        gr=(np.abs(a-bg).sum(2)<30)&fl; g2,kk=ndi.label(gr); hol=np.zeros_like(gr)
        for t in range(1,kk+1): z=g2==t; hol|=z if z.sum()>=3 and np.abs(a[z].mean(0)-bg).sum()<20 else False
        al=fl&~hol; b=np.dstack([a,np.where(al,255,0)]).clip(0,255).astype(np.uint8); ys,xs=np.where(al); b=b[ys.min():ys.max()+1,xs.min():xs.max()+1]
        e=(b[...,3]>0)&~ndi.binary_erosion(b[...,3]>0); b=kvant(b,40); h,w=b.shape[:2]; im=Image.fromarray(b); out.paste(im,(q*72+(72-w)//2,(72-h)//2)); print(q,w,h)
        z=min(1,46/max(w,h)); c=b.astype(np.float32); A=c[...,3:]/255; W2,H2=round(w*z),round(h*z); p=cv2.resize(c[...,:3]*A,(W2,H2),interpolation=cv2.INTER_AREA); A2=cv2.resize(A[...,0],(W2,H2),interpolation=cv2.INTER_AREA); p=p/np.maximum(A2,.01)[...,None]; p=p+(p-cv2.GaussianBlur(p,(0,0),1))*.55; s=np.dstack([p,np.where(A2>.45,255,0)]).clip(0,255).astype(np.uint8); s=kvant(s,36); cell=Image.new('RGBA',(48,48)); cell.paste(Image.fromarray(s),((48-W2)//2,(48-H2)//2)); de.paste(cell,(q*48,0))
    out.save(f'{D}/assets/odznaky.png'); de.save(f'{D}/assets/deco.png'); v=Image.new('RGB',(1296,380),(120,40,60)); x=out.resize((1296,216),0); v.paste(x,(0,0),x); x=de.crop((0,0,288,48)).resize((864,144),0); v.paste(x,(0,226),x); v.save('t/bdg.png')
def mag(a): return (a[...,0]-a[...,1]>90)&(a[...,2]-a[...,1]>90)&(np.abs(a[...,0]-a[...,2])<70)
def zmens(I,al,w,h,ost=.7):
    A=al.astype(np.float32); p=cv2.resize(I*A[...,None],(w,h),interpolation=cv2.INTER_AREA); A2=cv2.resize(A,(w,h),interpolation=cv2.INTER_AREA); p=p/np.maximum(A2,.02)[...,None]; p=p+(p-cv2.GaussianBlur(p,(0,0),1.0))*ost; return p,A2>.5
SNH=('#f2f7ff','#bcd2ec')
def ven():
    I=rd('mcenter_ven'); al=~mag(I); al=ndi.binary_opening(al,iterations=1); lb,k=ndi.label(al); sz=ndi.sum(al,lb,range(1,k+1)); al=lb==(np.argmax(sz)+1); al=ndi.binary_erosion(al); ys,xs=np.where(al); I,al=I[ys.min():ys.max()+1,xs.min():xs.max()+1],al[ys.min():ys.max()+1,xs.min():xs.max()+1]; w=196; h=round(I.shape[0]*w/I.shape[1]); p,a=zmens(I,al,w,h); print('budova',w,h)
    # purpurový lem pryč
    m=a&(p[...,0]-p[...,1]>60)&(p[...,2]-p[...,1]>50); p[m]=p[m]*.25+np.array([30,24,34])*.75
    # trocha světla: předloha je na hru tmavá
    y=p/255; p=(np.power(np.clip(y,0,1),.90)*255); L=p.mean(2,keepdims=True); p=L+(p-L)*1.22
    e=a&~ndi.binary_erosion(a); p[e]=np.array([38,24,36]); base=np.dstack([p,np.where(a,255,0)]).clip(0,255).astype(np.uint8); base=kvant(base,170)
    st=np.zeros((h,w),bool); hsv=cv2.cvtColor(base[...,:3],cv2.COLOR_RGB2HSV); roof=a&(hsv[...,0]>92)&(hsv[...,0]<125)&(hsv[...,1]>30)&(np.arange(h)[:,None]<h*.53); roof=ndi.binary_closing(roof,iterations=2)&a; komin=np.zeros_like(a); out=Image.new('RGBA',(w,h*4)); r=np.random.RandomState(4); n=(3+r.rand(w)*2+np.interp(np.arange(w),np.arange(0,w+12,12),r.rand(w//12+2))*6)
    n=ndi.gaussian_filter1d(n,1.4); T=['#ffb0cc','#ffffff'],[],['#f0a030','#d85c28','#f8d050'],[]
    hx=lambda s:np.array([int(s[i:i+2],16) for i in(1,3,5)])
    for s in range(4):
        b=base.copy()
        if s==3:
            c=np.zeros((h,w)); 
            for y in range(1,h): c[y]=np.where(roof[y],np.where(roof[y-1],c[y-1]+1,1),0)
            z=roof&(c<=n[None]); b[z,:3]=hx('#f2f7ff'); b[roof&(c>n[None]-1.6)&(c<=n[None]),:3]=hx('#bcd2ec'); q=roof&(c>n[None])&(c<=n[None]+1); b[q,:3]=b[q,:3]*.72; top=roof&(c==1); b[top,:3]=hx('#ffffff'); ee=roof&~ndi.binary_erosion(a); b[ee,:3]=np.array([38,24,36])
            # sníh na komínech a zvoničce
            for x in range(w):
                yy=np.where(a[:,x])[0]
                if len(yy) and not roof[yy[0]:yy[0]+4,x].any() and yy[0]<h*.4: b[yy[0]:yy[0]+1,x,:3]=[38,24,36]; b[yy[0]+1:yy[0]+3,x,:3]=hx('#ffffff')
        else:
            Y,X=np.where(roof&ndi.binary_erosion(a,iterations=2))
            for k in r.randint(0,len(Y),[14,0,22][s]): b[Y[k],X[k]:X[k]+2,:3]=hx(T[s][r.randint(len(T[s]))])
        out.paste(Image.fromarray(b),(0,s*h))
    out.save(f'{D}/assets/mcenter.png'); v=Image.new('RGB',(w*2*3,h*3*2),(104,164,88))
    for s in range(4): x=out.crop((0,s*h,w,s*h+h)).resize((w*3,h*3),0); v.paste(x,(s%2*w*3,s//2*h*3),x)
    v.save('t/mc.png'); return h
def vnitrek():
    I=rd('mcenter_vnitrek'); p=cv2.resize(I,(560,420),interpolation=cv2.INTER_AREA); p=p+(p-cv2.GaussianBlur(p,(0,0),1.0))*.75; y=np.clip(p/255,0,1); p=np.power(y,.88)*255; L=p.mean(2,keepdims=True); p=L+(p-L)*1.22
    dk=cv2.resize(I,(560,420),interpolation=cv2.INTER_AREA).sum(2)<150; yy,xx=np.mgrid[:420,:560]; okr=(yy<17)|(xx<17)|(xx>543)|(yy>403)&((xx<240)|(xx>320)); p[okr&dk]=np.array([16,20,32])
    a=p.clip(0,255).astype(np.uint8); C=paleta(a,250); im=Image.fromarray(prirad(a,C).reshape(420,560).astype(np.uint8),'P'); im.putpalette(C.tobytes()); im.save(f'{D}/assets/center.png'); im.convert('RGB').resize((1120,840),0).save('t/mcv.png'); return p
def stul():
    """katedra navíc, aby za ní šlo stát: výřez z místnosti podle obrysu stolu"""
    R=np.array(Image.open(f'{D}/assets/center.png').convert('RGB')); x0,y0,x1,y1=325,96,379,140; b=R[y0:y1,x0:x1].copy(); a=np.zeros(b.shape[:2],np.uint8); a[7:43,1:52]=255; a[0:8,6:14]=255; a[1:8,28:49]=255; Image.fromarray(np.dstack([b,a])).save(f'{D}/assets/mstul.png')
if __name__=='__main__':
    for k in(sys.argv[2:] or('odznaky','ven','vnitrek','stul')): globals()[k]()
