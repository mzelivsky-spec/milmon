'use strict';
/* MILMON 4.5: hádanky v arénách. Aurelia – pečeti sezón, Liána – květy a liány, Ignáta – balvany do lávy. */
const HA={
 gym:{sign:[4,12],txt:'Rok má svůj pořádek. Nejdřív kvete, potom pálí, pak padá a nakonec klouže. Kdo to splete, začíná od Silvestra.',
  pl:[[10,10,0],[2,7,1],[10,7,2],[2,10,3]],bar:5},
 gym4:{sign:[6,17],txt:'Dva květy, dvě barvy lián. Šlápneš na květ a liány jeho barvy se prohodí: zavřené se otevřou a otevřené zavřou. Květy se neomlouvají.',
  fl:[[5,11,0],[14,12,1]],gt:[[6,4,0,1],[9,4,0,1],[9,10,0,0],[7,12,0,0],[6,10,1,1],[4,12,1,1]]},
 gym5:{sign:[10,17],txt:'Balvan umí jediný směr: od tebe. V lávě z něj bude schod. Když ho zašprajcuješ, zatáhni za řetěz. Řetěz ti to nebude vyčítat.',
  bl:[[5,15],[5,10],[10,9]],lv:[[7,13],[8,7],[8,6]],ch:[[12,15],[10,12]]}};
const HABO={gym:'boss',gym4:'lia',gym5:'ign'},HAC=[['#ff9cc0','#ffd8e8','#a83c6c'],['#ffd040','#fff4a8','#a86410'],['#f08838','#ffc888','#8c3c10'],['#8cd8ff','#e8faff','#2c6ca8']],HAF=[['#f04858','#ff9ca0','#8c1428'],['#4c8cf8','#a8d0ff','#183c94']];
/* stav hádanek je v uložené pozici, takže se dá odejít i uprostřed */
function haS(){const f=G.f;if(!f.ha||typeof f.ha!='object')f.ha={};const h=f.ha;if(!(h.p>=0))h.p=0;h.r=h.r?1:0;h.b=h.b?1:0;if(!Array.isArray(h.k)||h.k.length!=3||h.k.some(q=>q&&!(q[0]>=0&&q[1]>=0)))h.k=HA.gym5.bl.map(q=>q.slice());if(!Array.isArray(h.l))h.l=[0,0,0];return h;}
const haDone=m=>!!G.beat[HABO[m]];
const haOpen=(h,q)=>haDone('gym4')||(q[2]?h.b:h.r)==q[3];
const haIs=(a,x,y)=>a[0]==x&&a[1]==y;
/* co je na políčku: '#' překážka, '.' volno, null = beze změny */
function haCell(x,y){const m=G.map,q=HA[m];if(!q)return null;if(haIs(q.sign,x,y))return'#';const h=haS();
 if(m=='gym')return y==q.bar&&(x%4==0||h.p<4&&!haDone(m))?'#':null;
 if(m=='gym4'){const t=q.gt.find(t=>haIs(t,x,y));return t&&!haOpen(h,t)?'#':null;}
 if(q.ch.some(c=>haIs(c,x,y)))return'#';const l=q.lv.findIndex(c=>haIs(c,x,y));if(l>=0&&(h.l[l]||haDone(m)))return h.k.some(k=>k&&haIs(k,x,y))&&!haDone(m)?'#':'.';
 return !haDone(m)&&h.k.some(k=>k&&haIs(k,x,y))?'#':null;}
