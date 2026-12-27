'use strict';
/* MILMON 7.7: želví ostrov. Obří želva plave po moři, každý den je jinde. Na krunýři je oheň s čajem, houpací síť, hnízdo, zvonkohra, kormidlo a domek z mušle.
   Obrázky dělá zazitky77.py (ZAZ = výřezy v zazitky.png). G.zl = {kd, ki: kam ji hráč odvezl a kdy, n: kolik návštěv, ...} */
const zK=(k,x,y,a)=>{const b=ZAZ[k];if(!b||!IMG.zazitky)return;if(a!=null){g.save();g.globalAlpha*=a;}g.drawImage(IMG.zazitky,b[0],b[1],b[2],b[3],RP(x-b[2]/2),RP(y-b[3]),b[2],b[3]);if(a!=null)g.restore();};
/* levý horní roh a část: na přesné místo */
const zR=(k,x,y)=>{const b=ZAZ[k];if(b&&IMG.zazitky)g.drawImage(IMG.zazitky,b[0],b[1],b[2],b[3],RP(x),RP(y),b[2],b[3]);};
/* kde všude plave: mapa, levý horní roh pevné části (6 × 3 políčka), jméno místa */
const ZEM=[['w1',25,40,'u Tajného ostrova'],['w1',33,37,'mezi pláží a molem v Perlově'],['w1',41,43,'pod molem v Perlově'],
 ['w3',33,23,'uprostřed Ohnivého souostroví'],['w3',60,30,'mezi sopkou a Bouřkovým ostrovem'],['w3',44,30,'pod sopečným ostrovem'],['w3',21,30,'mezi Lianovem a Korálovem'],['w3',6,30,'na západě za Korálovem'],['w3',33,2,'na dalekém severu souostroví']];
const zlD=()=>{const d=G.zl=G.zl&&typeof G.zl=='object'?G.zl:{};if(!(d.n>=0))d.n=0;return d;};
const zlSmi=()=>ZEM.filter(q=>q[0]=='w1'||(G.badge||0)>=3);
function zlKde(){const d=zlD(),L=zlSmi();if(d.kd==dayKey()&&ZEM[d.ki]&&L.includes(ZEM[d.ki]))return ZEM[d.ki];return L[Math.floor(rngOf('zelva'+dayKey())()*L.length)%L.length];}
const zlNa=(x,y)=>{if(G.map!='w1'&&G.map!='w3')return false;const q=zlKde();return q[0]==G.map&&x>=q[1]&&x<q[1]+6&&y>=q[2]&&y<q[2]+3;};
{const f=solid;solid=function(x,y){return f(x,y)||zlNa(x,y);};}
/* ---------- želva na moři ---------- */
{const f=prDeko;prDeko=function(L,cx,cy,x0,x1,y0,y1){f(L,cx,cy,x0,x1,y0,y1);if(G.map!='w1'&&G.map!='w3')return;const q=zlKde();if(q[0]!=G.map||q[1]>x1+3||q[1]+9<x0||q[2]>y1+4||q[2]+5<y0)return;
 const X=(q[1]+3)*T,Y=(q[2]+3)*T+14,b=Math.round(Math.sin(tick*.035)*1.4);L.push({y:Y-34,x:X,d:()=>{const x=X-cx,y=Y-cy;
  if(G.season!=3)for(let i=0;i<3;i++){const u=(tick*.008+i/3)%1;g.strokeStyle=`rgba(230,248,255,${.55*(1-u)})`;g.lineWidth=1.4;g.beginPath();g.ellipse(x,y-44,74+u*26,30+u*13,0,0,7);g.stroke();}else{g.fillStyle='rgba(60,140,190,.55)';g.beginPath();g.ellipse(x,y-46,100,46,0,0,7);g.fill();}
  zK('zmala',x,y+b);if(tick%6==0&&!ECO())part({x:x-31+R()*2,y:y-92+b,vy:-.35,vx:.1,l:40,c:'#eef2f6',s:3,shr:1});if(tick%150<12)glint(x+44,y-70);}});};}
