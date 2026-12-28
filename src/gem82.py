"""Čtvrté podoby Amethyraxe, Magmatitana, Carnivorexe a Gaiarchona z obrázků od Milana (28. 12. 2026 16:10), věrný převod do herních bodů.
python3 gem82.py [jméno…] → src/gem82.npz (jméno_0 předek, jméno_1 záda)"""
import sys; _a=sys.argv; sys.argv=['x']
exec(open('gem81.py').read().split("if __name__")[0]); sys.argv=_a
from linka81 import linka
def klic(I,kan,prah):
    """co není pozadí: kan = kanál pozadí (1 zelená, 2 modrá). Vrací masku a barvy bez zbarvení od pozadí"""
    o=[k for k in range(3) if k!=kan]; mx=np.maximum(I[...,o[0]],I[...,o[1]]); p=np.clip((I[...,kan]-mx)/250,0,1); return p<prah,p
def cisti(I,m,kan,mez):
    """barvu pozadí v přechodu stáhne"""
    o=[k for k in range(3) if k!=kan]; c=I.copy(); mx=np.maximum(I[...,o[0]],I[...,o[1]]); kr=nd.binary_dilation(~m,iterations=4); c[...,kan]=np.where(kr,np.minimum(c[...,kan],mx+mez),c[...,kan]); return c
def hotove(V,h,jm,**k): return [linka(q)[0] for q in verne(V,h,jm=jm,**k)]
exec(open('gem82_up.py').read())
if __name__=='__main__':
    try: R=dict(np.load('src/gem82.npz'))
    except FileNotFoundError: R={}
    for n in sys.argv[1:] or TELO:
        R[f'{n}_0'],R[f'{n}_1']=TELO[n](); print(n,[f"{np.ptp(np.where(q[...,3].any(0))[0])+1}x{np.ptp(np.where(q[...,3].any(1))[0])+1}" for q in (R[f'{n}_0'],R[f'{n}_1'])],flush=True)
    np.savez_compressed('src/gem82.npz',**R)
