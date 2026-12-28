import numpy as np
from PIL import Image,ImageDraw,ImageFont
z=np.load('/tmp/lesokral.npz'); a=z['a'].copy(); b=z['b'].copy()
D=(44,26,18); T=(240,226,196); W=(236,255,214); H=(96,60,34)
def p(y,c,*xs):
    for x in xs: a[y,x,:3]=c
p(53,D,101,102,112,113); p(54,D,*range(101,104),*range(111,114)); p(55,D,*range(101,114)); p(56,D,*range(101,114)); p(57,D,*range(102,113)); p(58,D,*range(103,112)); p(59,D,*range(104,111)); p(60,H,*range(104,111))
p(54,T,103,111); p(55,T,103,105,107,109,111); p(56,T,103,111); p(58,T,104,106,108,110); p(57,T,104,110); p(59,H,103,111)
p(46,D,100,101,113,114); p(47,D,102,103,110,111); p(48,D,104,109); p(47,(150,240,90),100,101,112,113); p(48,(150,240,90),100,113); p(48,W,101,102,111,112); p(49,D,101,102,103,110,111,112)
np.savez_compressed('/tmp/lesokral2.npz',a=a,b=b)
A=np.array(Image.open('g80/assets/mons.png').convert('RGBA')); B=np.array(Image.open('g80/assets/monsb.png').convert('RGBA')); c=lambda M:M[164:328,7*236:8*236]
g=np.load('src/gem80.npz'); F=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf',26)
S=Image.new('RGB',(1000,1216),'#2a2d3a'); d=ImageDraw.Draw(S)
for r,(q,t) in enumerate((((c(A),c(B)),'Thornamil (3. podoba)'),((g['Thornamil_0'],g['Thornamil_1']),'Sylvamil teď ve hře'),((a,b),'Sylvamil podle nového obrázku'))):
    y=8+r*402; d.rounded_rectangle((8,y,992,y+394),14,fill='#d5dbe8'); d.text((24,y+12),t,font=F,fill='#20222c')
    for k in(0,1): i=Image.fromarray(q[k]).resize((472,328),0); S.paste(i,(16+k*490,y+58),i)
S.save('gem/MILMON Sylvamil.png')
