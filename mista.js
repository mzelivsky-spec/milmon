'use strict';
/* MILMON 5.3: kdo kde žije. Každá louka má svou malou partu, další Milmoni přibývají cestou a s odznaky. */
Object.assign(WT,{
 /* údolí */
 r1:[{Plumfinch:3,Capybo:3,Larvini:1.6,Snaplet:1.2,Shibble:.22},2,4],
 r2:[{Sloppy:2.4,Sporelet:2.2,Cuppin:1.4,Bulblit:1},5,8],
 r2b:[{Mantikid:2,Nebulap:2,Cubrawl:1.4,Beamlet:.8},9,12],
 f0:[{Polypup:2.4,Tentapop:1.2,Milfin:.5},7,13],
 /* Hromová pláň */
 plain:[{Voltasp:2,Puffolt:1.8,Voltpup:1.4,Zaplet:1.3,Gramolin:.9},12,15],
 pl2:[{Pebblit:2,Ticklet:1.8,Rollin:1.3,Daggit:1.2},13,16],
 pl3:[{Nimbo:2,Thornbeetle:1.8,Toastik:1,Milbud:.6},14,17],
 /* Cesta 2 a pobřeží */
 r3:[{Silkit:1.8,Fumeling:1.6,Jinglet:1.4,Claymite:1.1,Utopling:1},17,19],
 r32:[{Lunik:2,Larvapour:1.5,Miralet:1.4,Nymphlit:1.1,Pantofel:.6},18,20],
 r33:[{Cactini:1.8,Shishling:1.8,Balloonie:1.4,Nigirin:.7,Shibble:.25},19,22],
 f1:[{Tentapop:2,Shishling:1.2,Nigirin:1.2,Krilling:.9,Milfin:.8},17,24],
 cave:[{Cragling:2,Orbitron:1.6,Claymite:1.4,Wickling:1,Truhlin:.35},22,26],
 fc:[{Sloppy:1.4,Krilling:1.2,Tentapop:1.1,Polypup:1},22,27],
 /* Cesta 3 a Hvězdov */
 r4:[{Nappling:1.7,Maskling:1.4,Cogwisp:1.3,Orbitron:1.1,Muffink:.5},27,29],
 r42:[{Flurriball:1.8,Foldle:1.3,Daggit:1.2,Ticklet:1,Polybit:.6},28,31],
 r43:[{Glacub:1.8,Pagelet:1.3,Cauldrimp:1.2,Lunik:1.1,Nordlit:.7},28,31],
 hv:[{Beamlet:1.7,Nebulap:1.6,Foldeye:1.2,Maskling:1,Cosmite:.45},30,33],
 so:[{Wickling:1.6,Mornie:1.5,Fumeling:1,Chroni:.35,Runite:.12},31,34],
 f2:[{Tentapop:1.4,Milfin:1.2,Glimshell:1.05,Polypup:1,Tideling:.1},26,32],
 /* ostrovy */
 k1:[{Cactini:1.8,Balloonie:1.3,Cubrawl:1.2,Shishling:1},36,40],
 k2:[{Larvini:2,Milbud:1.4,Snaplet:1.2,Sproutlet:.6,Sheetle:.5},38,42],
 k22:[{Mantikid:1.6,Bulblit:1.5,Silkit:1.4,Nymphlit:1.2,Finlet:.5},39,43],
 f3:[{Milfin:1.4,Tentapop:1.2,Glimshell:1,Finlet:.8,Tideling:.22},38,48],
 k3:[{Cratlet:1.8,Milscorch:1.5,Cauldrimp:1.2,Toastik:1,Embit:.5},43,46],
 k32:[{Larvapour:1.6,Pebblit:1.5,Cragling:1.2,Cindrake:.8,Solkit:.1},44,48],
 krater:[{Cindrake:1.6,Cratlet:1.5,Embit:.7,Solkit:.22,Runite:.18},46,51],
 k4:[{Zaplet:1.6,Puffolt:1.6,Voltpup:1.3,Polybit:1.2,Cosmite:.3},48,52],
 k42:[{Jinglet:1.6,Nimbo:1.5,Gramolin:1.3,Cogwisp:1,Chroni:.3},50,54],
 /* Říše ztracených věcí: level podle týmu */
 s1:[{Pantofel:2.2,Sheetle:1.7,Mornie:1.1,Wickling:.9},14,18],
 s2:[{Cuppin:1.8,Toastik:1.7,Muffink:1.7,Utopling:1.5},14,18],
 s3:[{Pagelet:2,Foldle:1.8,Foldeye:1.2,Miralet:1.1,Nappling:1},14,18],
 s4:[{Rollin:2,Daggit:1.3,Jinglet:1,Truhlin:.8},14,18]});