/* ---------- paluba ---------- */
const ZOX=68,ZOY=76;
{const gr=[],P=(y,x0,x1)=>{for(let x=x0;x<=x1;x++)gr[y][x]='.';};for(let y=0;y<17;y++)gr.push([...'#'.repeat(26)]);P(4,12,13);P(5,10,15);P(6,8,16);P(7,8,17);P(8,8,19);P(9,9,16);P(9,19,19);
 ROOMS.zelva={grid:gr.map(l=>l.join('')),w:26,h:17,exit:[19,8],img:'zelpl'};RN.zelva='ŽELVÍ OSTROV';DOOR.zelva=[19,8];
 const c=document.createElement('canvas');c.width=c.height=1;IMG.zelpl=c;}
/* [výřez, levé políčko, spodní řada, šířka, co to je] */
const ZVE=[['mus',8,6,3,'mus'],['sit',12,5,4,'sit'],['hnizd',15,6,2,'hnizd'],['ohen',13,7,2,'ohen'],['kormid',12,9,2,'kormid'],['lampa',16,9,1,'lampa'],['zvon',8,8,1,'zvon'],['lahev',9,9,2,'lahev']];
const ZVM=new Map();for(const q of ZVE)for(let i=0;i<q[3];i++)ZVM.set((q[1]+i)+','+q[2],q);ZVM.set('8,5',ZVE[0]);ZVM.set('9,5',ZVE[0]);
{const f=solid;solid=function(x,y){return f(x,y)||G.map=='zelva'&&ZVM.has(x+','+y);};}
const ZST=Array.from({length:150},(_,i)=>({x:HB(i*3.1)*900,y:HB(i*7.7+2)*620,l:6+Math.floor(HB(i*1.9+9)*10),f:Math.floor(HB(i*5.3)*40),k:i%3}));
let ZSP=.35,ZPO=0,ZEO={s:'spi',t:0,n:700};
/* hlava: většinou spí, občas otevře oko, zívne nebo se usměje */
function zlHlava(){if(ZEO.t>0){if(--ZEO.t<=0)ZEO.s='spi';return;}if(--ZEO.n<=0){ZEO.n=700+ri(0,900);ZEO.s=R()<.35?'ziv':'mrk';ZEO.t=ZEO.s=='ziv'?90:260;}}
{const f=update;update=function(dt){f(dt);if(G&&G.map=='zelva'){ZPO+=ZSP;zlHlava();}};}
function zlMore(cx,cy){r(0,0,VW,VE,'#256fb5');for(const s of ZST){const y=(((s.y-ZPO*(1+s.k*.12)-cy)%620)+620)%620-20,x=(((s.x-cx)%900)+900)%900-40;if(x>VW||y>VE||x<-20)continue;const q=(tick*.5+s.f)%40;if(q>30)continue;const l=q>4&&q<26?s.l:s.l>>1,c=s.k?'#74bee8':'#a0d6f0';r(RP(x),RP(y)+1,2,1,c);r(RP(x)+2,RP(y),l-4>0?l-4:1,1,c);r(RP(x)+l-2,RP(y)+1,2,1,c);}}
function zlKresli(L,cx,cy){zlMore(cx,cy);const X=ZOX-cx,Y=ZOY-cy,fr=ZSP>1?.16:.05,w=Math.sin(tick*fr)*(ZSP>1?8:5);
 /* ploutve pod hladinou se zvedají po proužcích */
 for(const[k,x0,dr]of[['plv_l',0,-1],['plv_p',358,1]]){const b=ZAZ[k];if(!b||!IMG.zazitky)continue;for(let i=0;i<b[2];i+=6){const d=dr<0?1-i/b[2]:i/b[2];g.drawImage(IMG.zazitky,b[0]+i,b[1],Math.min(6,b[2]-i),b[3],RP(X+x0+i),RP(Y+232+w*Math.pow(d,1.3)),Math.min(6,b[2]-i),b[3]);}}
 zR((tick>>4)&1?'pena1':'pena0',X-10,Y-10);zR('zelva',X,Y);const hb=ZEO.s=='spi'?Math.round(Math.sin(tick*.03)):0;zR('h_'+ZEO.s,X+246,Y+234+hb);
 if(ZEO.s=='spi'){const q=(tick*.008)%1;small('z',X+350+q*10,Y+262-q*22,`rgba(240,250,255,${1-q})`);small('Z',X+362+q*12,Y+244-q*26,`rgba(240,250,255,${.8*(1-q)})`);}
 zNoc(L,[[14*T-cx,7.4*T-cy,96,'255,150,60',.55],[16.5*T+11-cx,9*T-cy,64,'255,214,120',.5],[10*T-6-cx,5.4*T-cy,30,'255,200,120',.35]]);
 L.push({y:-8e3,d:()=>zK('molo',X+533,Y+228)});
 for(const[k,x,y,s]of ZVE){const a=(x+s/2)*T-cx+(k=='mus'?-6:0),b=(y+1)*T-3-cy;L.push({y:(y+1)*T-6,x:a+cx,d:()=>{if(k!='mus'){g.fillStyle='rgba(24,50,20,.26)';g.beginPath();g.ellipse(Math.round(a),Math.round(b-2),s*T*.4,5,0,0,7);g.fill();}
  zK(k,a,b);if(k=='mus'&&tick%8==0)part({x:a+31,y:b-84,vy:-.4,vx:.1+R()*.15,l:52,c:'#eef2f6',s:ri(3,5),shr:1});
  if(k=='ohen'){glow(a,b-20,44+Math.sin(tick*.13)*4,'255,170,70',.32);if(tick%14==0)part({x:a-8+R()*16,y:b-22,vy:-.9,l:26,c:'#ffb050',s:2});if(!zlDn('caj')&&tick%10==0)part({x:a+10,y:b-46,vy:-.5,vx:.1,l:34,c:'#f4f8fa',s:3,shr:1});}
  if(k=='lampa')glow(a+11,b-28,26+Math.sin(tick*.05)*2,'255,220,130',noc()>.3?.5:.22);if(k=='hnizd'&&!zlVej())dsk(a,b-34,1,'#c8a870');
  if(k=='zvon'&&ZVT0>0)ZVT0--;if(k=='zvon'&&(ZVT0>0||tick%200<8))glint(a-12+(tick>>3)%3*12,b-30);if(k=='lahev'&&!zlDn('lah')&&tick%100<10)glint(a+18,b-52);}});}}
