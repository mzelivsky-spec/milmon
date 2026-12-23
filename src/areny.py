"""První tři arény ve stylu 4.7: mramor, prapory sezón, ledová laguna, hvězdné plošiny. Půdorysy se nemění."""
import json,math,numpy as np
from PIL import Image
import pokoje as P
from pokoje import R,hx,T
A=dict(np.load('src/arenanab.npz')); N=P.N; P.N.update(A)
def noise(h,w,c,seed):
    r=np.random.RandomState(seed).rand(h//c+3,w//c+3); y,x=np.mgrid[:h,:w]/c; i,j=y.astype(int),x.astype(int); f,g=y-i,x-j; f=f*f*(3-2*f); g=g*g*(3-2*g); return (r[i,j]*(1-g)+r[i,j+1]*g)*(1-f)+(r[i+1,j]*(1-g)+r[i+1,j+1]*g)*f
def mramor(s,c1,c2,H=2*T,zila='#ffffff'):
    a,b=hx(c1),hx(c2); n=noise(s.h,s.w,17,s.w)+.5*noise(s.h,s.w,7,s.h); v=np.abs(((n*3.1)%1)-.5)
    for y in range(H//T,s.h//T):
        for x in range(s.w//T):
            k=(a if (x+y)%2 else b)*(1+s.r.uniform(-.02,.02)); X,Y=x*T,y*T; s.f(X,Y,T,T,k*.80); q=k[None,None]*(1+(n[Y+1:Y+T-1,X+1:X+T-1,None]-.75)*.13); w=(v[Y+1:Y+T-1,X+1:X+T-1]<.035)[...,None]; q=np.where(w,q*.90+hx(zila)*.10,q); s.a[Y+1:Y+T-1,X+1:X+T-1]=q; s.f(X+1,Y+1,T-2,1,k*1.13); s.f(X+1,Y+1,1,T-2,k*1.09); s.f(X+1,Y+T-2,T-2,1,k*.90); s.f(X+T-2,Y+1,1,T-2,k*.92)
            for i in range(5): s.f(X+4+i,Y+10-i,2,1,np.minimum(255,k*1.16))
    s.ao(H)
def stena(s,c,lam,kr='#e0b048'):
    c=hx(c); L=hx(lam); H=2*T; s.f(0,0,s.w,H,c)
    for x in range(0,s.w,28): s.f(x,6,27,36,c*1.05); s.f(x,6,27,1,c*1.22); s.f(x,6,1,36,c*1.12); s.f(x+27,6,1,36,c*.70); s.f(x+3,10,21,28,c*.93); s.f(x+3,10,21,1,c*.74); s.f(x+3,37,21,1,c*1.18)
    s.a[:H]*=np.linspace(1.08,.90,H)[:,None,None]; g=hx(kr); s.f(0,0,s.w,6,L*.75); s.f(0,5,s.w,1,L*.45); s.f(0,1,s.w,1,L*1.25); s.f(0,42,s.w,14,L); s.f(0,42,s.w,3,g); s.f(0,42,s.w,1,np.minimum(255,g*1.22)); s.f(0,45,s.w,1,g*.55); s.f(0,53,s.w,2,g*.8); s.f(0,55,s.w,1,L*.4)
    for x in range(4,s.w,14): s.f(x,47,8,4,L*1.12); s.f(x,47,8,1,L*1.35); s.f(x+3,48,2,2,g)
def kruh(s,cx,cy,rx,ry,c,al=1.): s.el(cx,cy,rx,ry,c,al)
def koberec(s,x,y,w,h,c,kr='#f0c050'):
    c=hx(c); s.f(x+1,y+2,w+1,h,'#100c20',.25); s.f(x,y,w,h,c*.55); s.f(x+1,y,w-2,h,hx(kr)); s.f(x+3,y,w-6,h,c*.70); s.f(x+4,y,w-8,h,c)
    for j in range(0,h,2): s.f(x+4,y+j,w-8,1,c*1.05)
    for j in range(8,h-4,18):
        X=x+w/2; [s.f(X-k,y+j-(5-k),2*k,1,hx(kr),.75) for k in range(1,6)]; [s.f(X-k,y+j+(5-k),2*k,1,hx(kr),.75) for k in range(1,6)]; [s.f(X-k,y+j-(3-k),2*k,1,c*.8) for k in range(1,4)]; [s.f(X-k,y+j+(3-k),2*k,1,c*.8) for k in range(1,4)]
def gym1():
    s=R(13,14,23); stena(s,'#46508c','#343c70'); mramor(s,'#7484c4','#6270ac'); cx,cy=182,150
    for q,c,al in((74,'#20264c',.35),(72,'#c89030',1),(70,'#ffe08c',1),(68,'#c89030',1),(66,'#3c4884',1),(50,'#c89030',1),(48,'#ffe08c',1),(46.6,'#8c5c18',1),(45.6,'#5464a8',1)): s.el(cx,cy,q,q*.80,c,al)
    for i in range(24): a=i*math.tau/24; s.el(cx+58*math.cos(a),cy+46.4*math.sin(a),2.2,1.8,'#ffe08c' if i%6==0 else '#7c8cd0')
    # čtyřlístek sezón
    for k,(a,c) in enumerate(((math.pi*1.25,'#f088b0'),(math.pi*1.75,'#f8c840'),(math.pi*.25,'#f08038'),(math.pi*.75,'#68c0ec'))):
        x,y=cx+19*math.cos(a),cy+15.4*math.sin(a); s.el(x+1,y+2,17,13.8,'#2c3468',.6); s.el(x,y,17,13.8,'#8c5c18'); s.el(x,y,16,12.8,'#f8d878'); s.el(x,y,14.6,11.6,P_(c,.74)); s.el(x-.6,y-.8,13.6,10.6,c); s.el(x-4,y-4.4,5.4,3,P_(c,1.28))
    s.el(cx,cy,9.6,7.8,'#8c5c18'); s.el(cx,cy,8.6,6.8,'#f8d878'); s.el(cx,cy,6.6,5.2,'#fffbe8'); s.el(cx-1.6,cy-1.6,2.6,1.6,'#ffffff')
    koberec(s,156,224,52,168,'#c03c54')
    for i,x in enumerate((57,127,239,309)): s.nab(f'prap{i}',x,44,st=0)
    for x in(22,92,182,274,344): s.nab('sloup1',x,60)
    for k,(x,y) in enumerate(((1,4),(11,4),(3,11),(9,11))): s.nab(f'soch{k}',x*T+14,y*T+26)
    return s
P_=lambda c,k:'#'+''.join('%02x'%int(min(255,max(0,v*k))) for v in hx(c))
def gym2(G):
    s=R(13,18,29); stena(s,'#3c84a8','#2c6488','#f0d890'); s.dlazba('#dcecf4','#c8dce8'); W0,W1=5*T,14*T
    # laguna: hladký led nad hloubkou
    yy,xx=np.mgrid[:s.h,:s.w]; n=noise(s.h,s.w,38,3)*.6+noise(s.h,s.w,15,5)*.4; m=(yy>=W0)&(yy<W1); C=np.array([hx(c) for c in('#3c9cd0','#58b4e0','#78c8ec','#98daf4','#b8e8fa')]); q=np.clip(n*4.6-.2,0,3.999); i=q.astype(int); f=np.round((q-i)[...,None]*3)/3; o=C[i]*(1-f)+C[i+1]*f; s.a[m]=o[m]
    v=np.abs(((noise(s.h,s.w,24,11)*2.6+noise(s.h,s.w,9,13)*.7)%1)-.5); w=m&(v<.030); s.a[w]=s.a[w]*.45+np.array([235,250,255])*.55
    for _ in range(46): x,y=s.r.randint(6,s.w-20),s.r.randint(W0+6,W1-6); k=s.r.randint(5,13); [s.f(x+j,y-j*.5,2,1,'#ffffff',.55) for j in range(k)]
    for _ in range(20): x,y=s.r.randint(8,s.w-8),s.r.randint(W0+8,W1-8); s.f(x-2,y,5,1,'#ffffff',.9); s.f(x,y-2,1,5,'#ffffff',.9)
    for k in range(8): s.a[W0+k]*=1-.28*(1-k/8)
    for k in range(5): s.a[W1-1-k]*=1-.10*(1-k/5)
    g=G['grid']; rs=0
    for y,l in enumerate(g):
        for x,c in enumerate(l):
            X,Y=x*T,y*T
            if y in(4,14) and c=='#':
                f0=x==0 or l[x-1]!='#'; f1=x==len(l)-1 or l[x+1]!='#'; H0=Y-4; B=hx('#4c98bc'); s.f(X,H0,T,32,'#1c4460'); s.f(X+(1 if f0 else 0),H0+1,T-(1 if f0 else 0)-(1 if f1 else 0),9,'#d8f0f8'); s.f(X+(1 if f0 else 0),H0+1,T-(1 if f0 else 0),1,'#ffffff'); s.f(X+(1 if f0 else 0),H0+9,T,1,'#8cb8cc'); s.f(X+(1 if f0 else 0),H0+10,T-(1 if f0 else 0)-(1 if f1 else 0),19,B); s.f(X+3,H0+13,T-6,12,B*.84); s.f(X+3,H0+13,T-6,1,B*.62); s.f(X+3,H0+24,T-6,1,B*1.2); s.f(X+11,H0+16,6,6,'#f0d078'); s.f(X+12,H0+17,2,2,'#fff6d0'); s.f(X,H0+29,T,2,B*.55)
                for k in range(4): (y==4 and s.a.__setitem__((slice(Y+T+k,Y+T+k+1),slice(X,X+T)),s.a[Y+T+k:Y+T+k+1,X:X+T]*(.80+.05*k)))
            elif 5<=y<=13 and c=='#':
                s.el(X+14,Y+22,15,7.6,'#e8fbff',.75); s.el(X+14,Y+22,13,6.2,'#4c9cc8',.8); s.nab(f'kam{(x*3+y)%4}',X+14,Y+26,st=0,flip=(x+y)%2)
            elif 5<=y<=13 and c=='.':
                s.el(X+14,Y+15,15.6,14.4,'#e8fbff',.85); s.el(X+14,Y+14.6,14,12.8,'#a8803c'); s.el(X+14,Y+13.6,13.4,12,'#e8c880'); s.el(X+13,Y+12.4,11,9.4,'#f8e4ac'); [s.f(X+6+s.r.randint(0,16),Y+6+s.r.randint(0,14),1,1,'#c89c54') for _ in range(12)]; s.f(X+18,Y+8,3,2,'#ffffff'); s.f(X+8,Y+17,3,2,'#f0a0a0'); s.f(X+9,Y+16,1,1,'#ffd0d0')
    # vedoucí: modrý koberec, fontánky, palmičky
    koberec(s,142,56,80,56,'#3480b8','#f8e0a0'); koberec(s,168,392,56,112,'#3480b8','#f8e0a0')
    for i,x in enumerate((57,127,239,309)):
        s.f(x-13,8,26,30,'#1c4460'); s.f(x-12,9,24,28,'#f0d890'); s.f(x-10,11,20,24,'#4cb0e0')
        for k in range(24): t=k/23; s.f(x-10,11+k,20,1,hx('#8cdcf8')*(1-t)+hx('#2c7cc0')*t)
        s.f(x-7,13,3,18,'#ffffff',.45); s.f(x+3+(i%2)*2,20,4,2,['#f08838','#f8d048','#f088b0','#ffffff'][i]); s.f(x+2+(i%2)*2,19,1,4,['#f08838','#f8d048','#f088b0','#ffffff'][i])
    for x in(22,92,274,344): s.nab('sloup2',x,60)
    s.nab('kvet0',14,108); s.nab('kvet1',350,108); s.rohoz(169,484,54,'#3480b8'); return s
def gym3(old):
    s=R(16,18,31); a=old.astype(float); n=noise(s.h,s.w,54,21)*.6+noise(s.h,s.w,22,23)*.4; void=(np.abs(old.astype(int)-np.array([14,14,40])).sum(2)<8); neb=np.clip((n-.42)*3,0,1)[...,None]; n2=np.clip((noise(s.h,s.w,46,41)-.5)*3,0,1)[...,None]; b=np.array([14,14,40.])+neb*np.array([52,22,84.])+n2*np.array([8,42,70.]); a[void]=b[void]
    f=((np.abs(old.astype(int)-np.array([0x36,0x3a,0x78])).sum(2)<8)|(np.abs(old.astype(int)-np.array([0x3e,0x42,0x82])).sum(2)<8)); m=noise(s.h,s.w,19,51); yy,xx=np.mgrid[:s.h,:s.w]; k=1+(m-.5)*.26; k=np.where(yy%T==1,k*1.22,k); k=np.where(xx%T==1,k*1.14,k); k=np.where(yy%T==T-2,k*.86,k); k=np.where(xx%T==T-2,k*.90,k); g=((xx%T)+(yy%T)==16)&(xx%T<11)&(xx%T>4); k=np.where(g,k*1.28,k); a[f]=(a*k[...,None])[f]
    # hrany plošin nad propastí: zlatá linka a záře
    import scipy.ndimage as ndi
    lb,cnt=ndi.label(~void); sz=ndi.sum(~void,lb,range(cnt+1)); w=sz[lb]>60; pr=~w
    d=ndi.distance_transform_edt(pr); gl=pr&(d<9)&(d>=1); a[gl]+=(np.array([70,60,150])[None]*((1-d[gl]/9)**1.6)[:,None]); e=pr&(d<1.5); a[e]=a[e]*.2+np.array([226,184,88])*.8; e2=pr&(d>=1.5)&(d<2.9); a[e2]=np.array([54,34,92]); s.a=a
    for _ in range(26): x,y=s.r.randint(4,s.w-4),s.r.randint(4,s.h-4); void[y,x] and (s.f(x-2,y,5,1,'#ffffff',.8),s.f(x,y-2,1,5,'#ffffff',.8))
    return s
if __name__=='__main__':
    J=open('game/meta.js').read(); j=J.index('ROOMS=')+6; RO=json.JSONDecoder().raw_decode(J[j:])[0]; L=[]
    for k,s in(('gym',gym1()),('gym2',gym2(RO['gym2'])),('gym3',gym3(np.array(Image.open('game_v46/assets/gym3.png').convert('RGB'))))): i=Image.fromarray(np.clip(s.a,0,255).astype(np.uint8)); i.save(f'game/assets/{k}.png'); L.append(i)
    W=Image.new('RGB',(2380,1020)); x=0
    for i in L: i=i.resize((i.width*2,i.height*2),0); W.paste(i,(x,0)); x+=i.width+10
    W.save('t/ar.png')
