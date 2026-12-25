'use strict';
/* MILMON 6.7: každý odznak naučí Milmony schopnost do terénu a otevře další cestu. Obrázky dělá teren67.py. */

const trk=(k,x,y,a)=>{const q=TRK[k];if(!q||!IMG.teren)return;if(a!=null){g.save();g.globalAlpha=a;}g.drawImage(IMG.teren,q[0],q[1],q[2],q[3],Math.round(x-q[2]/2),Math.round(y-q[3]),q[2],q[3]);if(a!=null)g.restore();};
const ABIL=[
 {n:'Kácení',t:'LBKD',d:'Rozseká trní a suché stromy.',c:'#58b848',m:'Rozsekni to'},
 {n:'Plavba',t:'WI',d:'Svezeš se na Milmonovi po vodě. Stoupni si k vodě a zmáčkni A.',c:'#48a0f0',m:'Plaveme'},
 {n:'Světlo',t:'HFEO',d:'Rozsvítí temné štoly.',c:'#ffe070',m:'Posviť'},
 {n:'Síla',t:'CGKD',d:'Odvalí balvany a rozbije popraskané skály.',c:'#d89858',m:'Do toho'},
 {n:'Chůze po lávě',t:'FG',d:'Láva pod nohama ztuhne. Po lávovém jezeře tě Milmon převeze.',c:'#ff7838',m:'Jdeme přes'},
 {n:'Proud',t:'EKT',d:'Nahodí staré stroje, páky a poklopy.',c:'#ffd840',m:'Pusť to tam'}];