Object.assign(HAB,{r1:'jih Cesty 1',r2:'střed Cesty 1',r2b:'palouk u Hvozdína',f0:'voda v údolí',plain:'západ Hromové pláně',pl2:'sever Hromové pláně',pl3:'jezírko na Hromové pláni',r3:'západ Cesty 2',r32:'střed Cesty 2',r33:'Cesta 2 u moře',f1:'moře u Perlova',cave:'Křišťálová jeskyně',fc:'jeskynní jezírko',r4:'jih Cesty 3',r42:'východ Cesty 3',r43:'horské louky',hv:'louky u Hvězdova',so:'Chrámová soutěska',f2:'horská jezera',k1:'Korálov',k2:'hlubina Lianova',k22:'Lianov u vody',f3:'moře u ostrovů',k3:'úpatí sopky',k32:'svah sopky',krater:'kráter sopky',k4:'sever Hromova',k42:'jih Hromova'});
/* kolik odznaků je potřeba, než se tam dá dojít */
const TIER={r1:0,r2:0,r2b:0,f0:0,plain:0,pl2:0,pl3:0,r3:1,r32:1,r33:1,f1:1,s1:1,s2:1,s3:1,s4:1,cave:2,fc:2,r4:2,r42:2,r43:2,hv:2,so:2,f2:2,k1:3,k2:3,k22:3,f3:3,k3:4,k32:4,krater:4,k4:5,k42:5};
/* louky na mapách: klíč a obdélník x0,y0,x1,y1 (první, co sedí, platí) */
const LOUKY={world:[['plain',36,0,46,31],['pl2',47,0,61,15],['pl3',47,16,61,40],['r1',0,35,35,65],['r2',0,29,35,34],['r2b',0,0,35,28]],
 w1:[['r3',0,0,12,32],['r32',13,0,26,32],['r33',27,0,65,53]],w2:[['r4',0,38,27,53],['r42',28,38,55,53],['so',48,20,55,30],['hv',18,16,46,25],['r43',0,24,47,37]],
 w3:[['k2',0,0,18,31],['k22',19,0,38,31],['k1',0,32,38,59],['k3',39,0,60,31],['k32',61,0,75,31],['k4',39,32,75,46],['k42',39,47,75,59]]};