/* noc v místech, která nejsou na velké mapě: modrý závoj a nad ním světla [x, y, dosah, barva, síla] */
function zNoc(L,sv){const k=noc();if(k<.08)return;L.push({y:8e5,d:()=>{r(0,0,VW,VE,`rgba(14,18,74,${k*.5})`);g.save();g.globalCompositeOperation='lighter';for(const[x,y,q,c,a]of sv)glow(x,y,q+Math.sin(tick*.08+x)*2,c,a*k);g.restore();}});}
let ZVT0=0;
{const f=mestaKresli;mestaKresli=function(L,cx,cy){f(L,cx,cy);if(G.map=='zelva')zlKresli(L,cx,cy);else if(G.map=='musle')muKresli(L,cx,cy);};}
/* co už dnes bylo */
const zlDn=k=>(G.f.sl||{})['zl_'+k]==dayKey();
/* vejce v hnízdě je jednou za sedm dní */
const zlDen=()=>{const d=today();return Math.floor(new Date(d.getFullYear(),d.getMonth(),d.getDate(),12).getTime()/864e5);},zlVej=()=>!(zlD().vj>0)||zlDen()-zlD().vj>=7||zlDen()<zlD().vj;
/* ---------- nahoru a dolů ---------- */
async function zlNahoru(){const d=zlD(),pv=!d.n;if(!G.party.length){await say('Obrovská želva. Bez parťáka si na ni netroufneš.');return;}
 if(pv){AU.sfx('see');await say('Tohle není ostrov. Tohle dýchá!');await say('Z krunýře visí dřevěné molo a nahoře se kouří z komína. Lezeš po schodech nahoru.');}
 d.n++;ZSP=.35;ZEO={s:'spi',t:0,n:400};ui.msg=null;await enter('zelva',18,8,2);if(pv){await say('Želví ostrov! Želva spí a plave zároveň. Každý den se probudí jinde na moři.');N1('zel');save();}}
