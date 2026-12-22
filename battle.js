'use strict';
const FXT={I:[0],H:[1],A:[1,'hue-rotate(190deg) saturate(.7)'],W:[2],F:[3],L:[5],E:[6,'hue-rotate(15deg) saturate(1.4) brightness(1.15)'],N:[6,'grayscale(1) brightness(1.5)'],G:[4,'sepia(1) brightness(.8)'],S:[6,'hue-rotate(230deg) saturate(1.2)'],D:[4,'hue-rotate(210deg)'],P:[6,'hue-rotate(260deg) saturate(1.3)'],K:[6,'grayscale(1) brightness(1.25)'],M:[1,'hue-rotate(280deg) saturate(1.6)'],B:[6,'hue-rotate(60deg) saturate(1.3)'],C:[4],O:[1,'hue-rotate(220deg) saturate(1.8)'],T:[1,'hue-rotate(110deg) saturate(1.1)']};
const PC={F:['#ff7a1a','#ffd84a','#e8481a'],W:['#6cc8f8','#d8f4ff','#3890e0'],L:['#6cc84c','#b8e868','#3c8c38'],E:['#ffe860','#fffbd0','#f0b820'],I:['#b8ecfc','#ffffff','#78c8e8'],G:['#c89858','#8a5c34','#e8c890'],A:['#d8e0ff','#ffffff','#a8b4f0'],S:['#8858c8','#4a2c80','#d088f0'],H:['#fff0a8','#ffffff','#ffc8dc'],N:['#ffffff','#f0e0c8','#d0c0a8'],D:['#7080ff','#c0a0ff','#4048c0'],P:['#b860d0','#70d850','#6c2890'],K:['#c8d4e0','#ffffff','#8090a8'],M:['#ff70a8','#ffd0f0','#c83880'],B:['#b0d038','#e8f890','#6c8820'],C:['#f07048','#ffd0a0','#b03020'],O:['#8868f0','#ffe8a0','#4838a0'],T:['#60d0b8','#f0e0a0','#309080']};
const FX0=[360,136],MX0=[112,234];
const pos=s=>s=='foe'?FX0:MX0;
function drawBattle(){const b=B,bx=b.bg*240,sh=shake?Math.round(Math.sin(tick*2.1)*shake):0;g.save();g.translate(sh,0);g.drawImage(IMG.battle,bx,0,240,160,0,0,480,320);
 const fo=b.fx.foe,me=b.fx.me,sl=Math.round(b.in*300);
 if(b.tint>0)r(-10,0,500,232,`rgba(8,4,28,${b.tint})`);
 if(b.weather)for(let i=0;i<18;i++){const x=(i*71+tick*(.4+i%3*.25))%500-10,y=(i*47+tick*(.5+i%4*.2))%236;r(x,y,2,2,['#ffc0dc','#fff0a0','#e0702a','#ffffff'][G.season]);}
 if(b.tr&&b.trX<300){g.drawImage(IMG.chars,b.tr.ch*256,0,64,64,Math.round(300+b.trX)-sl*0,20,128,128);}
 if(!fo.hide)drawMon(b.foe.id,FX0[0]+fo.x-sl,FX0[1]+fo.y,{a:fo.a,s:fo.s,w:fo.w,dark:b.dark,sh:b.foe.sh});
 if(b.pl<260){g.drawImage(IMG.chars,(G.look||0)*256+(b.pl>10?64*((tick>>3)%2?1:3):0),b.pl>10?128:192,64,64,Math.round(48-b.pl)+sl,112,128,128);}
 if(!me.hide)drawMon(b.me.id,MX0[0]+me.x,MX0[1]+me.y,{back:1,a:me.a,s:me.s,w:me.w,sh:b.me.sh});
 for(const q of b.lay)q();drawParts();if(b.bg>8)wxB(b);
 if(b.hit){const q=FXT[b.hit.t],p=b.hit.me?[104,170]:[FX0[0],92],f=Math.min(3,Math.floor(b.hit.f*4));g.save();if(q[1]&&'filter'in g)g.filter=q[1];g.drawImage(IMG.fx,f*192,q[0]*192,192,192,p[0]-96,p[1]-96,192,192);g.restore();}
 if(b.ber)drawItem('jahoda',b.ber[0]-13,b.ber[1]-13,3);
 if(b.beam){const q=b.beam,w=q.w;for(let i=0;i<5;i++){const k=w*(1-i*.2);g.globalAlpha=[.25,.35,.55,.8,1][i];r(q.x-k/2+Math.sin(tick*.9+i*2)*2,-4,k,q.y+8,q.c[[0,2,1,1,3][i]]||'#ffffff');}g.globalAlpha=1;g.fillStyle=q.c[1];g.globalAlpha=.6;g.beginPath();g.ellipse(q.x,q.y,w*.95,w*.28,0,0,7);g.fill();g.globalAlpha=1;}
 if(b.aim)drawAim();if(b.ball)drawBall(b.ball.k,b.ball.x,b.ball.y,b.ball.r);
 if(b.flash>0)r(-10,0,500,232,`rgba(255,255,255,${b.flash})`);
 g.restore();
 if(b.hud>0&&!b.cut){const o=Math.round((1-b.hud)*240);if(!fo.nohud){const m=b.foe,x=22-o,y=26,s=stats(m);hudBox(x,y,196,50);txt(nm(m),x+12,y+7,'#404040',{sh:'#d8d0b0'});txt('Lv'+m.lv,x+184,y+7,'#404040',{al:'right',sh:'#d8d0b0'});hpBar(x+44,y+32,116,dh(m)/s.hp);stBadge(m.st,x+12,y+31);if(!b.tr&&G.got[m.id])drawMini(x-2+178,y+36);if(m.sh)glint(x+192,y+4);}
  if(!me.nohud){const m=b.me,x=268+o,y=150,s=stats(m);hudBox(x,y,200,64,1);txt(nm(m),x+14,y+7,'#404040',{sh:'#d8d0b0'});txt('Lv'+m.lv,x+188,y+7,'#404040',{al:'right',sh:'#d8d0b0'});hpBar(x+48,y+30,116,dh(m)/s.hp);stBadge(m.st,x+14,y+42);txt(Math.max(0,Math.ceil(dh(m)))+'/'+s.hp,x+186,y+40,'#404040',{al:'right',sh:'#d8d0b0'});
   const a=xpAt(m.lv),z=xpAt(m.lv+1),f=clamp(((b.xpv!=null?b.xpv:m.xp)-a)/(z-a),0,1);r(x-6,y+66,196,8,'#50585c');small('EXP',x+2,y+62,'#f8d830');r(x+28,y+68,160,4,'#b8b088');r(x+28,y+68,160*f,4,'#48a8f8');r(x+28,y+71,160*f,1,'#3078c8');}}
 if(!b.cut)drawEn();drawVb();drawNum();if(b.lvl)drawLvl(b.lvl,318,60);
 navy(0,232,480,88);}