const BADG=['Odznakem sezón','Odznakem přílivu','Odznakem hvězd','Odznakem pralesa','Odznakem žáru','Odznakem bouře'];
const umi=n=>(G.badge||0)>=n&&G.party.some(m=>m.hp>0);
/* kdo to udělá: nejdřív ten, komu to sedí typem, jinak první zdravý */
const kdoTo=n=>{const l=G.party.filter(m=>m.hp>0);return l.find(m=>tOf(m).some(t=>ABIL[n-1].t.includes(t)))||l[0];};
const zvl=(n,m)=>!tOf(m).some(t=>ABIL[n-1].t.includes(t));
/* krátký pruh přes obrazovku s Milmonem */
async function pruhM(n,m){const A=ABIL[n-1],ps=SCR,pm=mode;let t=0;mode='show';SCR=()=>{drawWorld();const o=t<.2?eOut(t/.2):t>.82?1-(t-.82)/.18:1,h=92*o,y=150-h/2;r(0,y,480,h,'#140e24');r(0,y+3,480,Math.max(0,h-6),A.c);for(let i=0;i<22;i++){const X=(((i*97-tick*19)%620)+620)%620-70;r(X,y+5+(i*31)%Math.max(1,h-12),70,2,'rgba(255,255,255,.45)');}if(h>30){g.save();g.beginPath();g.rect(0,y+3,480,h-6);g.clip();const X=t<.25?560-eOut(t/.25)*420:t>.78?140-(t-.78)*1500:140;drawMon(m.id,X,206,{sh:SH(m)});g.restore();}if(h>30){const q=g.createLinearGradient(230,0,480,0);q.addColorStop(0,'rgba(20,10,36,0)');q.addColorStop(.35,'rgba(20,10,36,.62)');q.addColorStop(1,'rgba(20,10,36,.72)');g.fillStyle=q;g.fillRect(230,y+3,250,h-6);}if(o>.9){txt(A.n,300,132,'#ffffff',{sh:'#2c1430'});small(nm(m),300,154,'#ffffff');}drawParts();};AU.cry(m.id);await anim(980,x=>{t=pressed.b?1:x;});mode=pm;SCR=ps;}
async function pouzij(n){const m=kdoTo(n);await pruhM(n,m);if(zvl(n,m)&&!(G.f.zv=G.f.zv||{})[n]){G.f.zv[n]=1;await say(VR(`${nm(m)} na to není stavěný. Ale prý to viděl v jednom videu.`,`${nm(m)} dělá, že tohle umí odjakživa. Tak mu věříme.`));}return m;}
const hod2=(x,y,c,n,o)=>{const q=cam();for(let i=0;i<n;i++)part(Object.assign({x:x*T-q.cx+4+R()*20,y:y*T-q.cy+2+R()*20,vx:R()*5-2.5,vy:-1-R()*3,g:.14,l:26+R()*14,c:c[i%c.length],s:2+R()*2},o||{}));};
/* ---------- překážky a poklady: id, mapa, x, y, druh, odměna ---------- */
const pro=()=>{const f=G.f;if(!f.prk||typeof f.prk!='object')f.prk={};return f.prk;};
const TRN=[
 /* hlavní cesta */
 ['v1','world',58,18,'trn',0,'v'],['v2','world',58,19,'trn',0,'v'],
 ['m1','w3',41,13,'balvan',0,'m'],['m2','w3',41,14,'balvan',0,'m'],
 ['l1','w3',56,27,'lava',0,'l'],['l2','w3',57,27,'lava',0,'l'],['l3','w3',56,28,'lava',0,'l'],['l4','w3',57,28,'lava',0,'l'],
 ['p1','w3',27,43,'paka',0,'p'],
 /* tajná místa: Kvítkov a okolí */
 ['a1','world',46,7,'trn',0,'a'],['a2','world',47,7,'trn',0,'a'],['A','world',46,4,'zlat',[['star',1],['uball',3]]],
 ['b1','world',33,15,'strom'],['B','world',33,14,'truh',[['candy',5]]],
 ['c1','world',10,22,'skala',0,'c'],['c2','world',11,22,'skala',0,'c'],['C','world',14,20,'zlat',[['v_atk',1],['royal',1]]],
 ['D','world',55,27,'ostrov',[['plast',2],['cball',4]]],
 ['E','world',30,60,'kriz',[['mince',1]]],
 ['F','world',7,62,'poklop',[['baterka',1],['star',2]]],
 /* Perlové pobřeží */
 ['G','w1',30,39,'lahev','Třpytí se to, křupe to a nikdo to nehledá: tři kroky od palmy, tam kde písek má kříž. Podepsán kapitán Racek.'],
 ['H','w1',8,42,'palma',[['strip',4],['uball',4]]],
 ['I','w1',61,41,'ostrov',[['v_spd',1],['cball',5]]],
 ['J','w1',21,42,'kriz',[['zub',1],['candy',5]]],
 ['k1','w1',41,4,'trn',0,'k'],['k2','w1',41,5,'trn',0,'k'],['K','w1',38,4,'truh',[['revive',2],['hyper',2]]],
 ['L','w1',36,42,'sud',[['ether',2]]],
 ['M','w1',62,31,'majak',[['prsten',1]]],
 /* Hvězdné hory */
 ['N','w2',7,22,'ostrov',[['v_mag',1],['season',2]]],
 ['O','w2',26,4,'sud',[['star',1]]],
 ['q1','w2',53,14,'skala'],['Q','w2',53,15,'zlat',[['strepm',1],['royal',1]]],
 /* Ohnivé souostroví */
 ['r1','w3',13,6,'trn'],['R','w3',12,5,'zlat',[['xvse',3],['noc',4]]],
 ['S','w3',36,20,'palma',[['v_hp',1],['uball',5]]],
 ['T','w3',36,50,'ostrov',[['v_def',1],['tez',4]]],
 ['U','w3',34,8,'lahev','Milá lahvi, prosím vyřiď mamce, že jsem v pořádku. Jen jsem si sedl na velrybu a ona někam jede. Tvůj strejda.'],
 ['V','w3',2,33,'sud',[['maxp',2]]],
 ['X','krater',11,5,'zlatl',[['srdceb',1],['star',2]]],
 ['Y','w3',44,46,'poklop',[['xvse',2],['mist',1]]],
 ['Z','stola',4,13,'truh',[['revive',3],['kniha',2]]],['Z2','stola',14,6,'truh',[['ulomek',1],['star',1]]]
];
const TAJ=TRN.filter(q=>Array.isArray(q[5])||typeof q[5]=='string'),tajN=()=>TAJ.filter(q=>pro()[q[0]]).length;
const vyr=q=>pro()[q[6]?'g_'+q[6]:q[0]];
const TRTX={trn:['Hustý trn. Rukou se do toho nechce ani tobě.',1],strom:['Suchý strom stojí přesně v cestě. Tváří se, že tu byl první.',1],balvan:['Obrovský balvan. Ani o chlup.',4],skala:['Popraskaná skála. Jedna pořádná rána a je po ní.',4],lava:['Přes cestu teče láva. Boty protestují.',5],paka:['Rozvaděč zlaté síně. Je vypnutý a na dotek studí.',6],poklop:['Kulatý poklop s elektrickým zámkem. Bez proudu se neotevře.',6],majak:['Rozvaděč majáku. Pojistky jsou v pořádku, jen proud nikde.',6]};
async function trMluv(q){const[i,m,x,y,k,od,gr]=q,P=pro(),t=TRTX[k];
 if(t&&!P[i]){if(!umi(t[1])){await say(t[0]);await say((G.badge||0)>=t[1]?'Tvůj tým potřebuje nejdřív odpočinek.':`Tady pomůže ${ABIL[t[1]-1].n}. Naučíš se ji s ${BADG[t[1]-1]}.`);return;}
  const n=t[1],M=await pouzij(n),S=gr?TRN.filter(z=>z[6]==gr):[q];
  if(k=='trn'||k=='strom'){for(const z of S){z.an=1;AU.sfx('hit');hod2(z[2],z[3],k=='trn'?['#6c8c40','#4c6430','#a0b060','#8c6c40']:['#8c6440','#b08858','#5c4028'],16);}await wait(300);}
  else if(k=='skala'){for(const z of S){z.an=1;AU.sfx('dopad');hod2(z[2],z[3],['#9c9ca4','#6c6c78','#c8c8d0'],18);}await anim(360,t=>{shake=3*(1-t);});shake=0;}
  else if(k=='balvan'){AU.sfx('shake');for(const z of S)z.t=0;await anim(900,t=>{for(const z of S)z.t=t;if(R()<.5)hod2(x+DX[G.dir]*t*2,y,['#b8a888','#8c8068'],1);});AU.sfx('dopad');for(const z of S)hod2(z[2]+DX[G.dir]*2.4,z[3]+DY[G.dir]*2.4,['#c8ecff','#6cb8f0','#ffffff'],18);}
  else if(k=='lava'){for(const z of S){z.an=1;AU.sfx('heal');hod2(z[2],z[3],['#e8e8f0','#a8a8b8','#ff9040'],10);await wait(110);}await wait(200);}
  else if(k=='paka'||k=='majak'){q.an=1;AU.sfx('open');hod2(x,y,['#ffe890','#a8f070','#ffffff'],20);await wait(400);AU.sfx('sup');}
  else if(k=='poklop'){q.an=1;AU.sfx('open');hod2(x,y,['#ffe890','#c8d0d8'],14);await wait(400);}
  if(gr)P['g_'+gr]=1;P[i]=1;for(const z of S){delete z.t;if(k!='poklop'&&k!='majak'&&k!='paka')delete z.an;}fol=null;
  if(k=='paka'){G.f.proud=1;await say('Rozvaděčem projel proud. Nad zlatými dveřmi se rozsvítilo všech šest odznaků!');save();return;}
  if(k=='lava'&&!G.f.la1){G.f.la1=1;await say('Pšššš! Láva ztuhla a cesta je volná. Na jezera v kráteru si s Milmonem troufneš taky.');}
  if(k=='majak')await say('Maják se rozzářil! Rybáři na molu mávají čepicemi.');if(k=='poklop')await say('Poklop se odklopil. Dolů vede žebřík a dole se něco leskne.');
  if(Array.isArray(od))await najdi(q);else save();return;}
 if(P[i]){await say(k=='kriz'?'Jáma. Kopal jsi poctivě.':k=='lahev'?od:k=='majak'?'Maják svítí jako o život.':k=='paka'?'Rozvaděč spokojeně vrní.':k=='poklop'?'Dole už nic není. Jen ozvěna a pavouk. Zdraví.':VR('Truhla je prázdná. Zůstal v ní jen dobrý pocit.','Prázdno. Ale hezká truhla.'));return;}
 if(k=='lahev'){AU.sfx('ok');await say('V lahvi je vzkaz:');await say(od);P[i]=1;await tajHotovo();return;}
 if(k=='kriz'){if(!G.party.some(m=>m.hp>0)){await say('V písku je kříž. Chtělo by to někoho s tlapkami.');return;}const M=kdoTo(4);AU.cry(M.id);for(let j=0;j<4;j++){AU.sfx('hit');hod2(x,y,['#e8c888','#c8a060','#fff0c8'],10);await wait(170);}q.an=1;await say(`${nm(M)} hrabe jako o závod. A něco vyhrabal!`);}
 await najdi(q);}