function misto(){if(G.map=='cave'||G.map=='krater')return G.map;if(G.map=='sen')return G.y>=17?(G.x<=12?'s1':'s2'):G.x<=16?'s3':'s4';const q=(LOUKY[G.map]||[]).find(a=>G.x>=a[1]&&G.x<=a[3]&&G.y>=a[2]&&G.y<=a[4]);return q?q[0]:null;}
/* ---------- kdo už se dá potkat ---------- */
const DOMA=(()=>{const o={};for(const k in WT)for(const n in WT[k][0]){const i=ID[n];o[i]=Math.min(o[i]==null?9:o[i],TIER[k]);}return o;})(),tierOf=id=>{const t=DOMA[baseOf(id)];return t==null?9:t;},znamy=(id,o)=>tierOf(id)<=(G.badge||0)+(o||0);
const MKEYS=k=>Object.keys(WT[k][0]).sort((a,b)=>WT[k][0][b]-WT[k][0][a]).map(n=>ID[n]),rodina=id=>{while(id!=null){if(G.got[id])return true;const e=SPR[id].ev;id=e?e[1]:null;}return false;},mistoN=k=>MKEYS(k).filter(rodina).length;
SWM.push(['Mornie','so'],['Miralet','r32'],['Voltpup','plain'],['Utopling','r3'],['Cauldrimp','r43'],['Nymphlit','r32'],['Cogwisp','r4'],['Foldeye','hv'],['Polybit','k4'],['Shibble','r1'],['Zaplet','plain'],['Cubrawl','r2b'],['Lunik','r32'],['Ticklet','pl2'],['Nebulap','r2b'],['Orbitron','cave'],['Bulblit','r2'],['Mantikid','r2b'],['Fumeling','r3'],['Cosmite','hv'],['Glacub','r43'],['Silkit','r3'],['Jinglet','r3'],['Puffolt','plain'],['Larvini','r1'],['Wickling','cave'],['Nappling','r4'],['Cragling','cave'],['Larvapour','r32'],['Voltasp','plain'],['Cindrake','k32'],['Tentapop','f1'],['Pebblit','pl2'],['Cactini','r33'],['Sporelet','r2'],['Sproutlet','k2'],['Embit','k3'],['Finlet','f3']);
/* Den divností: jen tři uprchlíci na den, pro oba hráče stejní, když jsou stejně daleko */
function divni(d){d=d||today();const L=[],o=[],rn=rngOf('div'+d.getFullYear()+'-'+d.getMonth()+'-'+d.getDate());for(let i=108;i<145;i++)if(!evoFrom(i)&&znamy(i,1))L.push(i);while(L.length&&o.length<3)o.push(L.splice(Math.floor(rn()*L.length),1)[0]);return o;}
/* ---------- cedule louky: siluety těch, které ještě nemáš ---------- */
const SILC=new Map();function silu(id,s,c){const k=id+'@'+Math.round(s*999)+c;let q=SILC.get(k);if(q)return q;const a=smallCv(id,false,0,s);q=document.createElement('canvas');q.width=a.width;q.height=a.height;const x=q.getContext('2d');x.drawImage(a,0,0);x.globalCompositeOperation='source-in';x.fillStyle=c;x.fillRect(0,0,q.width,q.height);if(SILC.size>60)SILC.clear();SILC.set(k,q);return q;}
function drawKdo(k,x,y,st,c){MKEYS(k).forEach((id,i)=>{const M=META.mons[id],s=Math.min(st*.86/M[0],30/M[1]),X=x+i*st+st/2;if(rodina(id))drawSmall(id,X,y,s,{});else{const q=silu(id,s,c||'#3a2a20'),w=q.width/KS,h=q.height/KS;g.drawImage(q,X-w/2,y-h+4/KS,w,h);}});}
let MISK=null;function popK(k,Y){const n=MKEYS(k).length,w=n*36+58;r(24,Y+30,6,12,'#704828');r(w-20,Y+30,6,12,'#704828');rr(10,Y+38,w+8,42,'#4c3020');rr(12,Y+40,w+4,38,'#e8cc98');r(16,Y+42,w-4,2,'#f8e8c0');drawKdo(k,16,Y+75,36,'#6a5038');txt(mistoN(k)+'/'+n,w+8,Y+50,mistoN(k)>=n?'#2c8048':'#704828',{al:'right',sh:'#fff0c8'});}
/* cedule vyjede, když vejdeš na louku, kde ti ještě někdo chybí */
function mistoV(){const k=misto();if(!k||!WT[k]||k==MISK)return;MISK=k;const o=G.f.ms=G.f.ms||{},nv=!o[k];o[k]=1;if(nv||mistoN(k)<MKEYS(k).length){popup={n:HAB[k].toUpperCase(),t:0,k};if(nv)AU.sfx('see');}}
/* ---------- START → Kdo kde žije ---------- */
async function mistaScr(){const L=Object.keys(TIER).filter(k=>WT[k]);let i=0;for(;;){const o=G.f.ms||{},zn=L.filter(k=>o[k]).length;i=await choose(L,{i,rows:5,draw:(q,u)=>{bgNight();head('Kdo kde žije',`${zn} z ${L.length} míst`);for(let n=0;n<u.rows;n++){const k=L[u.top+n];if(!k)break;const y=36+n*55,on=u.top+n==q,ok=o[k],N=MKEYS(k).length,m=ok?mistoN(k):0;rr(12,y,456,51,on?'#f8d060':'#1a2038');rr(14,y+2,452,47,ok?(m>=N?'#4c7848':'#44608c'):'#2c3450');txt(ok?HAB[k][0].toUpperCase()+HAB[k].slice(1):'Neznámé místo',24,y+6,ok?'#fff':'#8890b0',{sh:'#1a2038'});if(ok){small(`${k[0]=='s'&&k.length==2&&k!='so'?'level podle tebe':'level '+WT[k][1]+' až '+WT[k][2]}`,24,y+29,'#c8d4f0');drawKdo(k,262,y+44,32,'#141a30');txt(m+'/'+N,456,y+16,m>=N?'#a8f0b0':'#f8e890',{al:'right',sh:'#1a2038'});}else small(TIER[k]>(G.badge||0)?`nejdřív bude potřeba ${TIER[k]}. odznak`:k[0]=='f'?'sem se dostaneš jen s udicí':'dá se tam dojít už teď',24,y+29,'#8890b0');}}});if(i<0)return;const k=L[i],o2=G.f.ms||{};AU.sfx('ok');if(!o2[k]){await say(TIER[k]>(G.badge||0)?'Tam ses ještě nedostal. Nejdřív další odznak!':k[0]=='f'?'Tady ještě někdo čeká pod hladinou. Vem si udici!':'Tady ještě někdo čeká na objevení. Běž se podívat!');continue;}await say(MKEYS(k).map(id=>rodina(id)?SP[id].n:'???').join(', ')+'.');}}
/* ---------- Mia: za každý odznak jeden ze tří ---------- */
const MIA=[[57,45,54],[63,66,51],[15,18,21],[30,72,69],[0,3,6],[75,78,100],[33,37,41]];
const miaDone=i=>{const o=G.f.gift||{};return !!(G.f.mia||{})[i]||MIA[i].some(k=>o[k]);};
async function gift(){if(!G.party.length){await say('Mia: Ahoj! Nejdřív si vyber parťáka u stolu. Pak ti ukážu, koho jsme objevili!');return;}
 const b=G.badge||0,i=MIA.findIndex((q,n)=>n<=b&&!miaDone(n));
 if(i<0){const n=MIA.findIndex((q,n)=>!miaDone(n)),d=dayKey();
  if(G.f.miad!=d&&!G.bag.star&&[...G.party,...G.box].some(m=>SP[m.id].ev)){G.f.miad=d;give('star',1);AU.sfx('item');await say('Mia: Došly ti hvězdné bonbony? Jeden denně ti dát smím. Víc ne, jinak by na tebe na loukách nikdo nezbyl.');save();return;}
  await say(n<0?'Mia: Všechny odznaky a všichni moji svěřenci v dobrých rukách. Teď už se učím já od tebe.':`Mia: Další trojici ti ukážu, až budeš mít ${n}. odznak. Do té doby koukej do trávy, každá louka má svou vlastní partu.`);return;}
 await say(i?`Mia: ${i==1?'První odznak':i+'. odznak'}! Slib je slib, zase si můžeš vybrat jednoho ze tří.`:'Mia: Tihle tři se u nás zabydleli v laboratoři. Jednoho ti dám na cestu. Vybírej dobře, další přijde na řadu až za odznak!');
 if(i==6)await say('Mia: A tentokrát to nejsou jen tak ledajací. Profesorka se kvůli nim celou noc bála zhasnout.');
 let c=0;for(;;){show('Kterého si chceš prohlédnout?');const T=MIA[i],j=await choose(T.map(k=>({t:SP[k].n,r:G.got[k]?'máš':SP[k].lg?'Legenda':TYPES[SP[k].t[0]].n})).concat(['Rozmyslím si to']),{x:222,y:60,w:250,i:c});ui.msg=null;if(j<0||j==T.length){await say('Mia: Jasně, nikam nespěchají. Dva z nich právě spí a třetí to předstírá.');return;}
  c=j;const id=T[j];if(!await reveal(id,`Chceš si vzít Milmona ${SP[id].n}?`))continue;
  (G.f.mia=G.f.mia||{})[i]=1;const lv=clamp(lv3()-5,5,Math.max(5,(SP[id].ev?SP[id].ev[0]:60)-1)),m=mk(id,lv);AU.sfx('item');const vt=place(m);give('star',1);
  await say(`Získal jsi Milmona ${SP[id].n} a k němu 1× Hvězdný bonbon!`);if(!vt)await say('Tým je plný, čeká na tebe v boxu v Milmoncentru.');await say('Mia: A ty zbylé dva jednou potkáš venku. Kde, to na tebe nepovím!');save();return;}}
