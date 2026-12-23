"""Složí atlas deco.png: odznaky a dárky (3.0) + kulisy eventů (4.7)"""
import json,numpy as np
from PIL import Image,ImageDraw
A=Image.open('src/deco_base.png').convert('RGBA'); D=json.load(open('src/deco_base.json')); Z=dict(np.load('src/deco47.npz'))
b=Image.fromarray(Z['balonky']); w,h=b.size; l=Image.new('RGBA',b.size); d=ImageDraw.Draw(l); kx,ky=w//2,h-19
import scipy.ndimage as ndi
a=np.array(b)[...,3]>0; lb,n=ndi.label(a)
for i,s in enumerate(ndi.find_objects(lb)):
    if s[0].stop>h-12: continue
    x=(s[1].start+s[1].stop)//2; d.line([(x,s[0].stop-1),((x+kx)//2+(1 if x>kx else -1 if x<kx else 0),(s[0].stop+ky)//2+2),(kx,ky)],fill=(96,72,104,255))
l.alpha_composite(b); Z['balonky']=np.array(l)
ks=sorted(Z,key=lambda k:-Z[k].shape[0]); W=300; x=0; y=150; row=0; pos={}
for k in ks:
    h,w=Z[k].shape[:2]
    if x+w>W: x=0; y+=row+2; row=0
    pos[k]=[x,y,w,h]; x+=w+2; row=max(row,h)
O=Image.new('RGBA',(W,y+row)); O.paste(A,(0,0))
for k,(x,y,w,h) in pos.items(): O.paste(Image.fromarray(Z[k]),(x,y))
O.save('game/assets/deco.png'); D.update(pos); json.dump(D,open('src/deco.json','w')); print(O.size,pos)
o=Image.new('RGBA',O.size,(150,196,130,255)); o.alpha_composite(O); o.resize((O.width*4,O.height*4),0).save('t/deco4.png')
