'use strict';
/* MILMON 6.9: nové věci do batohu podle Milanových obrázků. Ikony dělá itemy69.py (items.png od indexu 80). */
const SVPO='FWLEIAKDGSHMPCOBTN';
for(const[k,p]of Object.entries({kyselina:2900,roj:3400,pretoc:4200,kopyto:2400}))ITEMS['sv_'+k]={n:'Svitek: '+MV[k].n,d:`Naučí útok ${MV[k].n} (${TYPES[MV[k].t].n}, síla ${MV[k].p}). Vydrží napořád.`,p,tm:k,key:1};
for(const k in ITEMS)if(ITEMS[k].tm)ITIX[k]=80+SVPO.indexOf(MV[ITEMS[k].tm].t);
Object.assign(ITEMS,{
 tycinka:{n:'Proteinová tyčinka',d:'V souboji zvedne útok i obranu a doplní 40 HP. Schváleno fitkem Desáté koleno. Nohy neprocvičí.',p:320,bst:['atk','def'],b1:1},
 cinka:{n:'Činka',d:'Drží Milmon: útoky nablízko jsou o čtvrtinu silnější, ale o pětinu zpomalí. Zvedá se rukama, ne nohama.',p:3000,held:1},
 kachna:{n:'Pískací kachna',d:'Hoď ji divokému Milmonovi: tři kola na tebe nezaútočí a půjde líp chytit. Kvák.',p:260,bt:'kachna'},
 termoska:{n:'Termoska s čajem',d:'Drží Milmon: nikdy neusne. Hypnóza, uspávanky ani nudné proslovy na něj neplatí.',p:900,held:1},
 destnik:{n:'Deštník',d:'Drží Milmon: rány od Vody, Ledu a Větru bolí o čtvrtinu míň. V metru se zapomíná nejčastěji.',p:1800,held:1},
 kompas:{n:'Kompas',d:'Ukáže směr k nejbližšímu schovanému místu v kraji, které jsi ještě nenašel.',p:0,use:'kompas'},
 mapa2:{n:'Mapa pokladu',d:'Přečti ji venku a někde v kraji se objeví červený kříž. Pod ním je poklad.',p:900,use:'mapa2'},
 kost:{n:'Zlatá kost',d:'Jen pro Tayu a Kimi. Celou je uzdraví a pouto poskočí o dvě srdíčka. Pantofle zůstanou v bezpečí.',p:0,hp:999,cure2:1,bo:80,psi:1},
 pistalka:{n:'Dřevěná píšťalka',d:'Pískni v trávě nebo v jeskyni a hned někdo přiběhne. Vydrží napořád, jen je potřeba se nadechnout.',p:0,use:'pistalka'},
 budik:{n:'Budík',d:'Zazvoní a všechny omdlelé v týmu probudí s třetinou HP. Nikdo ti za to nepoděkuje.',p:1300,team:1},
 listekz:{n:'Zlatý lístek',d:'Použij ho v Koloseu: za celou jednu sérii dostaneš dvojnásob žetonů.',p:0,key:1,cnt:1},
 klubko:{n:'Klubíčko',d:'Hoď ho soupeři pod nohy. Zamotá se a prudce zpomalí. Babička ho prosí zpátky.',p:240,bst:['spd'],b1:1}});
'tycinka cinka kachna termoska destnik kompas mapa2 kost pistalka budik listekz klubko'.split(' ').forEach((k,i)=>ITIX[k]=100+i);
/* ---------- použití ---------- */
const hodIt=async k=>{AU.sfx('thr');await anim(420,t=>{B.hoz=[k,70+(FX0[0]-90)*t,200+(FX0[1]-214)*t-Math.sin(t*Math.PI)*70];});B.hoz=null;};
const applyItem69=applyItem;applyItem=async function(k,m,inB){
 if(k=='tycinka'){AU.sfx('heal');for(let i=0;i<10;i++)part({x:pos('me')[0]-40+R()*80,y:pos('me')[1]-R()*60,vy:-1.2,l:34,c:i%2?'#c87840':'#ffe890',star:1,s:5});await tween(m,m.hp+40);await chg('me','atk',1);await chg('me','def',1);return;}
 if(k=='klubko'){await hodIt(k);AU.sfx('hit');await chg('foe','spd',-2);await say(VR(`${who('foe')} se zamotal do klubka. Vypadá spokojeně.`,`${who('foe')} se zamotal. Nejdřív bojoval, teď si hraje.`));return;}
 if(k=='kachna'){await hodIt(k);AU.sfx('stat');B.kach=3;for(let i=0;i<8;i++)part({x:FX0[0]-30+R()*60,y:FX0[1]-40-R()*40,vy:-1,l:40,c:'#ffe040',star:1,s:6});await say(`Kvák! ${who('foe')} na ni zírá a na útok úplně zapomněl.`);return;}
 if(k=='budik'){const L=G.party.filter(q=>q.hp<=0);AU.sfx('sup');if(mode=='battle')shk(6,500);for(const q of L){q.hp=Math.max(1,Math.round(stats(q).hp/3));q.st=null;}await say(`Crrr! ${L.map(nm).join(', ')}: vstávat! Každý má třetinu HP a velmi špatnou náladu.`);return;}
 return applyItem69(k,m,inB);};
