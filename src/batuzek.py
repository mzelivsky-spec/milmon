"""Učební batůžek: ikona 24×24 do assets/items.png na políčko 72. python3 batuzek.py složka_hry"""
import sys,numpy as np
from PIL import Image
D=sys.argv[1]; R=[
"........kkkkkkkk........",
".......kmmmmmmmmk.......",
"......kmk......kmk......",
".....kkkkkkkkkkkkkk.....",
"....kLLLLGGGGGGGGDDk....",
"...kLLLLGGGGGGGGGGDDk...",
"...kLLLGGGGGGGGGGGDDk...",
"..kkLLGGGGGGGGGGGGDDkk..",
".kmkLLGGGGyyGGGGGGDDkmk.",
".kmkLGGGGGyyGGGGGGDDkmk.",
".kmkGGGyyyyyyyyGGGDDkmk.",
".kmkGGGGyyyyyyGGGGDDkmk.",
".kmkkGGGGyyyyGGGGDDkkmk.",
".kmkokkkkyokykkkkkkokmk.",
".kmkoookyokkoykooooskmk.",
".kmkooooooYYooooooosskk.",
"..kkoOOOOOYYOOOOOosskk..",
"...koOwwwwYYwwwwOossk...",
"...koOwwwwwwwwwwOossk...",
"...koOooooooooooOossk...",
"...koooooooooooossssk...",
"....kosssssssssssssk....",
".....kkkkkkkkkkkkkk.....",
"........................"]
P=dict(k=(38,24,44),m=(150,92,48),L=(150,226,232),G=(64,168,190),D=(36,112,146),y=(255,216,88),Y=(255,240,170),o=(222,120,66),O=(248,166,96),s=(166,74,44),w=(255,236,206))
c=np.zeros((24,24,4),np.uint8)
for y,r in enumerate(R):
    assert len(r)==24,(y,len(r))
    for x,ch in enumerate(r):
        if ch!='.': c[y,x]=P[ch]+(255,)
f=f'{D}/assets/items.png'; a=np.array(Image.open(f).convert('RGBA')); a[7*24:8*24,2*24:3*24]=c; Image.fromarray(a).save(f)
