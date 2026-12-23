"""náhled a uložení přes celý řetěz: python3 v2.py nahled výstup jména…  (nyní / nově, předek i záda) ; python3 v2.py save [jména]"""
import sys,os; os.chdir('/home/claude/m3/sculpt'); sys.path.insert(0,'/home/claude/m3/sculpt'); sys.path.insert(1,'/home/claude/m3')
import numpy as np,yawt,det
from PIL import Image,ImageDraw
from multiprocessing import Pool
U=None
def cell(i,b):
    if b: i=i[:min(round(i.shape[0]*.86),134)]
    c=np.zeros((136,232,4),np.uint8); i=i[-136:]; i=i[:,max(0,(i.shape[1]-232)//2):][:,:232]; x=(232-i.shape[1])//2; c[136-i.shape[0]:,x:x+i.shape[1]]=i; return c
def go(k,v): r=det.go6(k,v); return r.shape[:2],cell(r,v=='b')
def sav(q): return (*q,go(*q))
def fin(c,b):
    global U
    import unify as un
    if U is None: P=np.load('../src/pal3.npz'); P2=np.load('../src/pal42.npz')['P2']; U=(np.concatenate([P['PA'],P2]),np.concatenate([P['PO'],P2]))
    return un.quant(*un.work(c,b,1),*U,40)[0]
if __name__=='__main__':
    m=sys.argv[1]
    if m=='nahled':
        ks=sys.argv[3:]; L=[(k,v) for k in ks for v in 'fb']
        with Pool(2) as p: R=p.starmap(go,L,chunksize=1)
        A=[Image.open(f'../game/assets/mons{q}.png').convert('RGBA') for q in('','b')]; z=2; W=(236*4)*z; H=142*z; cols=2 if len(ks)>4 else 1; S=Image.new('RGB',(W*cols,H*((len(ks)+cols-1)//cols)),(150,176,144)); d=ImageDraw.Draw(S)
        for i,(k,v) in enumerate(L):
            b=v=='b'; n=i//2; x0,y0=n%cols*W,n//cols*H; id_=det.ALL[k][0]; o=A[b].crop((id_%10*236,id_//10*140,id_%10*236+236,id_//10*140+140)); q=Image.fromarray(fin(R[i][1],b))
            for j,im in((0,o),(1,q)): im=im.resize((236*z,140*z),0); S.paste(im,(x0+(b*2+j)*236*z,y0),im)
            d.text((x0+4+b*2*236*z,y0+4),k+(' zada' if b else '')+' | nyni -> nove '+str(R[i][0]),fill=(10,20,10)); d.rectangle((x0,y0,x0+W-1,y0+H-1),outline=(80,100,80))
        S.save(sys.argv[2]); print(S.size)
    if m=='save':
        ks=sys.argv[2:] or [k for k in det.ALL]; L=[(k,v) for k in ks for v in 'fb']; o={}
        with Pool(2) as p:
            for i,(k,v,r) in enumerate(p.imap(sav,L,chunksize=1)): o[f"{det.ALL[k][0]}_{'fb'.index(v)}"]=r[1]; print(i,k,v,r[0],'VELKÉ' if r[0][0]>136 or r[0][1]>232 else '',flush=True)
        q=dict(np.load('../src/over.npz')); q.update(o); np.savez_compressed('../src/over.npz',**q); print('HOTOVO')
