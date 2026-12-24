"""Verze 6.7: překážky, moře a poklady z Milanových obrázků z Gemini + voda v jeskyni a Hvězdná štola. python3 teren67.py složka"""
import sys, json, inspect, numpy as np, cv2
from PIL import Image
sys.argv=[sys.argv[0],sys.argv[1]]; D=sys.argv[1]
import areny65 as A, kusy65 as K, mcenter as mc
KS={'k1_prekazky':{'trn':(0,36),'trn2':(1,34),'strom':(2,38),'parez':(6,24),'skala':(3,33),'sut':(4,38),'balvan':(5,34),'dira':(10,34),'dira2':(11,34),'vir':(7,52),'paka0':(12,17),'paka1':(8,19),'poklop0':(13,34),'poklop1':(9,38),'jeskyne':(14,124)},
 'k2_more':{'truh0':(0,27),'truh1':(1,29),'zlat0':(2,27),'zlat1':(3,29),'lahev':(4,20),'sud':(5,30),'bedna':(6,30),'lodka':(7,42),'kruh':(8,26),'palma':(9,58),'ostrov':(10,54),'kriz':(11,38),'jama':(12,42),'maj0':(13,44),'maj1':(14,59)}}
out={}
for n,L in KS.items():
    I,al,lb,O=K.najdi(n,'m')
    for j,(i,w) in L.items(): s=A.kus(I,lb,O[i],'m',w); out[j]=mc.kvant(s,40)
s=out['maj1']; s=s[:,(s.shape[1]-44)//2:(s.shape[1]-44)//2+44]; y,x=np.mgrid[:s.shape[0],:s.shape[1]]; s[(y<52)&((x<12)|(x>31)),3]=0; out['maj1']=s
I,al,lb,O=K.najdi('a5_ks','g'); out['lava']=mc.kvant(A.kus(I,lb,O[16],'g',30),40)[1:29,1:29]; out['lava'][...,3]=255
# voda kolem ostrůvků a sudu má z předlohy fialový nádech
for j in('lahev','sud','palma','ostrov','lodka','kruh'):
    s=out[j]; c=s[...,:3].astype(int); m=(s[...,3]>0)&(c[...,2]>c[...,1]+14)&(c[...,0]>c[...,1]-6)&(c[...,2]>90); s[m,0]=(c[m][:,1]*.72).astype(np.uint8); s[m,1]=np.minimum(255,c[m][:,1]*1.08).astype(np.uint8)
N=sorted(out,key=lambda k:-out[k].shape[0]); W=512; x=y=rh=0; pos={}
for k in N:
    h,w=out[k].shape[:2]
    if x+w+1>W: x=0; y+=rh+1; rh=0
    pos[k]=[x,y,w,h]; x+=w+1; rh=max(rh,h)
im=np.zeros((y+rh,W,4),np.uint8)
for k,(x,y,w,h) in pos.items(): im[y:y+h,x:x+w]=out[k]
Image.fromarray(im).save(f'{D}/assets/teren.png'); open(f'{D}/terenkusy.js','w').write("'use strict';\n/* výřezy z teren.png, dělá teren67.py */\nconst TRK="+json.dumps(pos,separators=(',',':'))+';\n'); v=Image.new('RGB',(W*3,im.shape[0]*3),(96,130,110)); t=Image.fromarray(im).resize((W*3,im.shape[0]*3),0); v.paste(t,(0,0),t); v.save('t/teren.png')
# ---- jeskyně s podzemním potokem a nová štola stejným štětcem
import jeskyne as J
src=inspect.getsource(J.cave)
def potok(G):
    for x in range(len(G[9])):
        if G[9][x]!='#': G[9][x]='w'
    return G
ST=["#################","#######DD########","#######..########","#####......######","####..#......####","###..###..##..###","##...####..#...##","##..#####......##","##......###..####","###......########","######....#######","########....#####","###..#####....###","##.........##..##","##..###.....#..##","###..####......##","####...###..#####","#####.........###","#######....######","########DD#######"]
ST=[r.replace(' ','#') for r in ST]
a="M('cave',puv('cave',dc,[r.ljust(36,'#') for r in grd('rooms2.py','cave=[\"')]),dc)"; assert a in src
exec(compile(src.replace(a,"M('cave',potok(puv('cave',dc,[r.ljust(36,'#') for r in grd('rooms2.py','cave=[\"')])),dc)"),'c','exec'),{**J.__dict__,'potok':potok}); 
ns={**J.__dict__}; exec(compile(src,'c','exec'),ns); ns['cave']()  # výchozí (kontrola, přepíše se hned níž)
ns={**J.__dict__,'potok':potok}; exec(compile(src.replace(a,"M('cave',potok(puv('cave',dc,[r.ljust(36,'#') for r in grd('rooms2.py','cave=[\"')])),dc)"),'c','exec'),ns); ns['cave']()
ns={**J.__dict__,'ST':ST}; exec(compile(src.replace(a,"M('stola',[list(r) for r in ST],[])").replace("dc=zdeko('rooms2.py',\"rockroom('cave'\")","dc=[]").replace(",s.voda",",s.voda"),'c','exec'),ns); ns['cave']()
q=Image.open(f'{D}/assets/stola.png'); m=np.array(q); d=[abs(m[:,x].astype(int)-m[:,x-1].astype(int)).mean() for x in range(1,m.shape[1])]; x=216; m[:,x-1:x+2]=np.stack([m[:,x-3],m[:,x-2],m[:,x+3]],1); n=Image.fromarray(m,'P'); n.putpalette(q.getpalette()); n.save(f'{D}/assets/stola.png')