const drawAim69=drawAim;drawAim=function(){drawAim69();};
{const f=drawNum;drawNum=function(){if(B&&B.hoz)drawItem(B.hoz[0],B.hoz[1]-13,B.hoz[2]-13,3);return f.apply(this,arguments);};}
const SVS=['na sever','na severovýchod','na východ','na jihovýchod','na jih','na jihozápad','na západ','na severozápad'];
let PISK=0;
const useTool69=useTool;useTool=async function(u,k){
 if(u=='kompas'){const L=TRN.filter(q=>TAJ.includes(q)&&q[1]==G.map&&!pro()[q[0]]);if(!L.length){const n=TAJ.filter(q=>!pro()[q[0]]);await say(n.length?`Střelka se točí dokola. V tomhle kraji už máš všechno, jinde ale čeká ještě ${n.length} míst.`:'Střelka ukazuje na tebe. Našel jsi úplně všechno!');return false;}
  const d=q=>Math.abs(q[2]-G.x)+Math.abs(q[3]-G.y),q=L.sort((a,b)=>d(a)-d(b))[0],a=Math.atan2(q[2]-G.x,-(q[3]-G.y)),s=SVS[((Math.round(a/(Math.PI/4))%8)+8)%8],n=d(q);AU.sfx('stat');await say(n<=3?'Střelka se třese. Je to hned vedle!':`Střelka ukazuje ${s}. ${n<12?'Už je to kousek.':n<30?'Pár minut chůze.':'Je to daleko.'} (${L.length} ${L.length==1?'místo':L.length<5?'místa':'míst'} v tomhle kraji)`);return false;}
 if(u=='pistalka'){if(!'g'.includes(cell(G.x,G.y))&&!['cave','stola','krater'].includes(G.map)){await say('Pískl jsi. Otočil se jen jeden pes. Zkus to v trávě nebo v jeskyni.');return false;}if(!G.party.some(m=>m.hp>0)){await say('Tvůj tým odpočívá. Teď radši nepískat.');return false;}if(G.f.pis!=null&&G.steps-G.f.pis<12&&G.steps>=G.f.pis){await say('Ještě se vydýchej. Pár kroků to spraví.');return false;}G.f.pis=G.steps;PISK=1;return true;}
 if(u=='mapa2'){if(!W()){await say('V téhle místnosti se kopat nebude. Přečti si ji venku.');return false;}if(G.f.pok){await say(`Jeden kříž už na tebe čeká: ${WORLDS[G.f.pok.m].name||'jiný kraj'}. Nejdřív vykopej ten.`);return false;}const c=pokMisto();if(!c){await say('Mapa je vzhůru nohama. Zkus to o kus dál.');return false;}give(k,-1);G.f.pok={m:G.map,x:c[0],y:c[1]};save();AU.sfx('stat');const a=Math.atan2(c[0]-G.x,-(c[1]-G.y));await say(`Na mapě je kříž: ${SVS[((Math.round(a/(Math.PI/4))%8)+8)%8]}, asi ${Math.abs(c[0]-G.x)+Math.abs(c[1]-G.y)} kroků odtud. Hledej červené X!`);return true;}
 return useTool69(u,k);};
