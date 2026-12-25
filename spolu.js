'use strict';
/* MILMON 6.8: společný divoký souboj. Kdo Milmona potkal, tomu patří: počítá souboj, hází míčky a může utéct. Kamarád se přidá kdykoliv,
   zeslabuje a uspává, ale nikdy nedorazí. Když odejde nebo spadne spojení, souboj běží dál jako obyčejný. */
let spTok=0;
const spKonec=()=>!B||!NET.on||!!NET.spe;
/* zavře otevřenou nabídku, jako by hráč dal B */
const spPryc=()=>{const u=ui.menu;if(!u)return;ui.hold=u;ui.hB=B;ui.menu=null;u.res(u.cancel===false?-9:-1);};
const spPoz=()=>!!(NET.on&&NET.spi&&NET.fr&&NET.fr.m==G.map&&G.party.some(m=>m.hp>0));
function spZac(o){NET.spj=null;if(!NET.on||!NET.fr||NET.fr.v!=VER||G.nosp||o.tr||o.solo||o.boss||o.fix||o.nc||o.safe||o.skinIn||o.net||B.foes.length>1)return;B.spm=++spTok;const f=B.foe;nSend({t:'spz',k:spTok,id:f.id,lv:f.lv,sh:f.sh?1:0});}
function spKon(){if(B&&B.spm&&NET.on)nSend({t:'spk',k:B.spm});NET.spj=null;}
const spJde=()=>!!(B&&B.spm&&NET.on&&NET.spj&&NET.spj.k==B.spm&&B.foe.hp>0&&B.me.hp>0);
const onData68=onData;
onData=function(o){const t=o&&typeof o=='object'?o.t:'';
 if(t=='spz'){NET.spi={k:nInt(o.k,1,1e9,0),id:nInt(o.id,0,SP.length-1,0),lv:nInt(o.lv,1,100,5),sh:o.sh?1:0,n:0};if(!busy&&spPoz())AU.sfx('stat');return;}
 if(t=='spk'){if(NET.spi&&NET.spi.k==o.k)NET.spi=null;if(NET.spw){NET.spe='pozde';nStop();}return;}
 if(t=='spj'){if(B&&B.spm&&o.k==B.spm&&!B.sp){NET.spj={k:B.spm,v:o.v};if(ui.menu&&ui.menu.draw===drawCmd)spPryc();}else nSend({t:'spe',w:'pozde'});return;}
 if(t=='spx'){NET.spj=null;if(B&&B.sp){NET.spe='odesel';nStop();}return;}
 if(t=='spe'){NET.spe=nStr(o.w,10)||'konec';nStop();return;}
 onData68(o);};
