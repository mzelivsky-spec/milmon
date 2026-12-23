"""Pokoje 4.7: tapety, prkna, dlaždice, koberce, okna se závěsy a modelovaný nábytek. Obrázky mají stejné rozměry jako dřív, průchodnost se nemění."""
import json,math,numpy as np
from PIL import Image,ImageDraw
T=28; N=dict(np.load('src/nabytek.npz')); RS=np.random.RandomState
hx=lambda s:np.array([int(s[i:i+2],16) for i in(1,3,5)],float)
class R:
    def __init__(s,w,h,seed=1): s.w,s.h=w*T,h*T; s.a=np.zeros((s.h,s.w,3)); s.r=RS(seed); s.okna=[]
    def f(s,x,y,w,h,c,al=1.):
        x,y,w,h=map(int,(round(x),round(y),round(w),round(h))); c=hx(c) if isinstance(c,str) else np.asarray(c,float); q=s.a[max(0,y):max(0,y+h),max(0,x):max(0,x+w)]; q[:]=q*(1-al)+c*al
    def mul(s,x,y,w,h,k): q=s.a[max(0,int(y)):max(0,int(y+h)),max(0,int(x)):max(0,int(x+w))]; q*=k
    def el(s,cx,cy,rx,ry,c,al=1.):
        yy,xx=np.mgrid[:s.h,:s.w]; m=((xx-cx)/rx)**2+((yy-cy)/ry)**2<=1; s.a[m]=s.a[m]*(1-al)+hx(c)*al
    def spr(s,i,x,y):
        """x střed, y spodek"""
        h,w=i.shape[:2]; X=int(round(x-w/2)); Y=int(round(y-h)); 
        for j in range(h):
            for k in range(w):
                if i[j,k,3]>127 and 0<=Y+j<s.h and 0<=X+k<s.w: s.a[Y+j,X+k]=i[j,k,:3]
    def nab(s,k,x,y,st=1,flip=0):
        i=N[k]; i=i[:,::-1] if flip else i; h,w=i.shape[:2]
        if st:
            yy,xx=np.mgrid[:s.h,:s.w]; m=((xx-x-1.5)/(w/2+2))**2+((yy-y+2.4)/5.2)**2<=1; s.a[m]*=(.74,.70,.72)
            m=(xx>=x-w/2+2)&(xx<x+w/2+3)&(yy>=y-3)&(yy<y+2.4); s.a[m]*=(.82,.79,.80)
        s.spr(i,x,y)
    def zed(s,c,vz,lam,H=2*T,kresba='pruh'):
        """tapeta se vzorem, lišta, dřevěné obložení"""
        c=hx(c); v=hx(vz); s.f(0,0,s.w,H,c)
        for x in range(0,s.w,14):
            if kresba=='pruh': s.f(x,0,7,H,c*.965+v*.035); s.f(x+3,0,1,H,c*.86+v*.14)
            if kresba in('kvet','hvez'):
                for j,y in enumerate(range(11,37,9)):
                    X=x+(7 if j%2 else 0)+2
                    for a,b in((0,-1),(-1,0),(1,0),(0,1)): s.f(X+a,y+b,1,1,c*.55+v*.45)
                    s.f(X,y,1,1,'#ffffff' if kresba=='hvez' else '#f8d878')
            if kresba=='kost':
                for j,y in enumerate(range(8,38,10)): s.f(x+(7 if j%2 else 0)+2,y,3,3,c*.78+v*.22); s.f(x+(7 if j%2 else 0)+3,y+1,1,1,c*1.03)
        g=np.linspace(1.05,.93,H)[:,None,None]; s.a[:H]*=g
        L=hx(lam); s.f(0,0,s.w,3,L*.62); s.f(0,3,s.w,2,L*1.18); s.f(0,5,s.w,1,L*.55); s.mul(0,6,s.w,3,.88)
        y=H-18; s.f(0,y,s.w,18,L); s.f(0,y-1,s.w,1,L*.50); s.f(0,y,s.w,2,L*1.28); s.f(0,y+2,s.w,1,L*.70)
        for x in range(0,s.w,14): s.f(x+2,y+5,10,8,L*.88); s.f(x+2,y+5,10,1,L*.66); s.f(x+2,y+5,1,8,L*.70); s.f(x+2,y+12,10,1,L*1.16); s.f(x+11,y+5,1,8,L*1.12)
        s.f(0,H-3,s.w,2,L*.82); s.f(0,H-1,s.w,1,L*.45)
    def prkna(s,c,H=2*T):
        c=hx(c); 
        for y in range(H,s.h,7):
            x=-s.r.randint(0,40)
            while x<s.w:
                w=s.r.randint(30,62); k=c*(1+s.r.uniform(-.055,.05)); k=k*np.array([1,1+s.r.uniform(-.012,.012),1+s.r.uniform(-.03,.02)]); s.f(x,y,w,7,k); s.f(x,y,w,1,k*1.075); s.f(x,y+6,w,1,k*.80); s.f(x+w-1,y,1,7,k*.76); s.f(x,y+1,1,5,k*1.05)
                for _ in range(2): a=s.r.randint(3,max(4,w-12)); s.f(x+a,y+s.r.randint(2,5),s.r.randint(5,11),1,k*.93)
                if s.r.rand()<.16: a=s.r.randint(6,w-8); s.f(x+a,y+3,3,2,k*.80); s.f(x+a+1,y+3,1,1,k*.68)
                x+=w
        s.ao(H)
    def dlazba(s,c1,c2,H=2*T,sp=.88):
        a,b=hx(c1),hx(c2)
        for y in range(H//T,s.h//T):
            for x in range(s.w//T):
                k=(a if (x+y)%2 else b)*(1+s.r.uniform(-.016,.016)); X,Y=x*T,y*T; s.f(X,Y,T,T,k*sp); s.f(X+1,Y+1,T-2,T-2,k); s.f(X+1,Y+1,T-2,1,k*1.05); s.f(X+1,Y+1,1,T-2,k*1.04); s.f(X+1,Y+T-2,T-2,1,k*.95); s.f(X+T-2,Y+1,1,T-2,k*.96)
                for i in range(6): s.f(X+5+i,Y+12-i,2,1,np.minimum(255,k*1.055)); s.f(X+10+i,Y+13-i,1,1,np.minimum(255,k*1.045))
        s.ao(H)
    def ao(s,H):
        for i in range(12): s.a[H+i]*=1-.24*(1-i/12)**1.6
        for i in range(9): k=1-.13*(1-i/9)**1.5; s.a[H:,i]*=k; s.a[H:,s.w-1-i]*=k
        for i in range(6): s.a[s.h-1-i]*=1-.10*(1-i/6)
    def okno(s,x,w,za,y=9,h=27,pole=1,venku='den'):
        """okno se závěsy a světlem na podlaze"""
        W=hx('#f4ead8'); s.okna.append([int(x+3),y+3,int(w-6),h-6]); s.mul(x-1,y+2,w+4,h+3,.82); s.f(x,y,w,h,'#5c4434'); s.f(x+1,y+1,w-2,h-2,W); s.f(x+3,y+3,w-6,h-6,'#7cc4ec')
        for i in range(h-6): t=i/(h-7); s.f(x+3,y+3+i,w-6,1,hx('#6cb8ec')*(1-t)+hx('#d8f2fc')*t)
        for cx,cy,q in((x+w*.32,y+9,5),(x+w*.44,y+8,4),(x+w*.72,y+13,4)): 
            for j in range(-2,2): s.f(max(x+3,cx-q+abs(j)),cy+j,min(q*2-abs(j)*2,x+w-3-cx+q),1,'#ffffff',.85)
        for i in range(int(w-6)): hh=5+2.4*math.sin(i*.21+x)+1.2*math.sin(i*.6); s.f(x+3+i,y+h-3-hh,1,hh,'#6cb860'); s.f(x+3+i,y+h-3-hh,1,1,'#9cd884')
        s.f(x+w/2-1,y+2,2,h-4,W); s.f(x+3,y+h*.45,w-6,2,W); s.f(x+w/2+1,y+3,1,h-6,'#8c98a4',.4); s.f(x-2,y+h-1,w+4,4,W); s.f(x-2,y+h+2,w+4,1,'#a08c74'); s.f(x-2,y+h-1,w+4,1,'#ffffff')
        for i in range(5): s.f(x+6+i,y+13-i*2,1,3,'#ffffff',.75); s.f(x+9+i,y+13-i*2,1,3,'#ffffff',.45)
        Z=hx(za); s.f(x-6,y-4,w+12,2,'#6c4424'); s.f(x-7,y-5,2,4,'#f0c050'); s.f(x+w+5,y-5,2,4,'#f0c050'); s.f(x-5,y-2,w+10,4,Z*.94)
        for i in range(int(w+10)): (i%5<3) and s.f(x-5+i,y+2,1,1+(i%5==1),Z*.94)
        for sd in(0,1):
            for i in range(9):
                k=[1.08,1.0,.86,1.04,.94,.80,1.02,.92,.78][i]; X=x-5+i if not sd else x+w+4-i; L=h-1-(0 if i<5 else (i-4)*3.2); s.f(X,y-1,1,L,np.minimum(255,Z*k)); 
            X=x-5 if not sd else x+w-2; s.f(X,y+h*.6,7,2,'#f0c860')
        if pole:
            yy,xx=np.mgrid[:s.h,:s.w]
            for a,b in((3,w/2-2),(w/2+2,w-3)):
                for c,d in((62,86),(90,118)): m=(yy>=c)&(yy<d)&(xx>=x+a+(yy-56)*.30)&(xx<x+b+(yy-56)*.42); s.a[m]=np.minimum(255,s.a[m]*np.array([1.10,1.09,1.03])+np.array([7,6,1]))
    def obraz(s,x,y,w,h,k):
        s.mul(x+1,y+2,w,h,.80); s.f(x,y,w,h,'#6c4420'); s.f(x+1,y+1,w-2,h-2,'#e0a848'); s.f(x+2,y+2,w-4,h-4,'#7c4c20'); X,Y,W_,H_=x+3,y+3,w-6,h-6; s.f(X,Y,W_,H_,'#a8dcf4')
        if isinstance(k,np.ndarray): s.f(X,Y,W_,H_,'#c8e4dc'); i=Image.fromarray(k).resize((W_,H_),Image.LANCZOS); i=np.array(i).astype(float); m=i[...,3:]/255; q=s.a[Y:Y+H_,X:X+W_]; q[:]=q*(1-m)+i[...,:3]*m; return
        if k=='hory':
            for i in range(W_): t=abs((i%11)-5.5); s.f(X+i,Y+H_*.30+t*.9,1,H_-H_*.30-t*.9,'#6c80b0'); (t<2.4) and s.f(X+i,Y+H_*.30+t*.9,1,2,'#ffffff')
            s.f(X,Y+H_*.76,W_,H_-round(H_*.76),'#6cb060')
        elif k=='more': s.f(X,Y+H_*.5,W_,H_-round(H_*.5),'#3c84c8'); s.f(X+W_*.6,Y+2,3,3,'#fff0a0'); s.f(X+3,Y+H_*.45,5,2,'#b06030'); s.f(X+5,Y+H_*.2,1,4,'#ffffff'); [s.f(X+i*4+1,Y+H_*.72+(i%2)*2,3,1,'#a8d8f4') for i in range(W_//4)]
        elif k=='srdce': s.f(X,Y,W_,H_,'#fff0ec'); cx,cy=X+W_/2,Y+H_/2; [s.f(cx-l/2+o,cy-3+j,l,1,'#f05878') for j,(l,o) in enumerate(((3,-2.5),(3,2.5))) for j in(0,)]; [s.f(cx-l/2,cy-2+j,l,1,'#f05878') for j,l in enumerate((8,8,6,4,2))]
        elif k=='mapa':
            s.f(X,Y,W_,H_,'#e8d8a8'); 
            for i in range(26): a=s.r.rand()*W_; b=s.r.rand()*H_; s.f(X+a*.86,Y+b*.80,3,2,['#8cb868','#c8a868','#78b0d8'][i%3])
            s.f(X+W_*.6,Y+H_*.4,2,2,'#e04040')
        elif k=='hvezdy':
            s.f(X,Y,W_,H_,'#141c48'); p=[(X+3+i*(W_-6)/4,Y+4+(i*5)%(H_-7)) for i in range(5)]
            for (a,b),(c,d) in zip(p,p[1:]): [s.f(a+(c-a)*t,b+(d-b)*t,1,1,'#5c78c0') for t in np.linspace(0,1,12)]
            [s.f(a-.5,b-.5,2,2,'#fff4c0') for a,b in p]
    def hodiny(s,x,y): s.mul(x-7,y-5,16,15,.86); s.el(x,y,7.6,7.6,'#6c4420'); s.el(x,y,6.4,6.4,'#fff8e8'); s.f(x,y-4,1,5,'#303848'); s.f(x,y,4,1,'#303848'); [s.f(x+dx,y+dy,1,1,'#c04040') for dx,dy in((0,-6),(5,0),(0,5),(-6,0))]
    def police(s,x,y,w): s.mul(x,y+4,w,3,.84); s.f(x,y,w,3,'#9c6434'); s.f(x,y,w,1,'#d49c5c'); s.f(x,y+3,w,1,'#5c3418')
    def kober(s,cx,cy,rx,ry,L):
        s.el(cx+1,cy+2,rx+1,ry+1,'#3c2418',.30)
        for i,(k,c) in enumerate(L): s.el(cx,cy,rx*k,ry*k,c)
        n=int(rx*1.1)
        for i in range(n): a=i*math.tau/n; s.f(cx+math.cos(a)*rx*.80-.5,cy+math.sin(a)*ry*.80-.5,2,1.4,L[0][1] if i%2 else '#fff4d8')
        for i in range(8): a=i*math.tau/8; x,y=cx+math.cos(a)*rx*.38,cy+math.sin(a)*ry*.38; s.f(x-2,y,4,1,'#fff4d8'); s.f(x-.5,y-1.5,1,4,'#fff4d8')
    def rohoz(s,x,y,w,c):
        c=hx(c); s.f(x+1,y+2,w,20,'#2c1c18',.25); s.f(x,y,w,20,c*.62); s.f(x+1,y+1,w-2,18,c); s.f(x+3,y+3,w-6,14,c*.80); s.f(x+4,y+4,w-8,12,c*1.06)
        for i in range(0,int(w-14),8): s.f(x+8+i,y+8,3,1,'#fff0c8'); s.f(x+9+i,y+7,1,3,'#fff0c8'); s.f(x+8+i,y+12,3,1,'#f0b850')
        for i in range(0,int(w),3): s.f(x+i,y+20,1,2,c*.9)
    def save(s,k): Image.fromarray(np.clip(s.a,0,255).astype(np.uint8)).save(f'game/assets/{k}.png'); OK[k]=s.okna
OK={}
def zrc(s,x): return s.w-x
def dum(k,zv,vz,lam,pod,kob,za,mir=0,kres='kvet',post='postel1',st='stul1',kv='kvet0',kn='knih1',ob=(),krb=0,seed=1,extra=None):
    s=R(10,8,seed); X=(lambda x:s.w-x) if mir else (lambda x:x); s.zed(zv,vz,lam,kresba=kres); s.prkna(pod); 
    # koberec, rohožka
    s.kober(140,146,54,27,kob); s.rohoz(112,199,56,'#b83c40' if not mir else '#4870b8')
    s.okno(X(141)-20 if mir else 121,40,za)
    for a in ob: getattr(s,a[0])(*[(X(v)-(a[3] if a[0]!='hodiny' else 0) if mir and i==0 else v) for i,v in enumerate(a[1:])])
    s.nab(kn,X(28),83); s.nab('krb' if krb else 'kuchyn',X(224),82,flip=mir); s.nab(post,X(14)+(.5 if mir else 0),166); s.nab(st,140,141); s.nab(kv,X(266),195)
    if extra: extra(s,X)
    s.save(k); return s
def portret(i,box):
    import mons5
    o=mons5.go(i,3.0); x0,y0,x1,y1=box; h,w=o.shape[:2]; return o[int(h*y0):int(h*y1),int(w*x0):int(w*x1)]
if __name__=='__main__':
    TA=portret('ta1',(.02,.0,.66,.52)); KI=portret('ki1',(.10,.0,.62,.54))
    def domov(s,X):
        s.nab('peli1',28,193); s.nab('miska',55,194)
    dum('home','#fbe9c8','#e8a870','#b87848','#d8a468',[(1,'#a83c34'),(.9,'#e8a048'),(.72,'#c85840'),(.48,'#f0b860'),(.24,'#a83c34')],'#e06858',ob=[('obraz',62,12,24,22,TA),('obraz',202,12,24,22,KI),('hodiny',179,17),('obraz',250,12,24,20,'hory')],seed=3,kn='knih1',extra=domov)
    dum('h1','#e8f0d4','#88b068','#a87444','#cc9c64',[(1,'#3c7048'),(.9,'#e8e0b0'),(.72,'#5c9c60'),(.48,'#e8d890'),(.24,'#3c7048')],'#68a860',ob=[('obraz',70,13,36,22,'mapa'),('hodiny',182,17),('obraz',250,12,24,20,'more')],seed=5,kn='knih2',kv='kvet1',st='stul2')
    dum('h2','#d8e8f0','#6c98b8','#6c8ca0','#c49c74',[(1,'#30587c'),(.9,'#d8e8f0'),(.72,'#5090b8'),(.48,'#c8e4f0'),(.24,'#30587c')],'#5888c8',mir=1,ob=[('obraz',70,12,34,22,'more'),('hodiny',182,17),('obraz',250,12,24,20,'srdce')],seed=7,post='postel2',st='stul2',kn='knih3')
    dum('h3','#f8dcd4','#d07878','#9c5c4c','#d0a078',[(1,'#8c3054'),(.9,'#f4d0c8'),(.72,'#c85c78'),(.48,'#f8dcc8'),(.24,'#8c3054')],'#d86890',kres='pruh',ob=[('obraz',68,12,38,22,'hory'),('hodiny',182,17),('obraz',252,12,22,20,'srdce')],seed=9,post='postel2',kn='knih4',krb=1,kv='kvet1')
    dum('h4','#e4dcf0','#9478c0','#7c6498','#bc9878',[(1,'#54407c'),(.9,'#e4d8f0'),(.72,'#8464b0'),(.48,'#dcd0ec'),(.24,'#54407c')],'#9068c8',mir=1,kres='kost',ob=[('obraz',68,12,36,22,'hvezdy'),('hodiny',182,17),('obraz',250,12,24,20,'mapa')],seed=11,kn='knih1',krb=1)
    # ---- laboratoř a hvězdárna (stejný půdorys)
    for k,zv,vz,lam,c1,c2,za,kres in(('lab','#e4ece8','#88b0a8','#4c8090','#dce4ea','#c8d4de','#48a0a8','kost'),('obs','#2c3468','#7888c8','#40488c','#8c94bc','#7c84b0','#5868c0','hvez')):
        s=R(13,10,13 if k=='lab' else 17); s.zed(zv,vz,lam,kresba=kres); s.dlazba(c1,c2); 
        yy,xx=np.mgrid[:s.h,:s.w]; m=(np.abs(xx-196)<78)&(np.abs(yy-206)<40)
        if k=='lab':
            for q,c in((1,'#4c90a0'),(.93,'#eef4f4'),(.86,'#a8ccd0')): s.el(176,206,70*q,36*q,c,.55)
        else:
            s.el(172,206,74,38,'#20285c'); s.el(172,206,70,35,'#303c84'); [s.f(172+math.cos(a)*57-1,206+math.sin(a)*28-1,3,3,'#f8e090') for a in np.linspace(0,math.tau,13)[:-1]]; [s.f(172+s.r.uniform(-46,46),206+s.r.uniform(-22,22),1,1,'#ffffff') for _ in range(40)]; s.el(172,206,15,9,'#f8d878'); s.el(178,203,13,8,'#303c84')
        for x in(131,193): s.okno(x,42,za)
        s.obraz(236-59+59,14,14,18,'hvezdy') if 0 else None
        for i,(x,kn) in enumerate(((28,'knih1'),(84,'knih2'),(280,'knih3'),(336,'knih4'))): s.nab(kn,x,83)
        s.nab('labst',266,139); s.nab('pris1',28,166); s.nab('pris2',28,222); s.nab('knih2',280,222); s.nab('knih1',336,222); s.nab('kvet0',14,279); s.nab('kvet1',350,279); s.rohoz(155,256,56,'#3c8490' if k=='lab' else '#4c54a0'); s.hodiny(182,17); s.save(k)
    # ---- Léčebna
    s=R(14,9,19); s.zed('#fdeee4','#f0a8a0','#d85858',kresba='pruh'); s.dlazba('#fbe8d8','#f4d8c8')
    yy,xx=np.mgrid[:s.h,:s.w]
    for q,c in((1,'#d85c60'),(.94,'#fff4ec'),(.88,'#f4b0a8'),(.40,'#fff4ec')): s.el(196,176,70*q,34*q,c,.70)
    for a,b in((5,22),(22,5)): s.f(196-b/2*1.0,176-a/2,b,a,'#e05860',.8)
    s.okno(22,34,'#e87878',pole=0); s.okno(212,30,'#e87878'); s.nab('cedule',163,34,st=0); s.nab('lecic',85,88); s.nab('termin',211,83); s.nab('knih3',280,83); s.nab('knih4',364,83); s.nab('pultl',112,112); s.nab('pulto',322,112); s.nab('gauc',56,196); s.nab('stolek',308,196); s.nab('kvet0',14,84); s.nab('kvet1',14,251); s.nab('kvet0',378,251); s.rohoz(169,229,54,'#b83c40'); s.hodiny(132,17); s.save('center')
    json.dump(OK,open('src/okna.json','w')); print({k:len(v) for k,v in OK.items()})
    L=[Image.open(f'game/assets/{n}.png') for n in('home','h1','h2','h3','h4','center','lab','obs')]; W=Image.new('RGB',(2360,1700),(16,20,32)); x=y=h=0
    for i in L:
        i=i.resize((i.width*2,i.height*2),0)
        if x+i.width>2360: x=0; y+=h+8; h=0
        W.paste(i,(x,y)); x+=i.width+8; h=max(h,i.height)
    W.crop((0,0,2360,min(1700,y+h))).save('t/pok.png')
