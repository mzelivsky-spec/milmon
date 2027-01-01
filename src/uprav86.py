"""8.6: slabší živé efekty pro 54 prostředních podob. Pouští se na čistou kopii g85 (post86.sh)."""
import shutil,re
G='g86/'
def up(f,L):
    s=open(G+f).read()
    for a,b in L:
        assert s.count(a)==1,(f,s.count(a),a[:90]); s=s.replace(a,b)
    open(G+f,'w').write(s)
# zive.js: E.z = krok (1 normálně, 3 u slabších), E.n = počet kousků
s=open(G+'zive.js').read(); i=s.index('const ZVK={'); j=s.index('const zvR=')
def krok(m):
    n=int(m[1]); return f'for(let j=0;j<{n};j+=E.z)' if n>3 else f'for(let j=0;j<(E.z>1?{n-1}:{n});j++)'
t,k=re.subn(r'for\(let j=0;j<(\d+);j\+\+\)',krok,s[i:j]); print('smyček',k)
open(G+'zive.js','w').write(s[:i]+t+s[j:])
up('zive.js',[("s:Math.max(.7,s),t,f:hf,n:v=>ECO()?v>>1:v,src,c:null};","s:Math.max(.7,s)*(z?.9:1),t,f:hf,z:z?3:1,n:v=>{v=ECO()?v>>1:v;return z?Math.max(3,Math.round(v*.45)):v;},src,c:null};"),
 ("if(!KRA())return;const M=META.mons[id]","if(!KRA())return;const z=typeof ZVS=='object'&&ZVS[id],M=META.mons[id]"),
 ("g.globalAlpha=ga*(.16+.16*Math.sin(t*2.7));","g.globalAlpha=ga*(z?.5:1)*(.16+.16*Math.sin(t*2.7));")])
shutil.copy('src/efekty86.js',G+'efekty86.js')
up('plus.js',[("const VER='8.5'","const VER='8.6'")])
up('index.html',[('<script src="hudba.js"></script>','<script src="hudba.js"></script><script src="efekty86.js"></script>')])
