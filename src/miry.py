"""barevné míry všech druhů: sytost, jas, kontrast, zrnitost; výpis odchylek od starších várek"""
import numpy as np, json, sys
from PIL import Image
sys.path.insert(0,'.')
from unify import lab
D=sys.argv[1]; A={(p,b):np.array(Image.open(f"{D}/assets/mons{c}.png").convert('RGBA')) for (p,b),c in {(0,0):'',(0,1):'b',(1,0):'c',(1,1):'d'}.items()}; N=[q['n'] for q in json.load(open('t/names.json'))]
def bun(k,b): j=k%240 if k>=240 else k; return A[int(k>=240),b][j//10*164:j//10*164+164,j%10*236:j%10*236+236]
def mira(a):
    m=a[...,3]>127; L=lab(a[...,:3].astype(np.float32)); v=L[m]; c=np.hypot(v[:,1],v[:,2]); 
    d=[]; 
    for ax in(0,1):
        q=np.abs(np.diff(L[...,0],axis=ax)); mm=(m[1:]&m[:-1]) if ax==0 else (m[:,1:]&m[:,:-1]); d.append(q[mm])
    return np.percentile(c,75),c.mean(),v[:,0].mean(),v[:,0].std(),np.concatenate(d).mean()
if __name__=='__main__':
    R=np.array([mira(bun(k,0)) for k in range(248)]); np.save('t/miry.npy',R); ref=[k for k in range(171)]; q=np.percentile(R[ref],[10,25,50,75,90],axis=0); print('sytost75 sytost jas kontrast zrno'); print(np.round(q,3))
    for a,b,n in((0,170,'starší'),(170,179,'vlci pavouci'),(179,203,'5.1'),(203,227,'5.6'),(227,233,'5.7'),(233,239,'5.8'),(239,248,'6.0')): print(n,np.round(np.median(R[a:b],0),3))
    print([ (N[k],round(R[k,0],3)) for k in np.argsort(R[:,0])[:60]])
