"""Verze 6.6: domky, laboratoř, hvězdárna, síň velmistrů a jejich vnitřky z Milanových obrázků z Gemini. python3 mesta66.py složka [ven|vnitrky]"""
import numpy as np, cv2, sys, json
from PIL import Image, ImageDraw
from scipy import ndimage as ndi
import mcenter as mc
D=sys.argv[1]; T=28; hx=lambda s:np.array([int(s[i:i+2],16) for i in(1,3,5)],float)
def poly(sh,P):
    m=np.zeros(sh[:2],np.uint8)
    for p in P: cv2.fillPoly(m,[np.array(p,np.int32)],1)
    return m>0
def purp(p,a):   # purpurové zbytky klíče na okraji
    r,g,b=p[...,0],p[...,1],p[...,2]; m=a&(r>g+45)&(b>g+45)&(np.abs(r-b)<75)&(a&~ndi.binary_erosion(a,iterations=2)); p[m]=(p[m].min(1)*.8)[:,None]; return p
def hotovo(I,al,w,gm=1.,sa=1.15,n=110):
    ys,xs=np.where(al); I,al=I[ys.min():ys.max()+1,xs.min():xs.max()+1],al[ys.min():ys.max()+1,xs.min():xs.max()+1]; h=round(I.shape[0]*w/I.shape[1]); p,a=mc.zmens(I,al,w,h,.9); p=purp(p,a); p=np.power(np.clip(p/255,0,1),gm)*255; L=p.mean(2,keepdims=True); p=L+(p-L)*sa; e=a&~ndi.binary_erosion(a); p[e]=p[e]*.35+np.array([26,18,30])*.65; return mc.kvant(np.dstack([p,np.where(a,255,0)]).clip(0,255).astype(np.uint8),n)