const nClose68=nClose;nClose=function(m){NET.spi=NET.spj=null;nClose68(m);};
const netTick68=netTick;netTick=function(){netTick68();if(B&&B.sp&&B.vol&&ui.menu&&!ui.menu.nw&&(spKonec()||B.lim&&Date.now()>B.lim))spPryc();};
/* ---------- posílání týmů: opravdové HP a stav, příchozí data se kontrolují ---------- */
const spBal=(L,pl)=>packT(L).map((o,i)=>Object.assign(o,pl?{}:{h:L[i].hp,s:L[i].st,z:L[i].sl||0},{b:L[i].bl||0}));
function spRoz(v){const L=[];for(const o of(Array.isArray(v)?v:[]).slice(0,6)){const m=cleanMon(o);if(!m)return[];const H=stats(m).hp;m.hp=o.h==null?H:nInt(o.h,0,H,H);m.st=['slp','brn','psn','par'].includes(o.s)?o.s:null;m.sl=nInt(o.z,0,5,0);m.bl=nInt(o.b,0,13,0);L.push(m);}return L;}
/* čeká na zprávu; po pěti vteřinách nabídne, že se dá nečekat (vrací 0) */
async function spCekej(t,txt,lab){show(txt);let r0=null,ok=0;const t0=Date.now();nWait(t,180000).then(v=>{r0=v;ok=1;const u=ui.menu;if(u&&u.nw){ui.menu=null;u.res(-9);}});while(!ok&&Date.now()-t0<5000)await wait(60);if(!ok){const c=await choose([lab],{x:330,y:182,w:142,cancel:false,nw:1});if(c!=-9){nStop();ui.msg=null;return 0;}}ui.msg=null;return r0;}
/* ---------- výpočet kola, dělá ho jen majitel ---------- */
const spKl=m=>Object.assign({},m,{mv:m.mv.map(q=>({...q})),iv:(m.iv||[8,8,8,8,8]).slice(),_o:m});
function spStav(his){const T=[G.party.map(spKl),his.map(spKl)],X=spKl(B.foe),A=[...T[0],...T[1],X],s=z=>new Set(A.filter(c=>z.has(c._o)));return{T,X,A,i:[G.party.indexOf(B.me),his.indexOf(B.al)],sg:[B.sg.me,B.sg.al,B.sg.foe].map(q=>({...q})),en:[B.en.me,B.en.al,B.en.foe],prn:[B.prn.me?1:0,B.prn.al?1:0,B.prn.foe?1:0],nf:s(B.nf),ge:s(B.ge),ws:s(B.ws),stH:B.stH||0};}
/* výsledek kola zpátky na opravdové Milmony */
function spUl(S){for(const c of S.A){const m=c._o;m.hp=c.hp;m.st=c.st;m.sl=c.sl;if(m.it&&!c.it)delete m.it;m.mv.forEach((q,i)=>{if(c.mv[i])q.pp=c.mv[i].pp;});for(const k of['nf','ge','ws'])if(S[k].has(c))B[k].add(m);}['me','al','foe'].forEach((k,i)=>{B.sg[k]=S.sg[i];B.en[k]=S.en[i];B.prn[k]=S.prn[i];});B.stH=S.stH;}
const spOk=(a,S)=>{const t=S.T[1],i=S.i[1];if(!a||typeof a!='object')return{a:'kr'};if(a.a=='kr'||a.a=='pod')return{a:a.a};if(a.a=='ult')return S.en[1]>=100?{a:'ult'}:{a:'mv',i:0};const n=nInt(a.i,0,5,0);if(a.a=='sw')return t[n]&&t[n].hp>0&&n!=i?{a:'sw',i:n}:{a:'kr'};return{a:'mv',i:t[i].mv[n]?n:0};};
function spTurn(S,A){const E=[],X=S.X,M=s=>s==2?X:S.T[s][S.i[s]],put=(k,o)=>E.push(Object.assign({k},o)),V=s=>vl(M(s)),live=s=>M(s).hp>0,kr=[0,0,0],pr=[0,0,0],fl=[0,0,0],hot=new Set(),
  en=(s,v)=>{if(M(s).it=='prsten')v*=1.5;S.en[s]=clamp(S.en[s]+v,0,100);},
  setSt=(s,st,od)=>{const m=M(s),t=tOf(m);if(m.st||m.hp<=0||(st=='slp'&&m.it=='termoska')||(st=='brn'&&t.includes('F'))||(st=='par'&&t.includes('E'))||(st=='psn'&&(t.includes('P')||t.includes('K'))))return false;m.st=st;if(st=='slp')m.sl=ri(2,3);if(s==2)S.stH=od==1?1:0;put('st',{s,st});return true;},
  stage=(s,k,by,own)=>{if(by<0&&!own&&V(s)=='W'){put('vl',{s});put('say',{w:'klid',s});return;}const q=S.sg[s],o=q[k];q[k]=clamp(o+by,-6,6);if(q[k]!=o)put('sg',{s,q:k,by});},
  calc=(s,o,m)=>{const B0=B,a=M(s);B=Object.assign({},B0,{nf:S.nf,me:s==0?a:null,pvp:s==0?0:1});try{return dmg(a,M(o),m,S.sg[s],S.sg[o]);}finally{B=B0;}},
  sw=(s,i)=>{S.i[s]=i;S.sg[s]=dv0();S.prn[s]=0;put('sw',{s,i});if(V(s)=='S'&&live(2)){put('vl',{s});stage(2,'atk',-1);}},
  kon=()=>put('en',{e:S.en.slice()});
 if(A.rep){for(const s of[0,1])if(A.rep[s]!=null)sw(s,A.rep[s]);kon();return E;}
 const a0=A[0],a1=A[1];
 if(a0.a=='run'){if(a0.kour||stats(M(0)).spd>=stats(X).spd||dvR()<.62){put('run',{ok:1,d:a0.kour?1:0});put('end',{w:'r'});return E;}put('run',{ok:0});}
 for(const s of[0,1])if(A[s].a=='sw')sw(s,A[s].i);
 if(a0.a=='it'){const m=S.T[0][a0.i]||M(0);put('it',{n:a0.n,i:Math.max(0,a0.i),hp:m.hp,st:m.st,e:S.en[0]});}
 if(a0.a=='jah')put('jah',{});
 if(a1.a=='kr'){kr[1]=1;en(1,8);put('kr',{s:1});}
 if(a1.a=='pod'&&live(0)){const m=M(0),H=stats(m).hp;m.hp=Math.min(H,m.hp+Math.round(H*.16));en(0,20);if(m.st&&dvR()<.5)m.st=null;put('pod',{s:1,o:0,hp:m.hp,st:m.st});}
 if(a0.a=='ball'){const h=hodVyp(a0.b,X,a0.q);put('ball',{b:a0.b,q:a0.q,n:h.n,ok:h.ok});if(h.ok){put('end',{w:'c'});return E;}}
 /* divoký si vybere, na koho půjde; kdo se kryje, toho si všímá míň */
 const L=[0,1].filter(live),cil=L.length>1?(dvR()<(kr[1]?.75:.5)?0:1):L[0],xq=ai(X,M(cil)),
  pri=s=>s==2?(xq&&MV[xq.id].fx.pri||0):A[s].a=='mv'&&M(s).mv[A[s].i]?MV[M(s).mv[A[s].i].id].fx.pri||0:0,
  rych=s=>{const m=M(s);return stats(m).spd*sm(S.sg[s].spd)*(m.st=='par'?.5:1)*(m.it=='boty'?1.25:m.it=='cinka'?.8:1)*(m.it=='pero'&&dvR()<.2?99:1)*(.98+dvR()*.04);};
 const tah=(s,o,act)=>{hot.add(s);if(!live(s)||!live(o))return;const a=M(s),d=M(o);if(fl[s]){put('say',{w:fl[s]==2?'smich':'lek',s});return;}if(a.st=='slp'){if(--a.sl<=0){a.st=null;put('cure',{s,w:'vzbudil'});}else{put('say',{w:'spi',s});return;}}if(a.st=='par'&&dvR()<.25){put('say',{w:'par',s});return;}
  const ult=act.a=='ult',q=ult?null:s==2?xq:a.mv[act.i],m=ult?MV[ultOf(a)]:q&&q.pp>0?MV[q.id]:MV.naraz,id=m.id||'naraz';if(ult)S.en[s]=0;else if(q&&q.pp>0&&!(V(s)=='T'&&dvR()<.33))q.pp--;put('use',{s,o,m:id});
  if(m.a&&V(s)!='B'&&dvR()*100>m.a){put('say',{w:'vedle',s});return;}if(m.p&&!ult&&(V(o)=='A'||d.it=='dymka')&&dvR()<.1){if(V(o)=='A')put('vl',{s:o});put('say',{w:'uhyb',s:o});return;}if(pr[o]&&(m.p||m.fx.st||m.fx.foe)&&!ult){put('say',{w:'stit',s:o});return;}
  if(m.k=='x'){put('sup',{s,o,m:id});if(m.fx.prot){if(S.prn[s]&&dvR()<.6){S.prn[s]=0;put('say',{w:'rozpad',s});}else{pr[s]=S.prn[s]=1;put('say',{w:'schoval',s});}}else if(m.fx.st){if(!setSt(o,m.fx.st,s))put('say',{w:'nic',s});}else if(m.fx.foe)stage(o,m.fx.foe,m.fx.by);else if(m.fx.self)for(const k of m.fx.self)stage(s,k,m.fx.by,1);else if(m.fx.heal){a.hp=Math.min(stats(a).hp,a.hp+Math.round(stats(a).hp*m.fx.heal));put('hp',{s,hp:a.hp,w:'leci'});}en(s,8);return;}
  S.prn[s]=0;const n=m.fx.multi?+pickW({2:3,3:4,4:2,5:1.4}):1;let tot=0,h=null,cr=0,hits=0,sv=0,krot=0;
  for(let i=0;i<n&&d.hp>0&&!krot;i++){h=calc(s,o,m);if(!h.e){put('hit',{s,o,m:id,q:0,hp:d.hp,d:0,e:0});return;}S.nf.add(d);let v=kr[o]?Math.max(1,Math.round(h.d*.32)):h.d;
   if(v>=d.hp&&d.hp==stats(d).hp&&d.hp>1&&((V(o)=='G'&&!S.ge.has(d))||(d.it=='satek'&&!S.ws.has(d)))){sv=V(o)=='G'&&!S.ge.has(d)?1:2;(sv==1?S.ge:S.ws).add(d);v=d.hp-1;}
   /* pomocník nikdy nedorazí: soupeři vždycky zůstane aspoň 1 HP */
   if(s==1&&o==2&&v>=d.hp){v=d.hp-1;krot=1;if(v<1)break;}
   const rl=Math.min(d.hp,v);d.hp-=rl;tot+=rl;hits++;if(h.cr)cr++;en(s,(9+(h.e>1?8:0)+(h.cr?6:0))/n+2);en(o,(7+48*rl/stats(d).hp)/(n>1?1.6:1));put('hit',{s,o,m:id,q:i?1:0,hp:d.hp,d:rl,e:h.e,c:h.cr?1:0,kr:kr[o]});}
  if(hits)put('sum',{s,n:n>1?hits:0,e:h.e,c:cr});if(sv)put('say',{w:sv==1?'skala':'satek',s:o});if(krot)put('say',{w:'krot',s});
  if(m.k=='p'&&tot>0&&a.it!='kridlo'&&a.hp>0){if((V(o)=='E'||V(o)=='P')&&dvR()<.25&&setSt(s,V(o)=='E'?'par':'psn',o))put('vl',{s:o});if(d.it=='trny'){a.hp=Math.max(s==2&&o==1?1:0,a.hp-Math.max(1,Math.round(stats(a).hp/8)));put('hp',{s,hp:a.hp,w:'trny'});}}
  if(m.fx.rec&&a.hp>0&&tot>0){a.hp=Math.max(0,a.hp-Math.max(1,Math.round(tot*m.fx.rec)));put('hp',{s,hp:a.hp,w:'zpet'});}if(m.fx.drain&&a.hp>0&&a.hp<stats(a).hp&&tot>0){a.hp=Math.min(stats(a).hp,a.hp+Math.round(tot*m.fx.drain));put('hp',{s,hp:a.hp,w:'vysal'});}
  if(d.hp>0&&!hot.has(o)){if(m.fx.fl&&dvR()<m.fx.fl)fl[o]=1;if(a.it=='pantof'&&dvR()<.14)fl[o]=2;}if(d.hp>0&&m.fx.ch&&dvR()<m.fx.ch){if(m.fx.st)setSt(o,m.fx.st,s);else stage(o,m.fx.foe,m.fx.by);}};
 const O=[0,1,2].filter(s=>s==2?a0.a!='jah'&&!(B.kach>0):['mv','ult'].includes(A[s].a)).map(s=>[s,pri(s)*1e6+rych(s)]).sort((a,b)=>b[1]-a[1]).map(q=>q[0]);
 if(B.kach>0){B.kach--;put('say',{w:'kachna',s:2});}
 for(const s of O){if(!live(2))break;tah(s,s==2?cil:2,A[s]||{});}
 if(live(2))for(const s of[0,1,2]){const m=M(s),H=stats(m).hp,mn=s==2&&S.stH?1:0;if(m.hp<=0||!live(2))continue;if(m.it=='boruvka'&&m.hp<H/2){delete m.it;m.hp=Math.min(H,m.hp+Math.round(H/3));put('hp',{s,hp:m.hp,w:'boruvka'});}if(m.it=='malina'&&m.st){delete m.it;m.st=null;put('cure',{s,w:'malina'});}if((m.it=='plast'||V(s)=='L')&&m.hp<H){m.hp=Math.min(H,m.hp+Math.max(1,Math.round(H/16)));put('hp',{s,hp:m.hp,w:''});}if(V(s)=='H'&&m.st&&dvR()<.34){m.st=null;put('vl',{s});put('cure',{s,w:'zare'});}
  if((m.st=='brn'||m.st=='psn')&&m.hp>mn){m.hp=Math.max(mn,m.hp-Math.max(1,Math.round(H/(m.st=='brn'?14:10))));put('hp',{s,hp:m.hp,w:m.st});}}
 if(!live(2)){kon();put('end',{w:'k'});return E;}
 const al=s=>S.T[s].some(m=>m.hp>0);for(const s of[0,1])if(!live(s)){put('ko',{s});if(V(2)=='D'){put('vl',{s:2});stage(2,'atk',1,1);stage(2,'mag',1,1);}}
 kon();if(!al(0))put('end',{w:'l'});else if(!al(1))put('end',{w:'p'});return E;}