/* příchod dveřmi: balvany stojí zase na svém, rozešlapané pečeti zhasnou */
function haEnter(m){if(!HA[m])return;const h=haS();if(m=='gym'&&h.p<4)h.p=0;if(m=='gym5')haReset();HAN={};}
function haReset(){const h=haS();h.k=h.k.map((k,i)=>k&&HA.gym5.bl[i].slice());}
let HAN={},HAP=null,KAMO=null;
const haPuff=(x,y,c,n)=>{const q=cam();for(let i=0;i<(n||14);i++)part({x:x*T-q.cx+4+R()*20,y:y*T-q.cy+6+R()*18,vx:R()*3-1.5,vy:-R()*2.4-.4,g:.05,l:26+R()*16,c:Array.isArray(c)?c[i%c.length]:c,star:i%3==0,s:i%3==0?5:3});};
/* kamera se podívá, co se kde pohnulo */
async function haLook(x,y,f){const q=cam(),dx=(x-G.x)*T,dy=(y-G.y)*T,sx=x*T-q.cx,sy=y*T-q.cy,vis=sx>20&&sy>34&&sx<VW-48&&sy<VE-60;if(!vis){await anim(520,t=>{const e=t*t*(3-2*t);KAMO=[dx*e,dy*e];});KAMO=[dx,dy];await wait(120);}await f();await wait(vis?150:420);if(!vis){await anim(420,t=>{const e=1-t*t*(3-2*t);KAMO=[dx*e,dy*e];});}KAMO=null;}
/* došlap na políčko; vrací true, když něco spustí */
function haStep(){const m=G.map,q=HA[m];if(HAP)return haRoll();if(!q||haDone(m))return false;const h=haS();
 if(m=='gym'&&h.p<4){const p=q.pl.find(p=>haIs(p,G.x,G.y));if(!p||p[2]<h.p)return false;run(async()=>{
   if(p[2]!=h.p){AU.sfx('faint');haPuff(G.x,G.y,['#8890b0','#c8d0e8'],12);const v=h.p;h.p=0;await anim(260,t=>{shake=2.4*(1-t);});shake=0;await say(v?VR(`${SEASONS[p[2]].n}? Teď? Pečeti uraženě zhasly.`,'Tohle by nepoznal ani meteorolog. Pečeti zhasly.','Kalendář se zapotácel a pečeti zhasly.'):VR('Pečeť jen mlaskla. Tady rok nezačíná.','Nic. Rok začíná jinudy.'));return;}
   h.p++;if(h.p==4)HAN.bar=1;AU.sfx(h.p<4?'lvl':'sup');haPuff(G.x,G.y,HAC[p[2]],22);await wait(260);
   if(h.p==4)await haLook(6,q.bar,async()=>{AU.sfx('evo');await anim(900,t=>{HAN.bar=1-t;shake=2*(1-t);if(R()<.7)haPuff(Math.floor(R()*13),q.bar,HAC[Math.floor(R()*4)],2);});shake=0;AU.sfx('caught');}).then(()=>say('Všechny čtyři pečeti září a světelná hráz se rozpustila. Cesta k Aurelii je volná!'));
   save();});return true;}
 if(m=='gym4'){const f=q.fl.find(f=>haIs(f,G.x,G.y));if(!f)return false;run(async()=>{AU.sfx('grass');haPuff(G.x,G.y,HAF[f[2]],16);const L=q.gt.filter(t=>t[2]==f[2]);AU.sfx('stat');
   const ukaz=async()=>{if(f[2])h.b^=1;else h.r^=1;for(const t of L)haPuff(t[0],t[1],[HAF[t[2]][0],'#58b848','#2c7c34'],10);AU.sfx('open');await anim(420,t=>{shake=1.2*(1-t);});shake=0;};
   await haLook(L[0][0]+(L[1][1]==L[0][1]?1:0),L[0][1],ukaz);const C=f[2]?'Modré':'Červené';if(!h[f[2]?'nb':'nr']){h[f[2]?'nb':'nr']=1;await say(`${C} liány se pohnuly. Které byly zavřené, jsou otevřené. A naopak.`);}save();});return true;}
 return false;}
/* tlačení balvanu; true = pohyb obsloužen */
function haPush(x,y,d){if(G.map!='gym5'||haDone('gym5')||HAP)return false;const h=haS(),i=h.k.findIndex(k=>k&&haIs(k,x,y));if(i<0)return false;const X=x+DX[d],Y=y+DY[d],l=HA.gym5.lv.findIndex((c,j)=>haIs(c,X,Y)&&!h.l[j]);
 if(l<0&&(solid(X,Y)||npcAt(X,Y)||itemAt(X,Y)||cell(X,Y)=='D')){bump();return true;}
 AU.sfx('shake');HAP={i,x,y,X,Y,l,t:0};startMv(x,y,.34);haPuff(x,y,['#8c7068','#b89888'],5);return true;}
