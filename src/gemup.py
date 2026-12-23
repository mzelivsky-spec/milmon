"""Záda z Gemini: drobné úpravy na mřížce, zvětšení do velikosti pro souboj (hladké hrany), uložení do src/gem.npz. python3 gemup.py náhled|save"""
import numpy as np, sys, math
from PIL import Image,ImageDraw
from scipy import ndimage as nd
from scipy.cluster.vq import kmeans2
from unify import lab,rgb,edge
from zada_pack import pack
R={int(k):v for k,v in np.load('src/gem_nat.npz').items()}
hx=lambda s:np.array([int(s[i:i+2],16) for i in(1,3,5)])
SC={0:1.42,3:1.42,6:1.5,15:1.42,16:1.5,18:1.32,19:1.45,21:1.5,86:1.4,87:1.86,88:1.,89:1.48,90:1.92,91:.955}
def nadech(o,k):
    """zbytky růžového a zeleného pozadí na obrysu"""
    c=o[...,:3].astype(int); m=o[...,3]>0; e=edge(m)|edge(nd.binary_erosion(m)); r,g,b=c[...,0],c[...,1],c[...,2]
    if k in(0,15,16): z=e&(np.minimum(r,b)-g>8)&~((k==16)&(r>150)); c[z]=hx('#24442e')
    if k in(6,21): z=e&(r-g>0); c[z]=hx('#28285c')
    if k in(3,18,19): z=e&(b>g+6); c[z,2]=(g[z]*.6+8).astype(int); z2=z&(r>120)&(g<60); c[z2]=hx('#6c1c18')
    if k>=86: z=e&(g>np.maximum(r,b)-2)&(g>r+0); c[z,1]=np.maximum(r,b)[z]-6
    o[...,:3]=np.clip(c,0,255); o[~m]=0; return o
class K:
    def __init__(s,o): s.o=o; s.h,s.w=o.shape[:2]; s.y,s.x=np.mgrid[:s.h,:s.w].astype(float)
    def put(s,m,c): m=m&(s.o[...,3]>0); s.o[m,:3]=hx(c)
    def el(s,cx,cy,rx,ry): return ((s.x-cx)/rx)**2+((s.y-cy)/ry)**2<=1
    def ln(s,pts,c,w=1.):
        I=Image.new('L',(s.w*8,s.h*8)); ImageDraw.Draw(I).line([((x+.5)*8,(y+.5)*8) for x,y in pts],fill=255,width=int(w*8),joint='curve'); s.put(np.array(I.resize((s.w,s.h),Image.BOX))>118,c)
    def px(s,L,c):
        for x,y in L: s.put((s.x==x)&(s.y==y),c)
def spir(cx,cy,r,n,ph=0,sq=1.): return [(cx+r*t*math.cos(ph+t*n*6.283),cy+r*sq*t*math.sin(ph+t*n*6.283)) for t in np.linspace(.12,1,50)]
def chlup(z,L,c):
    for x,y in L: z.ln([(x-3,y-1),(x-.6,y+2),(x,y+3.4),(x+.6,y+2),(x+3,y-1)],c,1.5)