/* ---------- přehrání, stejné na obou stranách ---------- */
PVT.kachna=s=>`${who(s)} poslouchá pískací kachnu a na útok zapomněl.`;
PVT.krot=s=>`${who(s)} se v poslední chvíli zkrotil. ${nm(B.foe)} zůstává na 1 HP!`;
async function spPlay(E,my,TT){let res=null;const om=my==0;for(const e of E){if(!B)return res;
  if(e.k=='run'){if(e.ok){AU.sfx(e.d?'thr':'door');if(e.d)for(let i=0;i<40;i++)part({x:180+R()*200,y:100+R()*110,vx:R()*2-1,vy:-.6-R(),l:50,c:['#c8ccd8','#9aa0b0','#e8ecf4'][i%3],s:ri(6,14),shr:1});await say(om?'Zavelel jsi k ústupu. Jste pryč!':`${FN()} zavelel k ústupu. Jste pryč!`,auto);}else await say(om?'Útěk se nepovedl!':`${FN()} chtěl utéct, ale nepovedlo se to!`,auto);}
  else if(e.k=='it'){if(!om){const it=Object.prototype.hasOwnProperty.call(ITEMS,e.n)?ITEMS[e.n]:null,m=TT[0][nInt(e.i,0,5,0)];await say(`${FN()} použil: ${it?it.n:'věc z batohu'}.`,auto);if(m){m.st=e.st||null;if(m===B.al){AU.sfx('heal');await tween(m,+e.hp||0);}else m.hp=clamp(+e.hp||0,0,stats(m).hp);}B.en.al=clamp(+e.e||0,0,100);}}
  else if(e.k=='jah'){B.bait=1;AU.sfx('thr');await anim(420,t=>{B.ber=[70+(FX0[0]-90)*t,200+(FX0[1]-214)*t-Math.sin(t*Math.PI)*70];});B.ber=null;AU.sfx('heal');for(let i=0;i<8;i++)part({x:FX0[0]-30+R()*60,y:FX0[1]-40-R()*40,vy:-1,l:40,c:'#ff7898',star:1,s:6});await say(`${who('foe')} si pochutnává na jahodě. Teď půjde chytit snáz!`,auto);}
  else if(e.k=='ball'){const k=Object.prototype.hasOwnProperty.call(ITEMS,e.b)&&ITEMS[e.b].ball?e.b:'ball';await mic(k,nInt(e.q,0,2,0),nInt(e.n,0,3,0),e.ok?1:0,om?G.name:FN());}
  else if(e.k=='end')res=e.w;
  else{if(e.k=='sw'&&om&&e.s==0){B.pz.add(TT[0][e.i]);B.used.add(TT[0][e.i]);}await dvPlay([e],my,TT);}}return res;}
