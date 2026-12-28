"""Zklidní všechny Milmony v atlasech hry: python3 klid_vse.py zdroj cíl (např. g78 g79). Výsledek i do src/klid79.npz"""
import sys,json; sys.path.insert(0,'t')
from detail import *; import klid
from multiprocessing import Pool
A=atlas(sys.argv[1]); ID=range(int(sys.argv[3]) if len(sys.argv)>3 else 268)
MX={}   # kdo potřebuje jemnější ruku
def f(i): r,l=klid.hotovo([bun(A,i,b) for b in(0,1)],mx=MX.get(i,480)); return i,r,l
if __name__=='__main__':
    with Pool(2) as p: V=p.map(f,ID,chunksize=8)
    O={}
    for i,r,l in V:
        for b in(0,1):
            a=A[('monsb' if b else 'mons') if i<240 else ('monsd' if b else 'monsc')]; j=i if i<240 else i-240; x,y=j%10*CW,j//10*CH; a[y:y+CH,x:x+CW]=r[b]; O[f'{i}_{b}']=r[b]
    np.savez_compressed('src/klid79.npz',**O)
    for n in A: Image.fromarray(A[n]).save(f'{sys.argv[2]}/assets/{n}.png')
