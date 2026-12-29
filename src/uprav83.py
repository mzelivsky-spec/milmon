"""8.3: háčky pro pohled 3D. Pouští se na čistou kopii g82: rm -rf g83 && cp -r g82 g83 && cp src/pohled.js g83/ && python3 uprav83.py"""
import re
G='g83/'
def up(f,L):
    s=open(G+f).read()
    for a,b in L:
        assert s.count(a)==1,(f,s.count(a),a[:90]); s=s.replace(a,b)
    open(G+f,'w').write(s)
up('core.js',[("const VW=480,T=28,Z=3;","let VW=480;const T=28,Z=3;")])
up('plus.js',[("const VER='8.2'","const VER='8.3'")])
s=open(G+'game.js').read()
up('game.js',[
 ("const{px,py,cx,cy}=cam(),L=[],x0=Math.floor(cx/T)-2","const{px,py,cx,cy}=PO.A?poCam():cam(),L=[],x0=Math.floor(cx/T)-2"),
 ("if(gi)g.drawImage(gi,cx,cy,VW,VE,0,0,VW,VE);else","if(gi){g.drawImage(gi,cx,cy,VW,VE,0,0,VW,VE);if(PO.A)poKraj(gi,cx,cy);}else"),
 ("L.push({bx:[b.x,b.x+b.w],y:(b.y+b.h)*T-8,","L.push({bx:[b.x,b.x+b.w],im:b.img,bh:b.h,y:(b.y+b.h)*T-8,"),
 (" prDeko(L,cx,cy,x0,x1,y0,y1);}else{const q=ROOMS"," prDeko(L,cx,cy,x0,x1,y0,y1);if(PO.A)poLes(L,cx,cy,x0,x1,y0,y1);}else{const q=ROOMS"),
 ("if(W()&&KRA())mraky(cx,cy);","if(W()&&KRA()&&!PO.A)mraky(cx,cy);"),
 ("if(BOB){const X=BOB.x*T-cx+14,Y=BOB.y*T-cy+14+Math.sin(tick*.12)*2+(BOB.b?4:0);g.strokeStyle='rgba(255,255,255,.8)';g.lineWidth=1;g.beginPath();g.moveTo(px-cx+14+DX[G.dir]*12,py-cy-10);g.quadraticCurveTo((px-cx+X)/2+8,Y-26,X,Y-4);",
  "if(BOB){const[X,Y0]=bod3(BOB.x*T-cx+14,BOB.y*T-cy+14),Y=Y0+Math.sin(tick*.12)*2+(BOB.b?4:0),[HX,HY,HK]=bod3(px-cx+14,py-cy+24);g.strokeStyle='rgba(255,255,255,.8)';g.lineWidth=1;g.beginPath();g.moveTo(HX+DX[G.dir]*12*HK,HY-34*HK);g.quadraticCurveTo((HX-14+X)/2+8,Y-26,X,Y-4);"),
 ("if(exc){const X=exc.x*T-cx,Y=exc.y*T-cy-exc.h;","if(exc)na3(exc.x*T-cx+14,exc.y*T-cy+24,()=>{const X=exc.x*T-cx,Y=exc.y*T-cy-exc.h;"),
 ("r(X+12,Y-33,4,7,'#e04848');r(X+12,Y-24,4,3,'#e04848');}","r(X+12,Y-33,4,7,'#e04848');r(X+12,Y-24,4,3,'#e04848');});"),
 ("pfN++;if(d>27)pfS++;if(pfN>=240){if(pfS>130&&KS>2)setRes(2);pfN=pfS=0;}","pfN++;if(d>27)pfS++;if(pfN>=240){if(pfS>130){if(PO.u>0&&PO.L<2)PO.L++;else if(KS>2)setRes(2);}pfN=pfS=0;}"),
 ("$('fs').addEventListener('click',()=>setFull(true));","$('p3').addEventListener('click',()=>poPrep());$('fs').addEventListener('click',()=>setFull(true));"),
 ("if(e.key=='f'){setFull(!FULL);return;}","if(e.key=='f'){setFull(!FULL);return;}if(e.key=='3'){poPrep();return;}"),
])
up('fx.js',[
 ("const hole=(X,Y,q,v,nl)=>{const h=","const hole0=(X,Y,q,v,nl)=>{const h="),
 ("if(!nl)L.push([X,Y,q]);};const x0=","if(!nl)L.push([X,Y,q]);},hole=(X,Y,q,v,nl)=>{const p=bod3(X,Y);hole0(p[0],p[1],q*p[2],v,nl);},nr=PO.A?30:19,nc=PO.A?32:22;const x0="),
 ("for(let j=y0;j<y0+19;j++)for(let i=x0;i<x0+22;i++)","for(let j=y0;j<y0+nr;j++)for(let i=x0;i<x0+nc;i++)"),
 ("if(X>-120&&X<600&&Y>-60&&Y<480)for(const o of b.w>4","if(X>-120&&X<(PO.A?940:600)&&Y>-60&&Y<(PO.A?860:480))for(const o of b.w>4"),
 ("if(ELF)hole(ELF.x,ELF.y,120,.8,1);for(const u of LGH)hole(u[0],u[1],u[2],u[3],1);","if(ELF){const e=bod2(ELF.x,ELF.y);hole0(e[0],e[1],120*e[2],.8,1);}for(const u of LGH)hole0(u[0],u[1],u[2],u[3],1);"),
])
up('aura.js',[
 ("if(X>-10&&X<490&&Y>-10&&Y<330){const w=9","if(PO.A?poVid(X,Y):X>-10&&X<490&&Y>-10&&Y<330)na3(X,Y,()=>{const w=9"),
 ("k=4.5*Math.sin(u*Math.PI);if(k>1)hvez(X+[-15,14,2][i],Y+[-8,-15,-27][i],k,'#fff4c0');}}\n  else{const a=Math.atan2(Y-160,X-240),","k=4.5*Math.sin(u*Math.PI);if(k>1)hvez(X+[-15,14,2][i],Y+[-8,-15,-27][i],k,'#fff4c0');}});\n  else{const p=bod3(X,Y),a=Math.atan2(p[1]-160,p[0]-240),"),
 ("if(PAD){const e=Math.pow(PAD.t,1.4);for(let i=16;i>=0;i--){const q=Math.max(0,e-i*.022),x=lerp(PAD.x,PAD.X,q),y=lerp(PAD.y,PAD.Y,q);","if(PAD){const e=Math.pow(PAD.t,1.4);for(let i=16;i>=0;i--){const q=Math.max(0,e-i*.022),[x,y]=padM(q);"),
 ("glow(lerp(PAD.x,PAD.X,e),lerp(PAD.y,PAD.Y,e),40,'255,200,250',.7);}","glow(...padM(e),40,'255,200,250',.7);}"),
 ("const e=Math.pow(t,1.4),x=lerp(PAD.x,X,e),y=lerp(PAD.y,Y,e);for(let i=0;i<2;i++)part({x:x+R()*10-5,","const e=Math.pow(t,1.4),[x,y]=padM(e);for(let i=0;i<2;i++)part({obr:1,x:x+R()*10-5,"),
 ("if(X>-60&&X<540&&Y>-80&&Y<400&&studOn()){glow(X,Y,54","if((PO.A?poVid(X,Y):X>-60&&X<540&&Y>-80&&Y<400)&&studOn())na3(X,Y,()=>{glow(X,Y,54"),
 ("vy:-.7-R()*.5,l:54,c:R()<.5?'#a0ffe4':'#e0f4ff',s:2});}}","vy:-.7-R()*.5,l:54,c:R()<.5?'#a0ffe4':'#e0f4ff',s:2});});}"),
 ("if(ELF){const E=ELF,M=META.mons[154];","if(ELF){const E2=bod2(ELF.x,ELF.y),E={...ELF,x:E2[0],y:E2[1]},M=META.mons[154];"),
])
up('bludiste.js',[("BLSV.forEach((q,i)=>{const on=((tick>>4)+i)%3!=1,X=l+q[0],Y=t+q[1];","na3(l+143,9*T-1-cy,()=>{BLSV.forEach((q,i)=>{const on=((tick>>4)+i)%3!=1,X=l+q[0],Y=t+q[1];"),
 ("glow(l+143,t+158,54,'255,190,110',.5*k);g.restore();","glow(l+143,t+158,54,'255,190,110',.5*k);});g.restore();"),
 ("if(l>500||l<-260||t>VE||t<-220)return;","if(l>(PO.A?840:500)||l<-260||t>(PO.A?820:VE)||t<-220)return;")])