async function najdi(q){pro()[q[0]]=1;AU.sfx('caught');hod2(q[2],q[3]-.4,['#ffe890','#ffffff','#ffd050'],16,{star:1,s:4,g:.03});await wait(260);const l=q[5].filter(z=>z[1]>0);for(const[k,n]of l){give(k,n);AU.sfx('item');await say(`${l.indexOf(l.find(z=>z[0]==k))?'A ještě':'Našel jsi'} ${n}× ${ITEMS[k].n}!`);}await tajHotovo();}
async function tajHotovo(){const n=tajN(),N=TAJ.length;N1('taj');toast('Deník',`Tajná místa: ${n} z ${N}`,G.party[0]?G.party[0].id:25);if(n==N&&!G.f.tajV){G.f.tajV=1;await say('Našel jsi všechna tajná místa! Na mapě už není jediný kout, který by tě neznal.');give('mist',1);give('zrcad',1);AU.sfx('caught');await say('Dostal jsi Mistrovský ball a Třpytivé zrcátko!');}save();}
function trKresli(q,X,Y){const[i,m,x,y,k]=q,dn=pro()[i],cx=X+14,b=Y+T,sw=Math.round(Math.sin(tick*.05+x)*1.2);
 if(k=='trn')trk(q.an?'trn2':'trn',cx,b);else if(k=='strom')trk(q.an?'parez':'strom',cx,b+1);else if(k=='skala')trk(q.an?'sut':'skala',cx,b);
 else if(k=='balvan'){const t=q.t||0,z=1-Math.max(0,t-.75)*3.2;if(z<=0)return;const e=TRK.balvan,D=t*2.4*T;r(X+3+DX[G.dir]*D*(q.t!=null?1:0),b-5+DY[G.dir]*D*(q.t!=null?1:0),22,5,'rgba(20,24,20,.3)');g.save();g.translate(cx+(q.t!=null?DX[G.dir]*D:0),b-e[3]/2+(q.t!=null?DY[G.dir]*D:0)+(1-z)*14);g.rotate((q.t!=null?t*7*(DX[G.dir]||1):0));g.scale(z,z);g.drawImage(IMG.teren,e[0],e[1],e[2],e[3],-e[2]/2,-e[3]/2,e[2],e[3]);g.restore();}
 else if(k=='lava'){if(q.an){r(X,Y,28,28,'#4c4044');for(let j=0;j<5;j++)r(X+2+(j*11)%22,Y+3+(j*7)%20,7,2,'#6c5c5c');}else{const e=TRK.lava;if(IMG.teren)g.drawImage(IMG.teren,e[0],e[1],e[2],e[3],Math.round(X),Math.round(Y),28,28);for(let j=0;j<3;j++){const u=(tick*.02+j*.37+x*.3+y*.6)%1;r(X+3+(j*11)%22,Y+4+(j*9+y*5)%20,5*Math.sin(u*Math.PI),2,'rgba(255,240,150,.7)');}r(X,Y,28,1,'#8c2810');glow(X+14,Y+14,22+Math.sin(tick*.05+x)*2,'255,130,40',.32);if((tick+x*7+y*13)%50==0)part({x:X+R()*28,y:Y+8,vy:-1.1,g:.04,l:24,c:'#ffb040',s:2});}}
 else if(k=='paka'||k=='majak'){r(cx-3,b-16,6,15,'#2c2c34');r(cx-2,b-16,4,14,'#7c808c');trk(dn||q.an?'paka1':'paka0',cx,b-9);if(dn)glow(cx+4,b-26,12,'150,255,120',.5);}
 else if(k=='poklop')trk(dn||q.an?'poklop1':'poklop0',cx,b+(dn||q.an?2:0));
 else if(k=='truh'||k=='zlat')trk(k+(dn?'1':'0'),cx,b-1);
 else if(k=='zlatl'){g.fillStyle='#3c2c2c';g.beginPath();g.ellipse(cx,b-5,22,9,0,0,7);g.fill();g.fillStyle='#5c4844';g.beginPath();g.ellipse(cx,b-7,20,7,0,0,7);g.fill();trk('zlat'+(dn?'1':'0'),cx,b-6);}
 else if(k=='ostrov'||k=='palma'){trk(k,cx+(k=='palma'?6:0),b+7);trk('truh'+(dn?'1':'0'),cx-(k=='palma'?8:7),b-(k=='palma'?1:5));r(cx-24,b+7+sw,14,1,'rgba(230,248,255,.7)');r(cx+8,b+8-sw,16,1,'rgba(230,248,255,.7)');}
 else if(k=='kriz')trk(dn||q.an?'jama':'kriz',cx,b+3);
 else if(k=='lahev')trk('lahev',cx,b-2+sw,dn?.75:null);else if(k=='sud'){if(!dn)trk('sud',cx,b+2+sw);else trk('kruh',cx,b+1+sw);}
 if(!dn&&Array.isArray(q[5])&&k!='majak'&&k!='poklop'&&(tick+x*13)%90<9)glint(X+20,Y+4);}