const foeHudSp=b=>{g.save();g.translate(0,-OY);foeHud(b,Math.round((1-b.hud)*240));g.restore();if(b.vol&&b.lim){const s=Math.ceil((b.lim-Date.now())/1000);if(s<=12&&s>0)txt(`${s} s`,240,40,s<6?'#ff9070':'#fff0c0',{al:'center',sh:'#281838'});}};
/* kamarád přiběhne zleva, můj Milmon mu udělá místo */
const spFig=(ch,n)=>lay(1100,t=>{const q=eOut(Math.min(1,t*1.6)),x=-70+q*276,a=t>.8?(1-t)/.2:1;g.globalAlpha=a;g.drawImage(IMG.chars,ch*256+(q<1?[0,1,0,3][(tick>>2)&3]:0)*64,CROW[3]*64,64,64,x-64,96+meY()*.7,128,128);const w=tw(n,'fonts')+12;rr(x-w/2,92+meY()*.7,w,14,'#2c4020');rr(x-w/2+1,93+meY()*.7,w-2,12,'#4888d8');small(n,x,90+meY()*.7,'#ffffff',{al:'center'});g.globalAlpha=1;});
async function spSem(h){const f=B.fx.me,p0=pos('me');AU.sfx('see');B.al=h;B.en.al=h.it=='baterka'?25:0;B.sg.al=dv0();B.prn.al=0;B.fx.al={x:0,y:0,a:1,s:1,w:0,hide:true};B.kr={};B.dv=B.sp=1;const p1=pos('me'),x0=p0[0]-p1[0],y0=p0[1]-p1[1];f.x=x0;f.y=y0;spFig(NET.fr?NET.fr.l:0,NET.fr?NET.fr.n:'');await Promise.all([say(`${FN()} přibíhá na pomoc!`,auto),anim(520,t=>{const q=eOut(t);f.x=x0*(1-q);f.y=y0*(1-q);})]);f.x=f.y=0;await dvVen('al',h);}
async function spPa(){if(!B||!B.sp)return;const a=B.fx.al,f=B.fx.me,p0=pos('me');if(!a.hide&&B.al.hp>0){AU.sfx('open');await anim(240,t=>{a.w=t;a.s=1-t*.95;});}a.hide=true;B.dv=B.sp=0;const p1=pos('me'),x0=p0[0]-p1[0],y0=p0[1]-p1[1];f.x=x0;f.y=y0;await anim(300,t=>{f.x=x0*(1-t);f.y=y0*(1-t);});f.x=f.y=0;}
const spXp=f=>Math.max(1,Math.floor(SP[f.id].xp*f.lv/7*1.25));
/* ---------- majitel ---------- */
async function spActM(){let lc=0,lm=0;B.lim=0;B.vol=1;try{for(;;){if(spKonec())return null;const m=B.me;show(`Co má ${nm(m)} udělat?`);const c0=await choose(CMD,{cols:2,rows:3,cancel:false,i:lc,draw:drawCmd});if(c0<0||spKonec())return null;const c=[0,4,1,2,5,3][c0];lc=c0>3?0:c0;
  if(c==0){if(!m.mv.some(q=>q.pp>0)&&B.en.me<100)return{a:'mv',i:0};const L=m.mv.concat(B.en.me>=100?[{id:ultOf(m),pp:1,ult:1}]:[]),i=await choose(L,{cols:2,rows:3,i:Math.min(lm,L.length-1),draw:drawMoves});if(i<0)continue;if(L[i].ult)return{a:'ult'};if(L[i].pp<=0){AU.sfx('bump');continue;}lm=i;return{a:'mv',i};}
  if(c==5){await foeInfo();continue;}
  if(c==4){const k=await ballMenu();if(k)return{a:'ball',b:k};continue;}
  if(c==1){const it=await bagMenu(true);if(!it)continue;if(it.k=='jahoda'){if(B.bait){await say('Ještě si pochutnává na té předchozí.');continue;}return{a:'jah'};}if(it.k=='kour')return{a:'run',kour:1};if(ITEMS[it.k].ball)return{a:'ball',b:it.k};return{a:'it',it};}
  if(c==2){const i=await partyMenu({pick:q=>q.hp>0&&q!==m,title:'Koho pošleš?'});if(i>=0)return{a:'sw',i};continue;}
  if(c==3)return{a:'run'};}}finally{if(B)B.vol=0;}}
