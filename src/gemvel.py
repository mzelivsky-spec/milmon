"""Velikosti 5.3: z původních obrázků znovu převede druhy, které byly po evoluci malé (nebo před ní moc velké).
Buňka atlasu má nově 236×164. Výsledek src/gem53.npz. python3 gemvel.py část/z"""
import numpy as np, sys, cv2, json
import gemb3 as G3, gemb4 as G4, gemb2 as G2
from PIL import Image
# nová výška zepředu; záda se mění stejným poměrem
HN={36:155,39:127,40:158,43:127,44:156,92:156,93:160,181:131,182:160,186:160,189:130,190:160,191:73,194:160,200:131,201:160,2:130,5:132,8:132,63:92,64:106,65:130,66:90,67:118,68:134,71:132,56:134,75:74,76:124,78:84,79:112,
173:92,176:96,177:118,178:150,195:80,196:130,197:160,172:148,45:82,145:118,169:146,9:84,10:84,148:138,167:152,58:98,147:150,146:144,149:150,74:140,180:106,199:106,192:128,7:106,101:113,102:142}
M=[list(map(int,q)) for q in json.load(open('t/meta52.json'))]
ZAD={75:78,7:124,64:126,76:128,79:120,67:134}   # záda, která by přerostla další podobu
def cil(k,b):
    if b and k in ZAD: return ZAD[k]-2
    f=HN[k]/(M[k][1]); h=min(160,round(M[k][3]*f)) if b else HN[k]; w=M[k][2 if b else 0]*h/M[k][3 if b else 1]
    if w>228: h=int(h*228/w)
    return int(h)-2    # obrys přidá jeden pixel nahoře i dole
def bunka(r):
    c=np.zeros((164,236,4),np.uint8); h,w=r.shape[:2]; x=(236-w)//2; c[163-h:163,x:x+w]=r; return c
def zvets(k,b):
    """Taya a Kimi: hotový pixel art po barvách zvětšený (předlohy mají ruční úpravy, vzhled zůstane)"""
    A=np.array(Image.open(f"game_v52/assets/mons{'b' if b else ''}.png").convert('RGBA'))[k//10*140:k//10*140+140,k%10*236:k%10*236+236]; ys,xs=np.where(A[...,3]>0); c=A[ys.min():ys.max()+1,xs.min():xs.max()+1]
    H=cil(k,b)+2; W=round(c.shape[1]*H/c.shape[0]); v=c.reshape(-1,4).copy(); v[v[:,3]==0]=0; C,a=np.unique(v,axis=0,return_inverse=True); a=a.reshape(c.shape[:2]); best=np.full((H,W),-1.,np.float32); o=np.zeros((H,W,4),np.uint8)
    for i in range(len(C)):
        q=cv2.resize((a==i).astype(np.float32),(W,H),interpolation=cv2.INTER_CUBIC); q=cv2.GaussianBlur(q,(0,0),.35)*(1.08 if C[i,3] and C[i,:3].max()<90 else 1); z=q>best; best[z]=q[z]; o[z]=C[i]
    e=np.zeros((164,236,4),np.uint8); x=(236-W)//2; e[164-H:,x:x+W]=o; return e
if __name__=='__main__':
    i,n=map(int,sys.argv[1].split('/')); ks=sorted(HN)[i::n]; R={}
    for k in ks:
        if k in(92,93):
            for b in(0,1): R[f'{k}_{b}h']=zvets(k,b)
    G4_=[c for c in G4.cells() if c[0] in ks]; H4=dict(G4.HH); m3,HH3,GP3=G3.maska,G3.HH,dict(G3.GP)
    for k,b,I,bg in G4_:
        G3.maska=G4.maska; G3.HH={k:(cil(k,0),cil(k,1))}; G3.GP={}; r=G3.prevod(k,b,I,bg); r=r[:,::-1] if (k,b) in G4.OBR else r; r=G4.uklid(r,k,b); R[f'{k}_{b}']=bunka(r); print(k,b,r.shape[:2],flush=True)
    for (k,b),(I,bg) in G2.cells().items():
        if k not in ks or f'{k}_{b}' in R: continue
        G3.maska=m3; G3.HH={k:(cil(k,0),cil(k,1))}; G3.GP=GP3; r=G3.prevod(k,b,I,bg); R[f'{k}_{b}']=bunka(r); print(k,b,r.shape[:2],'gem2',flush=True)
    np.savez_compressed(f'src/gem53_{i}.npz',**R); print('hotovo',len(R),'chybí',[k for k in ks if f'{k}_0' not in R and k not in(92,93)])
