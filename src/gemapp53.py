"""Atlasy 5.3: buňky 236×164 (staré obrázky dole beze změny, velikosti ze src/gem53_*.npz). python3 gemapp53.py složka_hry"""
import numpy as np, json, sys, glob
from PIL import Image
import unify as U
from gemsheet import hra
U.grow=lambda o: o.copy()
D=sys.argv[1]; T=open('game_v52/meta.js').read(); M=json.load(open('t/meta52.json')); M0=json.dumps(M,separators=(',',':')); At=[]
for b in('','b'):
    a=np.array(Image.open(f'game_v52/assets/mons{b}.png').convert('RGBA')); R=a.shape[0]//140; o=np.zeros((R*164,a.shape[1],4),np.uint8)
    for r in range(R): o[r*164+24:r*164+164]=a[r*140:r*140+140]
    At.append(o)
n=0
for f in sorted(glob.glob('src/gem53_*.npz')):
    g=np.load(f)
    for s in g.files:
        k,b=map(int,s.rstrip('h').split('_')); o=g[s] if s[-1]=='h' else hra(g[s],b); y,x=k//10*164,k%10*236; At[b][y:y+164,x:x+236]=o; ys,xs=np.where(o[...,3]>0); M[k][2*b:2*b+2]=[int(xs.max()-xs.min()+1),int(164-ys.min())]; n+=1
# 202 Cragshell: vlastní model sculpt/crag.py
c=np.load('src/crag.npz'); M.append([0]*4)
for b,s in enumerate('fb'):
    r=c[s]; h,w=r.shape[:2]; o=np.zeros((164,236,4),np.uint8); x=(236-w)//2; o[163-h:163,x:x+w]=r; o=hra(o,b); At[b][20*164:21*164,2*236:3*236]=o; ys,xs=np.where(o[...,3]>0); M[202][2*b:2*b+2]=[int(xs.max()-xs.min()+1),int(164-ys.min())]
assert T.count(M0)==1; open(D+'/meta.js','w').write(T.replace(M0,json.dumps(M,separators=(',',':'))))
for b in(0,1): Image.fromarray(At[b]).save(f"{D}/assets/mons{'b' if b else ''}.png")
print('vloženo',n,At[0].shape)
