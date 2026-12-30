'use strict';
/* MILMON 7.7: lanovka z Hvězdova na Sněžný hřeben. Jede se z vlastního pohledu, z okna jde zahlédnout Milmona, který pak nahoře čeká.
   Obrázky dělá zazitky77.py (ZAZ, ZAP = pruhy krajiny, HRG = půdorys hřebene). G.lan = {n: kolik jízd, d: den, id: zahlédnutý, h: už vyřízený} */
const laD=()=>{const d=G.lan=G.lan&&typeof G.lan=='object'?G.lan:{};if(!(d.n>=0))d.n=0;return d;};
const LAX=11,LAY=13;
{const w=WORLDS.w2,P=(x,y,s)=>{const l=[...w.grid[y]];[...s].forEach((c,i)=>{l[x+i]=c;});w.grid[y]=l.join('');};P(9,12,'BBBB');P(9,13,'BBDB');w.doors[LAX+','+LAY]='lanovka';P(14,13,'S');w.signs['14,13']='LANOVKA NA SNĚŽNÝ HŘEBEN\nJízdné zdarma. Křik z oken na vlastní nebezpečí.';}
/* ---------- stanice, stožáry a kabinka na mapě ---------- */
const LAL=[[282,268],[182,150],[70,34],[-60,-70]];
{const f=prDeko;prDeko=function(L,cx,cy,x0,x1,y0,y1){f(L,cx,cy,x0,x1,y0,y1);if(G.map!='w2'||x0>15||y0>16)return;const z=G.season==3;
 L.push({y:(LAY+1)*T-8,x:(LAX)*T,d:()=>{const X=LAX*T+14-24-cx,Y=(LAY+1)*T-1-cy;zK(z?'l_dol3':'l_dol',X,Y);if(noc()>.3)glow(X+24,Y-20,26,'255,210,120',.35);}});
 for(const[x,y]of[[182,234],[70,120]])L.push({y:y+4,x,d:()=>zK(z?'l_stozs':'l_stoz',x-cx,y-cy)});
 const gon=(u,z0)=>{const q=u*3,i=Math.min(2,Math.floor(q)),k=q-i,a=LAL[i],b=LAL[i+1],x=a[0]+(b[0]-a[0])*k-cx,y=a[1]+(b[1]-a[1])*k-cy;if(x<-40||y<-20)return;const n=z?'l_kabs':'l_kab';zK(n,x,y+ZAZ[n][3]-2+Math.round(Math.sin(tick*.05+z0*9)*.6));};
 /* dokud je u stanice, je za její střechou */
 for(const o of[0,.5]){const u=(tick*.00075+o)%1;L.push({y:u<.2?(LAY+1)*T-9:9e5+1,d:()=>gon(u,o)});}
 L.push({y:9e5,d:()=>{g.strokeStyle='rgba(34,36,48,.85)';g.lineWidth=1;g.beginPath();LAL.forEach((p,i)=>i?g.lineTo(p[0]-cx,p[1]-cy):g.moveTo(p[0]-cx,p[1]-cy));g.stroke();}});};}
