import numpy as np,cv2,json
from PIL import Image
new=np.array(Image.open('game/assets/items.png').convert('RGBA')); ks=json.load(open('src/items.json')); old=np.array(Image.open('game_v31/assets/items.png').convert('RGBA')); print(old.shape,len(ks))
def cell(k): j=ks.index(k); return new[j//10*24:j//10*24+24,j%10*24:j%10*24+24]
def knof():
    o=np.zeros((24,24,4),np.uint8); yy,xx=np.mgrid[0:24,0:24]; d=np.hypot(xx-11.5,yy-12.5)
    for r,c in((10.6,(58,16,60)),(9.6,(214,70,140)),(7.4,(150,34,104)),(6.6,(232,100,164))): o[d<r]=c+(255,)
    o[(d<9.6)&(d>7.4)&(xx+yy<21)]=(255,170,206,255); o[(d<9.6)&(d>8.4)&(xx+yy>29)]=(160,40,112,255); o[(d<6.6)&(xx+yy<19)]=(248,140,190,255)
    for a,b in((9,10),(13,10),(9,14),(13,14)): o[b:b+2,a:a+2]=(58,16,60,255)
    o[5:7,7:9]=(255,240,248,255); return o
def strepk():
    o=np.zeros((24,24,4),np.uint8); K=(74,42,8,255); G=(236,178,48,255); H=(255,236,140,255); D=(176,112,24,255); yy,xx=np.mgrid[0:24,0:24]; d=np.hypot(xx-8,yy-7)
    o[d<6.9]=K; o[d<5.9]=G; o[(d<5.9)&(xx+yy<13)]=H; o[(d<5.9)&(xx+yy>18)]=D; o[d<3.4]=K; o[d<2.4]=(80,210,240,255); o[5:7,7:8]=(230,255,255,255)
    for i in range(10):
        x,y=12+i,11+i; o[y-1:y+3,x-1:x+3]=np.where(o[y-1:y+3,x-1:x+3,3:]>0,o[y-1:y+3,x-1:x+3],np.array(K,np.uint8))
    for i in range(10): x,y=12+i,11+i; o[y:y+2,x:x+2]=G; o[y,x]=H
    for x,y in((19,14),(16,11)): o[y-1:y+4,x-1:x+4][o[y-1:y+4,x-1:x+4,3]==0]=K; o[y:y+3,x:x+3]=G; o[y,x:x+3]=H
    return o
C=[cell('lepid'),knof(),strepk(),cell('polst')]; H=np.zeros((168,240,4),np.uint8); H[:old.shape[0]]=old; assert not H[144:168,3*24:7*24,3].any()
for i,c in enumerate(C): j=63+i; H[j//10*24:j//10*24+24,j%10*24:j%10*24+24]=c
Image.fromarray(H).save('game/assets/items.png'); q=Image.new('RGB',(960,672),(150,140,170)); a=Image.fromarray(H).resize((960,672),0); q.paste(a,(0,0),a); q.crop((0,480,960,672)).save('t/it4.png')
