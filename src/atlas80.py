"""8.0: šest nových podob za druhy 0 až 279. python3 atlas80.py g79 g80 (Z zůstává beze změny); ikony přidá do mini.png"""
import sys,json,re,numpy as np
from PIL import Image
import stred
Z,D=sys.argv[1:3]; g=np.load('src/gem80.npz'); E80=['Volcanomil','Tsunamil','Thornamil','Illusior','Shishultan','Mothessa']; N0=280
nac=lambda b:np.array(Image.open(f'{Z}/assets/mons{b}.png').convert('RGBA')); At=[nac(''),nac('b')]; A2=[nac('c'),nac('d')]; n=N0+len(E80); r=-(-(n-240)//10); A2=[np.concatenate([a,np.zeros((max(0,r*164-a.shape[0]),2360,4),np.uint8)]) for a in A2]
T=open(Z+'/meta.js').read(); m=re.search(r'"?mons"?:(\[\[.*?\]\])',T); M=json.loads(m.group(1)); assert len(M)==N0
for i,z in enumerate(E80):
    q=[0]*4
    for b in(0,1): o=g[f'{z}_{b}']; j=N0+i-240; y,x=j//10*164,j%10*236; A2[b][y:y+164,x:x+236]=o; ys,xs=np.where(o[...,3]>127); q[2*b:2*b+2]=[int(np.ptp(xs)+1),int(164-ys.min())]
    M.append(q)
MOF=stred.tabulka(At,240)+stred.tabulka(A2,n-240); MOF[283]=[-3,0]; T=T.replace(m.group(1),json.dumps(M,separators=(',',':')))
old=json.loads(re.search(r'const MOF=(\[.*?\]);',T,re.S).group(1)); print('MOF stejné',old==MOF[:N0],MOF[N0:])
T,c=re.subn(r'const MOF=\[.*?\];\n','const MOF='+json.dumps(MOF,separators=(',',':'))+';\n',T,flags=re.S); assert c==1; open(D+'/meta.js','w').write(T)
for b in(0,1): Image.fromarray(A2[b]).save(f"{D}/assets/mons{'cd'[b]}.png",optimize=True)
print(len(M),A2[0].shape)