/* v noci svítí stanice i kabinky */
{const f=nebeTop;nebeTop=function(cx,cy){f(cx,cy);if(G.map!='w2'||noc()<.3)return;const X=LAX*T+14-cx,Y=(LAY+1)*T-20-cy;if(PO.A?!poVid(X,Y):X<-60||Y<-60||X>540||Y>VE+60)return;g.save();g.globalCompositeOperation='lighter';na3(X,(LAY+1)*T-cy,()=>glow(X,Y,40,'255,190,100',.5*noc()));g.restore();};}
{const f=doorGo;doorGo=async function(k){return k=='lanovka'?lanNahoru():f(k);};}
/* ---------- jízda z vlastního pohledu ---------- */
const LAW=[132,102,350,216];
let LA=null;
const laPas=(n,x,y,h)=>{const b=ZAP[n];x=Math.floor(x);for(let X=-(((x%400)+400)%400);X<480;X+=400)g.drawImage(IMG.panorama,b[0],b[1],400,h||b[3],X,Math.round(y),400,h||b[3]);};
/* les: dole zelený, od půlky cesty zasněžený */
function laLes(x,y,x2){x=Math.floor(x);for(let i=Math.floor(x/400);i*400<x+480;i++){const b=ZAP[i>=x2?'lesysnih':'lesy'],X=i*400-x;g.drawImage(IMG.panorama,b[0],b[1],400,b[3],X,Math.round(y),400,b[3]);r(X,Math.round(y)+b[3],400,200,i>=x2?'#e2ecf6':'#1c3c34');}}
function laObloha(y0,h,k){const A=[[86,150,214],[206,232,246]],N_=[[16,20,52],[58,66,122]],Z=[[236,140,96],[250,214,160]],ho=hod(),v=ho>=17&&ho<20&&k<.6?.5:0,c=(i,j)=>{let a=A[i][j];a+=(Z[i][j]-a)*v;return Math.round(a+(N_[i][j]-a)*k);};for(let i=0;i<14;i++){const t=i/13;r(0,y0+Math.floor(h*i/14),480,Math.ceil(h/14)+1,`rgb(${[0,1,2].map(j=>Math.round(c(0,j)+(c(1,j)-c(0,j))*t)).join()})`);}if(k>.4)for(let i=0;i<40;i++)r(HB(i*3.3)*480,y0+HB(i*5.1)*h*.7,i%7?1:2,i%7?1:2,`rgba(255,250,220,${(k-.3)*(.5+.5*Math.sin(tick*.05+i))})`);}
/* mrak: spojené kruhy v herních bodech, tři tóny */
const LAMR=new Map();function laMrak(i,k){const K=i+(k?'n':'d');let c=LAMR.get(K);if(c)return c;c=document.createElement('canvas');const w=64+i*14,h=26+i*3;c.width=w;c.height=h;const x=c.getContext('2d'),B=[];for(let j=0;j<5+i;j++)B.push([w*(.16+.68*HB(i*9+j*2.3)),h*(.72-.36*HB(i*5+j*4.1)),h*(.2+.2*HB(i*3+j*1.7))]);const C=k?['#7a86b4','#64709e','#505c8a']:['#ffffff','#e8f2fc','#c8dcf0'];for(let a=0;a<h;a++)for(let b=0;b<w;b++){let d=9;if(a>h*.78)d=9;else for(const q of B)d=Math.min(d,Math.hypot((b-q[0])/1.25,a-q[1])/q[2]);if(a>h*.6&&a<=h*.78&&b>w*.2&&b<w*.8)d=Math.min(d,.8);if(d>1)continue;x.fillStyle=C[a>h*.66?2:a>h*.46&&((a+b)&1||a>h*.54)?1:0];x.fillRect(b,a,1,1);}LAMR.set(K,c);return c;}
const laMraky=(x0,y0,w,n,k)=>{for(let i=0;i<n;i++){const c=laMrak(i%4,k),x=((HB(i*2.7)*w+x0*(1+i%2))%w+w)%w-120;g.drawImage(c,Math.round(x),Math.round(y0+HB(i*4.1)*64));}};
/* průběh: s = ujetá dráha, u = výška 0 až 1 */
function laKresli(S){const u=S.u,s=S.s,O=OY,k=noc(),W0=Math.sin(tick*.027)*1.6*(S.v||1),b=Math.round(Math.sin(tick*.041)*1.2);
 g.save();g.translate(Math.round(W0),b);laObloha(O-4,270,k);
 laMraky(-s*.05*S.sm,O+88+u*14,640,6,k>.4);
 const X=s*S.sm;laPas('hory',X*.09,O+100+u*14);r(0,Math.round(O+184+u*14),480,120,k>.4?'#7c8cb4':'#aebfd8');{const y=O+140+u*22,z=clamp((u-.34)/.28,0,1),q=G.season==3?1:z;if(q<1)laPas('kopce',X*.24+130,y);if(q>0){g.save();g.globalAlpha=q;laPas('kopcesnih',X*.24+130,y);g.restore();}r(0,Math.round(y+88),480,90,q>.5?'#c8d8ea':'#3c5c40');if(u<.6&&G.season!=3)laPas('jezero',X*.4+60,O+166+u*120);}
 const V=S.vid1;if(V&&V.a>0){const M=META.mons[V.id],q=Math.min(.62,58/M[1],80/M[0]);drawMon(V.id,V.x,O+232-Math.round(V.a*52)+34,{s:q,flip:S.sm<0,sh:V.sh});}
 laLes(X*.62,O+186-u*8,G.season==3?-99:S.sn);
 const sn=u>.52||G.season==3;for(const t of S.st){const x=(t-s)*S.sm*1.1+(S.sm>0?0:480);if(x>-120&&x<600)zK(sn?'l_stozsv':'l_stozv',x,O+330);}
 if(S.pr!=null){const x=S.sm>0?620-S.pr*760:-140+S.pr*760;g.strokeStyle='#20222e';g.lineWidth=1;g.beginPath();g.moveTo(-10,O+104);g.lineTo(490,O+92);g.stroke();zK(sn?'l_kabsv':'l_kabv',x,O+100-(x-240)*.024+132);}
 if(sn)for(let i=0;i<46;i++){const x=((HB(i*1.3)*520-tick*(1.1+i%3*.5)*S.sm)%520+520)%520-20,y=((HB(i*2.9)*300+tick*(.7+i%4*.35))%300)+O;r(x,y,i%3?2:3,i%3?2:3,'#f8fcff');}
 g.restore();if(k>.2)r(0,O,480,VE,`rgba(14,18,60,${k*.38})`);
 /* odlesk a jinovatka na skle, pak kabina */
 g.fillStyle='rgba(255,255,255,.10)';for(const a of[0,26]){g.beginPath();g.moveTo(178+a,O+100);g.lineTo(196+a+(a?-8:0),O+100);g.lineTo(140+a+(a?-8:0),O+218);g.lineTo(122+a,O+218);g.fill();}
 if(sn){const m=clamp((u-.5)*2.4,.15,1);for(let i=0;i<230;i++){const q=HB(i*1.7),d=Math.pow(HB(i*3.9),1.6)*15*m,e=i%4,ro=Math.pow(Math.abs(q*2-1),.45)*.5*(q<.5?-1:1)+.5,x=e<2?LAW[0]+ro*(LAW[2]-LAW[0]):e==2?LAW[0]+d:LAW[2]-d-1,y=e==0?LAW[1]+d*.6:e==1?LAW[3]-d-1:LAW[1]+ro*(LAW[3]-LAW[1]);r(x,O+y,i%6?1:2,i%6?1:2,'rgba(244,251,255,.86)');}}
 g.drawImage(IMG.kabina,0,0,480,VE,0,O,480,VE);
 const m=G.party[0];if(m){const M=META.mons[m.id],q=Math.min(1,76/M[1],120/M[0]);r(246-M[0]*q*.4,O+305,M[0]*q*.8,4,'rgba(30,12,10,.35)');drawMon(m.id,246,O+309,{s:q,sh:SH(m)});}
 if(k>.2){r(0,O,480,VE,`rgba(12,10,40,${k*.42})`);glow(240,O+50,170,'255,200,120',.3*k);r(236,O+40,8,10,'#ffe8a8');}
 if(S.ok>0){S.ok--;const q=Math.min(1,(90-S.ok)/10);naOstro(()=>{gold(240-150*q,O+226,300*q,34);if(q>=1)txt(S.txt,240,O+234,'#303848',{al:'center',sh:'#d8d8e4'});});}
 if(S.nap)naOstro(()=>{const w=tw(S.nap,'fonts')+20;rr(240-w/2,O+8,w,20,'rgba(40,18,14,.78)');small(S.nap,240,O+10,tick%60<44?'#fff4d8':'#ffd070',{al:'center'});});drawParts();}
