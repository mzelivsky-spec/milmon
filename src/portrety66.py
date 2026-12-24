"""Verze 6.6: portréty vůdců a jejich postavičky v barvách podle portrétů. python3 portrety66.py složka"""
import numpy as np, cv2, sys, json
from PIL import Image
from scipy import ndimage as ndi
import mcenter as mc
D=sys.argv[1]; hx=lambda s:tuple(int(s[i:i+2],16) for i in(0,2,4))
def busta(I,x,y,w,h):
    q=I[y:y+h,x:x+w]; k=mc.mag(q); k|=(q[...,0]>150)&(q[...,2]>150)&(q[...,1]<90); al=~k; al=ndi.binary_opening(al); lb,n=ndi.label(al); al=lb==(np.argmax(ndi.sum(al,lb,range(1,n+1)))+1); dr=ndi.binary_fill_holes(al)&~al&~ndi.binary_dilation(k); al=ndi.binary_erosion(al|dr); return q,al
def male(q,al,H):
    ys,xs=np.where(al); z=H/q.shape[0]; w=round(q.shape[1]*z); p,a=mc.zmens(q,al,w,H,.8); r,g,b=p[...,0],p[...,1],p[...,2]; m=a&(r>g+45)&(b>g+45)&(np.abs(r-b)<70)&(b>90); p[m]=(p[m].min(1)*.8)[:,None]; L=p.mean(2,keepdims=True); p=L+(p-L)*1.1; return np.dstack([p,np.where(a,255,0)]).clip(0,255).astype(np.uint8)