async function zlDolu(){const q=zlKde(),x=q[1]+6,y=q[2]+1;WORLD=WORLDS[q[0]];let c=WORLD.grid[y][x],v=c=='w'&&G.season!=3;
 if(v&&!umi(2)){await say('Kolem je jen voda a plavat zatím neumíš. Želva tě vysadila na pláži.');ui.msg=null;const s=SAFE.w1.to();await enter('w1',s[0],s[1],0);return;}
 await enter(q[0],x,y,3);if(v){G.sf=1;fol=null;}save();}
{const f=tryMove;tryMove=function(d){if(G.map=='zelva'){if(G.x==19&&d==3){run(zlDolu);return;}if(G.x==10&&G.y==7&&d==1){if(!lock){lock=true;run(muDovnitr);}return;}}if(G.map=='musle'&&cell(G.x,G.y)=='D'&&d==0){run(()=>enter('zelva',10,7,0));return;}return f(d);};}
/* kdo by stál tam, kde želva zrovna plave, uhne */
{const f=idleTick;idleTick=function(){if(!busy&&G&&mode=='world'&&!mv&&zlNa(G.x,G.y)){const q=zlKde();G.x=q[1]+6;G.y=q[2]+1;fol=null;if(cell(G.x,G.y)=='w'&&G.season!=3)G.sf=1;}f();};}
/* ---------- co se dá na palubě dělat ---------- */
async function zlCaj(){if(!jednou('zl_caj')){await say(VR('Konvice je prázdná a želva má pořád ještě žízeň. Další čaj bude zítra.','Oheň praská. Čaj už jste vypili, zbyla vám po něm dobrá nálada.'));return;}
 AU.sfx('heal');G.party.forEach(m=>{addBo(m,8);m.st=null;m.sl=0;});for(let i=0;i<14;i++)part({x:180+R()*120,y:200+R()*30,vy:-1-R(),l:46,c:i%2?'#f8a0b8':'#fff4c0',star:1,s:4});await say(VR('Nalil jsi čaj celému týmu. Voní po mořské řase a trochu i po dobrodružství.','Čaj u ohně, moře kolem a nikdo nikam nespěchá. Hlavně želva ne.'));await say('Celý tým tě má o kousek radši!');save();}
async function zlSit(){if(!await yes('Zdřímnout si v houpací síti?'))return;await rest();const h=new Date().getHours();await say(h>=22||h<6?'Moře tě ukolébalo. Celý tým je odpočatý a nad hlavou máte plno hvězd.':VR('Jen na pět minut. Bylo jich víc. Celý tým je odpočatý!','Síť se houpala, želva se houpala a ty mezi nimi. Celý tým je zase plný sil!'));if(jednou('zl_sen')&&R()<.4){await say('Zdálo se ti o velkém klidném oku. Když ses probudil, ležela vedle tebe mušle a v ní…');await rew([[VR('jahoda','ether','cball'),2]]);save();}}
/* vejce: rody, které v trávě nikde nežijí, nebo ty nejvzácnější */
function zlRody(){const b=G.badge||0,L=[ID.Snowmil,ID.Pumpkeer,ID.Bunnegg,ID.Fogling,ID.Tideling,ID.Runite,ID.Cosmite,ID.Solkit,ID.Chroni,ID.Shibble,ID.Sproutlet,ID.Embit,ID.Finlet,ID.Milbud,ID.Milscorch,ID.Milfin];return L.filter(i=>i!=null&&(b>=4||![ID.Solkit,ID.Runite,ID.Tideling].includes(i)));}
async function zlHnizdo(){const d=zlD();if(!zlVej()){const n=7-(zlDen()-d.vj);await say(`Hnízdo je prázdné a ještě teplé. Další vejce tu bývá asi za ${n} ${n==1?'den':n<5?'dny':'dní'}.`);return;}G.eggs=G.eggs||[];if(G.eggs.length>=6){await say('V hnízdě leží velké skvrnité vejce! Jenže ty už jich neseš šest. Nejdřív nech nějaké vyklubat.');return;}
 const L=zlRody(),nm_=L.filter(i=>!G.got[i]),l=nm_.length?nm_:L,id=l[ri(0,l.length-1)];d.vj=zlDen();const e=mkEgg({});e.id=id;e.st=ri(260,380);e.sh=R()<1/40?1:0;e.li=1;e.iv=[0,1,2,3,4].map(()=>ri(8,15));e.u=ri(1,1e9);G.eggs.push(e);AU.sfx('caught');await say('V hnízdě leží velké skvrnité vejce a nikdo se k němu nehlásí.');await say('Máš vejce! Kdo je uvnitř, to neví ani želva. Tady nahoře se prý klubou jen ti, které v trávě nepotkáš.');save();}