/* zimní led: po zamrzlé vodě se k ostrůvkům dojde pěšky */
for(const q of TRN)NPC.push({id:'t_'+q[0],map:q[1],x:q[2],y:q[3],dir:0,when:()=>['trn','strom','skala','balvan','lava'].includes(q[4])?!vyr(q)||q.an!=null:true,dw:(X,Y)=>trKresli(q,X,Y),talk:()=>trMluv(q),teren:q});
/* ---------- plavba ---------- */
const jeV=(x,y)=>cell(x,y)=='w',lavaM=()=>G.map=='krater';
const muzeV=()=>G.map=='krater'?umi(5):(W()||G.map=='cave')&&umi(2);
const solid66=solid;solid=function(x,y){if(G.sf&&jeV(x,y)&&(W()||G.map=='cave'||G.map=='krater'))return false;return solid66(x,y);};
async function naVodu(x,y){const n=lavaM()?5:2;if(!G['sfv'+n]){G['sfv'+n]=1;await pouzij(n);}G.sf=1;AU.sfx('jump');fol=null;startMv(x,y,.42,true);}
const fish66=fish;fish=async function(x,y){if(G.map=='krater'){if(!muzeV()){await say(VR('Lávové jezero. Na koupání moc horké, na buřty akorát.','Láva líně bublá. Uprostřed se něco zlatě leskne.'));return;}if(await yes('Láva sálá. Projet se po ní s Milmonem?'))await naVodu(x,y);return;}
 if(!muzeV()||W()&&G.season==3){if(!G.bag.rod&&(W()||G.map=='cave')&&(G.badge||0)<2)await say('Voda je křišťálově čistá. S Odznakem přílivu by se po ní dalo plavat.');else await fish66(x,y);return;}
 if(G.sf){await fish66(x,y);return;}if(!G.bag.rod){if(await yes('Svezeš se na Milmonovi po vodě?'))await naVodu(x,y);return;}
 show('Voda se třpytí. Co podnikneš?');const c=await choose(['Plavat','Nahodit udici','Nic'],{x:320,y:140,w:150});ui.msg=null;if(c==0)await naVodu(x,y);else if(c==1)await fish66(x,y);};
