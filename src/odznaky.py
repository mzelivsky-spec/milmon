"""Odznaky 6.3: broušené drahokamy ve zlatě. python3 odznaky.py složka → assets/odznaky.png (6× 72 px) a horní řada deco.png (6× 48 px)"""
import numpy as np, cv2, math, sys
from PIL import Image
from scipy import ndimage as ndi
D=sys.argv[1]; hx=lambda s:np.array([int(s[i:i+2],16) for i in(1,3,5)],float)
B4=np.array([[0,8,2,10],[12,4,14,6],[3,11,1,9],[15,7,13,5]])/16-.47
def spl(P,n=14):   # hladká uzavřená křivka
    P=np.array(P,float); o=[]
    for i in range(len(P)):
        a,b,c,d=P[i-1],P[i],P[(i+1)%len(P)],P[(i+2)%len(P)]
        for t in np.linspace(0,1,n,endpoint=False): o.append(.5*((2*b)+(-a+c)*t+(2*a-5*b+4*c-d)*t*t+(-a+3*b-3*c+d)*t**3))
    return np.array(o)
class O:
    def __init__(s,S): s.S=S; s.k=S/72; s.a=np.zeros((S,S,4)); s.yy,s.xx=np.mgrid[:S,:S]; s.DI=np.tile(B4,(S//4+1,S//4+1))[:S,:S]
    def poly(s,P): m=np.zeros((s.S*8,s.S*8),np.uint8); cv2.fillPoly(m,[np.round(np.array(P)*s.k*8).astype(int)],255); return cv2.resize(m,(s.S,s.S),interpolation=cv2.INTER_AREA)>127
    def kruh(s,x,y,r): return np.hypot(s.xx+.5-x*s.k,s.yy+.5-y*s.k)<r*s.k
    def ramp(s,C,v): C=np.array([hx(c) for c in C]); return C[np.clip(np.floor(v*(len(C)-1)+.5+s.DI*.25),0,len(C)-1).astype(int)]
    def put(s,m,c): c=np.asarray(c,float); s.a[m,:3]=c[m] if c.ndim==3 else c; s.a[m,3]=255
    def norm(s,m,n=0):
        d=ndi.distance_transform_edt(np.pad(m,1))[1:-1,1:-1]; q=cv2.GaussianBlur(d.astype(np.float32),(0,0),1.6*s.k); gy,gx=np.gradient(q); an=np.arctan2(gy,gx); an=np.round(an/(math.tau/n))*(math.tau/n) if n else an; return d,an
    def zlato(s,m,w=5.):   # zlatý lem s perličkami
        d,an=s.norm(m); w*=s.k; L=np.cos(an-math.pi*.25); G=['#5c3008','#94581c','#cc8c2c','#f4c048','#ffe48c','#fffbe0']; v=np.where(d<w*.5,.52+L*.42,.50-L*.40); s.put(m,s.ramp(G,v)); r=(d>=w*.38)&(d<w*.62); t=((np.arctan2(s.yy-s.S/2,s.xx-s.S/2)/math.tau*44)%1<.42)&r; s.a[t,:3]=hx('#fffbe0'); e=m&(d<=1); s.a[e,:3]=hx('#3c1c08'); i=m&(d>w)&(d<=w+1); s.a[i,:3]=hx('#4c2408'); return m&(d>w+1)
    def drah(s,m,C,n=12,b=7.):   # broušený kámen: fasety po obvodu, tabulka uprostřed
        d,an=s.norm(m,n); b*=s.k; L=np.cos(an-math.pi*.25); cx,cy=s.xx[m].mean(),s.yy[m].mean(); g=-(s.xx-cx+s.yy-cy)/s.S; v=np.where(d<b*.55,.46+L*.46,np.where(d<b,.50+L*.24,.60+g*.55)); s.put(m,s.ramp(C,v)); r=m&(np.abs(d-b)<.6); s.a[r,:3]=s.a[r,:3]*.55+hx(C[-1])*.45; e=m&(d<=1); s.a[e,:3]=hx(C[0])*.55; q=m&(d>=b)&(np.abs((s.xx-cx)+(s.yy-cy)+8*s.k)<2.2*s.k); s.a[q,:3]=s.a[q,:3]*.5+hx(C[-1])*.5; return d
    def lesk(s,x,y,r=4):
        X,Y=int(round(x*s.k)),int(round(y*s.k)); r=max(2,round(r*s.k)); 
        for t in range(-r,r+1):
            for a,b in((X+t,Y),(X,Y+t)):
                if 0<=a<s.S and 0<=b<s.S: s.a[b,a]=(255,255,255,255) if abs(t)<r*.7 else (*(s.a[b,a,:3]*.4+153),255)
R_=dict(z=['#7c4c08','#b88018','#e8b828','#ffe058','#fff8c0','#ffffff'],r=['#64083c','#a01460','#dc3088','#ff70b0','#ffc0dc','#ffffff'],o=['#7c2c08','#b85018','#f08030','#ffb060','#ffe0b0','#ffffff'],m=['#083c6c','#1468a8','#2ca0dc','#70d0f8','#c8f4ff','#ffffff'],b=['#14145c','#282c9c','#4850dc','#8090ff','#c8d4ff','#ffffff'],g=['#0c4418','#1c7428','#40b03c','#84e060','#d0ffa0','#ffffff'],c=['#6c0c10','#ac2018','#e84828','#ff8848','#ffd090','#ffffff'],f=['#2c0c5c','#50209c','#8040dc','#b480ff','#e4ccff','#ffffff'])
star=lambda cx,cy,R,r,n=5:[(cx+math.cos(-math.pi/2+i*math.pi/n)*(R if i%2==0 else r),cy+math.sin(-math.pi/2+i*math.pi/n)*(R if i%2==0 else r)) for i in range(2*n)]
def o1(s):
    P=[(23,23,'z'),(49,23,'r'),(23,49,'o'),(49,49,'m')]; M=np.zeros((s.S,s.S),bool); [M.__ior__(s.kruh(x,y,19)) for x,y,_ in P]; s.zlato(M,4.4)
    for x,y,c in P: q=s.kruh(x,y,14.4); s.put(s.kruh(x,y,15.6),hx('#4c2408')); s.drah(q,R_[c],8,6)
    s.zlato(s.kruh(36,36,12.4),4); s.drah(s.kruh(36,36,8),['#6c7898','#a8b4d0','#dce4f4','#f8fbff','#ffffff'],8,4)
def o2(s):
    P=spl([(36,2),(42,17),(55,33),(59,48),(51,63),(36,70),(21,63),(13,48),(17,33),(30,17)]); i=s.zlato(s.poly(P),5); s.drah(i,R_['m'],12,7)
    for q,(y0,c) in enumerate(((44,'#c8f4ff'),(52,'#ffffff'))):
        w=np.abs(s.yy/s.k-y0-np.sin(s.xx/s.k*.42+q*1.6)*2.4)<1.5; d=ndi.distance_transform_edt(i); m=i&w&(d>5*s.k); s.a[m,:3]=hx(c); u=np.roll(m,1,0)&i&~m; s.a[u,:3]*=.62
def o3(s):
    i=s.zlato(s.poly(star(36,39,38,19)),4.6); s.drah(i,R_['b'],10,7); an=np.arctan2(s.yy+.5-39*s.k,s.xx+.5-36*s.k)+math.pi/2; k=(an/math.tau*10)%1; h=(np.floor(an/math.tau*10)%2)==0; d=ndi.distance_transform_edt(i); m=i&(d>2); s.a[m&h,:3]=np.minimum(255,s.a[m&h,:3]*1.16+8); s.a[m&~h,:3]*=.80
    s.zlato(s.kruh(36,39,12),4); s.drah(s.kruh(36,39,7.8),R_['z'],8,4)
def o4(s):
    s.put(s.poly([(34,62),(38,62),(39.5,71),(32.5,71)]),hx('#cc8c2c')); P=spl([(36,1),(47,13),(56,28),(57,43),(49,57),(36,66),(23,57),(15,43),(16,28),(25,13)]); i=s.zlato(s.poly(P),4.8); d=s.drah(i,R_['g'],12,7); G='#ffe48c'
    m=i&(np.abs(s.xx+.5-36*s.k)<1.5*s.k); s.a[m,:3]=hx(G); u=i&(np.abs(s.xx+.5-36*s.k-1.8*s.k)<.6); s.a[u,:3]=hx('#94581c')
    for y in(24,34,44,53):
        for sg in(-1,1): X=(s.xx+.5)/s.k-36; m=i&(X*sg>0)&(np.abs((s.yy+.5)/s.k-(y-np.abs(X)*.62))<1.15)&(np.abs(X)<13); s.a[m,:3]=hx(G); u=np.roll(m,1,0)&i&~m&(np.abs(X)>2); s.a[u,:3]*=.6
def o5(s):
    P=spl([(37,1),(42,12),(50,19),(53,14),(58,27),(60,43),(55,59),(44,69),(30,69),(17,60),(12,45),(16,31),(22,24),(26,31),(29,17)],12); i=s.zlato(s.poly(P),4.6); s.drah(i,R_['c'],12,7)
    q=s.poly(spl([(36,26),(42,38),(47,49),(43,60),(35,63),(26,59),(24,49),(30,39)])); s.put(ndi.binary_dilation(q)&i,hx('#7c2408')); s.drah(q,R_['z'],10,5); q=s.poly(spl([(36,43),(40,51),(37,58),(33,57),(31,51)])); s.put(q,hx('#ffffff'))
def o6(s):
    M=np.zeros((s.S,s.S),bool)
    for a in range(12): M|=s.kruh(36+math.cos(a*math.pi/6)*29,36+math.sin(a*math.pi/6)*29,6.4)
    i=s.zlato(M|s.kruh(36,36,31),6); s.drah(i,R_['f'],16,7)
    for a in range(12): x,y=36+math.cos(a*math.pi/6)*30.2,36+math.sin(a*math.pi/6)*30.2; s.put(s.kruh(x,y,2.6),hx('#50209c')); s.put(s.kruh(x-.4,y-.4,1.6),hx('#d8b8ff'))
    b=s.poly([(43,9),(23,38),(34,38),(27,63),(51,31),(39,31),(47,12)]); s.put(ndi.binary_dilation(b,iterations=max(1,round(1.6*s.k))),hx('#2c0c5c')); s.drah(b,['#8c5008','#d89018','#ffc830','#ffe870','#fffbd0','#ffffff'],8,3.4)
G=[(16,15),(27,31),(26,34),(26,25),(23,42),(17,24)]
if __name__=='__main__':
    im=Image.new('RGBA',(432,72)); de=Image.open(f'{D}/assets/deco.png').convert('RGBA')
    for q,f in enumerate((o1,o2,o3,o4,o5,o6)):
        for S in(72,48):
            s=O(S); f(s); s.lesk(*G[q],5); a=Image.fromarray(np.clip(s.a,0,255).astype(np.uint8)); (im if S==72 else de).paste(a,(q*S,0))
    im.save(f'{D}/assets/odznaky.png'); de.save(f'{D}/assets/deco.png'); p=Image.new('RGB',(1296,216+160),(120,40,60)); b=im.resize((1296,216),0); p.paste(b,(0,0),b); c=de.crop((0,0,288,48)).resize((864,144),0); p.paste(c,(0,224),c); p.save('t/bdg.png')