async function zlZvon(){ZVT0=120;AU.sfx('stat');await wait(260);AU.sfx('heal');if(ZEO.s=='smi'){await say('Mušle zacinkaly a želva si brouká s nimi.');return;}ZEO={s:'mrk',t:900,n:900};await say(VR('Mušle tiše zacinkaly. Obrovská hlava se pohnula a jedno oko se otevřelo!','Cink, cink. Želva otevřela jedno oko a hledá, kdo to hraje.'));if(!(G.f.sl||{}).zl_poh)await say('Dojdi dopředu ke kormidlu a zkus ji pohladit po hlavě.');}
async function zlHlad(){if(ZEO.s=='spi'){await say(VR('Želva spí. Hlava je velká jako dveře od stodoly. Zkus na ni zazvonit mušlemi.','Pravidelně oddechuje. Budit se má jen hezky, třeba zvonkohrou.'));return;}
 AU.cry(ID.Tiamaris);ZEO={s:'smi',t:600,n:1200};const n=jednou('zl_poh');for(let i=0;i<8;i++)part({x:200+R()*80,y:230,vy:-1.2-R(),vx:R()-.5,l:44,c:'#f05878',star:1,s:4});await say(VR('Pohladil jsi želvu mezi očima. Celý ostrov se spokojeně zachvěl.','Želva přimhouřila oči a usmála se. Voda kolem začala tiše bublat.'));
 if(n){const d=zlD();d.po=(d.po||0)+1;const L=[['strip',1],['cball',3],['star',1],['ulomek',1],['plast',1]],q=d.po%7==0?['royal',1]:L[(d.po-1)%L.length];await say('Pak nabrala pod hladinou něco lesklého a položila ti to k nohám.');await rew([q]);N1('zelp');save();}else await say('Dneska už tě zná. Podruhé ti nic nedá, ale hlavu nastaví ráda.');}
const ZPS={t:['Milane, posílám flašku! Tu s dopisem, ne tu druhou. Tu druhou jsem vypil.','Jsem na tajném místě. Neřeknu kde. Je tu pláž, palma a cedule Korálov.','Kdybys našel tuhle lahev, tak mi ji vrať. Je na ni záloha tři koruny.','Kimi mi sežrala telefon, tak píšu po staru. Hezky, ne? Ona u toho sedí a vrtí ocasem.','Zkoušel jsem zvednout želvu. Trenér říká, že mám začít s menší.'],k:['Posílám zprávu v lahvi, protože signál tu mám jen na jedné noze. A nohy necvičím.','Až to najdeš, zavolej. Vlastně nemusíš, stojím za tebou. Dělám si legraci. Nebo ne?','Večeři platíš ty. Tímto je to písemně, a dokonce v lahvi.','Taya mi přinesla tvoji pantofli. Jak ji vzala až od tebe, to nevím.','Prý jsi na želvě. Tak pozdravuj a neopírej se o ni, spí.']};
async function zlLahev(){if(!jednou('zl_lah')){await say('Schránka z lahve. Dneska už je vybraná, další pošta připluje zítra.');return;}const L=ZPS[G.dog=='k'?'k':'t']||ZPS.t,t=L[Math.floor(rngOf('lah'+dayKey())()*L.length)];AU.sfx('ok');await say('Ve schránce z lahve je vzkaz:');await say(CS(t.replace(/^Milane, p/,'P')));if(R()<.5)await rew([[VR('candy','ball','bobule'),3]],'A v lahvi ještě něco chřestí: ');save();}
/* ---------- kormidlo ---------- */
async function zlKorm(){const d=zlD(),L=zlSmi();if(!d.ko){d.ko=1;await say('Staré kormidlo přidělané ke krunýři. Želva sice spí, ale když s ním zatočíš, líně změní směr.');}
 const ted=zlKde();show('Kam má želva doplavat?');const i=await choose(L.map(q=>({t:q[3][0].toUpperCase()+q[3].slice(1),r:q==ted?'tady':''})).concat(['Nikam']),{x:96,y:20,w:376,rows:Math.min(9,L.length+1)});ui.msg=null;if(i<0||i>=L.length||L[i]==ted){AU.sfx('back');if((G.badge||0)<3&&i>=0&&i<L.length)await say('Tady už jste.');return;}
 AU.sfx('shake');ZEO={s:'mrk',t:260,n:900};await anim(420,()=>{});AU.sfx('sup');await anim(3400,t=>{ZSP=.35+Math.sin(t*Math.PI)*7;if(tick%3==0)part({x:R()*480,y:VE+4,vy:-7*Math.sin(t*Math.PI)-1,vx:R()*2-1,l:34,c:'#e8f8ff',s:ri(2,4)});});ZSP=.35;d.kd=dayKey();d.ki=ZEM.indexOf(L[i]);N1('zelk');await say(`Želva zpomalila. Jste ${L[i][3]}!`);if((G.badge||0)<3&&!d.k3){d.k3=1;await say('Na Ohnivé souostroví zatím nechce. Prý až budeš mít tři odznaky, tam jsou větší vlny.');}save();}