up('lanovka.js',[("if(X<-60||Y<-60||X>540||Y>VE+60)return;","if(PO.A?!poVid(X,Y):X<-60||Y<-60||X>540||Y>VE+60)return;"),("glow(X,Y,40,'255,190,100',.5*noc());","na3(X,(LAY+1)*T-cy,()=>glow(X,Y,40,'255,190,100',.5*noc()));")])
up('net.js',[("L.push({y:q.py+400,d:()=>bub(","L.push({y:q.py+400,f3:q.py+T,d:()=>bub("),("L.push({y:f.cy*T+500,d:()=>{const w=tw(","L.push({y:f.cy*T+500,f3:f.cy*T+T,d:()=>{const w=tw(")])
up('priroda.js',[("if(!W()||!IMG.trava)return ovl69(X,Y);const c=cam(),","if(!W()||!IMG.trava)return ovl69(X,Y);const c=PO.A?PO:cam(),")])
up('mega.js',[("'Ptát se na střídání','Hotovo'],","'Ptát se na střídání','Pohled při chození','Hotovo'],"),("pref('vym')=='0'?'ne':'ano, u trenérů',''];i=await choose(it,{i,rows:11,","pref('vym')=='0'?'ne':'ano, u trenérů',PO.c?'3D':'2D',''];i=await choose(it,{i,rows:12,"),
 ("it.forEach((t,k)=>{const y=33+k*26;rr(20,y,440,25,k==q?'#f8d060':'#1a2038');rr(22,y+2,436,21,k==q?'#fffaf0':'#4a5880');txt(t,34,y+3,k==q?'#303848':'#f4f4ff');txt(V[k],448,y+3,","it.forEach((t,k)=>{const y=31+k*24;rr(20,y,440,23,k==q?'#f8d060':'#1a2038');rr(22,y+2,436,19,k==q?'#fffaf0':'#4a5880');txt(t,34,y+2,k==q?'#303848':'#f4f4ff');txt(V[k],448,y+2,"),
 ("if(i<0||i==10)return;if(i==9)","if(i<0||i==11)return;if(i==10)poPrep(1);if(i==9)")])