const plavec=()=>kdoTo(lavaM()?5:2)||G.party[0];
function plavKresli(X,Y,o0){const m=o0?{id:o0.s,k:o0.sh}:plavec(),b=Math.sin(tick*.07)*1.6,d=o0?o0.d:G.dir,lv=lavaM(),mvg=o0?o0.v:!!mv,lk=o0?o0.l:G.look||0;const c=lv?'rgba(255,220,120,.8)':'rgba(236,250,255,.85)';
 for(let i=0;i<3;i++){const u=((tick*.02+i/3)%1),w=16+u*18;g.strokeStyle=lv?`rgba(255,200,90,${.6*(1-u)})`:`rgba(230,248,255,${.6*(1-u)})`;g.lineWidth=1.4;g.beginPath();g.ellipse(X+14,Y+26,w,w*.34,0,0,7);g.stroke();}
 if(m){g.save();g.translate(X+14,Y+30+b);g.scale(1.22,1.22);drawWalk(m.id,0,0,d,mvg,o0?m.k:SH(m));g.restore();}
 const h=45,yy=Y+T-61-13+b,o=d==3?-4:d==2?4:0;g.drawImage(IMG.chars,lk*256,CROW[d]*64,64,h,RP(X)+14-32+o,RP(yy),64,h);
 r(X-6,Y+29+b*.4,14,1.6,c);r(X+20,Y+30-b*.4,14,1.6,c);if(mvg&&tick%3==0)part({x:X+14-DX[d]*12+R()*10-5,y:Y+24,vx:-DX[d]*1.2+R()-.5,vy:-1-R(),g:.12,l:18,c:lv?'#ffb040':'#e8f8ff',s:2});}
/* náhodní Milmoni na vodě a konec plavby na břehu */
const landed66=landed;landed=function(){if(G.sf){if(!jeV(G.x,G.y)){G.sf=0;AU.sfx('grass');hod2(G.x,G.y,lavaM()?['#ffb040','#ff7030']:['#e8f8ff','#8cd0f8'],10);}
  else{G.steps++;stepN++;if(!lavaM()&&G.party.some(m=>m.hp>0)&&!(G.rep>0)&&R()<.05){run(async()=>{const c=G.map=='cave',m=wildK(c?'fc':G.map=='w1'?'f1':G.map=='w2'?'f2':'f0');await battle([m],{intro:`Z ${c?'hlubiny':'vln'} se vynořil ${nm(m)}!`,bg:c?5:6});});return true;}if(G.rep>0)G.rep--;if(lavaM()&&G.party.some(m=>m.hp>0)&&R()<.04){run(()=>battle([wild()],{bg:9,intro:'Láva se zavlnila a něco z ní vylezlo!'}));return true;}
   if(W()){const z=zone(G.x,G.y);if(z!=zoneN){zoneN=z;pop(ZN[z]);visit(z);mapMusic();}}return false;}}
 return landed66();};