def uprav(k,o):
    z=K(o); c=lambda x,y:'#%02x%02x%02x'%tuple(int(v) for v in o[y,x,:3])
    if k==6:   # hřeben od ploutve po hlavě až na záda
        b=c(60,30); z.put(z.el(63,21,8,6)&(z.y>15),b); z.ln([(62,18),(66,20)],'#a8ecf4',1.6)
        P=[(51,14),(47,19),(44.5,25),(43.5,31),(45,35)]; z.ln(P,'#28407c',5.4); z.ln(P,'#7cd4ec',3.4); z.ln([(x+.8,y) for x,y in P],'#d4f6ff',1.4); [z.px([(x-1,y),(x,y)],'#3c74b8') for x,y in((48,17),(46,21),(44,25),(43,29),(43,33))]
    if k==21: b=c(50,30); z.put(z.el(56,19,6.5,6.4)&(z.y>13)&(z.x<62),b); z.ln([(54,17),(58,18.6)],'#a8e4f4',1.5)
    if k==16:  # listové znaky jako na těle
        z.ln(spir(55,27,6.4,1.45,2.2,.86),'#5c9c48',1.7); z.px([(44,27),(45,28),(44,29),(65,31),(66,30),(67,31),(47,33),(48,34),(49,34)],'#5c9c48')
    if k==18:  # plamenná hříva dolů na krk
        P=[(48,22),(46.4,28),(44.4,34),(43.4,40),(44.4,46)]; z.ln(P[:4]+[(43.6,42)],'#b8381c',8.6); z.ln(P,'#f07c28',6.2); z.ln(P[:4],'#fca83c',4); z.ln([(48,20),(46.8,26),(45.2,32)],'#ffd85c',2.2)
        for x,y,s in((51,27,1),(49,33,1),(48,39,1),(42,27,-1),(40,33,-1),(39,39,-1)): z.px([(x,y),(x+s,y+1),(x,y+1),(x+s,y+2),(x+2*s,y+3)],'#f07c28')
    if k==91:
        for x,y,r in((122.6,49,4.6),(132.8,57,5.3),(142.8,66,5.3),(149.6,76,4.4)):
            z.put(z.el(x,y,r,r),'#6c2018'); z.put(z.el(x,y,r-1,r-1),'#c4401c'); z.put(z.el(x-.4,y-.4,r-2,r-2),'#f07c28'); z.put(z.el(x-.8,y-.8,r-3.2,r-3.2),'#ffd070')
        z.put((z.x>=162)&(z.x<=166)&(z.y>=54)&(z.y<=57),'#2c1c28'); z.ln([(153,60.5),(158,61),(164,60.4)],'#4c2c30',1.1); z.put((z.x>=150)&(z.x<=165)&(z.y>=61.4)&(z.y<=64)&(o[...,0]>120),'#a86c4c')
        for y,x in((36,124),(36,125),(35,125),(37,124),(41,118),(40,118)):
            if o[y,x,3]==0: o[y,x]=(60,40,56,255)
    return z.o
def zvetsi(o,s,n=34):
    m=o[...,3]>0; L=lab(o[...,:3]); h,w=m.shape; H,W=int(round(h*s)),int(round(w*s)); S=np.array([1,2,2]); v=L[m]*S
    n=min(n,len(np.unique(o[m][:,:3],axis=0))); C,a=kmeans2(v,n,iter=30,minit='++',seed=3); idx=np.full((h+4,w+4),n); t=np.zeros((h,w),int)+n; t[m]=a; idx[2:-2,2:-2]=t
    yy=(np.arange(H)+.5)/s-.5+2; xx=(np.arange(W)+.5)/s-.5+2; G=np.meshgrid(yy,xx,indexing='ij'); best=np.full((H,W),-1.); out=np.full((H,W),n); dk=C[:,0]<.42
    for i in range(n+1):
        q=nd.map_coordinates(nd.gaussian_filter((idx==i).astype(float),.50 if s>1.2 else .3),G,order=1); q=q*(1.12 if i<n and dk[i] else 1.); z=q>best; best[z]=q[z]; out[z]=i
    r=np.zeros((H,W,4),np.uint8); b=out<n; r[b,:3]=rgb(C[out[b]]/S); r[b,3]=255; return r
def bunka(r,k):
    c=np.zeros((136,232,4),np.uint8); h,w=r.shape[:2]; h2=min(h,135); x=(232-w)//2; c[136-h2:,x:x+w]=r[:h2] if h<=135 else r[h-h2:]; return c
def vse(): return {k:zvetsi(uprav(k,nadech(R[k].copy(),k)),SC[k]) for k in R}
if __name__=='__main__':
    V=vse(); [print(k,V[k].shape[:2],end=' ') for k in V]
    if sys.argv[1]=='save': np.savez_compressed('src/gem.npz',**{str(k):bunka(V[k],k) for k in V})
    L=[]
    for k in V: a=Image.fromarray(V[k]); a=a.resize((a.width*3,a.height*3),0); b=Image.new('RGB',(a.width+16,a.height+16),(150,176,150)); b.paste(a,(8,8),a); L.append(b)
    pack(L,'t/gemup.png',1950)