/* vrací: caught, run, lose, ko (soupeř padl), solo (dál hraju sám) */
async function spolu(){const his=spRoz(NET.spj&&NET.spj.v);NET.spj=null;if(!his.length){nSend({t:'spe',w:'nic'});return'solo';}
 NET.spe=0;NET.box=NET.box.filter(q=>q.t!='sa'&&q.t!='sr');const own=G.party,TT=[own,his];nSend({t:'spo',v:spBal(own),i:own.indexOf(B.me),x:spBal([B.foe])[0],bg:B.bg,w:B.weather?1:0,e:[B.en.me,B.en.foe]});N1('sps');
 await spSem(his[0]);let v=null,b=null;
 while(!v){const act=await spActM();if(!act||spKonec()){v='solo';break;}const q=await spCekej('sa',`Čekám, co vymyslí ${FN()}…`,'HRÁT SÁM');if(q===0){nSend({t:'spe',w:'sam'});NET.spe='sam';}if(!q){v='solo';break;}
  if(act.a=='ball'){act.q=act.b=='mist'?0:await aimThrow();give(act.b,-1);N1('thr');b=act.b;}if(act.a=='jah')give('jahoda',-1);if(act.kour)give('kour',-1);
  if(act.a=='it'){const{k,m}=act.it;give(k,-1);await say(`Použil jsi: ${ITEMS[k].n}.`,auto);await applyItem(k,m,true);act.n=k;act.i=own.indexOf(m);}
  const S=spStav(his),E=spTurn(S,{0:act,1:spOk(q.v,S)});nSend({t:'se',v:E});const r0=await spPlay(E,0,TT);spUl(S);B.turn++;if(r0){v={c:'caught',r:'run',k:'ko',l:'lose',p:'solo'}[r0];if(r0=='p')NET.spe='padl';break;}
  const kM=B.me.hp<=0,kH=B.al.hp<=0;if(kM||kH){const rep=[null,null];if(kM)rep[0]=await partyMenu({pick:q=>q.hp>0,title:'Koho pošleš?',force:true});if(kH){const q=spKonec()?null:await spCekej('sr',`Čekám, koho pošle ${FN()}…`,'HRÁT SÁM');if(q===0){nSend({t:'spe',w:'sam'});NET.spe='sam';}if(q){const j=nInt(q.i,0,5,-1);rep[1]=his[j]&&his[j].hp>0?j:his.findIndex(m=>m.hp>0);}else v='solo';}
   const S2=spStav(his),E2=spTurn(S2,{rep});nSend({t:'se',v:E2});await spPlay(E2,0,TT);spUl(S2);}}
 B.spm=v=='solo'?0:B.spm;
 if(v=='solo'){const w=NET.spe,on=NET.on;NET.spe=0;await spPa();if(!on)NET.bye=null;await say(!on?`Spojení spadlo. ${nm(B.foe)} ale nikam neutekl, dobojuješ to sám.`:w=='padl'?`${FN()} už nemá koho poslat. Zbytek je na tobě!`:w=='sam'?'Dál bojuješ sám.':`${FN()} musel jít. Dobojuješ to sám.`);}
 else if(v=='ko')await spPa();
 else if(v=='caught'){await chyt(b,B.foe);await say(`Chytili jste ho spolu! Za společný souboj jsou i zkušenosti.`,auto);await gainXp(B.me,Math.max(1,Math.floor(spXp(B.foe)*.5)),true);}
 return v;}
