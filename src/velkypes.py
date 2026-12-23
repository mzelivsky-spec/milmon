"""Větší podoby psů z předlohy pro pohled zezadu (zrcadlené, bez ručních očí)"""
import numpy as np, mons5
O={}
for i,k,F in((86,'ta1',2.72),(89,'ki1',2.66),(87,'ta2',2.72),(90,'ki2',2.62)):
    o=mons5.go(k,F)[:,::-1]; h,w=o.shape[:2]; print(i,(w,h)); o=o[-136:]; h=o.shape[0]; c=np.zeros((136,232,4),np.uint8); x=(232-w)//2; c[136-h:,x:x+w]=o; O[str(i)]=c
np.savez_compressed('src/psi_zezadu.npz',**O)