function glint(x,y){const k=2+Math.round(Math.abs(Math.sin(tick*.08))*4);r(x-k,y,k*2+1,1,'#fff0a0');r(x,y-k,1,k*2+1,'#fff0a0');r(x-1,y-1,3,3,'#ffffff');}
function drawMini(x,y){r(x,y,8,8,'#303848');r(x+1,y+1,6,6,'#26b0a0');r(x+3,y+3,2,2,'#f8d060');}
function drawLvl(L,x,y){win(x,y,150,140);const k=[['HP','hp'],['Útok','atk'],['Obrana','def'],['Magie','mag'],['Rychlost','spd']];k.forEach((q,i)=>{txt(q[0],x+16,y+12+i*23,'#303848',{sh:'#d8dce8'});txt(L.d?'+'+(L.n[q[1]]-L.o[q[1]]):L.n[q[1]],x+134,y+12+i*23,L.d?'#2c9858':'#303848',{al:'right',sh:'#d8dce8'});});}
const DH=new Map(),dh=m=>DH.has(m)?DH.get(m):m.hp;
async function tween(m,to){to=clamp(Math.round(to),0,stats(m).hp);const f=m.hp;m.hp=to;const d=Math.abs(f-to)/stats(m).hp;await anim(220+d*800,t=>DH.set(m,f+(to-f)*t));DH.delete(m);}
function dmg(a,d,m,A,D){const s=stats(a),q=stats(d),ph=m.k=='p';let at=(ph?s.atk*sm(A.atk):s.mag*sm(A.mag)),df=(ph?q.def*sm(D.def):q.mag*sm(D.mag));if(ph&&a.st=='brn')at*=.6;const e=eff(m.t,d.id),stab=SP[a.id].t.includes(m.t)?1.5:1,se=B.bg<4&&SEASONS[G.season].b.includes(m.t)?1.15:1,cr=vl(d)!='K'&&R()<(m.fx.crit?.18:.06)+(a.it=='zub'?.14:0)+(!B.pvp&&a===B.me&&hearts(a)>=4?.06:0);
 return{d:e?Math.max(1,Math.floor(((2*a.lv/5+2)*m.p*(m.fx.snu&&d.st=='slp'?1.7:1)*(ph&&a.it=='rukav'?1.12:1)*at/df/50+2)*(!B.pvp&&a===B.me&&FEMI(a.id)&&duo()?1.12:1)*stab*(a.it=='amulet'&&stab>1?1.15:1)*e*se*vAtk(a,e)*vDef(d,e,ph)*(cr?1.6:1)*(.86+R()*.14))):0,e,cr};}
function ai(a,d){const o=a.mv.filter(q=>q.pp>0);if(!o.length)return null;let bs=-1,b=o[0];for(const q of o){const m=MV[q.id];let s=m.p?m.p*eff(m.t,d.id)*(SP[a.id].t.includes(m.t)?1.5:1):(m.fx.st&&!d.st?55:m.fx.heal&&a.hp<stats(a).hp*.4?120:R()<.3?60:12);s*=B.tr?.8+R()*.4:.3+R();if(s>bs){bs=s;b=q;}}return b;}
const SN={atk:'Útok',def:'Obrana',mag:'Magie',spd:'Rychlost'};
async function chg(side,k,by){const m=B[side],s=B.sg[side];if(by<0&&vl(m)=='W'){vlBan(side);await say(`${who(side)} zůstává klidný. ${SN[k]} neklesne.`);return;}if(s[k]+by>6||s[k]+by<-6){await say(`${SN[k]} už víc ${by>0?'nevzroste':'neklesne'}.`);return;}s[k]+=by;AU.sfx(by>0?'stat':'down');const p=pos(side),up=by>0;await anim(520,t=>{if(tick%2==0)part({x:p[0]-50+R()*100,y:p[1]-(up?0:80)-R()*20,vy:up?-2.2:2.2,l:26,c:up?'#ff9a5a':'#6aa8ff',s:3});});const f=k!='atk';await say(`${who(side)}: ${SN[k]} ${by>0?'se zvýšil':'se snížil'}${f?'a':''}!`);}
async function setSt(side,st){const m=B[side];if(m.st){return false;}if((st=='brn'&&SP[m.id].t.includes('F'))||(st=='par'&&SP[m.id].t.includes('E'))||(st=='psn'&&(SP[m.id].t.includes('P')||SP[m.id].t.includes('K'))))return false;m.st=st;if(st=='slp')m.sl=ri(2,4);await say(`${nm(m)} ${{slp:'usnul!',brn:'se popálil!',psn:'je otrávený!',par:'je paralyzovaný! Možná nezaútočí.'}[st]}`);return true;}
const who=s=>(s=='foe'?(FEMI(B.foe.id)?(B.tr?'Soupeřova ':'Divoká '):B.tr?'Soupeřův ':'Divoký '):'')+nm(B[s]);
async function godFx(m,p0,p1,C){const big=m.fx.god>1;AU.sfx('evo');await anim(big?1000:640,t=>{B.tint=.7*Math.min(1,t*2);shake=1+t*(big?5:2);for(let i=0;i<(big?4:2);i++){const a=R()*6.28,q=70+R()*60;part({x:p0[0]+Math.cos(a)*q,y:p0[1]-60+Math.sin(a)*q*.8,vx:-Math.cos(a)*q/18,vy:-Math.sin(a)*q*.8/18,l:18,c:C[ri(0,2)],s:ri(3,6),shr:1});}});
 AU.sfx('see');B.flash=.8;anim(240,t=>{if(B)B.flash=.8*(1-t);});AU.sfx('sup');B.beam={x:p1[0],y:p1[1],w:0,c:[...C,'#ffffff']};await anim(big?1100:640,t=>{B.beam.w=(big?120:70)*Math.min(1,t*6)*(t>.75?(1-t)/.25:1);shake=big?9:5;for(let i=0;i<(big?5:3);i++)part({x:p1[0]+R()*120-60,y:p1[1]-R()*14,vx:R()*8-4,vy:-3-R()*6,g:.22,l:30,c:C[ri(0,2)],s:ri(3,7),shr:1,leaf:0});});B.beam=null;shake=0;}