function haRoll(){const b=HAP,h=haS();if(b.l<0){h.k[b.i]=[b.X,b.Y];HAP=null;return false;}
 run(async()=>{b.t=1;AU.sfx('dopad');await anim(380,t=>{b.d=t;shake=3*(1-t);if(R()<.8)haPuff(b.X,b.Y,['#ffd040','#ff8c28','#f04818','#fff0a0'],3);});shake=0;h.k[b.i]=null;h.l[b.l]=1;HAP=null;AU.sfx('heal');haPuff(b.X,b.Y,['#e8e8f0','#a8a8b8'],16);
  if(!h.nl){h.nl=1;await say('Pššššš! Balvan ztuhl na schod. Horký, ale tvoje boty už zažily horší věci.');}else if(h.l.every(q=>q))await say('Poslední schod je na místě. Nahoře už někdo rozdmýchává výheň…');save();});return true;}
/* starší uložení uvnitř přestavěné arény: postav hráče ke dveřím, hotové arény zůstanou otevřené */
function haLoad(){HAN={};HAP=null;KAMO=null;if(!G||!HA[G.map])return;const old=!G.f.ha,h=haS();if(old&&G.map=='gym'&&G.y<=HA.gym.bar)h.p=4;if(old&&G.map!='gym'&&!haDone(G.map)||solid(G.x,G.y)&&G.map!='gym'){[G.x,G.y]=DOOR[G.map];G.dir=1;}}
/* cedule a řetěz */
async function haAct(x,y){const q=HA[G.map];if(!q)return false;if(haIs(q.sign,x,y)){AU.sfx('ok');await say(q.txt);return true;}
 if(q.ch&&q.ch.some(c=>haIs(c,x,y))){AU.sfx('click');if(haDone('gym5')){await say('Řetěz už má padla. Balvany taky.');return true;}if(!await yes('Zatáhnout za řetěz a vrátit balvany na místo?'))return true;const h=haS();await anim(260,t=>{HAN.ch=Math.sin(t*Math.PI)*6;});HAN.ch=0;AU.sfx('dopad');await fadeTo(1,220);haReset();h.k.forEach((k,i)=>{if(k&&haIs(k,G.x,G.y)){const c=q.ch.find(c=>haIs(c,x,y));G.x=c[0]-1;G.y=c[1];}});fol=null;await fadeTo(0,260);await say(VR('Balvany jsou zpátky na svém. Tváří se, že se nic nestalo.','Rachot, prach… a balvany stojí zase na začátku.'));save();return true;}
 if(G.map=='gym5'&&cell(x,y)=='w'){await say(VR('Láva. Na krok moc horká, na opékání buřtů akorát.','Láva bublá. Chtělo by to do ní něco velkého a kamenného.'));return true;}
 if(G.map=='gym'&&y==q.bar&&cell(x,y)=='#'){await say(VR('Světelná hráz jemně brní do prstů. Svítí v ní čtyři barvy.','Hráz ze světla. Podle cedule u vchodu za to můžou pečeti na podlaze.'));return true;}
 if(G.map=='gym4'){const t=q.gt.find(t=>haIs(t,x,y));if(t&&cell(x,y)=='#'){await say(t[2]?'Husté liány s modrými poupaty. Trhat je nejde, zkoušel to i Stopař Libor.':'Husté liány s červenými poupaty. Voní po malinách a po zákazu.');return true;}}
 return false;}
/* ---- kreslení */
const haPl=(()=>{let S=null;return()=>{if(S)return S;const t=document.createElement('canvas');t.width=30;t.height=30;const c=t.getContext('2d'),P=['#2c1c1c','#4c3430','#6c5048','#8c6c60','#ac8c7c','#ccb09c','#e8d4c0'];for(let y=0;y<30;y++)for(let x=0;x<30;x++){const u=(x-14.5)/13.6,v=(y-14.5)/13.2,q=u*u+v*v;if(q>1)continue;const z=Math.sqrt(1-q),n=Math.sin(x*1.7+y*.9)*Math.cos(y*1.3-x*.6)*.09,L=.34-u*.30-v*.42+z*.34+n;let i=Math.max(1,Math.min(6,Math.round(L*6.4)));if(q>.86)i=0;c.fillStyle=P[i];c.fillRect(x,y,1,1);}
 c.fillStyle='#3c2824';for(const[x,y]of[[9,9],[10,10],[11,10],[12,11],[12,12],[13,13],[20,17],[19,18],[18,18],[18,19],[17,20],[9,19],[10,20],[11,20]])c.fillRect(x,y,1,1);c.fillStyle='#f08030';for(const[x,y]of[[10,9],[12,10],[13,12],[19,17],[18,20],[10,19]])c.fillRect(x,y,1,1);return S=t;};})();
