"""Sváteční trojice o kousek menší, ať je vidět růst. Výsledek src/gem53_s.npz (gemapp53.py bere všechny gem53_*)"""
import numpy as np, gemvel as V, gemb3 as G3, gemb4 as G4, gemb2 as G2
V.HN.update({105:94,106:108,107:100}); V.ZAD.update({105:112,106:112,107:112}); R={}
m3,GP3=G3.maska,dict(G3.GP)
for k,b,I,bg in [c for c in G4.cells() if c[0] in(105,106,107)]:
    G3.maska=G4.maska; G3.HH={k:(V.cil(k,0),V.cil(k,1))}; G3.GP={}; r=G3.prevod(k,b,I,bg); r=r[:,::-1] if (k,b) in G4.OBR else r; r=G4.uklid(r,k,b); R[f'{k}_{b}']=V.bunka(r); print(k,b,r.shape[:2])
for (k,b),(I,bg) in G2.cells().items():
    if k not in(105,106,107) or f'{k}_{b}' in R: continue
    G3.maska=m3; G3.HH={k:(V.cil(k,0),V.cil(k,1))}; G3.GP=GP3; r=G3.prevod(k,b,I,bg); R[f'{k}_{b}']=V.bunka(r); print(k,b,r.shape[:2],'gem2')
np.savez_compressed('src/gem53_s.npz',**R)