async function useMove(side,q){const o=side=='me'?'foe':'me',a=B[side],d=B[o],fa=B.fx[side],fd=B.fx[o];
 if(B.fl[side]){B.fl[side]=0;await say(`${who(side)} se lekl a nestihl nic udělat!`);return;}
 if(a.st=='slp'){if(--a.sl<=0){a.st=null;await say(`${who(side)} se probudil!`);}else{await say(`${who(side)} tvrdě spí.`);return;}}
 if(a.st=='par'&&R()<.25){await say(`${who(side)} je paralyzovaný a nemůže se hýbat!`);return;}
 const m=q?MV[q.id]:MV.naraz,ult=!!m.fx.ult,dir=side=='me'?1:-1,p0=pos(side),p1=pos(o),C=PC[m.t];if(ult){B.en[side]=0;if(side=='me')N1('ult');}else if(q&&!(vl(a)=='T'&&R()<.33))q.pp--;
 if(ult){await say(`${who(side)} září silou! ${m.n}!`,{auto:1});await ultFx(side,m);}else await say(`${who(side)} použil ${m.n}!`,{auto:1});
 if(m.a&&vl(a)!='B'&&R()*100>m.a){await wait(200);B.num.push({x:p1[0],y:p1[1]-66,v:'VEDLE',n:50,c:'#d8dce8',k:.9});await say('Útok minul!');return;}
 if(m.p&&!ult&&vl(d)=='A'&&R()<.1){vlBan(o);AU.sfx('jump');await anim(320,t=>{fd.x=Math.sin(t*Math.PI)*46*(side=='me'?1:-1);fd.y=-Math.sin(t*Math.PI)*16;});fd.x=fd.y=0;await say(`${who(o)} se lehce vyhnul!`);return;}
 if(B.pr[o]&&(m.p||m.fx.st||m.fx.foe)&&!ult){await supFx(o,side,MV.stit,p1,p0,PC.N);await say(`${who(o)} se ubránil štítem!`);return;}
 if(m.k=='x'){await supFx(side,o,m,p0,p1,C);
  if(m.fx.prot){if(B.prn[side]&&R()<.6){B.prn[side]=0;await say('Ale štít se rozpadl!');return;}B.pr[side]=1;B.prn[side]=1;await say(`${who(side)} se schoval za štít.`);return;}
  if(m.fx.st){if(!await setSt(o,m.fx.st))await say('Nic se nestalo.');}
  else if(m.fx.foe)await chg(o,m.fx.foe,m.fx.by);else if(m.fx.self){for(const k of m.fx.self)await chg(side,k,m.fx.by);}
  else if(m.fx.heal){await tween(a,a.hp+stats(a).hp*m.fx.heal);await say(`${nm(a)} si doplnil síly.`);}enAdd(side,8);
  return;}
 B.prn[side]=0;const n=m.fx.multi?pickW({2:3,3:4,4:2,5:1.4})*1:1;let tot=0,hits=0,h=null,sv=null,crits=0;
 for(let i=0;i<n&&d.hp>0;i++){h=dmg(a,d,m,B.sg[side],B.sg[o]);if(!h.e){if(!i)await moveFx(side,o,m,p0,p1,C);await say(`Na ${nm(d)} to vůbec nepůsobí…`);return;}
  await moveFx(side,o,m,p0,p1,C,i>0);
  AU.sfx(h.e>1?'sup':h.e<1?'weak':'hit');if(h.e>1||h.cr||m.fx.god||ult)shk(m.fx.god||ult?10:6,ult?500:260);if(h.cr){B.flash=.6;anim(200,t=>{if(B)B.flash=.6*(1-t);});}
  if(vl(d)=='N'&&!B.nf.has(d)){B.nf.add(d);vlBan(o);}else if(vl(d)=='M'&&h.e>1&&!i)vlBan(o);
  sv=null;if(h.d>=d.hp){if(vl(d)=='G'&&d.hp==stats(d).hp&&d.hp>1&&!B.ge.has(d)){sv='g';B.ge.add(d);vlBan(o);}else if(d.it=='satek'&&d.hp==stats(d).hp&&d.hp>1&&!B.ws.has(d)){sv='s';B.ws.add(d);}else if(o=='me'&&d.hp>1&&!B.bo.has(d)&&hearts(d)>=3&&R()<(hearts(d)-2)*.12){sv='b';B.bo.add(d);}if(sv)h.d=d.hp-1;}
  const real=Math.min(d.hp,h.d);tot+=real;hits++;if(h.cr)crits++;dNum(o,real,h);
  const jolt=anim(n>1?200:380,t=>{fd.x=Math.sin(t*26)*(h.cr?9:5)*(1-t);fd.w=t<.18?.8:0;fd.a=t>.3&&Math.floor(t*12)%2?.2:1;});await tween(d,d.hp-h.d);await jolt;fd.a=1;fd.x=0;fd.w=0;
  enAdd(side,(9+(h.e>1?8:0)+(h.cr?6:0))/n+2);enAdd(o,(7+48*real/stats(d).hp)/(n>1?1.6:1));}
 if(crits)await say(crits>1?`Kritický zásah, hned ${crits}×!`:'Kritický zásah!');if(n>1)await say(`Zásahů: ${hits}!`);if(h.e>1)await say(h.e>2?'Je to extra účinné!':'Je to super účinné!');else if(h.e<1)await say('Není to moc účinné…');
 if(sv=='g')await say(`${who(o)} stojí pevně jako skála!`);if(sv=='s')await say(`${who(o)} to ustál díky Pevnému šátku!`);if(sv=='b'){for(let i=0;i<8;i++)part({x:MX0[0]-40+R()*80,y:MX0[1]-30-R()*50,vy:-1.2,l:40,c:'#ff7898',star:1,s:6});AU.sfx('heal');await say(`${nm(d)} vydržel, aby tě nezklamal!`);}
 if(m.k=='p'&&tot>0&&a.it!='kridlo')await touchFx(side,o);
 if(m.fx.rec&&tot>0&&a.hp>0){await tween(a,a.hp-Math.max(1,tot*m.fx.rec));await say(`${who(side)} se zranil vlastní silou.`);}
 if(m.fx.drain&&a.hp>0&&a.hp<stats(a).hp){await anim(420,()=>part({x:p1[0]+R()*40-20,y:p1[1]-50+R()*30,vx:(p0[0]-p1[0])/26,vy:(p0[1]-p1[1])/26,l:26,c:'#b8f090',s:3}));await tween(a,a.hp+tot*m.fx.drain);await say(`${nm(a)} vysál energii.`);}
 if(m.fx.fl&&d.hp>0&&R()<m.fx.fl&&B.ord==side)B.fl[o]=1;
 if(d.hp>0&&m.fx.ch&&R()<m.fx.ch){if(m.fx.st)await setSt(o,m.fx.st);else await chg(o,m.fx.foe,m.fx.by);}}
async function faint(side){const f=B.fx[side];AU.cry(B[side].id,.7);await wait(250);AU.sfx('faint');await anim(420,t=>{f.y=t*70;f.a=1-t;});f.hide=true;f.nohud=true;await say(`${who(side)} omdlel!`);}
async function sendOut(m,first){B.me=m;const f=B.fx.me;Object.assign(f,{x:0,y:0,a:1,s:.05,w:1,hide:true,nohud:true});B.sg.me={atk:0,def:0,mag:0,spd:0};
 const line=say(`Do toho, ${nm(m)}!`,{auto:1});B.ball={k:0,x:80,y:180,r:0};AU.sfx('thr');if(first)anim(420,t=>{B.pl=t*280;});
 await anim(420,t=>{B.ball.x=70+t*46;B.ball.y=170-Math.sin(t*Math.PI)*60+t*36;B.ball.r=t*14;});B.ball=null;AU.sfx('open');for(let i=0;i<24;i++){const a=i/24*6.28;part({x:116,y:190,vx:Math.cos(a)*4,vy:Math.sin(a)*3,l:22,c:i%2?'#fff':'#ffe890',s:4,shr:1});}
 f.hide=false;await anim(300,t=>{f.s=.05+.95*t;f.w=1-t*.3;});await anim(200,t=>{f.w=.7*(1-t);});f.s=1;f.w=0;AU.cry(m.id);f.nohud=false;await line;await wait(120);}
