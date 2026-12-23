"""záda, která jsou vrstvou přes původní obrázek: Astronova (77) s hvězdnou hřívou a Kimigeddon (93) s hlavou odvrácenou od nás. python3 zada5.py save"""
import numpy as np,zada4 as Z,shiba5
from kit import render
f='../src/over.npz'; o=dict(np.load(f))
import sys; sys.path.insert(0,'..')
import os; os.chdir('..'); 
import importlib; sys.argv=['zada','-']; zd=importlib.import_module('zada'); q=zd.make(77).copy(); os.chdir('sculpt')
b=render(Z.astro_hriva(),'b',90,Z.PT,scale=.86,W=200,H=200,SS=4); h,w=b.shape[:2]; x=116-w//2; y=34; a=b[...,3]>0; h=min(h,136-y); q[y:y+h,x:x+w][a[:h]]=b[:h][a[:h]]; o['77_1']=q
k=shiba5.kimi_back(); c=np.zeros((136,232,4),np.uint8); h,w=k.shape[:2]; k=k[:136]; c[136-k.shape[0]:,(232-w)//2:(232-w)//2+w]=k; o['93_1']=c
np.savez_compressed(f,**o); print('uloženo 77, 93')
