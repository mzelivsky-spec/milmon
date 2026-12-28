"""8.1: čtyři nové podoby za druhy 0 až 285 a nový Sylvamil (282). python3 atlas81.py g80 g81"""
import sys,json,re,numpy as np
from PIL import Image
import stred
Z,D=sys.argv[1:3]; g=np.load('src/gem81.npz'); y0=np.load('src/sylvamil_s5a2.npz'); E=['Aethechron','Astronova','Symphoniel','Ostarares']; N0=286
nac=lambda b:np.array(Image.open(f'{Z}/assets/mons{b}.png').convert('RGBA')); At=[nac(''),nac('b')]; A2=[nac('c'),nac('d')]; n=N0+len(E); r=-(-(n-240)//10); A2=[np.concatenate([a,np.zeros((max(0,r*164-a.shape[0]),2360,4),np.uint8)]) for a in A2]
T=open(Z+'/meta.js').read(); m=re.search(r'"?mons"?:(\[\[.*?\]\])',T); M=json.loads(m.group(1)); assert len(M)==N0
def vloz(i,O):
    q=[0]*4
    for b in(0,1): o=O[b]; j=i-240; y,x=j//10*164,j%10*236; A2[b][y:y+164,x:x+236]=o; ys,xs=np.where(o[...,3]>127); q[2*b:2*b+2]=[int(np.ptp(xs)+1),int(164-ys.min())]
    return q
M[282]=vloz(282,(y0['a'],y0['b']))
for i,z in enumerate(E): M.append(vloz(N0+i,(g[f'{z}_0'],g[f'{z}_1'])))
MOF=stred.tabulka(At,240)+stred.tabulka(A2,n-240); MOF[283]=[-3,0]; T=T.replace(m.group(1),json.dumps(M,separators=(',',':')))
old=json.loads(re.search(r'const MOF=(\[.*?\]);',T,re.S).group(1)); print('MOF jiné',[i for i in range(N0) if old[i]!=MOF[i]],MOF[282],MOF[N0:],M[282],M[N0:])
T,c=re.subn(r'const MOF=\[.*?\];\n','const MOF='+json.dumps(MOF,separators=(',',':'))+';\n',T,flags=re.S); assert c==1; open(D+'/meta.js','w').write(T)
for b in(0,1): Image.fromarray(A2[b]).save(f"{D}/assets/mons{'cd'[b]}.png",optimize=True)
print(len(M),A2[0].shape)