/* ---------- domek z mušle ---------- */
ROOMS.musle={grid:['#################','#################','#################','###...........###','###...........###','###...........###','###...........###','####.........####','########.########','########D########'],w:17,h:10,exit:[8,9],img:'musle'};RN.musle='DOMEK Z MUŠLE';DOOR.musle=[8,9];
const MUV=[['n:knihovna',3,3,3],['n:kamna',11,3,1],['n:truhla',13,4,1],['n:stolek',3,5,1],['n:kytka',13,6,1],['n:sud',4,7,1]],MUM=new Map();for(const q of MUV)for(let i=0;i<q[3];i++)MUM.set((q[1]+i)+','+q[2],q);
{const f=solid;solid=function(x,y){return f(x,y)||G.map=='musle'&&MUM.has(x+','+y);};}
function muKresli(L,cx,cy){L.push({y:-9e3,d:()=>bytKres('koberec',8.5*T-cx,7*T-cy)});for(const[k,x,y,w]of MUV)L.push({y:(y+1)*T-6,d:()=>bytKres(k.slice(2),(x+w/2)*T-cx,(y+1)*T-3-cy)});}
async function muDovnitr(){await enter('musle',8,8,1);if(!zlD().mu){zlD().mu=1;save();}}
/* poustevník mění každý den něco jiného: [co chce, kolik, co dá, kolik] */
const ZMEN=[['bobule',4,'ether',1],['ball',6,'cball',3],['potion',3,'hyper',2],['jahoda',3,'srdceb',1],['candy',4,'star',1],['bobule',5,'plast',1],['super',4,'tez',3],['cure',2,'kolac',2],['strip',2,'royal',1],['potion',2,'vune',1],['kolac',2,'zub',1],['bobule',3,'noc',3],['ether',1,'v_spd',1],['uball',3,'royal',1],['jahoda',4,'v_hp',1]];
const zlMena=()=>ZMEN[Math.floor(rngOf('mena'+dayKey())()*ZMEN.length)%ZMEN.length];
NPC.push({id:'kvido',map:'musle',x:8,y:4,ch:9,dir:0,talk:async()=>{const d=zlD(),q=zlMena(),A=ITEMS[q[0]].n,Z=ITEMS[q[2]].n;if(!d.kv){d.kv=1;await say('Kvido: Návštěva! Poslední tu byla před osmi lety a byl to racek.');await say('Kvido: Bydlím na želvě. Nájem žádný, sousedi žádní a výhled každý den jiný. Jen poštu mi nosí divně.');}
  if(zlDn('men')){await say(VR('Kvido: Dneska máme vyměněno. Zítra budu chtít zase něco jiného, já se znám.','Kvido: Když želva kýchne, drž se nábytku. To jen tak na okraj.','Kvido: Zkus zazvonit na mušle. Má je ráda. A když ji pak pohladíš, tak teprve uvidíš.'));return;}
  await say(`Kvido: Dneska mám chuť na výměnu. Sháním ${q[1]}× ${A}. Dal bych za to ${q[3]}× ${Z}.`);if((G.bag[q[0]]||0)<q[1]){await say(`Kvido: Máš jen ${G.bag[q[0]]||0}. Do půlnoci tu na tebe počkám. Stejně nemám kam jít.`);return;}
  if(!await yes(`Vyměnit ${q[1]}× ${A} za ${q[3]}× ${Z}?`)){await say('Kvido: Tak nic. Zeptám se racka.');return;}jednou('zl_men');give(q[0],-q[1]);await rew([[q[2],q[3]]]);d.me=(d.me||0)+1;await say(VR('Kvido: Obchod roku! Tedy, jediný letos.','Kvido: Potěšení na mé straně. Na tvé je to zboží.'));save();}});
