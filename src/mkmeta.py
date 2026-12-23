import json
m=json.load(open('game/meta.json')); w0=json.load(open('game/world.json')); w2=json.load(open('game/world2.json')); r=json.load(open('game/rooms.json'))
for k in('atlas','rowh'): w0.pop(k,None)
w0['name']='Údolí Kvítkov'; w0['tree']=['tree','tree2']; w0['warps']={'61,18':['w1',1,20,3],'61,19':['w1',1,21,3]}
w3=json.load(open('game/world3.json')); w2['atlas'],w2['rowh']=w3['atlas'],w3['rowh']; D3=w3['region']; A,B=w2['regions']; A['warps']={'0,20':['world',60,18,2],'0,21':['world',60,19,2]}
def put(R,x,y,c): assert R['grid'][y][x]=='.',(x,y,R['grid'][y][x]); R['grid'][y]=R['grid'][y][:x]+c+R['grid'][y][x+1:]
put(A,42,27,'M'); put(B,34,12,'M')
if D3['grid'][46][20]=='.': put(D3,20,46,'M')
else: put(D3,21,46,'M')
al={'home':'h1','rival':'h2','house3':'h2','p1':'h2','p2':'h1','p3':'h1','m1':'h2','m2':'h1','obs':'lab','q1':'h1','q2':'h2','q3':'h2','q4':'h1'}
OB={'home':'home','p3':'h3','q4':'h3','m1':'h4','q2':'h4','obs':'obs'}; OKN=json.load(open('src/okna.json'))
for k,a in al.items(): r[k]=dict(r[a],img=OB.get(k,a))
for k in r:
    q=OKN.get(r[k].get('img',k))
    if q: r[k]['okna']=q
J=lambda o:json.dumps(o,ensure_ascii=False,separators=(',',':'))
s=open('game/meta.js').read() if False else ''
old=open('game_v13/meta.js').read(); i=old.index('const MC='); META=old[i:old.index(';\nconst WORLD=')]
j=META.index('"mons":')+7; tx=META[j:]; lead=len(tx)-len(tx.lstrip()); mm,e0=json.JSONDecoder().raw_decode(tx.lstrip()); assert len(mm)==81; MONS=json.load(open('src/mons_meta.json')); assert len(MONS)==168; META=META[:j]+J(MONS)+tx[lead+e0:]
assert 'MR=9' in META; META=META.replace('MR=9','MR=0')
open('game/meta.js','w').write(META+',\nATLAS='+J(w2['atlas'])+',ROWH='+str(w2['rowh'])+',\nWORLDS={world:'+J(w0)+',\nw1:'+J(A)+',\nw2:'+J(B)+',\nw3:'+J(D3)+'},\nDECO='+open('src/deco.json').read()+',\nLATL='+open('src/lost.json').read()+',\nROOMS='+J(r)+';\n')