/* ---------- pomocník ---------- */
const SPH=['BOJ','MILMONI','KRÝT SE','PODPOŘIT','TYPY','ODEJÍT'];
async function spActH(){let i0=0;B.lim=Date.now()+45000;B.vol=1;try{for(;;){if(spKonec())return null;if(Date.now()>B.lim)return{a:'kr'};show(`Co má ${nm(B.me)} udělat?`);const c=await choose(SPH,{cols:2,rows:3,i:i0,cancel:false,draw:drawDC});if(c<0)continue;i0=c>1?0:c;
  if(c==0){const L=B.me.mv.concat(B.en.me>=100?[{id:ultOf(B.me),pp:1,ult:1}]:[]);if(!B.me.mv.some(q=>q.pp>0)&&B.en.me<100)return{a:'mv',i:0};const i=await choose(L,{cols:2,rows:3,draw:drawMoves});if(i<0)continue;if(L[i].ult)return{a:'ult'};if(L[i].pp<=0){AU.sfx('bump');continue;}return{a:'mv',i};}
  if(c==1){const i=await partyMenu({pick:q=>q.hp>0&&q!==B.me,title:'Koho pošleš?'});if(i>=0)return{a:'sw',i};}
  if(c==2)return{a:'kr'};if(c==3)return{a:'pod'};if(c==4)await foeInfo();if(c==5&&await yes(`Opravdu odejít? ${FN()} to dobojuje sám.`))return{a:'ven'};}}finally{if(B){B.vol=0;B.lim=0;}}}