const setSeason66=setSeason;setSeason=async function(s){const v=W()&&jeV(G.x,G.y),x=G.x,y=G.y;await setSeason66(s);if(!W())return;if(s==3){G.sf=0;return;}if((G.badge||0)>=2&&G.party.some(m=>m.hp>0)&&v&&jeV(x,y)){G.x=x;G.y=y;G.sf=1;fol=null;await say('Led pod nohama praskl, ale tvůj Milmon byl rychlejší. Už se vezeš!');save();}};
{const s66={};for(const k in SAFE){s66[k]=SAFE[k].t;SAFE[k].t=(x,y)=>(G.badge||0)>=2?false:s66[k](x,y);}}
const enter66=enter;enter=async function(...a){const z=enter66(...a);G.sf=0;G.sv=0;return z;};
const flyTo66=flyTo;flyTo=async function(...a){G.sf=0;return flyTo66(...a);};
/* mosty hlídá stráž, moře proud */
for(const q of GATES){const s=q.s;Object.defineProperty(q,'s',{get:()=>G.sf?(G.map=='w3'?'Proud je tu silnější než Milmon a vrací vás zpátky. Tudy zatím ne.':'Vlny tě vracejí ke břehu.'):s});}
/* ---------- potok v jeskyni ---------- */
{const l=[...ROOMS.cave.grid[9]];for(let x=0;x<l.length;x++)if(l[x]=='.')l[x]='w';ROOMS.cave.grid[9]=l.join('');}
/* ---------- Hvězdná štola: jediná cesta na vrchol k šampionovi ---------- */
const STG=['#################','#######DD########','#######..########','#####......######','####..#......####','###..###..##..###','##...####..#...##','##..#####......##','##......###..####','###......########','######....#######','########....#####','###..#####....###','##.........##..##','##..###.....#..##','###..####......##','####...###..#####','#####.........###','#######....######','########DD#######'];
ROOMS.stola={grid:STG,w:17,h:20,exit:[8,18],warps:{'8,19':['w2',30,8,0],'9,19':['w2',31,8,0],'7,1':['w2',30,4,1],'8,1':['w2',31,4,1]}};
RN.stola='HVĚZDNÁ ŠTOLA';DOOR.stola=[8,18];ATLAS.stola=[0,0,124,85];
{const w=WORLDS.w2,p=(x,y,q)=>{const l=[...w.grid[y]];l[x]=q;w.grid[y]=l.join('');};w.buildings.push({img:'stola',x:29,y:6,w:4,h:2});for(let x=29;x<=32;x++){p(x,6,'B');p(x,7,'B');}p(30,7,'D');p(31,7,'D');w.doors['30,7']='stola';w.doors['31,7']='stola';for(const y of[2,3,5])p(29,y,'o');w.warps['30,5']=['stola',7,2,0];w.warps['31,5']=['stola',8,2,0];if(w.items['29,6']){w.items['25,2']=w.items['29,6'];delete w.items['29,6'];}}
const obj66=obj;obj=(n,x,y)=>{if(n=='stola'){const q=TRK.jeskyne;if(IMG.teren)g.drawImage(IMG.teren,q[0],q[1],q[2],q[3],RP(x),RP(y),q[2],q[3]);return;}if(n=='light'){const l=pro().M,q=TRK[l?'maj1':'maj0'];if(IMG.teren)g.drawImage(IMG.teren,q[0],q[1],q[2],q[3],RP(x),RP(y)+1,q[2],q[3]);if(l){const X=x+22,Y=y+27;glow(X,Y,30+Math.sin(tick*.06)*3,'255,230,140',.7);g.save();g.globalCompositeOperation='lighter';for(const s of[0,Math.PI]){const a=tick*.012+s;g.fillStyle='rgba(255,236,160,.13)';g.beginPath();g.moveTo(X,Y);g.lineTo(X+Math.cos(a-.12)*240,Y+Math.sin(a-.12)*70);g.lineTo(X+Math.cos(a+.12)*240,Y+Math.sin(a+.12)*70);g.fill();}g.restore();}return;}return obj66(n,x,y);};
ATLAS.light=[0,0,TRK.maj0[2],TRK.maj0[3]];
const misto66=misto;misto=function(){return G.map=='stola'?'cave':misto66();};
const wild66=wild;wild=function(){const m=wild66();if(G.map!='stola')return m;const q=mk(m.id,Math.min(60,Math.max(m.lv+9,36)));if(m.sh)q.sh=m.sh;return q;};
/* tma a světlo */
let stTr=46;function stTma(X,Y){if(G.map!='stola')return;const to=G.sv?178:46;stTr+=(to-stTr)*.08;const R0=stTr+Math.sin(tick*.07)*2,q=g.createRadialGradient(X,Y,R0*.35,X,Y,R0);q.addColorStop(0,G.sv?'rgba(255,226,150,.05)':'rgba(6,4,18,.10)');q.addColorStop(.6,G.sv?'rgba(20,12,30,.34)':'rgba(6,4,18,.62)');q.addColorStop(1,'rgba(4,2,14,.985)');g.fillStyle=q;g.fillRect(0,0,VW,VE);}
/* souputníci ve štole */
NPC.push({id:'st1',map:'stola',x:4,y:8,ch:6,dir:3,rg:3,n:'Horník Vendelín',pay:2600,team:()=>[P('Geodillo',37),P('Idolith',38),P('Magmatitan',39)],say:'Kopu tu už třetí měsíc a pořád jsem nenašel vypínač! Posviť mi na souboj!',lose:'Vendelín: Vypínač nikde, výhra taky ne.',aft:'Vendelín: Kdybys šel kolem elektrikáře, pošli ho sem. A svačinu.'},
 {id:'st2',map:'stola',x:12,y:7,ch:8,dir:2,rg:2,n:'Hvězdářka Emilka',pay:2700,team:()=>[P('Selenarch',38),P('Chronoset',39)],say:'Ve tmě jsou hvězdy vidět nejlíp. Jen tu žádné nejsou. Tak si aspoň zabojujeme!',lose:'Emilka: Teď vidím hvězdy i bez oblohy.',aft:'Emilka: Nahoře na vrcholu je jich spousta. A pod nimi Viktor, ten si taky svítí.'});