function haBall(X,Y,rot,s){g.save();g.translate(X+14,Y+13);g.rotate(rot||0);if(s)g.scale(s,s);g.drawImage(haPl(),-15,-15);g.restore();}
function haSign(L,q,cx,cy){L.push({y:(q[1]+1)*T-6,d:()=>{const X=q[0]*T-cx,Y=q[1]*T-cy;r(X+4,Y+22,20,4,'rgba(20,16,30,.3)');r(X+12,Y+10,4,15,'#4c2c1c');r(X+13,Y+10,2,15,'#8c5c38');rr(X+1,Y-5,26,17,'#4c2c1c');rr(X+2,Y-4,24,15,'#c89058');r(X+3,Y-3,22,2,'#e8bc80');r(X+6,Y+1,16,1,'#6c4428');r(X+6,Y+4,12,1,'#6c4428');r(X+6,Y+7,14,1,'#6c4428');}});}
function haIkon(k,X,Y,on){const c=HAC[k],a=on?c[0]:'#6c749c',b=on?c[1]:'#98a0c4',d=on?c[2]:'#3c4468';
 if(k==0){for(let i=0;i<5;i++){const t=i*1.2566-1.57;r(X+Math.round(Math.cos(t)*5)-2,Y+Math.round(Math.sin(t)*4)-2,5,4,a);}r(X-1,Y-1,3,3,on?'#ffe060':b);}
 else if(k==1){for(let i=0;i<8;i++){const t=i*.7854;r(X+Math.round(Math.cos(t)*8)-1,Y+Math.round(Math.sin(t)*6)-1,2,2,a);}r(X-4,Y-3,9,7,a);r(X-3,Y-4,7,9,a);r(X-2,Y-2,4,3,b);}
 else if(k==2){r(X-1,Y-6,3,12,a);r(X-4,Y-4,9,7,a);r(X-6,Y-2,13,3,a);r(X-2,Y-3,2,5,b);r(X,Y+5,1,3,d);}
 else{r(X-7,Y,15,1,a);r(X,Y-6,1,13,a);for(const[x,y]of[[-4,-4],[4,-4],[-4,4],[4,4],[-3,-3],[3,-3],[-3,3],[3,3],[-2,-2],[2,-2],[-2,2],[2,2]])r(X+x,Y+y,1,1,b);r(X-1,Y-1,3,3,b);}}