/* koho jde cestou zahlédnout: tři různí, pro celý den stejní */
const LAKO=()=>[ID.Nordlit,ID.Glacub,ID.Flurriball,ID.Fogling,ID.Lunik,ID.Foldeye,ID.Cosmite,ID.Chroni,ID.Nimbo,ID.Glimshell,ID.Orbitron,ID.Shibble,ID.Snowmil].filter(i=>i!=null);
function laDnes(){const rn=rngOf('lan'+dayKey()),L=LAKO(),o=[];while(o.length<3)o.push(L.splice(Math.floor(rn()*L.length),1)[0]);return o;}
async function laJed(nah){const pm=mode,ps=SCR,um=ui.msg,d=laD(),hl=nah&&d.d!=dayKey(),ko=hl?laDnes():[];ui.msg=null;await fadeTo(1,320);
 const S=LA={u:nah?0:1,s:0,sm:nah?1:-1,st:[260,900,1540,2180],sn:nah?3:-3,pr:null,vid1:null,ok:0,txt:'',nap:hl?'Koukej z okna. Zahlédneš někoho? A!':'B: rychleji',v:1},ot=[.17,.45,.72];let cek=0,vz=0,t0=0;
 mode='show';parts=[];SCR=()=>pixl(()=>laKresli(S));if(G.mus)AU.play('lanovka');AU.sfx('shake');fadeTo(0,420);
 await anim(17000,t=>{const dt=t-t0;t0=t;S.u=nah?eInOut(t):1-eInOut(t);S.s+=dt*2600*(t<.06?t/.06:t>.95?Math.max(.1,(1-t)/.05):1);if(t>.3&&t<.46)S.pr=(t-.3)/.16;else S.pr=null;S.sn=nah?2:-3;if(cek>0)cek--;
  const i=ot.findIndex(a=>t>=a&&t<a+.115);if(hl&&i>=0){if(!S.vid1||S.vid1.i!=i){S.vid1={i,id:ko[i],a:0,x:170+HB(i*7+zlDen())*130,sh:0};AU.sfx('grass');}const q=(t-ot[i])/.115;S.vid1.a=Math.min(1,Math.sin(q*Math.PI)*1.5);S.vid1.x-=.32*S.sm;if(vz===i+1)S.vid1.a=Math.max(S.vid1.a,.9);}else S.vid1=null;
  if(pressed.a&&!cek&&hl){cek=30;if(S.vid1&&S.vid1.a>.3&&vz!==i+1){const nv=!vz;vz=i+1;d.id=S.vid1.id;d.d=dayKey();d.h=0;AU.sfx('see');AU.cry(d.id);S.txt=(nv?'Zahlédl jsi: ':'A teď: ')+SP[d.id].n+'!';S.ok=90;S.nap='';for(let k=0;k<10;k++)part({x:S.vid1.x+R()*40-20,y:OY+180+R()*20,vy:-1-R(),vx:R()*2-1,l:30,c:'#fff0a0',star:1,s:4});}else{AU.sfx('bump');}}
  if(pressed.b&&!S.ry){S.ry=1;const a=anims.find(q=>q.ms==17000);if(a)a.ms=5000;}});
 if(hl&&!vz){d.d=dayKey();d.id=null;}fadeC='10,12,24';fade=1;LA=null;parts=[];mode=pm;SCR=ps;ui.msg=um;d.n++;N1('lan');}