/* dveře zlaté síně chtějí proud */
const doorGo66=doorGo;doorGo=async function(k){if(k=='kolo'&&(G.badge||0)>=6&&!G.f.proud&&!G.beat.zora){await say('Zlaté dveře se ani nehnou. V síni není proud.');await say('Hned vedle vpravo je rozvaděč. Tvůj Milmon by ho uměl nahodit.');return;}return doorGo66(k);};
const TMAV=async()=>{const m=kdoTo(3);if(!m||!umi(3)){await say('Tma jako v pytli. Radši ani krok.');return;}await say('Tma jako v pytli. Neviděl bys ani vlastní Kimi. Jen bys ji slyšel.');await pouzij(3);G.sv=1;AU.sfx('heal');await say(`${nm(m)} rozsvítil štolu!`);};
/* ---------- co umí který odznak ---------- */
['Kácení trní a suchých stromů, přelety po mapě a Ultraball v obchodě','Plavba na Milmonovi, výpravy vydělávají o čtvrtinu víc zkušeností','Světlo do temných štol, zkušenosti ze soubojů +10 %','Síla na balvany a skály, Milmoni se chytají o 15 % snáz','Chůze po lávě, mince za výhry +25 %','Proud do starých strojů, Záře se plní o pětinu rychleji'].forEach((t,i)=>{BPERK[i]=t;});
const KAMT=['Na východní cestě do Perlova roste přes silnici trní. To zvládneš!','V Křišťálové jeskyni teče potok. A ostrůvky na moři už nejsou jen na koukání.','Na Vrchol šampionů vede Hvězdná štola. Bez světla by v ní zabloudil i netopýr.','Na mostě na sopečný ostrov leží balvany. Už ne dlouho.','K mostu na bouřkový ostrov teče láva. A v kráteru je jezero s něčím zlatým.','Zlatá síň v Korálově čeká na proud. Rozvaděč je vedle ní.'];
const gotBadge66=gotBadge;gotBadge=async function(n){const u=(G.badge||0)>=n;await gotBadge66(n);if(u)return;AU.sfx('evo');await say(`Tvoji Milmoni se naučili ${ABIL[n-1].n=='Chůze po lávě'?'Chůzi po lávě':ABIL[n-1].n=='Síla'?'Sílu':ABIL[n-1].n=='Plavba'?'Plavbu':ABIL[n-1].n}! ${ABIL[n-1].d}`);await say(KAMT[n-1]);G.f.p67=1;save();};
async function gift67(){G.f.p67=1;AU.sfx('see');const n=G.badge||0;await say('Jasana: Velká novinka! Každý odznak teď naučí tvoje Milmony něco do terénu. Kácet, plavat, svítit, hýbat balvany, chodit po lávě a pouštět proud.');if(n){await say(`Jasana: Ty máš ${n==1?'jeden odznak':n<5?n+' odznaky':n+' odznaků'}, takže už umíš: ${ABIL.slice(0,n).map(a=>a.n).join(', ')}.`);await say(`Jasana: Stačí přijít k překážce a zmáčknout A. Po světě je schovaných ${TAJ.length} tajných míst. Truhly, ostrůvky, kříže v písku.`);}else await say('Jasana: Až získáš první odznak, naučí se Kácení. Trní na východní cestě se už klepe strachy.');save();}
const idleTick66=idleTick;idleTick=function(){if(!busy&&G&&mode=='world'&&!mv){if(G.sf&&!jeV(G.x,G.y))G.sf=0;if(G.map=='stola'&&!G.sv&&!G.svz&&tick%6==0){G.svz=1;run(TMAV);return;}if(G.map!='stola')G.svz=0;if(tick%45==0&&G.party.length&&G.f.rival&&G.f.p60&&!G.f.p67&&(G.badge||G.steps>500)){run(gift67);return;}}idleTick66();};
/* načtená hra: kdo stojí na nové věci nebo je zavřený v malé kapse, popojde na nejbližší volné místo */
function dostVolno(x0,y0){const S=new Set([x0+','+y0]),q=[[x0,y0]];while(q.length&&S.size<40){const[x,y]=q.shift();for(let d=0;d<4;d++){let X=x+DX[d],Y=y+DY[d];if(cell(X,Y)=='L'){if(d)continue;Y++;}const v=muzeV()&&cell(X,Y)=='w';if((solid(X,Y)&&!v)||npcAt(X,Y)||cell(X,Y)=='D')continue;const k=X+','+Y;if(!S.has(k)){S.add(k);q.push([X,Y]);}}}return S.size>=40;}
function vyprosti(){if(!W()||G.sf||(!npcAt(G.x,G.y)&&!solid(G.x,G.y)&&dostVolno(G.x,G.y)))return;for(let r=1;r<9;r++)for(let j=-r;j<=r;j++)for(let i=-r;i<=r;i++){if(Math.abs(i)+Math.abs(j)!=r)continue;const X=G.x+i,Y=G.y+j;if(solid(X,Y)||npcAt(X,Y)||cell(X,Y)=='D'||cell(X,Y)=='L'||!dostVolno(X,Y))continue;G.x=X;G.y=Y;return;}}
const haLoad66=haLoad;haLoad=function(){haLoad66();if(!G)return;G.sv=0;G.svz=0;if(G.map=='cave'&&jeV(G.x,G.y)||G.map=='krater'&&G.sf&&jeV(G.x,G.y)){if(muzeV())G.sf=1;else[G.x,G.y]=[G.x,G.y+1];}if(W()){if(jeV(G.x,G.y)&&G.season!=3){if(G.party.some(m=>m.hp>0)&&(G.badge||0)>=2)G.sf=1;}else G.sf=0;if(G.map=='w2'&&(G.x>=29&&G.x<=32&&(G.y==6||G.y==7)||G.x==29&&G.y<6)){G.x=30;G.y=G.y<6?4:8;}const n=npcAt(G.x,G.y);if(n&&n.teren&&n.teren[6]){const v=pro();v['g_'+n.teren[6]]=1;}}
 /* kdo už za překážkou byl, má ji uklizenou */
 const v=pro();if(!G.f.p67&&!G.f.prk0){G.f.prk0=1;const V=G.vis||{};if(V.perlov||(G.badge||0)>=2)v.g_v=1;if(V.popelov)v.g_m=1;if(V.hromov)v.g_l=1;if(G.beat.zora)G.f.proud=1;}vyprosti();};
