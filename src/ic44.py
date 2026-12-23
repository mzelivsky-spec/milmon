"""dvě ikony předmětů verze 4.4: suši talíř a bublinková vodnice"""
import numpy as np, math
from PIL import Image,ImageDraw
S=8
def mk(fn):
    im=Image.new('RGBA',(24*S,24*S)); d=ImageDraw.Draw(im); fn(d,lambda *p:[v*S for v in p]); q=np.array(im)[S//2::S,S//2::S].copy(); m=q[...,3]>0; q[m,3]=255
    from scipy import ndimage as nd
    e=nd.binary_dilation(m)&~m; q[e]=(44,28,60,255); return q
def susi(d,p):
    d.ellipse(p(1.5,13.5,22.5,21.5),fill='#8c98b8'); d.ellipse(p(1.5,12.4,22.5,20.2),fill='#eef4ff'); d.ellipse(p(4,13.6,20,18.8),fill='#b8c8e4')
    for x,y,c,c2 in((3.6,6.2,'#ff8a5a','#ffd0b0'),(12.4,4.6,'#ff5f78','#ffc0cc')):
        d.rounded_rectangle(p(x,y+3.4,x+8.4,y+9.6),radius=2.2*S,fill='#ffffff'); d.rounded_rectangle(p(x,y+6.4,x+8.4,y+9.6),radius=1.6*S,fill='#d8dcec'); d.rounded_rectangle(p(x-.6,y,x+9,y+5),radius=2.4*S,fill=c)
        for i in range(3): d.line(p(x+1.4+i*2.6,y+.6,x+.4+i*2.6,y+4.4),fill=c2,width=S)
        d.rectangle(p(x+3.2,y,x+5.2,y+9.6),fill='#1c4434'); d.rectangle(p(x+3.2,y,x+4,y+9.6),fill='#3c8460')
    d.ellipse(p(9.4,13.4,14.6,18.6),fill='#24382c'); d.ellipse(p(10.2,14,13.8,17.4),fill='#ffffff'); d.ellipse(p(11.2,14.9,12.9,16.5),fill='#ff9a3c')
def dymka(d,p):
    d.line(p(13,9,18.5,10,20.5,14,18.5,18,15.6,19.4),fill='#c84878',width=int(1.7*S),joint='curve'); d.ellipse(p(6,12.6,16,22.4),fill='#3c78c8'); d.ellipse(p(6.8,13.2,14.4,20.6),fill='#68b0f0'); d.ellipse(p(8,14.2,11,17),fill='#d8f4ff'); d.rectangle(p(6.8,16.6,15.2,17.6),fill='#f8d060')
    d.rectangle(p(9.7,5.6,12.3,13),fill='#d8a838'); d.rectangle(p(9.7,5.6,10.6,13),fill='#fff0a0'); d.ellipse(p(8.6,9.2,13.4,11.4),fill='#e8b848'); d.polygon(p(7.4,3.6,14.6,3.6,13,7,9,7),fill='#a83c50'); d.ellipse(p(7.4,2.6,14.6,4.8),fill='#ff9048'); d.ellipse(p(9.4,2.9,12.6,4.3),fill='#fff0a0')
    for x,y,r in((3.4,8,2),(4.8,3.2,1.4),(18.6,4.2,2.2),(21,8,1.2)): d.ellipse(p(x-r,y-r,x+r,y+r),fill='#a8e8ff'); d.ellipse(p(x-r*.6,y-r*.6,x,y),fill='#ffffff')
I=Image.open('game_v43/assets/items.png').convert('RGBA'); N=Image.new('RGBA',(240,192)); N.paste(I,(0,0)); V=Image.new('RGB',(384,192),(120,150,120))
for i,f in enumerate((susi,dymka)): c=Image.fromarray(mk(f)); N.paste(c,(i*24,168)); V.paste(c.resize((192,192),0),(i*192,0),c.resize((192,192),0))
N.save('game/assets/items.png'); V.save('t/ic44.png')