/* ---------- A na věci ---------- */
{const f=interact;interact=async function(){const x=G.x+DX[G.dir],y=G.y+DY[G.dir];if(zlNa(x,y))return zlNahoru();
 if(G.map=='zelva'){if(G.y==9&&G.dir==0&&G.x>=10&&G.x<=15)return zlHlad();const q=ZVM.get(x+','+y);if(q){switch(q[4]){case'ohen':return zlCaj();case'sit':return zlSit();case'hnizd':return zlHnizdo();case'zvon':return zlZvon();case'kormid':return zlKorm();case'lahev':return zlLahev();case'lampa':await say('Lucerna na želvě. Rybáři si ji pletou s majákem a pak se diví, že maják odplaval.');return;case'mus':if(x==10&&y==6)return muDovnitr();await say('Domek z obří mušle. Když k ní přiložíš ucho, slyšíš, jak si někdo vaří polévku.');return;}}
  if(cell(x,y)=='#'&&!npcAt(x,y)){await say(y>=9?'Pod tebou se vlní moře a pod mořem pádluje ploutev velká jako stodola.':VR('Mezi kameny roste mech. Želva ho prý nosí od mládí.','Stromky na krunýři voní po soli.'));return;}}
 if(G.map=='musle'){const q=!npcAt(x,y)&&MUM.get(x+','+y);if(q){await say({'n:knihovna':'Knihy o želvách. Všechny jsou hodně tlusté a dějou se v nich věci velmi pomalu.','n:kamna':'Kamínka. Komín vede ven špičkou mušle.','n:truhla':'Kvidova truhla. Na víku stojí: Nesahat, i když se želva nakloní.','n:stolek':'Na stolku leží deník. Poslední zápis: Dnes nic. Krása.','n:kytka':'Kytka. Zalévá se sama, vždycky když je vlna.','n:sud':'Sud s mořskou vodou. Kvido jí říká domácí mazlíček.'}[q[0]]);return;}}
 return f.apply(this,arguments);};}
/* ---------- kdo poradí, kde želva je ---------- */
const zlRada=async(n)=>{const q=zlKde();await say(VR(`${n}: Viděl jsi tu želvu? Je velká jako ostrov! Dneska plave ${q[3]}.`,`${n}: Želva? Dneska je ${q[3]}. Zítra bude zase jinde, ta nikde dlouho nevydrží.`));await say(umi(2)?`${n}: Doplav k ní na Milmonovi a zmáčkni A. Nahoře se prý vaří čaj.`:G.season==3?`${n}: Moře je zamrzlé, dojdeš k ní pěšky. Kolem ní led praská, ale ji to neštve.`:`${n}: Bez Plavby se k ní nedostaneš. Umí ji Milmoni s druhým odznakem.`);};
NPC.push({id:'tonka',map:'w1',x:44,y:32,ch:23,dir:0,talk:()=>zlRada('Tonka')},{id:'vojta',map:'w3',x:20,y:54,ch:12,dir:0,talk:()=>zlRada('Vojta')});
