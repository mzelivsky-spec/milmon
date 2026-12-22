"""appka: ikony, manifest a service worker se seznamem všech souborů (verze = otisk obsahu)"""
import os,json,hashlib
import numpy as np
from PIL import Image,ImageDraw
G='game/'
def ico(n,mask=False):
    S=128; im=Image.new('RGBA',(S,S)); d=ImageDraw.Draw(im)
    for y in range(S): t=y/S; d.line((0,y,S,y),fill=(int(76-40*t),int(66-34*t),int(150-62*t),255))
    for i,(x,y) in enumerate(((14,20),(30,9),(98,14),(114,30),(108,84),(16,78),(64,8),(120,58),(8,48))): d.point([(x,y),(x+1,y),(x,y+1),(x-1,y),(x,y-1)] if i%2 else [(x,y)],fill=(255,240,180,255))
    A=Image.open(G+'assets/mons.png'); pass
    b=Image.open('src/ballbig.png'); q=Image.new('RGBA',(S,S)); q.paste(b,((S-b.width)//2,16),b)
    im.paste(q,(0,0),q); f=A.crop((6*236,8*140,7*236,9*140)); bb=f.getbbox(); f=f.crop(bb)   # Tayapup
    im.paste(f,((S-f.width)//2,S-f.height-(16 if mask else 8)),f)
    if not mask:
        m=Image.new('L',(S*4,S*4),0); ImageDraw.Draw(m).rounded_rectangle((0,0,S*4-1,S*4-1),112,fill=255); im.putalpha(m.resize((S,S),Image.LANCZOS))
    return im.resize((n,n),0 if n%S==0 else Image.LANCZOS)
for n in(192,512): ico(n).save(G+f'assets/icon{n}.png'); ico(n,True).save(G+f'assets/icon{n}m.png')
ico(180,True).convert('RGB').save(G+'assets/icon180.png')
M=dict(id='./',name='MILMON: Seasons of Legends',short_name='MILMON',description='Pixelová RPG hra s chytáním Milmonů, čtyřmi sezónami, arénami a božskými evolucemi.',lang='cs',start_url='./',scope='./',display='fullscreen',display_override=['fullscreen','standalone'],orientation='any',background_color='#0c0b12',theme_color='#0c0b12',categories=['games','entertainment'],
 icons=[dict(src=f'assets/icon{n}{m}.png',sizes=f'{n}x{n}',type='image/png',purpose='maskable' if m else 'any') for n in(192,512) for m in('','m')])
if os.path.exists(G+'assets/shot1.png'): M['screenshots']=[dict(src='assets/shot1.png',sizes='960x640',type='image/png',form_factor='wide',label='Souboj'),dict(src='assets/shot2.png',sizes='412x892',type='image/png',form_factor='narrow',label='Hra na mobilu')]
json.dump(M,open(G+'manifest.json','w'),ensure_ascii=False,indent=1)
F=sorted([f for f in os.listdir(G) if f.endswith('.js') and f!='sw.js']+['index.html','manifest.json']+['assets/'+f for f in os.listdir(G+'assets') if not f.startswith('shot')]); h=hashlib.sha1()
for f in F: h.update(f.encode()); h.update(open(G+f,'rb').read())
V=h.hexdigest()[:10]
open(G+'sw.js','w').write("""/* MILMON: hra funguje i bez internetu. Nová verze se stáhne na pozadí a naskočí při dalším spuštění. */
const C='milmon-%s',F=%s;
self.addEventListener('install',e=>{e.waitUntil(caches.open(C).then(c=>Promise.all(['./'].concat(F).map(u=>fetch(new Request(u,{cache:'reload'})).then(r=>{if(!r.ok)throw new Error(u);return c.put(u,r);})))));});
self.addEventListener('activate',e=>{e.waitUntil(caches.keys().then(k=>Promise.all(k.filter(n=>n.startsWith('milmon-')&&n!=C).map(n=>caches.delete(n)))).then(()=>self.clients.claim()));});
self.addEventListener('message',e=>{if(e.data=='hned')self.skipWaiting();});
self.addEventListener('fetch',e=>{if(e.request.method!='GET'||new URL(e.request.url).origin!=location.origin)return;e.respondWith(caches.open(C).then(c=>c.match(e.request,{ignoreSearch:true})).then(r=>r||fetch(e.request)));});
"""%(V,json.dumps(F)))
print(V,len(F),sum(os.path.getsize(G+f) for f in F)//1024,'KB')