async function pomoc(){const q=NET.spi;if(!q||!NET.on)return;const L=G.party.filter(m=>m.hp>0);if(!L.length){await say('Celý tvůj tým odpočívá. Nejdřív do Milmoncentra!');return;}
 NET.spe=0;NET.spi=null;NET.box=NET.box.filter(z=>z.t!='spo'&&z.t!='se');NET.spw=1;nSend({t:'spj',k:q.k,v:spBal(L,1)});const a=await spCekej('spo',`Běžíš na pomoc! ${FN()} jen dohraje tah…`,'ZPĚT');NET.spw=0;
 if(!a){if(a===0)nSend({t:'spx',k:q.k});await say(!NET.on?'Spojení se ztratilo.':a===0?'Tak příště!':'Už je po souboji. Příště to stihneš!');return;}
 const his=spRoz(a.v),X=spRoz([a.x])[0],mine=spRoz(spBal(L,1)),i0=nInt(a.i,0,5,0),en=Array.isArray(a.e)?a.e:[0,0];if(!X||!his[i0]||!mine.length){nSend({t:'spe',w:'odesel'});return;}
 const own=G.party,pd=mode,TT=[his,mine];let res=null,kdo=mine[0];G.party=mine;
 try{AU.play('battle');AU.sfx('enc');parts=[];await anim(420,t=>{fadeC='255,255,255';fade=Math.floor(t*6)%2?.75:0;});fadeC='10,12,24';fade=0;await anim(420,t=>{WIPE=t;});
  B={dv:1,sp:1,foe:X,me:mine[0],al:his[i0],foes:[X],tr:null,trX:300,pl:300,in:1,hud:0,dark:0,bg:nInt(a.bg,0,16,0),weather:a.w?1:0,lay:[],num:[],turn:1,bait:0,nf:new Set(),ge:new Set(),ws:new Set(),bo:new Set(),pz:new Set(),kr:{},en:{me:mine[0].it=='baterka'?25:0,al:clamp(+en[0]||0,0,100),foe:clamp(+en[1]||0,0,100)},fl:{},pr:{},prn:{},big:0,pvp:1,hl:0,flash:0,fx:{foe:{x:0,y:0,a:1,s:1,w:0},me:{x:0,y:0,a:1,s:1,w:0,hide:true},al:{x:0,y:0,a:1,s:1,w:0}},sg:{me:dv0(),al:dv0(),foe:dv0()},used:new Set()};mode='battle';WIPE=0;ui.msg=null;
  await anim(560,t=>{B.in=1-t;});B.in=0;seen(X.id);AU.cry(X.id);anim(300,t=>{if(B)B.hud=t;});await say(`${FN()} potkal: ${nm(X)}. Pomoz ho zeslabit!`,auto);B.hud=1;await dvVen('me',mine[0]);
  for(;;){const act=await spActH();if(!act)break;if(act.a=='ven'){nSend({t:'spe',w:'odesel'});res='o';break;}nSend({t:'sa',v:act});const z=await spCekej('se',`Čekám, co vymyslí ${FN()}…`,'ODEJÍT');if(z===0){nSend({t:'spe',w:'odesel'});res='o';break;}if(!z||!Array.isArray(z.v))break;
   if(act.a=='mv'&&B.me.mv[act.i]&&B.me.mv[act.i].pp>0)B.me.mv[act.i].pp--;res=await spPlay(z.v.slice(0,160),1,TT);if(res)break;if(B.me.hp>0)kdo=B.me;
   const kM=B.me.hp<=0,kH=B.al.hp<=0;if(kM||kH){if(kM){let i=-1;B.vol=1;while(i<0&&!spKonec())i=await partyMenu({pick:q=>q.hp>0,title:'Koho pošleš?'});B.vol=0;nSend({t:'sr',i});}const z2=spKonec()?null:await spCekej('se',`Čekám, koho pošle ${FN()}…`,'ODEJÍT');if(z2===0){nSend({t:'spe',w:'odesel'});res='o';break;}if(!z2||!Array.isArray(z2.v))break;await spPlay(z2.v.slice(0,40),1,TT);if(B.me.hp>0)kdo=B.me;}}
  if(res=='k'){await faint('foe');AU.play('win');await say(`${FN()} dorazil souboj do konce. Skvělá spolupráce!`);}
  else if(res=='c'){await say(`${FN()} chytil: ${nm(X)}! Bez tebe by se trápil.`);}
  else if(res=='l')await say(`${FN()} už nemá, kdo by bojoval. Radši jste oba utekli.`);
  else if(res=='p')await say(`Tvůj tým už odpočívá. ${FN()} to dobojuje sám.`);
  else if(res==null)await say(!NET.on?'Spojení se ztratilo. Souboj doběhne u kamaráda.':NET.spe=='sam'?`${FN()} to chce dobojovat sám.`:'Souboj skončil.');
 }catch(e){console.error(e);nSend({t:'spe',w:'odesel'});}finally{G.party=own;await fadeTo(1,260);B=null;parts=[];mode=pd;ui.msg=null;AU.stop();mapMusic();await fadeTo(0,260);}
 if(res=='k'||res=='c'){N1('spb');const m=L[Math.max(0,mine.indexOf(kdo))],v=Math.floor(spXp(X)*(res=='k'?1:.5));/* silný soupeř kamaráda nesmí vystřelit o víc než level */const z=xpAt(m.lv+1),s=m.lv<99?Math.floor((xpAt(m.lv+2)-z)*.5):0;await gainXp(m,Math.max(1,Math.min(v,z-m.xp+s)),false);addBo(m,1);await evoCheck(m);fol=null;save();}}
