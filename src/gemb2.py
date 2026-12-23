import numpy as np, json, sys
from PIL import Image
from gemback import period,key
U='/mnt/user-data/uploads/'
SH={'547a291c':(94,95,96),'ed110abf':(149,146,147),'50c8835b':(116,117,142),'acd0fc2c':(33,57,64),'b373dcf5':(79,58,76),'d0c730a8':(72,65)}
def cells():
    R={}
    for f,ks in SH.items():
        I=np.array(Image.open(U+f+'-image.jpg').convert('RGB')).astype(float); H,W=I.shape[:2]; n=len(ks)
        for i,k in enumerate(ks):
            for b in(0,1): R[k,b]=(I[b*H//2:(b+1)*H//2,i*W//n:(i+1)*W//n],'m' if f=='d0c730a8' else 'g')
    return R
if __name__=='__main__':
    M=json.load(open('src/mons_meta.json'))
    for (k,b),(I,bg) in cells().items():
        q=key(I,bg)<40; ys,xs=np.where(q); print(k,b,'px',xs.max()-xs.min(),ys.max()-ys.min(),'okraj',xs.min(),ys.min(),I.shape[1]-xs.max(),I.shape[0]-ys.max(),'mřížka',[(float(p),float(s)) for p,_,s in period(I)],'dnes',M[k][b*2:b*2+2])
