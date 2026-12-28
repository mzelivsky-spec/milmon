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
# kamenná rodina podle obrázku z 24. 12. odpoledne (gem54.py); dřívější vlastní model Cragshella je v sculpt/crag.py
M.append([0]*4); g=np.load('src/gem54.npz')
for s in g.files:
    k,b=map(int,s.split('_')); o=hra(g[s],b); y,x=k//10*164,k%10*236; At[b][y:y+164,x:x+236]=o; ys,xs=np.where(o[...,3]>0); M[k][2*b:2*b+2]=[int(xs.max()-xs.min()+1),int(164-ys.min())]
# šest rodin z 24. 12. odpoledne (gem56.py): druhy 203 až 226, atlas má 23 řad
At=[np.concatenate([a,np.zeros((23*164-a.shape[0],a.shape[1],4),np.uint8)]) for a in At]; M+=[[0]*4 for _ in range(24)]; g=np.load('src/gem56.npz')
for s in g.files:
    k,b=map(int,s.split('_')); o=hra(g[s],b); y,x=k//10*164,k%10*236; At[b][y:y+164,x:x+236]=o; ys,xs=np.where(o[...,3]>0); M[k][2*b:2*b+2]=[int(xs.max()-xs.min()+1),int(164-ys.min())]
# šnek a čert (gem57.py): druhy 227 až 232, atlas má 24 řad, víc se do 4096 bodů nevejde
At=[np.concatenate([a,np.zeros((24*164-a.shape[0],a.shape[1],4),np.uint8)]) for a in At]; M+=[[0]*4 for _ in range(6)]; g=np.load('src/gem57.npz')
for s in g.files:
    k,b=map(int,s.split('_')); o=hra(g[s],b); y,x=k//10*164,k%10*236; At[b][y:y+164,x:x+236]=o; ys,xs=np.where(o[...,3]>0); M[k][2*b:2*b+2]=[int(xs.max()-xs.min()+1),int(164-ys.min())]
# sváteční evoluce (gem58.py): druhy 233 až 238, v atlasu zbývá jediné políčko
M+=[[0]*4 for _ in range(6)]; g=np.load('src/gem58.npz')
for s in g.files:
    k,b=map(int,s.split('_')); o=hra(g[s],b); y,x=k//10*164,k%10*236; At[b][y:y+164,x:x+236]=o; ys,xs=np.where(o[...,3]>0); M[k][2*b:2*b+2]=[int(xs.max()-xs.min()+1),int(164-ys.min())]
# Mornie, Miralet a Voltpup s rodinami (gem60.py): 239 je poslední políčko starého atlasu, od 240 běží druhý (monsc.png předek, monsd.png záda)
M+=[[0]*4 for _ in range(9)]; A2=[np.zeros((-(-(len(M)-240)//10)*164,2360,4),np.uint8) for _ in(0,1)]; g=np.load('src/gem60.npz')   # vlastní barvy a průhledná záře, bez společné palety (ta jim brala barvy)
for s in g.files:
    k,b=map(int,s.split('_')); o=g[s]; Z,j=(At[b],k) if k<240 else (A2[b],k-240); y,x=j//10*164,j%10*236; Z[y:y+164,x:x+236]=o; ys,xs=np.where(o[...,3]>127); M[k][2*b:2*b+2]=[int(xs.max()-xs.min()+1),int(164-ys.min())]
# věrné barvy (6.1): prevod2.py a prevod3.py, vlastní paleta každé rodiny
for f in('src/gem61b.npz','src/gem61.npz'):
    g=np.load(f)
    for s in g.files:
        k,b=map(int,s.split('_')); o=g[s]; y,x=k//10*164,k%10*236; At[b][y:y+164,x:x+236]=o; ys,xs=np.where(o[...,3]>127); M[k][2*b:2*b+2]=[int(xs.max()-xs.min()+1),int(164-ys.min())]
# starší várky 1 až 169 stejným převodem (6.2, prevod4.py) a ruční dočištění výřezů u všech (opravy62.py)
R={}
for f in('src/gem60.npz','src/gem61b.npz','src/gem61.npz','src/gem62.npz'): R.update(np.load(f))
import opravy62; opravy62.vse(R)
for s,o in R.items():
    k,b=map(int,s.split('_')); Z,j=(At[b],k) if k<240 else (A2[b],k-240); y,x=j//10*164,j%10*236; Z[y:y+164,x:x+236]=o; ys,xs=np.where(o[...,3]>127); M[k][2*b:2*b+2]=[int(xs.max()-xs.min()+1),int(164-ys.min())]
# evoluce šutrem (7.0, gem70.py): druhy od 248 v druhém atlasu, jména jsou v data.js ve stejném pořadí
E70=['Capytide','Capyshroom','Lunapir','Pavobloom','Eclipavo','Helianthorn','Nimbasp','Toasterrier','Mantaloon','Crystalibur','Krystruhl','Origrus','Cactorch','Ballerosa','Pharocrab','Yetiklaus','Shroudmare','Midnice']; g=np.load('src/gem70.npz'); M+=[[0]*4 for _ in E70]; r70=-(-(len(M)-240)//10); A2=[np.concatenate([a,np.zeros((max(0,r70*164-a.shape[0]),2360,4),np.uint8)]) for a in A2]
for i,n_ in enumerate(E70):
    for b in(0,1): o=g[f'{n_}_{b}']; k=248+i; j=k-240; y,x=j//10*164,j%10*236; A2[b][y:y+164,x:x+236]=o; ys,xs=np.where(o[...,3]>127); M[k][2*b:2*b+2]=[int(xs.max()-xs.min()+1),int(164-ys.min())]
# čtvrté podoby (7.8, gem78.py): Pandemort → Nocturnival, Voltastrike → Pentavolt
E78=[('Pandemort','Nocturnival'),('Voltastrike','Pentavolt')]; g=np.load('src/gem78.npz'); M+=[[0]*4 for _ in E78]; r78=-(-(len(M)-240)//10); A2=[np.concatenate([a,np.zeros((max(0,r78*164-a.shape[0]),2360,4),np.uint8)]) for a in A2]
for i,(z_,_n) in enumerate(E78):
    for b in(0,1): o=g[f'{z_}_{b}']; k=266+i; j=k-240; y,x=j//10*164,j%10*236; A2[b][y:y+164,x:x+236]=o; ys,xs=np.where(o[...,3]>127); M[k][2*b:2*b+2]=[int(xs.max()-xs.min()+1),int(164-ys.min())]
import stred
MOF=stred.tabulka(At,240)+stred.tabulka(A2,len(M)-240)   # o kolik je tělo mimo střed obrázku (předek, záda), podle toho se staví na bojiště
assert T.count(M0)==1; open(D+'/meta.js','w').write(T.replace(M0,json.dumps(M,separators=(',',':')))+'\nconst MOF='+json.dumps(MOF,separators=(',',':'))+';\n')
for b in(0,1): Image.fromarray(At[b]).save(f"{D}/assets/mons{'b' if b else ''}.png"); Image.fromarray(A2[b]).save(f"{D}/assets/mons{'cd'[b]}.png")
print('vloženo',n,At[0].shape)
