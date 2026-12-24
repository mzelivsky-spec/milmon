"""Najde jednotlivé kousky na listu z Gemini. python3 kusy65.py list klíč(g|m) → t/ks_list.png s čísly"""
import numpy as np, cv2, sys
from PIL import Image, ImageDraw
from scipy import ndimage as ndi
S='src/gem_predlohy/'
def rd(n): return cv2.cvtColor(cv2.imread(S+n+'.jpg'),cv2.COLOR_BGR2RGB).astype(np.float32)
def klic(I,k):
    r,g,b=I[...,0],I[...,1],I[...,2]
    return (g-np.maximum(r,b)>70)&(g>120) if k=='g' else (r-g>90)&(b-g>90)&(np.abs(r-b)<90)
def najdi(n,k,spoj=5,mn=350):
    I=rd(n); al=~klic(I,k); al=ndi.binary_opening(al,iterations=1); lb,c=ndi.label(ndi.binary_dilation(al,iterations=spoj)); lb=lb*al; O=[]
    for i,o in enumerate(ndi.find_objects(lb),1):
        if o is None: continue
        m=lb[o]==i
        if m.sum()<mn: continue
        ys,xs=np.where(m); O.append((o[1].start+xs.min(),o[0].start+ys.min(),xs.max()-xs.min()+1,ys.max()-ys.min()+1,i))
    O.sort(key=lambda q:(round((q[1]+q[3]/2)/110),q[0])); return I,al,lb,O
if __name__=='__main__':
    for a in sys.argv[1:]:
        n,k=a.split(':'); I,al,lb,O=najdi(n,k); im=Image.fromarray(I.astype(np.uint8)); d=ImageDraw.Draw(im)
        for j,(x,y,w,h,i) in enumerate(O): d.rectangle((x,y,x+w,y+h),outline=(255,255,255)); d.text((x+2,y+1),str(j),fill=(255,255,255),stroke_width=2,stroke_fill=(0,0,0),font_size=26)
        im.save(f't/ks_{n}.png'); print(n,[(j,x,y,w,h) for j,(x,y,w,h,i) in enumerate(O)])