const eInOut=t=>t<.5?2*t*t:1-Math.pow(-2*t+2,2)/2;
async function lanNahoru(){const d=laD();if((G.badge||0)<3){await say('Lanovkář Ruda: Nahoru? Bez tří odznaků ani náhodou. Fouká tam tak, že minule odletěl i vítr.');return;}if(!G.party.some(m=>m.hp>0)){await say('Lanovkář Ruda: Tvůj tým sotva stojí. Nejdřív do Milmoncentra, nahoře žádné není.');return;}
 if(!d.n)await say('Lanovkář Ruda: Vítej v nejstarší lanovce v kraji! Jezdí spolehlivě. Většinou nahoru.');else if(!await yes('Vyjet lanovkou na Sněžný hřeben?'))return;
 if(!d.n)await say('Lanovkář Ruda: Koukej z okna. Mezi stromy někdy vykoukne Milmon. Když ho včas zahlédneš, nahoře na tebe počká.');
 await laJed(1);await enter('hreben',14,22,0);if(d.n==1)await say('Vzduch tu štípe do nosu a svět pod tebou je najednou malinký.');if(d.d==dayKey()&&d.id!=null&&!d.h)await say(`${SP[d.id].n} z okna lanovky tu někde pobíhá. Rozhlédni se!`);save();}
