"""python3 linka_vse.py zdroj cíl – dotáhne linku všem, komu chybí (předek i záda). Duchové a mlžní zůstávají. Výsledek i do src/linka81.npz"""
import sys,json; sys.path.insert(0,'t')
from linka81 import *; from multiprocessing import Pool
N=json.load(open('src/jmena81.json')); A=atlas(sys.argv[1])
DUCH='Symphoniel Requiel Sheetle Phantasheet Fogling Howlmist Cerbermist Nimbo Cogwisp'.split(); NAVIC=['Orlochron']
def f(i):
    v=[linka(bun(A,i,b)) for b in(0,1)]; return i,v
if __name__=='__main__':
    with Pool(2) as p: V=p.map(f,range(len(N)),chunksize=8)
    O={}; Z=[]
    for i,v in V:
        if N[i] in DUCH: continue
        pr=v[0][1]>.5 or N[i] in NAVIC
        for b in(0,1):
            if pr or v[b][1]>.5:
                a=A[('monsb' if b else 'mons') if i<240 else ('monsd' if b else 'monsc')]; j=i if i<240 else i-240; x,y=j%10*CW,j//10*CH
                assert (a[y:y+CH,x:x+CW,3]==v[b][0][...,3]).all(); a[y:y+CH,x:x+CW]=v[b][0]; O[f'{i}_{b}']=v[b][0]; Z.append((i,b))
    np.savez_compressed('src/linka81.npz',**O); json.dump(Z,open('/tmp/linka.json','w'))
    for n in A: Image.fromarray(A[n]).save(f'{sys.argv[2]}/assets/{n}.png')
    P=[N[i] for i,b in Z if b==0]; print('předků',len(P),'zad',len([1 for i,b in Z if b]),'jen záda',[N[i] for i,b in Z if b and (i,0) not in Z])
