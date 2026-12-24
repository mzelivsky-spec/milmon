"""Kde má Milmon opticky střed: posun od středu výřezu ke středu těla a nohou. python3 stred.py složka [tisk]"""
import numpy as np, sys, json
from PIL import Image
from scipy import ndimage as nd
CW,CH=236,164
def posun(a):
    m=a[...,3]>127
    if m.sum()<50: return 0,0,0
    xs=np.where(m)[1]; mid=(xs.min()+xs.max()+1)/2
    lb,n=nd.label(m,np.ones((3,3))); sz=nd.sum(m,lb,range(1,n+1)); t=lb==1+int(np.argmax(sz))          # hlavní tělo bez poletujících věcí
    # tenké věci (kosa, kopí, paprsky, ocasy) váží málo: trup je to, co zbude po otevření
    j=nd.binary_opening(t,np.ones((9,9))); j=j if j.sum()>.25*t.sum() else t
    ys,xj=np.where(j); body=xj.mean()+.5
    y1=np.where(t)[0].max(); y0=np.where(t)[0].min(); h=y1-y0+1; fy,fx=np.where(t[y1-max(4,int(h*.12)):y1+1]); feet=(np.percentile(fx,4)+np.percentile(fx,96))/2+.5
    sir=(np.percentile(fx,96)-np.percentile(fx,4))/(xs.max()-xs.min()+1); w=.4 if sir>.3 else .12      # kdo stojí na širokých nohách, u toho rozhodují i nohy
    return body-mid,feet-mid,int(np.clip(round((1-w)*(body-mid)+w*(feet-mid)),-34,34))
def tabulka(At,n): return [[posun(A[k//10*CH:k//10*CH+CH,k%10*CW:k%10*CW+CW])[2] for A in At] for k in range(n)]
if __name__=='__main__':
    D=sys.argv[1]; N=[v['n'] for v in json.load(open('t/names.json'))]; R=[]
    for b in(0,1):
        A=np.array(Image.open(f"{D}/assets/mons{'b' if b else ''}.png").convert('RGBA'))
        for k in range(len(N)): q=posun(A[k//10*CH:k//10*CH+CH,k%10*CW:k%10*CW+CW]); R.append((k,b,*q))
    for k,b,p,f,o in sorted(R,key=lambda q:-abs(q[4]))[:46]: print(N[k],'záda' if b else 'předek',f'{o} (tělo {p:.0f} nohy {f:.0f})',end=' | ')
    v=np.array([abs(q[4]) for q in R]); print('\nnad 4 px:',(v>4).sum(),'nad 8:',(v>8).sum(),'nad 14:',(v>14).sum(),'z',len(v))