async function lanDolu(){if(!await yes('Sjet lanovkou zpátky do Hvězdova?'))return;await laJed(0);await enter('w2',LAX,LAY+1,0);save();}
/* ---------- Sněžný hřeben ---------- */
ROOMS.hreben={grid:HRG.map(l=>[...l].map(c=>'TRB'.includes(c)?'#':c=='#'?'.':c=='w'?'i':c).join('')),w:30,h:25,exit:[14,22],img:'hreben',items:{'5,9':['ether',2],'25,8':['star',1],'24,17':['k_zima',1],'6,14':['kridlo',1],'3,6':['uball',3]}};RN.hreben='SNĚŽNÝ HŘEBEN';DOOR.hreben=[14,22];
const HRT=[],HRV=[['rozhledna3',21,4,2],['skalnik3',6,4,2],['hnizdo3',2,5,2],['skalnik3',25,4,2],['muzik3',11,7,1],['balvan3',10,10,1],['kmen3',3,17,1],['balvan3',22,18,1],['hnizdo3',26,17,2],['krystal',11,16,1],['krystal',27,11,1],['stan3',19,8,2],['ohniste3',18,8,1],['l_cedule',12,6,2],['l_lavka',17,6,2],['balvan3',4,19,1],['krystal',9,18,1]];
{const u=new Set();HRG.forEach((l,y)=>{for(let x=0;x<29;x++){const K=(a,b)=>HRG[b]&&HRG[b][a]=='T'&&!u.has(a+','+b);if(K(x,y)&&K(x+1,y)&&K(x,y+1)&&K(x+1,y+1)){HRT.push([x,y]);for(const[a,b]of[[0,0],[1,0],[0,1],[1,1]])u.add((x+a)+','+(y+b));}}});}
const HRM=new Map();for(const q of HRV)for(let i=0;i<q[3];i++)HRM.set((q[1]+i)+','+q[2],q);
{const f=solid;solid=function(x,y){return f(x,y)||G.map=='hreben'&&HRM.has(x+','+y);};}
const hrKus=(n,x,y,s)=>{if(n[0]=='l'&&n[1]=='_')return zK(n,x,y);const k=SVE[n]?n:SVE[n.replace('3','')]?n.replace('3',''):null;if(k){const a=SVE[k];if(IMG.svet)g.drawImage(IMG.svet,a[0],a[1],a[2],a[3],RP(x-(a[2]>>1)),RP(y-a[3]),a[2],a[3]);if(n=='ohniste3')glow(x,y-14,24+Math.sin(tick*.12)*3,'255,150,60',.35);return;}const p=PRI[n]?n:n.replace('3','');if(PRI[p])prKres(p,x,y,s);};
function hrKresli(L,cx,cy){const x0=Math.floor(cx/T)-2,x1=Math.ceil((cx+VW)/T)+1,y0=Math.floor(cy/T)-2,y1=Math.ceil((cy+VE)/T)+3,I=IMG.trava,Y3=3*TRB;
 for(let y=y0;y<=y1;y++)for(let x=x0;x<=x1;x++)if(cell(x,y)=='g'){const X=RP(x*T-cx),Y=RP(y*T-cy),sx=(x&1)*28,sy=Y3+(y&1)*28,q=grassT.find(t=>t.x==x&&t.y==y),hy=q?Math.round(Math.sin(q.t*.8)*2):0;if(cell(x-1,y)!='g')g.drawImage(I,TRL,sy,7,28,X-5,Y,7,28);if(cell(x+1,y)!='g')g.drawImage(I,TRL+10,sy,7,28,X+26,Y,7,28);g.drawImage(I,sx,sy,28,28,X,Y,28,28);if(hy)g.drawImage(I,sx,sy+2,28,24,X+hy,Y+3,28,24);if(cell(x,y+1)!='g')g.drawImage(I,TRX+sx,Y3,28,TRV.vd,X,Y+28-TRV.vd+3,28,TRV.vd);if(cell(x,y-1)!='g')g.drawImage(I,TRB+sx,Y3,28,TRV.vr,X,Y-9,28,TRV.vr);
  L.push({y:(y+1)*T-5,d:()=>{const po=mv?[[mv.fx,mv.fy],[mv.tx,mv.ty]]:[[G.x,G.y]];if(po.some(p=>p[0]==x&&p[1]==y))g.drawImage(I,TRB+sx,Y3,28,TRV.vr,X,Y+14,28,TRV.vr);}});}
 for(const[x,y]of HRT)if(x>=x0&&x<=x1&&y>=y0&&y<=y1)L.push({y:(y+2)*T-6,x:x*T+28,d:()=>prKres('smrksnih',x*T+28-cx,(y+2)*T-2-cy,x*3+y)});
 for(const[n,x,y,w]of HRV)L.push({y:(y+1)*T-6,x:(x+w/2)*T,d:()=>{const a=(x+w/2)*T-cx,b=(y+1)*T-3-cy;g.fillStyle='rgba(70,96,140,.22)';g.beginPath();g.ellipse(Math.round(a+1),Math.round(b-1),w*T*.42,5,0,0,7);g.fill();hrKus(n,a,b,x*3+y);}});
 zNoc(L,[[18.5*T-cx,8.2*T-cy,90,'255,150,60',.55],[14.5*T-cx,21*T-cy,60,'255,210,120',.5],[11.5*T-cx,16*T-cy,36,'110,190,255',.4],[9.5*T-cx,18*T-cy,36,'110,190,255',.4],[27.5*T-cx,11*T-cy,36,'110,190,255',.4]]);
 L.push({y:22*T-8,x:14*T-10,xs:[322,446],zv:104,d:()=>zK('l_hor',14*T+14-24-cx,22*T-1-cy)});
 L.push({y:9e5,d:()=>{for(let i=0;i<60;i++){const x=((HB(i*1.7)*560-tick*(.5+i%3*.3)-cx*(.6+i%3*.2))%560+560)%560-30,y=((HB(i*3.1)*VE+tick*(.6+i%4*.25)-cy*(.6+i%3*.2))%(VE+20)+VE+20)%(VE+20)-10;r(x,y,i%4?2:3,i%4?2:3,i%5?'#ffffff':'#d4e6f8');}}});}
{const f=mestaKresli;mestaKresli=function(L,cx,cy){f(L,cx,cy);if(G.map=='hreben')hrKresli(L,cx,cy);};}
{const f=tryMove;tryMove=function(d){if(G.map=='hreben'&&d==1&&cell(G.x,G.y-1)=='D'){if(!lock){lock=true;run(lanDolu);}return;}return f(d);};}
/* kdo tu žije */
WT.hr=[{Glacub:1.8,Nordlit:1.4,Flurriball:1.2,Fogling:.7,Snowmil:.18},35,39];HAB.hr='Sněžný hřeben';TIER.hr=3;
{const f=misto;misto=function(){return G.map=='hreben'?'hr':f();};}
{const f=landed;landed=function(){if(f())return true;if(G.map!='hreben'||cell(G.x,G.y)!='g')return false;mistoV();grassT.push({x:G.x,y:G.y,t:0});AU.sfx('grass');const q=cam();for(let i=0;i<4;i++)part({x:G.x*T-q.cx+R()*28,y:G.y*T-q.cy+18,vx:R()*2-1,vy:-1-R(),g:.09,l:22,c:'#e8f4ff',s:3});
 if(!(G.rep>0)&&G.party.some(m=>m.hp>0)&&R()<(G.lure>0?.2:.115)){const m=wildK('hr');run(()=>battle([m],{bg:3}));return true;}return false;};}
{const f=mapMusic;mapMusic=function(){if(G&&G.mus&&G.map=='hreben'){AU.play('snow');return;}if(G&&G.mus&&(G.map=='zelva'||G.map=='musle')){AU.play('sea');return;}return f();};}
NPC.push({id:'hr1',map:'hreben',x:20,y:12,ch:32,dir:2,rg:4,n:'Horolezkyně Týna',pay:3200,team:()=>[P('Rimane',37),P('Globelisk',38),P('Nightalon',38)],say:'Vylezla jsem sem po laně. Šest hodin! A ty jsi přijel lanovkou?! Tak to si vyřídíme.',lose:'Týna: Příště jedu taky lanovkou.',aft:'Týna: Dolů slezu sama. Hned jak zjistím kudy.'},
 {id:'hr2',map:'hreben',x:18,y:20,ch:21,dir:1,rg:3,n:'Lyžař Luděk',pay:3000,team:()=>[P('Fjordrake',38),P('Howlmist',38)],say:'Nevíš, kde jsou moje lyže? Ne? Tak aspoň bojuj, zahřejeme se!',lose:'Luděk: Aha, už vím. Nechal jsem je v lanovce. Dole.',aft:'Luděk: Bez lyží je sjezdovka jenom hodně dlouhá procházka.'},
 {id:'lanm',map:'hreben',x:23,y:14,dir:2,get mon(){return G.lan&&G.lan.id!=null?G.lan.id:ID.Glacub;},when:()=>G.lan&&G.lan.d==dayKey()&&G.lan.id!=null&&!G.lan.h&&!!SP[G.lan.id],talk:async()=>{const d=laD(),id=d.id;AU.cry(id);await say(`${SP[id].n} si tě prohlíží. Tebe už přece viděl. Z okna lanovky!`);const m=mk(id,ri(36,40));m.iv=m.iv.map(v=>Math.max(v,ri(9,15)));if(R()<1/24)m.sh=1;m.hp=stats(m).hp;const res=await battle([m],{bg:3,intro:`${SP[id].n} čekal, až vystoupíš z lanovky!`});if(res!='lose'){d.h=1;if(res=='caught')N1('lanc');save();}}});