/* uvítání verze 5.5: kdo viděl 5.4, ví o Cragshellovi z geody */
async function gift55(){const v=G.f.p54;G.f.p54=G.f.p55=1;AU.sfx('see');if(v)await say('Jasana: Cragshell už v geodě nebydlí, prý tam měl vysoký nájem. Místo ní si pořídil kamenné brnění. Sluší mu to!');else await say('Jasana: Konečně vím, kam Craglingové mizí! Na levelu 18 jim naroste kamenné brnění a říkají si Cragshell. Z něj je pak na levelu 36 Gemwyrm.');await say('Jasana: Celá rodina se nechala nově vyfotit. Žijí v Křišťálové jeskyni a na svahu sopky.');save();}
/* uvítání verze 5.8: sváteční evoluce a střed kola */
async function gift60(){G.f.p60=1;AU.sfx('see');await say('Jasana: Tři nové rodiny! A tyhle si prosím vymyslel sám velký mistr. Já jsem jen ořezala tužky.');await say('Jasana: Mornie svítí lucernou v Chrámové soutěsce. Miralet kouzlí na Cestě 2 a Voltpup boxuje se vzduchem na Hromové pláni.');await say('Jasana: Mornie se vyvíjí na levelu 22 a 44, ti dva na 20 a 42. A Voltastrike má čtyři ruce. Na nohy se ho neptej.');save();}
async function gift58(){G.f.p58=1;AU.sfx('see');await say('Jasana: Sváteční Milmoni vyrostli! Snowmil, Pumpkeer i Bunnegg se teď vyvíjejí na levelu 24 a 44.');await say('Jasana: Kdo už má Snowmila doma, ať ho vezme na trénink. I ten třpytivý si svoje barvy nechá.');await say('Jasana: A v souboji teď všichni stojí hezky uprostřed kola. Stačilo je tam postavit podle břicha, a ne podle ocasu.');save();}
/* uvítání verze 5.7: šnek a čert */
async function gift57(){G.f.p57=1;AU.sfx('see');await say('Jasana: Na Cestě 2 se objevil šnek, co si na zádech nosí utopence. Ne, neochutnávej. Je na nich docela závislý.');await say('Jasana: A na horských loukách prý v kotli bydlí čertík. Je hodný, jen u něj všechno voní po chlebu a trochu po síře.');await say('Jasana: Oba mají tři podoby a vyvíjejí se na levelu 20 a 42. Šnek na poslední z nich dorazí o něco později.');save();}
/* uvítání verze 5.6: šest nových rodin */
async function gift56(){G.f.p56=1;AU.sfx('see');await say('Jasana: Šest nových rodin! Přišly přes noc a všechny naráz. Papír do tiskárny mi došel u čtvrté.');await say('Jasana: Cogwisp je plamínek s převodovkou, z Nymphlita jednou bude opálová vážka a Krilling si svítí na cestu sám. Hned na Cestu 2 a k moři u Perlova!');await say('Jasana: Foldeye se složí z papíru, Polybit z kostek a Glimshell ze skla. Na toho posledního prosím nesahej mastnýma rukama.');await say('Jasana: Kdo z nich kde bydlí, najdeš na stránce Kdo kde žije. A na levelu 52 si vezmi sluneční brýle!');save();}
/* uvítání verze 5.3 */
async function gift53(){G.f.p53=1;AU.sfx('see');await say('Jasana: Milmoni se konečně usadili! Už neběhají všude všichni. Každá louka má jen pár druhů a na některé si musíš dojít.');await say('Jasana: Když vejdeš do trávy, vyjede cedule. Koho ještě nemáš, ten je na ní jen jako stín. A v nabídce START je nová stránka Kdo kde žije.');await say('Jasana: Kdo už je tvůj, ten samozřejmě zůstává. A změřila jsem je všechny znovu! Poslední podoby jsou teď opravdu největší. Dveře do laboratoře to nepřežily.');await rew([['uball',10],['vune',2]],'Na cestu dostáváš: ');save();}
IKO['Kdo kde žije']=(x,y)=>{rr(x,y+1,16,14,'#3c6c34');rr(x+1,y+2,14,12,'#8cc868');for(const[a,b]of[[3,12],[6,13],[11,13],[13,11]]){r(x+a,y+b-4,1,4,'#3c8038');r(x+a+1,y+b-3,1,3,'#58a848');}dsk(x+8.5,y+6.5,3.4,'#c03040');dsk(x+8.5,y+6.5,1.4,'#ffffff');};