def main():
    I=mc.rd('p1_vudci'); B=[busta(I,48+416*i,50+416*j,318,320) for j in(0,1) for i in(0,1,2)]
    for n in('p2_sampion','p3_zora'): I=mc.rd(n); B.append(busta(I,92,94,846,846))
    im=np.zeros((184+88,8*184,4),np.uint8)
    for i,(q,a) in enumerate(B):
        for H,y0 in((184,0),(88,184)): s=mc.kvant(male(q,a,H),72 if H>100 else 48); x=i*184+(184-s.shape[1])//2 if H>100 else i*88+(88-s.shape[1])//2; x0=max(0,x); im[y0:y0+H,x0:x0+s.shape[1]]=s[:, :im.shape[1]-x0]
    Image.fromarray(im).save(f'{D}/assets/portrety.png'); v=Image.new('RGB',(im.shape[1],im.shape[0]),(168,48,72)); t=Image.fromarray(im); v.paste(t,(0,0),t); v.save('t/port.png')
    # postavičky
    c=np.array(Image.open('game_v65/assets/chars.png').convert('RGBA')); N=c.shape[1]//256; out=np.zeros((256,(N+8)*256,4),np.uint8); out[:,:c.shape[1]]=c
    vlas=['be6149','a54f39','6f2c1c','eb8e77']; R={
     0:(5,{'61b9be':'e4b444','4f8aa5':'c48a2c','2d546f':'7c4c18','8febc4':'ffe494','3074cf':'5c9440','72b5ff':'a8d474','194682':'34601c','8c2663':'8c3454'}),
     1:(13,{'65c785':'28b4bc','52ad85':'1c8c9c','2e745c':'14505c','a5f695':'7cf0ec','6f2793':'8c6448','fca7ff':'fff0d8','c067db':'e0bc90','fdd1ff':'ffffff','32d9bd':'2c5c9c','71ffe2':'5094d0','1a8875':'183864','813161':'7b382f'}),
     2:(14,{'5b55a8':'34364c','342e88':'242438','171167':'0c0c1a','7d79c0':'60648c','221e62':'181a2c','4a4778':'2c4484','282454':'1c2c5c','a8a0ec':'3c58a8','4d4891':'d8a848','9794cc':'5c78c8','615e94':'d8a848','2219a5':'2c2c44','110b68':'14142a'}),
     3:(17,{'a1bd56':'3ca04c','8aa445':'2c8040','5a6e25':'184c28','cde983':'8cdc78','6d8b1b':'5c3c20','d9f296':'d8c088','afd057':'a07c44','e5f2c2':'f0e0b8','9fce20':'6c7c3c','caf25d':'98a858','62810e':'445428','637a27':'7b382f'}),
     4:(16,{'be6149':'f0642c','a54f39':'cc441c','6f2c1c':'742010','eb8e77':'ffb070','8c260c':'5c3420','fca691':'d8b080','d16348':'986440','ffd1c5':'f0d8b0','cf2f08':'8c5c34','ff724e':'bc8854','821a00':'5c3418'}),
     5:(18,{'544c5b':'70482c','3e304a':'4c2c18','9240db':'34588c','50207b':'1c3054','a85aec':'5c84b8','6f2fa8':'284878','522679':'1c3054','653a8c':'d8a840','591f8c':'284878','722ab2':'34588c','301e40':'241c30'}),
     6:(4,{'50982d':'8c4c2c','247132':'6c3420','13491c':'341a14','80af23':'c4804c','505232':'2c3854','999c70':'4c6088','ebdba7':'ecc464','68a97a':'cc4040','2e7353':'98282c','115345':'5c1820','0a4b42':'4c1418','38886d':'dc5448','737650':'3c4c70','175948':'701c20','5ccfc4':'7c4c2c'}),
     7:(20,{'ebc55e':'ccd0dc','906900':'6c7084','bf9625':'a4a8b8','896a14':'7c8094','ffe08a':'f0f2f8','4b3b10':'4c4c5c','a99254':'dcb450','766025':'a07828','cba94e':'e8c868'})}
    for i,(s,M) in R.items():
        q=c[:,s*256:s*256+256].copy(); o=q.copy()
        for a,b in M.items(): q[(o[...,:3]==np.array(hx(a))).all(2)&(o[...,3]>0),:3]=hx(b)
        if i==5:   # hřeben nad čelem hnědý, kombinéza modrá
            y=np.arange(256)[:,None]%64
            for a,b in(('9240db','8c5c34'),('50207b','4c2c18'),('a85aec','b48250'),('6f2fa8','6c4428'),('522679','4c2c18'),('591f8c','6c4428'),('722ab2','8c5c34')): q[(o[...,:3]==np.array(hx(a))).all(2)&(o[...,3]>0)&(y<19),:3]=hx(b)
        for f in range(4):
            for d in range(4):
                z=q[d*64:d*64+64,f*64:f*64+64]; a=z[...,3]>128; ys=np.where(a[:,18:46].any(1))[0]
                if not len(ys): continue
                t=ys[0]
                if i==0:   # věnec z květin
                    y=t+5; xs=np.where(a[y])[0]; xs=xs[(xs>17)&(xs<47)]
                    for k,x in enumerate(range(xs.min()+1,xs.max(),3)): cc=['f48cb0','ffffff','78b850','ffd860','e85c8c'][k%5]; z[y-1:y+1,x:x+2,:3]=hx(cc); z[y+1,x:x+2,:3]=hx('3c7c34')
                if i==7:   # koruna
                    y=t+3; xs=np.where(a[y+1])[0]; xs=xs[(xs>17)&(xs<47)]; l,r_=xs.min()+2,xs.max()-2; z[y:y+3,l:r_+1]=[232,176,48,255]; z[y+2,l:r_+1]=[168,112,24,255]; z[y,l:r_+1]=[255,232,140,255]
                    for k,x in enumerate(range(l,r_+1,4)): z[max(0,y-3):y,x]=[240,190,60,255]; z[y+1,min(x+2,r_)]=[*hx(['58b0ff','e04848','58d878','ffa040','c078ff'][k%5]),255]
        out[:,(N+i)*256:(N+i)*256+256]=q
    Image.fromarray(out).save(f'{D}/assets/chars.png'); print('postaviček',N+8); v=Image.new('RGB',(64*3*8,64*6),(90,120,100))
    for i in range(8):
        for d in(0,1): x=Image.fromarray(out[d*64:d*64+64,(N+i)*256:(N+i)*256+64]).resize((192,192),0); v.paste(x,(i*192,d*192),x)
    v.save('t/ved.png')
main()
