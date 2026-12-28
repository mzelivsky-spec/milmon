"""Dotáhne tmavou obrysovou linku tam, kde chybí. Nic jiného nemění: jen krajní body těla, a jen ty světlé."""
import sys; sys.path.insert(0,'t')
from detail import *
K8=np.ones((3,3),bool); K4=nd.generate_binary_structure(2,1)
def linka(s,cil=21,prah=33,tel=60):
    o=s.copy(); m=s[...,3]>128
    lb,n=nd.label(m,K8); vel=nd.sum(m,lb,range(n+1)); okr=nd.sum(m&~nd.binary_erosion(m,K4),lb,range(n+1))/np.maximum(vel,1); m2=m&((vel>=tel)&~((vel<170)&(okr>.5)))[lb]   # drobné plamínky a jiskry nechat
    jadro=nd.binary_erosion(m2,K8)                        # kde má tělo aspoň 3 body tloušťky
    kr=m2&~nd.binary_erosion(m,K4)&nd.binary_dilation(jadro,K8)
    L=lab(s); vn=L[...,0].copy(); z=kr&(vn>prah)
    q=L.copy(); k=(cil+.12*(vn-prah))/np.maximum(vn,1); q[...,0]=vn*k; c=np.clip(.45+k*.6,0,1); q[...,1]*=c; q[...,2]*=c
    r=np.clip(cv2.cvtColor(q.astype(np.float32),cv2.COLOR_LAB2RGB)*255,0,255).astype(np.uint8)
    # do barev, které už v obrázku jsou tmavé, ať nepřibývají odstíny
    pal=np.unique(s[m][:,:3],axis=0); pl=cv2.cvtColor((pal[None]/255).astype(np.float32),cv2.COLOR_RGB2LAB)[0]; tm=pl[:,0]<25
    if tm.sum()>=2:
        P=pal[tm]; Q=pl[tm]; ql=lab(r)[z]; j=((ql[:,None]-Q[None])**2).sum(2).argmin(1); r[z]=P[j]
    o[...,:3][z]=r[z]; return o,float(z.sum()/max(1,kr.sum()))
if __name__=='__main__':
    import json; from PIL import ImageDraw,ImageFont
    N=json.load(open('/tmp/jm81.json')); A=atlas('game'); f=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf',18)
    W=sys.argv[2:]; S=Image.new('RGB',(4*472,((len(W)+1)//2)*352),'#8fb48a'); d=ImageDraw.Draw(S)
    for k,n in enumerate(W):
        i=N.index(n); a=bun(A,i,0); b,p=linka(a); x,y=k%2*944,k//2*352; d.text((x+8,y+2),f'{n} {p*100:.0f} %',fill='#102010',font=f)
        for j,q in enumerate((a,b)): im=Image.fromarray(q).resize((472,328),0); S.paste(im,(x+j*472,y+22),im)
    S.save(sys.argv[1])