/* ---------- výhled z hřebene: rozhlížení z vlastního pohledu ---------- */
async function laVyhled(){const pm=mode,ps=SCR,um=ui.msg;ui.msg=null;await fadeTo(1,260);mode='show';parts=[];let x=0,v=0,konec=0,nov=jednou('la_vyh');const Z=zlKde(),za=Z[0]=='w1';
 SCR=()=>pixl(()=>{const O=OY,k=noc();laObloha(O,250,k);laMraky(tick*.05-x*.3,O+34,900,9,k>.4);
  laPas('hory',x*.3+80,O+118);r(0,O+198,480,60,k>.4?'#5c6c94':'#7ea0a8');laPas(G.season==3?'kopcesnih':'kopce',x*.6,O+180);r(0,O+262,480,110,'#2a6296');laPas('jezero',x*.9+40,O+236);const JX=(((318-x*.9-40)%400)+400)%400;for(const X of[JX-400,JX,JX+400])if(X>-40&&X<520)g.drawImage(IMG.zazitky,...ZAZ.zmala,Math.round(X-18),O+(EX?292:266)+Math.round(Math.sin(tick*.03)),36,21);
  laLes(x*1.5,O+(EX?330:276),-99);
  if(k>.2)r(0,O,480,VE,`rgba(14,18,60,${k*.4})`);for(let i=0;i<50;i++){const X=((HB(i*1.3)*520-tick*(.8+i%3*.4)-x*1.6)%520+520)%520-20,Y=((HB(i*2.9)*VE+tick*(.6+i%4*.3))%VE)+O;r(X,Y,i%3?2:3,i%3?2:3,'#ffffff');}
  naOstro(()=>{const w=210;rr(240-w/2,O+VE-26,w,20,'rgba(20,34,54,.72)');small('Doleva a doprava, B: zpátky',240,O+VE-24,'#f4f8ff',{al:'center'});});});
 fadeTo(0,300);while(!konec){await anim(1e3/60*6,()=>{const k=(keys.right?1:0)-(keys.left?1:0);v+=(k*2.6-v)*.08;x+=v;if(pressed.b||pressed.a||pressed.s)konec=1;});}
 await fadeTo(1,240);mode=pm;SCR=ps;ui.msg=um;parts=[];await fadeTo(0,260);if(nov){G.party.forEach(m=>addBo(m,2));N1('vyh');await say(`Je odsud vidět až na moře. Ta zelená tečka na vodě je želva! Dneska plave ${Z[3]}.`);save();}}
{const f=interact;interact=async function(){const x=G.x+DX[G.dir],y=G.y+DY[G.dir];if(G.map=='hreben'&&!npcAt(x,y)&&!itemAt(x,y)){if(y<=1&&G.dir==1)return laVyhled();if(cell(x,y)=='D')return lanDolu();const q=HRM.get(x+','+y);if(q){const n=q[0];if(n=='l_cedule'){await say('SNĚŽNÝ HŘEBEN\nNadmořská výška: hodně. Vyhlídka o kousek výš, stoupni si na kraj a zmáčkni A.');return;}
  await say(n=='l_lavka'?'Lavička s lyžemi. Na lyžích je jmenovka: Luděk, dole.':n=='rozhledna3'?'Rozhledna. Žebřík je zamrzlý a nahoře spí sova.':n=='krystal'?'Ledový krystal. Uvnitř je zamrzlá vločka, větší než tvoje dlaň.':n=='stan3'?'Stan. Zevnitř se ozývá drkotání zubů.':n=='ohniste3'?'Oheň uprostřed sněhu. Oba se tváří, že ten druhý tu nemá co dělat.':n=='muzik3'?'Kamenný mužík. Má čepici ze sněhu a je na ni pyšný.':n[0]=='h'?'Hnízdo plné sněhu. Kdo tu bydlel, ten si našel něco s topením.':'Pod sněhem je kámen. Pod kamenem taky sníh.');return;}
  if(cell(x,y)=='i'){await say('Zamrzlé jezírko. Kdo na něj vkročí, ten zastaví až na druhé straně.');return;}}return f.apply(this,arguments);};}
