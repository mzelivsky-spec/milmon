"""8.4: místnosti, jeskyně a arény ve 3D. Pouští se na čistou kopii g83: rm -rf g84 && cp -r g83 g84 && python3 uprav84.py"""
import shutil,os
G='g84/'
def up(f,L):
    s=open(G+f).read()
    for a,b in L:
        assert s.count(a)==1,(f,s.count(a),a[:90]); s=s.replace(a,b)
    open(G+f,'w').write(s)
shutil.copy('src/pohled84.js',G+'pohled.js'); shutil.copy('src/mistnosti3d.js',G+'mistnosti3d.js')
if os.path.exists('src/m3kusy.js'): shutil.copy('src/m3kusy.js',G+'m3kusy.js')
else: open(G+'m3kusy.js','w').write('const M3K={};\n')
if os.path.isdir('gem/m3'):
    for f in os.listdir('gem/m3'): shutil.copy('gem/m3/'+f,G+'assets/'+f)
if os.path.isdir('gem/oprava84'):
    for f in os.listdir('gem/oprava84'): shutil.copy('gem/oprava84/'+f,G+'assets/'+f)
up('plus.js',[("const VER='8.3'","const VER='8.4'")])
up('index.html',[('<script src="pohled.js"></script>','<script src="pohled.js"></script><script src="m3kusy.js"></script><script src="mistnosti3d.js"></script>')])
up('game.js',[
 ("r(0,0,VW,VE,G.map=='cave'?","r(0,0,VW,VE,PO.A&&PO.M?PO.M.barva:G.map=='cave'?"),
 ("const pokZ=()=>{if(!EX||W())return 1;","const pokZ=()=>{if(!EX||W()||PO.A)return 1;"),
 ("g.drawImage(IMG[q.img||G.map],-cx,-cy);if(q.okna)","g.drawImage(PO.A&&PO.M?PO.M.zem:IMG[q.img||G.map],-cx,-cy);if(PO.A&&PO.M)m3Okraj(cx,cy);if(q.okna)"),
 ("if(G.map=='stola')stTma(px-cx+14,py-cy+8);if((G.map=='cave'||G.map=='krater')&&mode!='show'){const X=px-cx+14,Y=py-cy+8,q=","if(G.map=='stola'){const p=bod3(px-cx+14,py-cy+8);stTma(p[0],p[1]);}if((G.map=='cave'||G.map=='krater')&&mode!='show'){const[X,Y]=bod3(px-cx+14,py-cy+8),q="),
])
up('areny.js',[(" for(const p of ROOMS[m].pred||[])L.push({y:p[4],d:()=>"," (ROOMS[m].pred||[]).forEach((p,i)=>L.push({pr:i,y:p[4],d:()=>"),("p[0]-cx,p[1]-cy,p[2],p[3])});\n if(m=='gym'){q.pl","p[0]-cx,p[1]-cy,p[2],p[3])}));\n if(m=='gym'){q.pl")])
up('mesta.js',[("for(const p of ROOMS[m].pred)L.push({y:p[4],d:","for(const p of ROOMS[m].pred)L.push({pr:0,y:p[4],d:"),("L.push({y:9*28+27,d:()=>{const X=x-cx,Y=219-cy","L.push({y:9*28+27,f3:PO.A?262:null,d:()=>{const X=x-cx,Y=219-cy")])
up('lanovka.js',[("L.push({y:22*T-8,d:","L.push({y:22*T-8,x:14*T-10,xs:[322,446],zv:104,d:")])
up('battle.js',[("g.save();g.translate(0,BGY);bgB(b.bg);bgLive(b);g.restore();","g.save();g.translate(0,BGY);if(!bo3(b)){bgB(b.bg);bgLive(b);}g.restore();"),
 ("Math.round(300+b.trX)-sl*0,20+BGY,128,128)","Math.round(300+b.trX+BO3.f)-sl*0,20+BGY,128,128)"),("*fo.s+fo.x-sl-(ob?14:0),","*fo.s+fo.x+BO3.f-sl-(ob?14:0),"),(";g.save();g.translate(ox*.9,oy*1.2);if(b.pl<260)",";g.save();g.translate(ox*.9+BO3.m,oy*1.2);if(b.pl<260)")])
up('mega.js',[("'Pohled při chození'","'Pohled 2D / 3D'")])
up('byt.js',[("Math.abs(G.x*T+14-(x+cam().cx))<30","Math.abs(G.x*T+14-(x+(PO.A?PO:cam()).cx))<30")])
up('game.js',[("function ovl(x,y){if(!W()){const c=cam(),","function ovl(x,y){if(!W()){const c=PO.A?PO:cam(),")])
up('byt.js',[("function bytEdKres(i){const x=i%18","function bytEdKres(i){if(!BYE)return;const x=i%18")])