async function foeOut(m){B.foe=m;const f=B.fx.foe;Object.assign(f,{x:0,y:0,a:1,s:.05,w:1,hide:false,nohud:true});B.sg.foe={atk:0,def:0,mag:0,spd:0};seen(m.id);AU.sfx('open');for(let i=0;i<20;i++){const a=i/20*6.28;part({x:FX0[0],y:FX0[1]-44,vx:Math.cos(a)*4,vy:Math.sin(a)*3,l:20,c:'#fff',s:4,shr:1});}
 await anim(320,t=>{f.s=.05+.95*t;f.w=1-t*.4;});await anim(180,t=>{f.w=.6*(1-t);});f.s=1;f.w=0;f.nohud=false;AU.cry(m.id);await wait(300);}
async function throwBall(k){const it=ITEMS[k],f=B.foe,s=stats(f),fx=B.fx.foe,q=k=='mist'?0:await aimThrow();give(k,-1);N1('thr');await say(q==2?`Skvělý hod! ${G.name} hodil ${it.n}!`:q==1?`Dobrý hod! ${G.name} hodil ${it.n}!`:`${G.name} hodil ${it.n}!`,{auto:1});
 B.ball={k:it.k,x:60,y:210,r:0};AU.sfx('thr');await anim(620,t=>{B.ball.x=60+(FX0[0]-60)*t;B.ball.y=210+(76-210)*t-Math.sin(t*Math.PI)*80;B.ball.r=t*22;});B.ball.r=0;AU.sfx('open');B.flash=.5;
 await anim(420,t=>{B.flash=.5*(1-t);fx.w=t;fx.s=1-t*.92;fx.y=-60*t;for(let i=0;i<2;i++)part({x:FX0[0]+R()*70-35,y:80+R()*50-25,vx:0,vy:0,l:14,c:'#fff',star:1,s:6});});fx.hide=true;B.flash=0;
 await anim(420,t=>{B.ball.y=76+(FX0[1]-20-76)*Math.min(1,t*1.4)-(t>.71?Math.abs(Math.sin((t-.71)/.29*Math.PI))*10:0);});B.ball.y=FX0[1]-16;AU.sfx('shake');await wait(350);
 const a=catchA(k,f,[1,1.35,1.8][q]),p=a>=255?1:Math.pow(a/255,.5);let ok=true,n=0;
 for(;n<3;n++){if(R()>Math.pow(p,.62)){ok=false;break;}AU.sfx('shake');await anim(420,t=>{B.ball.x=FX0[0]+Math.sin(t*Math.PI*2)*5;B.ball.r=Math.round(Math.sin(t*Math.PI*2)*1.2);});B.ball.x=FX0[0];B.ball.r=0;await wait(330);}
 if(!ok){AU.sfx('open');B.ball=null;fx.hide=false;await anim(280,t=>{fx.s=.08+.92*t;fx.w=1-t;fx.y=-60*(1-t);});fx.s=1;fx.w=0;fx.y=0;AU.cry(f.id);await say(['Ale ne! Vyskočil ven!','Škoda, už to skoro bylo!','Ach! Zdálo se, že je chycený!'][n]);return false;}
 AU.sfx('click');for(let i=0;i<10;i++)part({x:FX0[0]+R()*50-25,y:FX0[1]-20-R()*30,vy:-.6,l:34,c:'#ffe060',star:1,s:7});await wait(500);AU.stop();AU.sfx('caught');await say(`Skvěle! ${nm(f)} je chycený!`);
 const nw=!G.got[f.id];got(f.id);N1('catch');if(f.sh){G.shi=G.shi||{};G.shi[f.id]=1;N1('shiny');}if(k=='leci'){f.hp=stats(f).hp;f.st=null;f.mv.forEach(q=>q.pp=MV[q.id].pp);await say(`Léčivý ball ho hned celého uzdravil.`);}if(k=='srdce'){f.bo=160;await say(`${nm(f)} se na tebe usmívá. Máte spolu 3 srdíčka!`);}if(nw)await say(`Údaje o ${nm(f)} přibyly do Milmodexu.`);
 if(G.party.length<6)G.party.push(f);else{G.box.push(f);await say(`Tým je plný. ${nm(f)} čeká v boxu v Léčebně.`);}return true;}
async function learn(m,k){if(m.mv.some(q=>q.id==k))return;if(m.mv.length<4){m.mv.push({id:k,pp:MV[k].pp});AU.sfx('item');await say(`${nm(m)} se naučil ${MV[k].n}!`);return;}
 await say(`${nm(m)} se chce naučit ${MV[k].n}, ale umí už čtyři útoky.`);show(`Který útok má zapomenout kvůli ${MV[k].n}?`);
 const i=await choose(m.mv.map(q=>({t:MV[q.id].n,r:MV[q.id].p||'–'})).concat([{t:MV[k].n+' neučit'}]),{x:210,y:60,w:260});if(i<0||i==4){await say(`${nm(m)} se ${MV[k].n} nenaučil.`);return;}
 const o=MV[m.mv[i].id].n;m.mv[i]={id:k,pp:MV[k].pp};AU.sfx('item');await say(`Raz, dva… ${nm(m)} zapomněl ${o} a naučil se ${MV[k].n}!`);}
async function lvlUp(m,inB){const o=stats(m);m.lv++;const n=stats(m);m.hp=Math.min(n.hp,m.hp+n.hp-o.hp);if(m.hp<=0&&!inB)m.hp=0;addBo(m,2);AU.sfx('lvl');await say(`${nm(m)} dosáhl levelu ${m.lv}!`);if(inB){B.lvl={o,n,d:1};await press1();B.lvl.d=0;await press1();B.lvl=null;}
 for(const[l,k]of SP[m.id].ls)if(l==m.lv)await learn(m,k);}
