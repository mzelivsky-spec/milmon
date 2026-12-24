"""Verze 6.6.2: osm vůdců v Milanově stylu z Gemini → řady 28 až 35 v chars.png. python3 vudci66.py složka"""
import sys, numpy as np
from PIL import Image
import postavy as P
D=sys.argv[1]; Z=np.array(Image.open('game_v65/assets/chars.png').convert('RGBA')); assert Z.shape[1]==28*256
o=np.concatenate([Z]+[P.rada(f'l{i+1}',[12,10,12,10,11,10,13,13][i]) for i in range(8)],1); Image.fromarray(o).save(D+'/assets/chars.png'); print(o.shape)
v=Image.new('RGB',(4*64*2*2+0,64*2*4*2),(96,140,112))
v=Image.new('RGB',(8*128,8*128),(96,140,112))
for i in range(8):
    for d in range(4):
        for f in(0,1): q=Image.fromarray(o[d*64:d*64+64,(28+i)*256+f*64:(28+i)*256+f*64+64]).resize((128,128),0); v.paste(q,(i*128,(d*2+f)*128),q)
v.save('t/vud.png')