function haDraw(L,cx,cy){const m=G.map,q=HA[m];if(!q)return;const h=haS(),dn=haDone(m);haSign(L,q.sign,cx,cy);
 if(m=='gym'){q.pl.forEach(p=>{const X=p[0]*T-cx,Y=p[1]*T-cy,on=dn||p[2]<h.p,c=HAC[p[2]],dv=on?0:2;rr(X+1,Y+4,26,21,'#2c3458');rr(X+2,Y+5-dv+1,24,17,on?c[2]:'#48527c');rr(X+3,Y+5-dv+1,22,15,on?'#fffaf0':'#7c86b0');r(X+4,Y+6-dv+1,20,1,on?'#ffffff':'#a4acd0');haIkon(p[2],X+14,Y+13-dv+1,on);if(on){glow(X+14,Y+13,26+Math.sin(tick*.07+p[2])*3,['255,150,200','255,220,90','255,160,80','150,220,255'][p[2]],.42);if((tick+p[2]*9)%26==0)part({x:X+4+R()*20,y:Y+12,vy:-.7,l:34,c:c[0],star:1,s:4});}});
  const a=dn?0:HAN.bar!=null&&h.p>=4?HAN.bar:h.p>=4?0:1;
  if(a>0){const Y=q.bar*T-cy;L.push({y:q.bar*T+T-10,d:()=>{g.save();g.globalAlpha=a;const x0=-cx,w=13*T;for(let i=0;i<4;i++){const on=i>=h.p,c=on?HAC[i][0]:'#5c648c';for(let x=0;x<w;x+=4){const y=Y+16-i*7+Math.round(Math.sin((x*.045)+tick*.05+i*1.7)*2.2);r(x0+x,y,4,on?3:1,c);if(on)r(x0+x,y+1,4,1,HAC[i][1]);}}g.globalAlpha=a*.16;for(let i=h.p;i<4;i++)r(x0,Y-10+i*7,w,8,HAC[i][0]);g.restore();if(tick%5==0&&h.p<4)part({x:x0+R()*w,y:Y+14,vy:-.8,l:30,c:HAC[h.p+Math.floor(R()*(4-h.p))][0],s:2});}});
   for(const x of[0,4,8,12])L.push({y:q.bar*T+T-8,d:()=>{const X=x*T-cx;r(X+7,Y+21,14,4,'#2c3458');r(X+8,Y+20,12,4,'#c8a048');r(X+11,Y-14,6,35,'#2c3458');r(X+12,Y-13,4,34,'#a0a8d0');r(X+12,Y-13,1,34,'#e8ecff');rr(X+9,Y-20,10,9,'#2c3458');rr(X+10,Y-19,8,7,h.p<4?HAC[h.p][0]:'#fffaf0');r(X+11,Y-18,3,2,'#ffffff');glow(X+14,Y-16,15,'255,240,220',.35*a);}});}}
 if(m=='gym4'){q.fl.forEach(f=>{const X=f[0]*T-cx,Y=f[1]*T-cy,c=HAF[f[2]],s=(f[2]?h.b:h.r)||dn,o=Math.sin(tick*.04+f[0])*.8;r(X+5,Y+20,18,4,'rgba(16,40,20,.35)');for(let i=0;i<6;i++){const t=i*1.0472+o*.06,q1=s?8.5:7;rr(X+14+Math.round(Math.cos(t)*q1)-4,Y+14+Math.round(Math.sin(t)*q1*.72)-3,9,7,c[2]);}for(let i=0;i<6;i++){const t=i*1.0472+o*.06,q1=s?8.5:7;rr(X+14+Math.round(Math.cos(t)*q1)-3,Y+13+Math.round(Math.sin(t)*q1*.72)-3,7,6,c[0]);r(X+14+Math.round(Math.cos(t)*q1)-2,Y+13+Math.round(Math.sin(t)*q1*.72)-2,3,1,c[1]);}rr(X+10,Y+10,8,7,'#8c5c10');rr(X+11,Y+10,6,5,'#ffd850');r(X+12,Y+11,2,1,'#fffbd0');if(s)glow(X+14,Y+13,22,f[2]?'110,170,255':'255,110,120',.34);if((tick+f[0]*7)%40==0)part({x:X+6+R()*16,y:Y+8,vy:-.5,vx:R()-.5,l:40,c:c[1],s:2});});
  HAN.g=HAN.g||{};q.gt.forEach((t,i)=>{const X=t[0]*T-cx,Y=t[1]*T-cy,to=haOpen(h,t)?0:1;let v=HAN.g[i];v=HAN.g[i]=v==null?to:v+(to-v)*.12;if(Math.abs(v-to)<.02)v=HAN.g[i]=to;const c=HAF[t[2]];
   for(const s of[0,1]){r(X+(s?24:1),Y+20,4,4,'#1c4c24');r(X+(s?25:2),Y+19,2,4,c[0]);}
   if(v<=0)return;L.push({y:t[1]*T+T-7,d:()=>{g.save();g.beginPath();g.rect(X-4,Y-16,36,42);g.clip();const H=Math.round(38*v);for(const z of[0,1])for(let k=z;k<9;k+=2){const bx=X+k*3.2,ph=k*1.9;for(let y=0;y<H;y+=2){const sx=Math.round(bx+Math.sin(y*.15+ph+tick*.02)*2.2);r(sx-1,Y+24-y,6,2,'#143c1c');r(sx,Y+24-y,4,2,z?'#5cc04c':'#2f8038');r(sx,Y+24-y,1,2,z?'#a4ec78':'#4ca44c');if((y+k*6)%12==0){r(sx+3,Y+23-y,4,3,'#143c1c');r(sx+3,Y+23-y,3,2,z?'#8cdc5c':'#48a044');}}}
     for(let k=0;k<5;k++){const y=6+((k*13)%30),x=X+1+((k*9)%22);if(y>H)continue;rr(x-1,Y+20-y,8,8,'#143c1c');rr(x,Y+20-y,6,6,c[2]);rr(x,Y+19-y,6,5,c[0]);r(x+1,Y+20-y,3,1,c[1]);r(x+2,Y+21-y,2,2,'#ffd850');}g.restore();}});});}
 if(m=='gym5'){q.lv.forEach((c,i)=>{const X=c[0]*T-cx,Y=c[1]*T-cy;if(h.l[i]||dn){rr(X+2,Y+4,24,21,'#3c2420');rr(X+3,Y+4,22,18,'#6c5048');rr(X+4,Y+5,19,14,'#8c6c60');r(X+6,Y+6,13,2,'#b09484');r(X+8,Y+12,7,1,'#5c4038');r(X+14,Y+15,6,1,'#5c4038');if((tick+i*13)%46==0)part({x:X+4+R()*20,y:Y+4,vy:-.5,l:40,c:'rgba(230,230,240,.7)',s:3});}else{const k=(tick*.02+i)%1;glow(X+14,Y+14,24+Math.sin(tick*.05+i)*3,'255,150,40',.4);if((tick+i*17)%34==0)part({x:X+6+R()*16,y:Y+10,vy:-1.1-R(),g:.05,l:24,c:R()<.5?'#ffd850':'#ff8c30',s:3});}});
  q.ch.forEach(c=>L.push({y:(c[1]+1)*T-7,d:()=>{const X=c[0]*T-cx,Y=c[1]*T-cy,v=Math.round(HAN.ch||0);r(X+5,Y+21,18,4,'rgba(20,10,16,.4)');r(X+6,Y-12,3,35,'#2c1c24');r(X+7,Y-12,1,35,'#7c6470');r(X+6,Y-13,17,3,'#2c1c24');r(X+7,Y-12,15,1,'#a08894');for(let y=0;y<14+v;y+=4){r(X+18,Y-10+y,4,4,'#3c2c10');r(X+19,Y-9+y,2,2,y%8?'#ffe08c':'#c89838');}rr(X+15,Y+4+v,10,9,'#3c2c10');rr(X+16,Y+5+v,8,7,'#e8b848');r(X+18,Y+7+v,4,3,'#5c2c1c');r(X+17,Y+5+v,4,1,'#fff0b0');}}));
  if(!dn){h.k.forEach((k,i)=>{if(k&&!(HAP&&HAP.i==i))L.push({y:(k[1]+1)*T-7,d:()=>{const X=k[0]*T-cx,Y=k[1]*T-cy;r(X+3,Y+20,22,5,'rgba(20,10,16,.42)');haBall(X,Y-1,(k[0]+k[1])*1.57);}});});
   if(HAP){const b=HAP;if(!b.d)b.t=mv?mv.t:1;const x=b.x+(b.X-b.x)*b.t,y=b.y+(b.Y-b.y)*b.t;L.push({y:(y+1)*T-(b.d?20:7),d:()=>{const X=x*T-cx,Y=y*T-cy,D=b.d||0;if(!D)r(X+3,Y+20,22,5,'rgba(20,10,16,.42)');g.save();if(D){g.beginPath();g.rect(X-4,Y-20,36,42);g.clip();}haBall(X,Y-1+D*13,(b.x+b.y+b.t)*1.57*(b.X<b.x||b.Y<b.y?-1:1),1-D*.12);g.restore();if(D)glow(X+14,Y+14,30,'255,170,60',.6*(1-D));}});}}}}
GUIDE.push(['Hádanky v arénách',['Každá aréna má vlastní hádanku. U vchodu stojí cedule s nápovědou.','Aurelia: rozsviť pečeti v pořadí roku. Marína: klouzavý led. Orion a Bořivoj: teleporty.','Liána: květy přehazují liány své barvy. Ignáta: balvany do lávy; řetěz je vrátí na začátek.']]);