# krajina: stopy, odrazy a stíny mraků i pro širší záběr; voda v noci zvlášť, aby šla namalovat na zem
s=open(G+'krajina.js').read()
def z(a,b,n=1):
    global s; assert s.count(a)==n,(s.count(a),a[:80]); s=s.replace(a,b)
z("if(X<-8||X>488||Y<-8||Y>328)continue;","if(X<-8||X>VW+8||Y<-8||Y>VE+8)continue;")
z("if(x<480&&y<VE)g.drawImage(CLS,","if(x<VW&&y<VE)g.drawImage(CLS,")
i=s.index("let OPC=null"); j=s.index("function odrazy("); b=s[i:j].replace("OPC.width=480;OPC.height=420","OPC.width=820;OPC.height=820"); s=s[:i]+b+s[j:]
i=s.index("function odrazy(cx,cy,L)"); j=s.index("/* ryba, která si jen tak"); b=s[i:j]
b=b.replace("function odrazy(cx,cy,L){WPA=null;","function odrazy(cx,cy,L){WPA=null;const OW=VW,OH=VW>480?800:408;if(WRC&&WRC.width!=OW){WRC=WR2=WRY=null;WRP=null;}")
for a in("WRC.width=480;WRC.height=408","WR2.width=480;WR2.height=408","c.width=480;c.height=408"): assert a in b,a; b=b.replace(a,a.replace("480","OW").replace("408","OH"))
b=b.replace("0,0,480,408","0,0,OW,OH").replace("drawImage(WRC,0,y,480,st,Math.round(o),y,480,st)","drawImage(WRC,0,y,OW,st,Math.round(o),y,OW,st)").replace("drawImage(WR2,0,WBB[0],480,H0,0,WBB[0],480,H0)","drawImage(WR2,0,WBB[0],OW,H0,0,WBB[0],OW,H0)")
b=b.replace("Math.abs(X-300)+Math.abs(Y-190)*.8","Math.abs(X-VW*.625)+Math.abs(Y-(PO.A?450:190))*.8").replace("ok=X>30&&X<450&&Y>20&&Y<VE-20","ok=X>30&&X<VW-30&&Y>20&&Y<VE-20").replace("const st=ECO()?8:3;","const st=ECO()?8:PO.A?5:3;")
assert b.count('480')==1,re.findall('.{20}480.{20}',b); s=s[:i]+b+s[j:]
z(" /* měsíc a slunce ve vodě */\n if(WPA&&s!=3){"," if(!PO.A)kraVoda(cx,cy);\n"); i=s.index(" if(!PO.A)kraVoda(cx,cy);\n")+len(" if(!PO.A)kraVoda(cx,cy);\n"); j=s.index(" /* paprsky nízkého slunce */"); vo=s[i:j]; s=s[:i]+s[j:]
k=s.index("function kraTop(cx,cy,px,py)"); s=s[:k]+"/* měsíc a slunce ve vodě */\nfunction kraVoda(cx,cy){const n=noc(),z=zlata(),wx=wxNow(),s=G.season;if(WPA&&s!=3){"+vo.rstrip()+"}\n"+s[k:]
z("X=px-cx+14+DX[G.dir]*(8+t*.2),Y=py-cy-12-t*.16;","[HX,HY,HK]=bod3(px-cx+14,py-cy+24),X=HX+DX[G.dir]*(8+t*.2)*HK,Y=HY-(36+t*.16)*HK;")
open(G+'krajina.js','w').write(s)
s=open(G+'index.html').read()
a='<script src="vzhled.js"></script>'; assert s.count(a)==1; s=s.replace(a,a+'<script src="pohled.js"></script>')
a='<button id="fs" aria-label="Celá obrazovka">'; assert s.count(a)==1; s=s.replace(a,'<button id="p3" aria-label="Přepnout pohled 2D a 3D">3D</button>'+a)
a='#fs{width:34px;'; assert s.count(a)==1; s=s.replace(a,'#p3{height:19px;padding:0 7px;border-radius:6px;border:1px solid #57526e;color:#a9a4c4;font-size:14px;line-height:17px;margin-right:4px}#p3.on{background:#f3cf62;border-color:#f3cf62;color:#17151f}\n'+a)
open(G+'index.html','w').write(s)
print('ok')
