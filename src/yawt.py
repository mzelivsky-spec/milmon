import sys,det,importlib
from multiprocessing import Pool
from kit import grid
import new7a,new6,new7b
def reg(): 
    for mod in(new7a,new6,new7b):
        for n in dir(mod):
            v=getattr(mod,n)
            if n[0]=='B' and isinstance(v,dict): det.ALL.update({k:q for k,q in v.items() if isinstance(q,tuple) and k not in det.ALL})
reg()
def go(k,y): q=det.ALL[k]; o=dict(q[3] if len(q)>3 else {}); o['yb']=y; det.ALL[k]=(*q[:3],o); return det.go6(k,'b')
def ulozit(ks,out):
    import numpy as np
    with Pool(2) as p: r=p.starmap(det.go6,[(k,'b') for k in ks],chunksize=1)
    o=dict(np.load('/home/claude/m3/src/over.npz')); r2=[]
    for k,i in zip(ks,r):
        i=i[:min(round(i.shape[0]*.86),134)][-136:]; i=i[:,max(0,(i.shape[1]-232)//2):][:,:232]; c=np.zeros((136,232,4),np.uint8); x=(232-i.shape[1])//2; c[136-i.shape[0]:,x:x+i.shape[1]]=i; o[f'{det.ALL[k][0]}_1']=c; r2.append(i); print(k,i.shape[:2],flush=True)
    np.savez_compressed('/home/claude/m3/src/over.npz',**o); grid(r2,out,6,2,240,138,lab=ks)
if __name__=='__main__' and sys.argv[1]=='save': ulozit(sys.argv[3:] or list(det.YB)+['mothessa'],sys.argv[2])
elif __name__=='__main__':
    ys=[int(x) for x in sys.argv[2].split(',')]; ks=sys.argv[3:]; L=[(k,y) for k in ks for y in ys]
    with Pool(2) as p: r=p.starmap(go,L,chunksize=1)
    r=[i[:min(round(i.shape[0]*.86),134)] for i in r]; print([i.shape[:2] for i in r]); grid(r,sys.argv[1],len(ys)*2,2,240,138,lab=[f'{k} {y}' for k,y in L])