/* ---------- pozvánka na mapě ---------- */
async function spNab(){const q=NET.spi;if(!q)return;show(`${FN()} bojuje s divokým Milmonem: ${SP[q.id].n}, level ${q.lv}.`);const c=await choose(['Přidat se','Můj tým','Nechat ho'],{x:300,y:112,w:172});ui.msg=null;if(c==0)await pomoc();else if(c==1)await partyMenu();else if(c==2)NET.spi=null;}
const drawToast68=drawToast;drawToast=function(){drawToast68();if(!spPoz()||mode!='world'||busy||ui.menu||ui.msg||TST)return;const q=NET.spi,k=Math.min(1,++q.n/12),y=VE-42*eOut(k),p=(tick>>4)&1;rr(8,y,464,34,'#283048');rr(10,y+2,460,30,'#f8f8f8');mikro(q.id,q.sh,32,y+31);txt(`${NET.fr.n} potkal: ${SP[q.id].n}`,56,y+1,'#303848',{sh:'#d8dce8'});small(`divoký, level ${q.lv}${q.sh?', třpytivý!':''}`,56,y+18,'#687088');rr(350,y+6,114,22,p?'#e8a030':'#d08820');txt('R: přidat se',407,y+7,'#ffffff',{al:'center',sh:'#704010'});};
const friendMenu68=friendMenu;friendMenu=async function(){if(spPoz())return spNab();return friendMenu68();};
TROF.push(['spb','Dobrá parta','Pomoz kamarádovi v 5 divokých soubojích.',()=>[NC('spb'),5],[['super',5],['jahoda',3]]]);
GUIDE.push(['Spolu do trávy',['Když jste ve hře ve dvou a kamarád na stejné mapě potká divokého Milmona, objeví se ti dole pozvánka. R a přidáš se.','Milmon patří tomu, kdo ho potkal. Jen on má míčky. Ty ho zeslabuješ, uspáváš a kryješ záda, dorazit ho ale nemůžeš.','Pomoc nic nestojí, tvůj tým se vrátí zdravý jako předtím, a zkušenosti dostanete oba. Kdybys toho Milmona chtěl, vyměňte si ho.','Vypnout to jde v nabídce S kamarádem.']]);