const press1=()=>new Promise(res=>{ui.msg={p:[ui.msg?ui.msg.p[ui.msg.i]:['']],i:0,n:1e9,res};});
async function gainXp(m,v,inB){await say(`${nm(m)} získal ${v} zkušeností.`,inB?{auto:1}:null);const goal=m.xp+v;while(m.lv<100){const z=xpAt(m.lv+1),to=Math.min(goal,z),f=m.xp;if(inB){AU.sfx('xp');await anim(300+400*(to-f)/(z-xpAt(m.lv)),t=>{B.xpv=f+(to-f)*t;});}m.xp=to;B&&(B.xpv=null);if(goal>=z)await lvlUp(m,inB);else break;}}
async function foeTurn(q){if(B.big&&B.en.foe>=100&&B.foe.st!='slp'){await useMove('foe',{id:ultOf(B.foe),pp:1});return;}if(B.hl>0&&B.foe.hp<stats(B.foe).hp*.28){B.hl--;await say(`${B.tr.n} používá Velký lektvar!`,{auto:1});AU.sfx('heal');for(let i=0;i<10;i++)part({x:FX0[0]-40+R()*80,y:FX0[1]-R()*70,vy:-1,l:30,c:'#a8ffb8',star:1,s:5});await tween(B.foe,B.foe.hp+stats(B.foe).hp*.6);await say(`${who('foe')} se uzdravil.`);return;}await useMove('foe',q);}
const spdOf=(m,s)=>stats(m).spd*sm(B.sg[s].spd)*(m.st=='par'?.5:1)*(m.it=='boty'?1.25:1);
async function battle(foes,o){o=o||{};const pm=mode;AU.play(o.song||(o.boss?'boss':'battle'));AU.sfx('enc');parts=[];BLI=0;if(!o.tr)N1('enc');
 await anim(520,t=>{fadeC='255,255,255';fade=Math.floor(t*6)%2?.75:0;});fadeC='10,12,24';WIPE=0;if(o.tr&&o.boss)await vsIntro(o.tr);await anim(520,t=>{WIPE=t;});
 const me=G.party.find(m=>m.hp>0);foes.forEach(f=>{});B={foe:foes[0],me,foes,tr:o.tr||null,trX:0,pl:0,in:1,hud:0,dark:1,bg:o.bg!=null?o.bg:o.gym?4:bgOf(),weather:!o.gym&&(o.bg==null?bgOf():o.bg)<4,turn:1,bait:0,lay:[],num:[],en:{me:me.it=='baterka'?25:0,foe:foes[0].it=='baterka'?25:0},fl:{},pr:{},prn:{},big:!!(o.boss),nf:new Set(),ge:new Set(),ws:new Set(),bo:new Set(),hl:o.hl||0,fish:o.fish,flash:0,fx:{foe:{x:0,y:0,a:1,s:1,w:0,hide:!!o.tr},me:{x:0,y:0,a:1,s:1,w:0,hide:true,nohud:true}},sg:{me:{atk:0,def:0,mag:0,spd:0},foe:{atk:0,def:0,mag:0,spd:0}},used:new Set()};mode='battle';WIPE=0;ui.msg=null;
 await anim(780,t=>{B.in=1-t;});B.in=0;await anim(160,t=>{B.dark=1-t;});B.dark=0;
 if(o.tr){await say(`${o.tr.n} tě vyzývá na souboj!`);await say(`${o.tr.n} posílá ${nm(foes[0])}!`,{auto:1});await anim(260,t=>{B.trX=t*300;});B.fx.foe.nohud=true;B.hud=1;await foeOut(foes[0]);}
 else{seen(B.foe.id);AU.cry(B.foe.id);B.hud=.001;anim(300,t=>{B.hud=t;});await say(o.intro||`Divoký ${nm(B.foe)} vyskočil z trávy!`);}
 B.hud=1;if(B.foe.sh&&!o.tr){for(let i=0;i<18;i++)part({x:FX0[0]-60+R()*120,y:FX0[1]-R()*90,vy:-.4,l:50+R()*30,c:i%2?'#fff':'#ffe890',star:1,s:ri(5,10)});AU.sfx('stat');await say(`Třpyt! Tenhle ${nm(B.foe)} má vzácné zbarvení!`);}
 await sendOut(me,true);await enterFx('foe');await enterFx('me');let res=null,lastC=0,lastM=0;if(!o.tr&&G.f.rival&&!NC('catch')&&!G.f.tipC&&Object.keys(ITEMS).some(k=>ITEMS[k].ball&&G.bag[k])){G.f.tipC=1;await say('Tip: divokého Milmona nejdřív oslab a pak zkus MÍČKY. U každého uvidíš, jakou máš šanci.');}
 while(!res){const m=B.me;B.used.add(m);let act=null;
  while(!act){show(`Co má ${nm(m)} udělat?`);const c0=await choose(CMD,{cols:2,rows:3,cancel:false,i:lastC,draw:drawCmd}),c=[0,4,1,2,5,3][c0];lastC=c0>3?0:c0;
   if(c==0){if(!m.mv.some(q=>q.pp>0)){act={k:'mv',q:null};break;}const LM_=m.mv.concat(B.en.me>=100?[{id:ultOf(m),pp:1,ult:1}]:[]);const i=await choose(LM_,{cols:2,rows:3,i:B.en.me>=100&&lastM==4?m.mv.length:Math.min(lastM,m.mv.length-1),draw:drawMoves});if(i<0)continue;if(LM_[i].ult){act={k:'mv',q:LM_[i]};break;}if(m.mv[i].pp<=0){await say('Na tenhle útok už nezbývají síly.');continue;}lastM=i;act={k:'mv',q:m.mv[i]};}
   else if(c==5){await foeInfo();continue;}
   else if(c==4){if(o.tr){await say('Cizího Milmona přece chytit nemůžeš!');continue;}const k=await ballMenu();if(!k)continue;act={k:'ball',b:k};}
   else if(c==1){const it=await bagMenu(true);if(!it)continue;if(ITEMS[it.k].bt&&o.tr){await say('To funguje jen na divoké Milmony.');continue;}if(it.k=='jahoda'&&B.bait){await say('Ještě si pochutnává na té předchozí.');continue;}if(ITEMS[it.k].ball){if(o.tr){await say('Cizího Milmona přece chytit nemůžeš!');continue;}act={k:'ball',b:it.k};}else act={k:'item',it};}
   else if(c==2){const i=await partyMenu({pick:q=>q.hp>0&&q!==m,title:'Koho pošleš?'});if(i<0)continue;act={k:'sw',i};}
   else{if(o.tr){await say('Ze souboje s trenérem se neutíká!');continue;}if(stats(m).spd>=stats(B.foe).spd||R()<.62){AU.sfx('door');await say('Uf, podařilo se ti utéct!');res='run';act={k:'run'};}else{await say('Útěk se nepovedl!');act={k:'none'};}}}
  if(res)break;if(act.k=='item'&&act.it.k=='kour'){give('kour',-1);AU.sfx('thr');for(let i=0;i<40;i++)part({x:180+R()*200,y:100+R()*110,vx:R()*2-1,vy:-.6-R(),l:50,c:['#c8ccd8','#9aa0b0','#e8ecf4'][i%3],s:ri(6,14),shr:1});await wait(420);await say('Dým zahalil celé pole. Jsi pryč!');res='run';break;}const fq=ai(B.foe,m);
  B.pr={};B.fl={};
  if(act.k=='mv'){const pa=act.q&&MV[act.q.id].fx.pri||0,pb=fq&&MV[fq.id].fx.pri||0,sa=spdOf(m,'me')*(m.it=='pero'&&R()<.2?99:1),sb=spdOf(B.foe,'foe'),first=pa!=pb?pa>pb:sa==sb?R()<.5:sa>sb;
   B.ord=first?'me':'foe';for(const s of first?['me','foe']:['foe','me']){if(B.me.hp>0&&B.foe.hp>0)await(s=='me'?useMove('me',act.q):foeTurn(fq));}}
  else{if(act.k=='sw'){await say(`${nm(m)}, zpátky!`,{auto:1});const f=B.fx.me;AU.sfx('open');await anim(260,t=>{f.w=t;f.s=1-t*.95;});f.hide=true;await sendOut(G.party[act.i]);await enterFx('me');}
   if(act.k=='item'&&act.it.k=='jahoda'){give('jahoda',-1);B.bait=1;AU.sfx('thr');await anim(420,t=>{B.ber=[70+(FX0[0]-20-70)*t,200+(FX0[1]-14-200)*t-Math.sin(t*Math.PI)*70];});B.ber=null;AU.sfx('heal');for(let i=0;i<8;i++)part({x:FX0[0]-30+R()*60,y:FX0[1]-40-R()*40,vy:-1,l:40,c:'#ff7898',star:1,s:6});await say(`${who('foe')} si pochutnává na jahodě. Teď půjde chytit snáz!`);B.turn++;continue;}
   if(act.k=='item'){give(act.it.k,-1);await say(`Použil jsi: ${ITEMS[act.it.k].n}.`,{auto:1});await applyItem(act.it.k,act.it.m,true);}
   if(act.k=='ball'&&await throwBall(act.b)){res='caught';break;}
   if(B.foe.hp>0)await foeTurn(ai(B.foe,B.me));}
  B.turn++;await endFx();
  for(const s of['me','foe'])if(B[s].hp>0&&B[s].it=='plast'&&B[s].hp<stats(B[s]).hp&&B.me.hp>0&&B.foe.hp>0){const p=pos(s);AU.sfx('heal');await anim(260,()=>part({x:p[0]+R()*60-30,y:p[1]-R()*50,vy:-1,l:18,c:'#ffd860',star:1,s:4}));await tween(B[s],B[s].hp+Math.max(1,stats(B[s]).hp/14));}
  for(const s of['me','foe'])if(B[s].hp>0&&(B[s].st=='brn'||B[s].st=='psn')&&B.me.hp>0&&B.foe.hp>0){const p=pos(s);await anim(300,()=>part({x:p[0]+R()*60-30,y:p[1]-R()*50,vy:-1.5,l:18,c:B[s].st=='brn'?'#ff8030':'#b860d0',s:4,shr:1}));await tween(B[s],B[s].hp-Math.max(1,stats(B[s]).hp/(B[s].st=='brn'?14:10)));await say(`${who(s)} trpí ${B[s].st=='brn'?'popálením':'otravou'}.`);}
  if(B.foe.hp<=0){await faint('foe');if(B.me.hp>0&&vl(B.me)=='D'&&foes.some(q=>q.hp>0)){vlBan('me');await chg('me','atk',1);await chg('me','mag',1);}const v=Math.max(1,Math.floor(SP[B.foe.id].xp*B.foe.lv/7*(o.tr?1.6:1.25)*(B.me.it=='vejce'?1.5:1)*(dev('xp')?1.5:1)*((G.badge||0)>=3?1.1:1)));addBo(B.me,1);
   if(B.me.hp>0)await gainXp(B.me,v,true);const rest=G.party.filter(q=>q!==B.me&&q.hp>0);if(rest.length){await say('I zbytek týmu získal trochu zkušeností.');for(const q of rest){q.xp+=Math.floor(v*.4);while(q.lv<100&&q.xp>=xpAt(q.lv+1)){const mmm=B.xpv;await lvlUp(q,false);}}}
   const nx=foes.find(q=>q.hp>0);if(nx){await say(`${o.tr.n} posílá ${nm(nx)}!`,{auto:1});await foeOut(nx);await enterFx('foe');}else res='win';}
  if(B.me.hp<=0){await faint('me');if(G.party.some(q=>q.hp>0)){if(vl(B.foe)=='D'&&B.foe.hp>0){vlBan('foe');await chg('foe','atk',1);await chg('foe','mag',1);}if(res!='win'){const i=await partyMenu({pick:q=>q.hp>0,title:'Koho pošleš?',force:true});await sendOut(G.party[i]);await enterFx('me');}}else res='lose';}}
 if(res=='win'){N1('win');if(!o.tr||!o.safe){const ec=evNow();if(ec&&G.f.rival&&R()<(o.tr?.9:.35)){const n=o.tr?2:1;give(ec.cur,n);B.drop=[ec.cur,n];}else if(dev('meteor')&&R()<.4){give('strip',1);B.drop=['strip',1];}}AU.play('win');if(o.tr){await anim(300,t=>{B.trX=300*(1-t);});await say(`Porazil jsi: ${o.tr.n}!`);if(o.lose)await say(o.lose);const py=Math.round(o.pay*([...B.used].some(q=>q.it=='mince')?2:1)*(dev('mince')?2:1)*((G.badge||0)>=5?1.25:1));G.money+=py;await say(`Získáváš ${py} mincí.${py>o.pay?' Šťastná mince je zdvojnásobila!':''}`);}else await wait(200);if(B.drop)await say(`Po souboji zůstalo na zemi: ${B.drop[1]}× ${ITEMS[B.drop[0]].n}!`);}
 if(res=='lose'&&o.safe){await say(o.win||'To nic, příště to vyjde.');}
 else if(res=='lose'){await say('Nezbývá ti žádný Milmon, který by mohl bojovat…');await say('Všechno se ti zatmělo před očima!');}
 await fadeTo(1,320);const ev=res=='lose'?[]:[...G.party];B=null;parts=[];mode=pm;ui.msg=null;
 if(res=='lose'&&o.safe)healAll();
 else if(res=='lose'){G.money-=Math.floor(G.money/10);healAll();const c=G.f.center?['center',6,5]:['world',10,51];if(G.f.center)G.f.back=G.f.cback||[9,16,'world'];else await needGround('world',G.season);G.map=c[0];G.x=c[1];G.y=c[2];G.dir=c[0]=='center'?1:0;fol=null;}
 else for(const m of ev)await evoCheck(m);
 AU.stop();mapMusic();await fadeTo(0,320);if(res=='lose'&&!o.safe)await say(G.map=='center'?'Sestra: Tvoji Milmoni už jsou v pořádku. Příště to vyjde!':'Máma: Odpočiň si, zlato. Tvoji Milmoni už jsou zase fit.');save();return res;}
