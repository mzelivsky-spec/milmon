"""7.9: atlasy zklidněné (klid_vse.py) a dvanáct nových podob za ně (druhy 268 až 279). python3 atlas79.py g78 g79"""
import sys,json,re,numpy as np
from PIL import Image
import stred
Z,D=sys.argv[1:3]; K=np.load('src/klid79.npz'); g=np.load('src/gem79.npz'); E79=['Grimoirex','Personarch','Orchestron','Ursamaul','Harvesthorn','Moirachne','Kronoverse','Titanoid','Colossherd','Abyssarch','Blizzagon','Omakaiju']
At=[np.array(Image.open(f'{Z}/assets/mons{b}.png').convert('RGBA')) for b in('','b')]; A2=[np.array(Image.open(f'{Z}/assets/mons{b}.png').convert('RGBA')) for b in'cd']; n=268+len(E79); r=-(-(n-240)//10); A2=[np.concatenate([a,np.zeros((max(0,r*164-a.shape[0]),2360,4),np.uint8)]) for a in A2]
def vloz(k,b,o): Q,j=(At[b],k) if k<240 else (A2[b],k-240); y,x=j//10*164,j%10*236; Q[y:y+164,x:x+236]=o
for s in K.files: k,b=map(int,s.split('_')); vloz(k,b,K[s])
T=open(Z+'/meta.js').read(); i=T.index('mons'); m=re.search(r'"?mons"?:(\[\[.*?\]\])',T); M=json.loads(m.group(1)); assert len(M)==268
for i,z in enumerate(E79):
    q=[0]*4
    for b in(0,1): o=g[f'{z}_{b}']; vloz(268+i,b,o); ys,xs=np.where(o[...,3]>127); q[2*b:2*b+2]=[int(np.ptp(xs)+1),int(164-ys.min())]
    M.append(q)
MOF=stred.tabulka(At,240)+stred.tabulka(A2,n-240); T=T.replace(m.group(1),json.dumps(M,separators=(',',':')))
T,c=re.subn(r'const MOF=\[.*?\];\n','const MOF='+json.dumps(MOF,separators=(',',':'))+';\n',T,flags=re.S); assert c==1; open(D+'/meta.js','w').write(T)
for b in(0,1): Image.fromarray(At[b]).save(f"{D}/assets/mons{'b' if b else ''}.png",optimize=True); Image.fromarray(A2[b]).save(f"{D}/assets/mons{'cd'[b]}.png",optimize=True)
json.dump(M,open('/tmp/M79.json','w')); print(len(M),A2[0].shape)