QS.tajna={n:'Tajná místa',w:'Celý svět',d:'Truhly za trním, ostrůvky, kříže v písku, lahve na moři. Najdi je všechny.',p:()=>`${tajN()} z ${TAJ.length} míst`};
GUIDE.push(['Schopnosti za odznaky',['Každý odznak naučí Milmony schopnost do terénu. Přijď k překážce a zmáčkni A.','1 Kácení: trní a suché stromy. 2 Plavba: u vody zmáčkni A. 3 Světlo: temné štoly.','4 Síla: balvany a skály. 5 Chůze po lávě. 6 Proud: páky, poklopy a rozvaděče.']]);
/* ---------- Učební batůžek: Milmon, který ho nese, dostane polovinu zkušeností, i když nebojuje ---------- */
ITEMS.batuz={n:'Učební batůžek',d:'Drží Milmon: z každého souboje dostane polovinu zkušeností, i když nebojuje. Je jen jeden.',p:0,held:1};ITIX.batuz=72;
async function giftBat(){G.f.bat=1;AU.sfx('see');await say('Jasana: Mám pro tebe Učební batůžek! Šila ho máma, takže má i kapsu na svačinu.');await rew([['batuz',1]]);await say('Jasana: Kdo ho nese, dostane z každého souboje polovinu zkušeností, i když jen kouká. Dáš mu ho přes Milmoni, Dát předmět.');await say('Jasana: Polovinu dostane i každý, koho v souboji vystřídáš. Ostatní už jen pomaličku odkoukávají. V Nastavení se to dá i vypnout.');save();}
const idleTick67=idleTick;idleTick=function(){if(!busy&&G&&mode=='world'&&!mv&&!G.f.bat&&tick%45==20&&G.party.length>1&&G.f.rival&&G.f.p60&&((G.badge||0)>=1||G.vis&&G.vis.hvo)){run(giftBat);return;}idleTick67();};
GUIDE.push(['Zkušenosti',['Celou porci dostane ten, kdo souboj dohraje. Kdo se v něm vystřídal, dostane polovinu.','Polovinu dostane i ten, kdo nese Učební batůžek. Dostaneš ho od Jasany v Hvozdíně.','Zbytek týmu jen pomalu odkoukává. V Nastavení to jde vypnout.']]);
/* ---------- klidné nabídky: mezi zprávami zůstává vidět nabídka, ne mapa (scena v game.js) ---------- */
partyMenu=scena(partyMenu);bagMenu=scena(bagMenu);expMenu=scena(expMenu);shop=scena(shop);boxScr=scena(boxScr);barter=scena(barter);skinScr=scena(skinScr);holdMenu=scena(holdMenu);
setScr=scena(setScr);card=scena(card);dex=scena(dex);trofScr=scena(trofScr);typesScr=scena(typesScr);guide=scena(guide);badgeScr=scena(badgeScr);evScr=scena(evScr);mistaScr=scena(mistaScr);diary=scena(diary);
{const f=useTool;useTool=async function(...a){const d=ui.dp;ui.dp=0;try{return await f.apply(this,a);}finally{ui.dp=d;}};}