let WIPE=0;
const CMD=['BOJ','MÍČKY','BATOH','MILMONI','TYPY','ÚTĚK'];
function drawCmd(i){navy(0,232,480,88);const m=ui.msg;if(m)m.p[0].forEach((l,k)=>txt(l,22,247+k*21,'#f8f8f8',{sh:'#685870'}));gold(236,232,244,88);CMD.forEach((t,k)=>{const x=266+(k%2)*106,y=241+(k>>1)*24;if(k==i){r(x-20,y-1,98,22,'#fff0c0');arrow(x-16,y+5);}txt(t,x,y,B&&B.tr&&(k==1||k==5)?'#a8a4a8':'#404048',{sh:'#d0d0d8'});});}
function drawMoves(i,u){const U=u.items.some(q=>q.ult);gold(0,232,330,88);u.items.forEach((q,k)=>{if(q.ult){const p=(tick>>2)&1;rr(14,293,302,20,k==i?'#fff0a0':'#5a4028');rr(16,295,298,16,TYPES[MV[q.id].t].c);r(16,295,298,3,'rgba(255,255,255,.4)');if(k==i)arrow(22,298,'#ffffff');txt('ZÁŘE: '+MV[q.id].n,165,294,p?'#ffffff':'#fff0a0',{al:'center',sh:'#38203c'});return;}const x=34+(k%2)*152,y=U?241+(k>>1)*25:248+(k>>1)*30;if(k==i)arrow(x-16,y+5);txt(MV[q.id].n,x,y,q.pp?'#404048':'#b0a0a0',{sh:'#d0d0d8'});});gold(330,232,150,88);const q=u.items[i],m=MV[q.id];if(q.ult){txt('Jednou za',346,244,'#404048',{sh:'#d0d0d8'});txt('nabití!',346,264,'#404048',{sh:'#d0d0d8'});badge(m.t,346,290,52);small('síla '+m.p,404,290,'#606878');return;}txt('PP',346,246,'#404048',{sh:'#d0d0d8'});txt(q.pp+'/'+m.pp,464,246,'#404048',{al:'right',sh:'#d0d0d8'});badge(m.t,346,270,52);const e=B&&m.p?eff(m.t,B.foe.id):1;small(m.p?'síla '+m.p+(m.fx.multi?'×':''):'podpora',404,270,'#606878');small(G.got[B.foe.id]||G.seen[B.foe.id]?(e>2?'extra účinné':e>1?'super účinné':e==0?'nepůsobí':e<1?'slabé':m.p?'běžné':''):'',346,290,e>1?'#2c9858':e<1?'#c05040':'#808898');}
/* ---------- evoluce ---------- */
async function evoCheck(m){const e=SP[m.id].ev;if(e&&m.lv>=e[0]&&m.hp>0)await evolve(m,e[1]);}
const duo=()=>G.party.some(m=>m.hp>0&&TAY(m.id))&&G.party.some(m=>m.hp>0&&KIM(m.id));
const EPAL={H:['#1c1440','#3c2c78','#7c5cc0','#ffe8a0'],D:['#0c0818','#241440','#58289c','#70ffdc'],K:['#10040c','#3c0814','#a01c28','#ffb060'],F:['#0e2a44','#17505e','#2f8a80','#8cf0dc'],W:['#2a1444','#4c2470','#8448a0','#f0b8ff'],L:['#141c4c','#24387c','#4870b8','#b8d8ff']},GPAL={F:['#0c0414','#2c0c30','#6c1c58','#ffd060'],G:['#04100c','#0c3024','#1c6c48','#a8ffcc'],W:['#040820','#101c54','#2c3c98','#90f0ff'],H:['#140c34','#2c1c68','#6438a8','#ffe0a0']};
const SPAL=[['#3c1430','#6c2850','#b85888','#ffd8ec'],['#3c0c08','#7c2410','#d0601c','#ffe890'],['#1c1a14','#40382c','#7c6844','#ffcc68'],['#0c1840','#1c3c74','#3c84b8','#d0fff4']];
async function evolve(m,to,sea){const pm=mode,ps=SCR,from=m.id,on=SP[from].n,nn=SP[to].n,god=SP[to].lg==2,ty=SP[from].t[0],S={a:0,w:0,cur:from,oth:to,k:1,ray:0,fin:0,panel:null,sh:0,dk:0,ttl:0,run:0};mode='show';ui.msg=null;AU.stop();
 SCR=()=>{const c=sea!=null?SPAL[sea]:(god?GPAL[ty]:EPAL[KIM(from)?'K':ty])||EPAL.F,cy=god?146:150;g.save();if(S.sh)g.translate(Math.round(Math.sin(tick*2.3)*S.sh),Math.round(Math.cos(tick*1.9)*S.sh*.6));
  r(-12,-12,504,344,c[0]);for(let i=5;i>0;i--){g.fillStyle=i>3?c[0]:i>1?c[1]:c[2];g.globalAlpha=i>3?1:.55;g.beginPath();g.arc(240,cy,i*46+Math.sin(tick*.05)*4,0,7);g.fill();}g.globalAlpha=1;
  const nr=god?14:9;g.save();g.translate(240,cy);g.rotate(tick*(god?.007:.004));for(let i=0;i<nr;i++){g.rotate(Math.PI*2/nr);g.fillStyle=god?`rgba(255,226,140,${(i%2?.16:.09)*S.ray})`:`rgba(200,255,240,${.10*S.ray})`;g.beginPath();g.moveTo(0,0);g.lineTo(420,-26-(i%3)*12);g.lineTo(420,22);g.fill();}g.restore();
  if(god){for(const[q,n,v]of[[104,12,.011],[136,18,-.008],[190,26,.005]])for(let i=0;i<n;i++){const a=i/n*6.283+tick*v,x=240+Math.cos(a)*q,y=cy+Math.sin(a)*q*.9,k=(i%3?2:4);if(i/n<S.run){r(x-k/2,y-k,k,k*2,i%3?c[3]:'#ffe890');r(x-k,y-k/2,k*2,k,i%3?c[3]:'#ffe890');}}}
  else{g.strokeStyle=c[3];g.lineWidth=2;for(const q of[110,176]){g.globalAlpha=.5;g.beginPath();g.arc(240,150,q+Math.sin(tick*.04+q)*3,0,7);g.stroke();}g.globalAlpha=1;}
  if(tick%(god?2:3)==0)part({x:R()*480,y:R()*232,l:30,c:god&&R()<.6?'#ffe890':'#e8fff8',star:1,s:ri(3,9)});
  if(S.dk>0)r(-12,-12,504,344,`rgba(0,0,0,${S.dk})`);
  const by=(god?132:140)+META.mons[S.fin<1?S.cur:to][1]/2+(S.fin<1?0:6);if(S.fin<1)drawMon(S.cur,240,by,{sh:m.sh,w:S.w,s:S.k,still:S.w>.5,wc:god?'255,240,190':null});else drawMon(to,S.panel?170:240,by,{w:S.w,sh:m.sh});drawParts();if(S.fl>0)r(-12,-12,504,344,`rgba(255,255,255,${S.fl})`);
  if(S.ttl>0){const y=236-30*S.ttl;r(0,y-6,480*S.ttl,72,'rgba(12,6,28,.82)');r(0,y-6,480*S.ttl,2,'#f8d060');r(480-480*S.ttl,y+64,480*S.ttl,2,'#f8d060');if(S.ttl>=1){txt('✦ BOŽSKÁ FORMA ✦'.replace(/✦/g,'·'),240,y,'#ffe890',{al:'center',sh:'#5c3010'});for(const[dx,dy,cc]of[[2,2,'#5c3010'],[0,2,'#a86020']])big(nn.toUpperCase(),240+dx,y+20+dy,1.7,cc);big(nn.toUpperCase(),240,y+20,1.7,'#fff0a8');}}
  if(S.panel){const p=S.panel;win(316,66,156,142);txt(nn,328,74,'#303848',{sh:'#d8dce8'});txt('Lv'+m.lv,462,74,'#303848',{al:'right',sh:'#d8dce8'});r(328,96,134,2,'#b8c0d0');[['HP','hp'],['Útok','atk'],['Obrana','def'],['Magie','mag'],['Rychlost','spd']].forEach((q,i)=>{txt(q[0],328,99+i*20,'#303848',{sh:'#d8dce8'});const df=p.n[q[1]]-p.o[q[1]];txt((df<0?'-':'+')+Math.abs(df),462,99+i*20,df<0?'#c05040':'#2c9858',{al:'right',sh:'#d8dce8'});});}g.restore();};
 await fadeTo(0,300);if(god){await say(FEMI(from)?`${on} se staví na zadní! ${KIM(from)?'Zem se třese a vzduch hoří…':'Na obloze se otevírá brána…'}`:`${on} vzhlíží k nebi. Vzduch se chvěje…`);AU.sfx('stat');await anim(900,t=>{S.run=t;S.sh=t*2;});await say(`Probouzí se v ${FEMI(from)?'ní':'něm'} prastará síla!`);ui.msg=null;}else await say(`Cože? ${on} se vyvíjí!`);AU.play(god?'boss':'evo');AU.cry(from);await anim(900,t=>{S.w=t;S.ray=t;});
 let stop=false;await anim(god?7200:5200,t=>{if(keys.b&&t>.05)stop=true;const f=t*t*(god?22:16),ph=f%1,odd=Math.floor(f)%2;S.cur=odd?to:from;S.k=.25+.75*Math.sin(ph*Math.PI);if(god){S.sh=1+t*5;if(R()<.02+t*.05)S.fl=.5;S.fl=Math.max(0,(S.fl||0)-.06);}if(tick%2==0||god){const a=R()*6.28,q=god?170:120;part({x:240+Math.cos(a)*q,y:146+Math.sin(a)*q*.75,vx:-Math.cos(a)*q/28,vy:-Math.sin(a)*q*.75/28,l:26,c:god?(R()<.5?'#ffe890':GPAL[ty][3]):'#e8fff8',s:god?ri(2,5):3});}});
 AU.stop();S.sh=0;if(stop){S.cur=from;S.k=1;S.fl=0;await anim(400,t=>{S.w=1-t;});await say(`Hm? ${on} se přestal vyvíjet!`);}
 else{if(god){S.cur=to;S.k=.12;S.fl=0;parts=[];await anim(700,t=>{S.dk=Math.min(1,t*2);S.k=.12+Math.sin(t*20)*.03;});AU.sfx('open');}
  S.fin=1;S.cur=to;S.k=1;S.fl=1;S.dk=0;AU.sfx(god?'badge':'open');const np=god?90:40;for(let i=0;i<np;i++){const a=i/np*6.28;part({x:240,y:146,vx:Math.cos(a)*(3+R()*(god?7:4)),vy:Math.sin(a)*(3+R()*(god?5:3)),l:god?60:40,c:i%2?'#fff':'#ffe890',s:god?ri(3,7):5,shr:1});}
  if(god)S.sh=7;await anim(god?900:500,t=>{S.fl=1-t;if(god)S.sh=7*(1-t);});S.sh=0;await anim(800,t=>{S.w=1-t;});AU.cry(to);if(god){await anim(500,t=>{S.ttl=t;});S.ttl=1;await wait(1700);await anim(300,t=>{S.ttl=1-t;});S.ttl=0;}
  const o=stats(m);m.id=to;N1('evo');const n=stats(m);m.hp=Math.min(n.hp,m.hp+n.hp-o.hp);got(to);S.panel={o,n};AU.sfx('evo');await wait(300);await say(god?`Zrodilo se božstvo! ${on} se proměnil v ${nn}!`:`Gratulujeme! ${on} se vyvinul v ${nn}!`);S.panel=null;if(sea!=null){const nw=SP[to].ls.filter(([l,k])=>l<=m.lv&&!m.mv.some(q=>q.id==k)&&!SP[from].ls.some(q=>q[1]==k)).slice(-2);for(const[,k]of nw)await learn(m,k);}else for(const[l,k]of SP[to].ls)if(l==m.lv)await learn(m,k);}
 await fadeTo(1,300);parts=[];mode=pm;SCR=ps;}
