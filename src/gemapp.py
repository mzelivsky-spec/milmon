"""Vloží Milmony z Gemini (src/gem.npz záda, src/gem2.npz předek i záda) do atlasů. python3 gemapp.py složka_hry"""
import numpy as np, json, sys
from PIL import Image
from gemsheet import hra
D=sys.argv[1]; At=[np.array(Image.open(f'game_v471/assets/mons{b}.png').convert('RGBA')) for b in('','b')]; T=open('game_v471/meta.js').read(); M=json.load(open('src/mons_meta.json')); M0=json.dumps(M,separators=(',',':')); M+=[[1,1,1,1] for _ in range(34)]; At=[np.concatenate([a,np.zeros((140*(21-a.shape[0]//140),a.shape[1],4),np.uint8)]) for a in At]   # 168 Symphoniel, 169 Terrorix, 170 až 178 vlci, pavouci a muzikanti, 179 až 201 šest řad z 24. 12.: jen z Gemini
n=0
for f in('src/gem.npz','src/gem2.npz','src/gem3.npz'):
    g=np.load(f)
    for s in g.files:
        k,b=(int(s),1) if '_' not in s else map(int,s.split('_')); o=hra(g[s],b); y,x=k//10*140,k%10*236; At[b][y:y+140,x:x+236]=o; ys,xs=np.where(o[...,3]>0); M[k][2*b:2*b+2]=[int(xs.max()-xs.min()+1),int(140-ys.min())]; n+=1
assert T.count(M0)==1; open(D+'/meta.js','w').write(T.replace(M0,json.dumps(M,separators=(',',':'))))
for b in(0,1): Image.fromarray(At[b]).save(f"{D}/assets/mons{'b' if b else ''}.png")
print('vloženo',n)