def obdobi(b,seed,strecha=None,vys=.8):
    """jaro květy, podzim listí, zima sníh na střeše a na všech hranách, které míří nahoru"""
    h,w=b.shape[:2]; a=b[...,3]>0; r=np.random.RandomState(seed); g=b[...,:3].astype(float).mean(2); up=np.zeros((h,w),bool); up[3:]=(g[3:]-g[1:-2]>34)&(g[3:]>g[2:-1]+6); lab,c=ndi.label(up,np.ones((3,3))); hr=np.zeros_like(up); O=[]
    for i,o in enumerate(ndi.find_objects(lab),1): hr[o]|=(lab[o]==i)&(o[1].stop-o[1].start>=5)
    if strecha is not None: hr&=~strecha
    for s in range(4):
        q=b.copy()
        if s==3:
            nn=ndi.gaussian_filter1d(2.6+np.interp(np.arange(w),np.arange(0,w+9,9),r.rand(w//9+2))*(8 if strecha is not None else 5),1.2); sn=np.zeros((h,w))
            for x in range(w):
                yy=np.where(strecha[:,x] if strecha is not None and strecha[:,x].any() else a[:,x])[0]
                if not len(yy): continue
                t=yy[0]; m=min(int(round(nn[x])),14)
                if strecha is not None and t>14: continue
                sn[t+1:t+1+m,x]=1; sn[min(t+m,h-1),x]=2
                yy=np.where(a[:,x])[0]
                if yy[0]<t-2: sn[yy[0]+1:yy[0]+3,x]=1
            if strecha is None or vys: sn[hr&(np.arange(h)[:,None]<h*vys)&a]=1
            sn[~a]=0; q[sn==1,:3]=hx('#f2f7ff'); q[sn==2,:3]=hx('#bcd2ec'); e=a&~ndi.binary_erosion(a); q[e,:3]=[34,26,40]
        elif s!=1:
            z=(strecha if strecha is not None else hr&(np.arange(h)[:,None]<h*vys))&ndi.binary_erosion(a,iterations=2); Y,X=np.where(z); C=['#ffb0cc','#ffffff'] if s==0 else ['#f0a030','#d85c28','#f8d050']
            if len(Y):
                for j in r.randint(0,len(Y),10 if s==0 else 18): q[Y[j],X[j]:X[j]+2,:3]=hx(C[r.randint(len(C))])
        O.append(q)
    return O
def ven():
    out={}; I=mc.rd('d1_domy'); K=mc.mag(I)
    # čtyři domky: střecha a komín, stěna s dveřmi posunutými na druhé políčko zleva
    for i,(nm,x0) in enumerate((('house',70),('house_b',382),('house_y',695),('house_p',1007))):
        q=I[250:488,x0:x0+268].copy(); al=np.zeros(q.shape[:2],bool); al[20:130,0:268]=True; al[2:62,28:66]=True; al[128:,10:258]=True; al&=~ndi.binary_dilation(K[250:488,x0:x0+268])
        w=q[128:].copy(); L=[(10,24),(39,84),(100,166),(165,184),(165,184),(184,232),(224,258)]   # o 33 bodů doleva: ubrat vlevo, přidat vpravo
        seg=[w[:,a:b] for a,b in L]; n=np.concatenate(seg,1); 
        n=cv2.resize(n,(248,n.shape[0]),interpolation=cv2.INTER_AREA) if n.shape[1]!=248 else n; q[128:,10:258]=n; al[128:,10:258]=True
        b=hotovo(q,al,112,.98,1.06); h=b.shape[0]; st=np.zeros(b.shape[:2],bool); st[int(20*.4179)+1:int(129*.4179)]=True; st&=b[...,3]>0; kom=np.zeros_like(st); kom[:int(62*.4179),int(28*.4179):int(66*.4179)+1]=True; st&=~kom; out[nm]=(b,st)
        if nm=='house':   # zelená střecha z červené
            g=b.copy(); z=np.zeros_like(st); z[int(18*.4179):int(131*.4179)]=True; hs=cv2.cvtColor(g[...,:3],cv2.COLOR_RGB2HSV); m=z&(b[...,3]>0)&((hs[...,0]<12)|(hs[...,0]>168))&(hs[...,1]>70); hs[m,0]=60; hs[m,2]=(hs[m,2]*.84).astype(np.uint8); hs[m,1]=(hs[m,1]*.60).astype(np.uint8); g[m,:3]=cv2.cvtColor(hs,cv2.COLOR_HSV2RGB)[m]; out['house2']=(g,st)
    I=mc.rd('d2_lab'); K=ndi.binary_dilation(mc.mag(I)); m=poly(I.shape,[[(344,296),(486,296),(486,545),(346,545)],[(480,110),(866,110),(866,576),(480,576)],[(858,296),(1002,296),(1002,545),(858,545)],[(604,540),(740,540),(740,594),(604,594)]])&~K; out['lab']=(hotovo(I,m,196,.96,1.14,130),None)
    I=mc.rd('d3_hvezdarna'); K=ndi.binary_dilation(mc.mag(I)); m=poly(I.shape,[[(405,280),(540,230),(480,60),(860,60),(860,230),(940,280),(940,556),(880,590),(740,612),(740,650),(604,650),(604,612),(470,590),(405,556)]])&~K; out['obs']=(hotovo(I,m,110,.80,1.2,120),None)
    I=mc.rd('d4_sin'); K=ndi.binary_dilation(mc.mag(I)); m=poly(I.shape,[[(205,30),(1140,30),(1140,562),(205,562)],[(397,540),(947,540),(947,604),(397,604)],[(478,590),(868,590),(868,668),(478,668)]])&~K; out['kolo']=(hotovo(I,m,224,1.0,1.12,140),None)
    pos={}; x=0; H=max(b.shape[0] for b,_ in out.values()); W=sum(b.shape[1] for b,_ in out.values()); im=np.zeros((H*4,W,4),np.uint8)
    for k,(b,st) in out.items():
        h,w=b.shape[:2]
        for s,q in enumerate(obdobi(b,len(k)+w+h,st,.8 if st is None else 0)): im[s*H:s*H+h,x:x+w]=q
        pos[k]=[x,w,h]; x+=w
    Image.fromarray(im).save(f'{D}/assets/domy.png'); print('DOV',H,json.dumps(pos)); v=Image.new('RGB',(W,H*4),(104,164,88)); t=Image.fromarray(im); v.paste(t,(0,0),t); v.resize((W*2,H*8),0).crop((0,H*2,W*2,H*8)).save('t/domy.png')
def vnitrek(n,x0,y0,cw,ch,P,gm,sa,bg,zrc=0,uprava=None):
    I=mc.rd(n); k=ndi.binary_dilation(mc.mag(I),iterations=2); W,H=cw*T,ch*T; M=np.float32([[T/P,0,-x0*T/P],[0,T/P,-y0*T/P]]); q=I.copy(); q[k]=hx(bg); s=T/P; b=cv2.GaussianBlur(q,(0,0),max(.01,.42/s-.3)); p=cv2.warpAffine(q,M,(W,H),flags=cv2.INTER_AREA,borderValue=tuple(hx(bg))); 
    X0,Y0=int(round(x0)),int(round(y0)); X1,Y1=int(round(x0+cw*P)),int(round(y0+ch*P)); pad=np.full((Y1-Y0,X1-X0,3),hx(bg),np.float32); a0,b0=max(0,X0),max(0,Y0); c=q[b0:min(Y1,I.shape[0]),a0:min(X1,I.shape[1])]; pad[b0-Y0:b0-Y0+c.shape[0],a0-X0:a0-X0+c.shape[1]]=c; p=cv2.resize(pad,(W,H),interpolation=cv2.INTER_AREA); p=p+(p-cv2.GaussianBlur(p,(0,0),1.0))*.75; p=np.power(np.clip(p/255,0,1),gm)*255; L=p.mean(2,keepdims=True); p=(L+(p-L)*sa).clip(0,255)
    if uprava: p=uprava(p)
    if zrc: p=p[:,::-1]
    return p.astype(np.uint8)
def uloz(k,p):
    C=mc.paleta(p,250,8); im=Image.fromarray(mc.prirad(p,C).reshape(p.shape[:2]).astype(np.uint8),'P'); im.putpalette(C.tobytes()); im.save(f'{D}/assets/{k}.png')
def sit(k,p,z=2):
    im=Image.fromarray(p).resize((p.shape[1]*z,p.shape[0]*z),0); d=ImageDraw.Draw(im,'RGBA')
    for x in range(0,p.shape[1]+1,T): d.line((x*z,0,x*z,im.height),fill=(255,255,0,110))
    for y in range(0,p.shape[0]+1,T): d.line((0,y*z,im.width,y*z),fill=(255,255,0,110))
    for x in range(p.shape[1]//T):
        for y in range(p.shape[0]//T): d.text((x*T*z+3,y*T*z+2),f'{x},{y}',fill=(255,255,255,230),stroke_width=1,stroke_fill=(0,0,0,255))
    im.save(f't/sit_{k}.png')
def odstin(ds,lo,hi,sat=1.,val=1.,mn=60):   # posune odstín jen u barev v rozsahu (koberce, přehoz, stěna)
    def f(p):
        h=cv2.cvtColor(p.astype(np.uint8),cv2.COLOR_RGB2HSV).astype(np.int32); m=(h[...,0]>=lo)&(h[...,0]<=hi)&(h[...,1]>mn); h[m,0]=(h[m,0]+ds)%180; h[m,1]=np.clip(h[m,1]*sat,0,255); h[m,2]=np.clip(h[m,2]*val,0,255); return cv2.cvtColor(h.clip(0,255).astype(np.uint8),cv2.COLOR_HSV2RGB).astype(np.float32)
    return f
def stena(c,k):   # jiná barva omítky
    def f(p): 
        q=p.copy(); y=np.zeros(p.shape[:2],bool); y[int(.6*T):int(3.2*T)]=True; h=cv2.cvtColor(p.astype(np.uint8),cv2.COLOR_RGB2HSV); m=y&(h[...,1]<95)&(h[...,2]>150); q[m]=q[m]*(1-k)+q[m].mean(1,keepdims=True)*hx(c)/255*1.1*k; return q
    return f
def vnitrky():
    P=57.6; A=(P,P,18,13,P)
    for k,z,u in(('home',0,None),('h1',0,stena('#dceaf4',.75)),('h2',1,stena('#f4e2c0',.4)),('h3',0,stena('#e4f0d0',.8)),('h4',1,stena('#ecdcf4',.8))): p=vnitrek('v1_dum',*A,.90,1.10,'#101420',z,u); uloz(k,p); sit(k,p) if k in('home','h2') else 0
    p=vnitrek('v5_pokoj',*A,.90,1.10,'#101420'); uloz('pokoj',p)
    p=vnitrek('v2_lab',*A,.92,1.12,'#101420'); uloz('lab',p); sit('lab',p)
    p=vnitrek('v3_hvezdarna',*A,.80,1.16,'#101420'); uloz('obs',p); sit('obs',p)
    Q=692.4/18; p=vnitrek('v4_sin',576-10*Q,864-22*Q,20,22,Q,1.06,1.12,'#141018'); uloz('kolo',p); sit('kolo',p)
if __name__=='__main__':
    for k in(sys.argv[2:] or('ven','vnitrky')): globals()[k]()