/* místo pro poklad: jen tam, kam se dá odsud dojít */
function pokMisto(){const S=new Map([[G.x+','+G.y,0]]),q=[[G.x,G.y]],o=[];while(q.length){const[x,y]=q.shift(),n=S.get(x+','+y),c0=cell(x,y);if(n>=12&&n<=60&&(c0=='.'||c0=='s')&&!npcAt(x,y)&&!itemAt(x,y)&&!spAt(x,y))o.push([x,y]);for(let k=0;k<4;k++){const X=x+DX[k],Y=y+DY[k],i=X+','+Y,c=cell(X,Y);if(S.has(i)||'DLw'.includes(c)||solid(X,Y)||npcAt(X,Y)||GATES.some(t=>t.m==G.map&&t.t(X,Y)&&!t.ok()))continue;S.set(i,n+1);q.push([X,Y]);}}return o.length?o[ri(0,o.length-1)]:null;}
{const n={id:'poklX',dir:0,when:()=>!!G.f.pok,dw:(X,Y)=>{trk('kriz',X+14,Y+T);if((tick+7)%70<12)glint(X+20,Y+8);},talk:async()=>{const p=G.f.pok;AU.sfx('hit');for(let i=0;i<26;i++){const q=cam();part({x:p.x*T-q.cx+4+R()*20,y:p.y*T-q.cy+20,vx:R()*4-2,vy:-2-R()*2.5,g:.18,l:32,c:['#c89858','#e8c890','#8a5c34'][i%3],s:ri(2,5),shr:1});}await wait(500);G.f.pok=null;N1('pokl');const b=G.badge||0,L=pickW({a:4,b:3,c:3,d:1.4,e:1});await say(VR('Kopeš, kopeš… Cink! Truhla!','Hrabeš jako šiba. A něco tam je!'));AU.sfx('caught');await rew({a:[['candy',5],['strip',2]],b:[['uball',3+b],['kachna',1]],c:[[VR('v_hp','v_atk','v_def','v_mag','v_spd'),1],['kolac',2]],d:[['star',1],['strip',3]],e:[['royal',1],['kost',1]]}[L]);const m=ri(300,700)*(1+b);G.money+=m;await say(`A na dně ještě ${m} mincí. Pirát asi pospíchal.`);save();}};for(const k of['map','x','y'])Object.defineProperty(n,k,{get:()=>G&&G.f&&G.f.pok?G.f.pok[k=='map'?'m':k]:k=='map'?'-':-9});NPC.push(n);}
async function gift69(){G.f.p69=1;AU.sfx('see');await say('Jasana: Všiml sis? Přes noc všude vyrostly nové stromy, kameny a tráva. Každý kraj má svoje!');await say('Jasana: A já jsem uklízela sklad. Tohle všechno je pro tebe.');await rew([['kompas',1],['pistalka',1],['termoska',1]]);await rew([['kachna',3],['klubko',2],['tycinka',2],['mapa2',1],['kost',1]]);await say('Jasana: Kompas hledá schovaná místa, s píšťalkou si v trávě někoho přivoláš a kdo drží termosku, nikdy neusne. Zbytek zjistíš v batohu.');await say('Jasana: A mrkni na START. Je teď přes celou obrazovku a každé roční období mu sluší jinak.');save();}
const idleTick69=idleTick;idleTick=function(){if(!busy&&G&&mode=='world'&&!mv){if(PISK){PISK=0;run(async()=>{AU.sfx('caught');await say('Fíí!',{auto:1});const m=wild();await battle([m],G.map=='cave'||G.map=='krater'||G.map=='stola'?{intro:`Ze tmy přiběhl ${nm(m)}!`}:{intro:`Na zapískání přiběhl ${nm(m)}!`});});return;}
  if(!G.f.p69&&G.f.bat&&tick%45==30&&G.party.length&&G.f.rival){run(gift69);return;}
  if(G.f.sp&&G.f.sp.m&&!G.f.sp.ok69){G.f.sp.ok69=1;for(const m in G.f.sp.m)G.f.sp.m[m]=G.f.sp.m[m].filter(k=>!(PRS[m]&&PRS[m].has(k)));}}idleTick69();};
TROF.push(['pokl','Pirát','Vykopej 5 pokladů podle mapy.',()=>[NC('pokl'),5],[['listekz',1],['mapa2',2]]]);
GUIDE.push(['Nové věci',['Pískací kachna: divoký na tebe tři kola nezaútočí. Klubíčko soupeře zpomalí, tyčinka tě posílí.','Termoska: kdo ji drží, neusne. Deštník tlumí Vodu, Led a Vítr. Činka přidá sílu a ubere rychlost.','Kompas ukazuje schovaná místa, Mapa pokladu udělá v kraji kříž, píšťalka v trávě někoho přivolá.','START je celá obrazovka. Nahoře je tvoje karta, dole dlaždice. Červené číslo znamená, že tam něco čeká.','Zlatá kost je jen pro Tayu a Kimi, Zlatý lístek zdvojnásobí žetony v Koloseu.']]);
