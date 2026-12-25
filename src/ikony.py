"""Malé ikony do týmu (styl Game Boy Advance): assets/mini.png, políčko 46×38, 16 sloupců. python3 ikony.py složka"""
import sys, numpy as np
D=sys.argv[1]; sys.path.insert(0,'t'); sys.argv=['x',D]
import miniz as Z, miry as M, json, re
SPN=len(json.loads(re.search(r'const MOF=(\[.*?\]);',open(D+'/meta.js').read(),re.S).group(1)))
from PIL import Image
o=np.zeros((-(-SPN//16)*38,16*46,4),np.uint8)
for k in range(SPN):
    h=(M.bun(k,0)[...,3]>127).any(1).sum(); a=Z.ikona(k,20+min(12,h*.078),1)[:38,:46]; y,x=k//16*38,k%16*46; H,W=a.shape[:2]; o[y+38-H:y+38,x+(46-W)//2:x+(46-W)//2+W]=a
if len(sys.argv)<9: Image.fromarray(o).save(f'{D}/assets/mini.png'); print(o.shape)