/* ---------- předměty ---------- */
async function applyItem(k,m,inB){const it=ITEMS[k];if(it.zar){AU.sfx('stat');for(let i=0;i<14;i++)part({x:MX0[0]-50+R()*100,y:MX0[1]-R()*70,vy:-1.4,l:34,c:'#ffe890',star:1,s:6});B.en.me=Math.min(100,B.en.me+it.zar);if(B.en.me>=100)B.enN={s:'me',n:80};await say(`${nm(m)} cítí, jak v něm roste záře!`);return;}if(it.team){AU.sfx('heal');for(const q of G.party)if(q.hp>0){q.hp=Math.min(stats(q).hp,q.hp+it.team);addBo(q,6);}await say('Celý tým si pochutnal. Každý si doplnil 60 HP!');return;}
 if(it.vit!=null){m.iv=m.iv||[8,8,8,8,8];m.iv[it.vit]=Math.min(31,m.iv[it.vit]+6);AU.sfx('stat');await say(`${nm(m)} spolkl ${it.n}. ${['Nejvyšší HP','Útok','Obrana','Magie','Rychlost'][it.vit]} natrvalo zesílí!`);return;}
 if(it.hp){AU.sfx('heal');const o=m.hp;await tween(m,m.hp+it.hp);if(it.cure2)m.st=null;if(it.bo)addBo(m,it.bo);await say(`${nm(m)} si doplnil ${m.hp-o} HP.`);}
 if(it.pp){m.mv.forEach(q=>q.pp=MV[q.id].pp);AU.sfx('heal');await say(`${nm(m)} má zase plno PP.`);}if(it.bst)for(const s of it.bst)await chg('me',s,it.b1?1:2);
 if(it.cure){m.st=null;AU.sfx('heal');await say(`${nm(m)} je zase v pořádku.`);}if(it.rev){m.hp=Math.floor(stats(m).hp/2);AU.sfx('heal');await say(`${nm(m)} se probral!`);}}
const canUse=(k,m)=>{const it=ITEMS[k];return it.shn?true:it.team?G.party.some(q=>q.hp>0&&q.hp<stats(q).hp):it.vit!=null?(m.iv||[8,8,8,8,8])[it.vit]<31:it.tm?tmOk(it.tm,m.id)&&!m.mv.some(q=>q.id==it.tm):it.evo!=null?!!(SP[m.id].sv&&SP[m.id].sv[k])&&m.hp>0:it.held?true:it.bst?!!B&&m===B.me:it.pp?m.hp>0&&m.mv.some(q=>q.pp<MV[q.id].pp):it.hp?m.hp>0&&(m.hp<stats(m).hp||(it.cure2&&!!m.st)):it.cure?!!m.st&&m.hp>0:it.rev?m.hp<=0:it.lv?m.lv<100&&m.hp>0:it.star?!!SP[m.id].ev&&m.hp>0:false;};
