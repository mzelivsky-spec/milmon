'use strict';
/* MILMON 7.3: popis každého útoku, tabulka při učení, střídání mezi soupeři trenéra a pořádně viditelný kritický zásah */
/* útoky, které zraňují a mají léčit, dosud neléčily; vracejí část způsobeného zranění */
for(const k in MV){const m=MV[k];if(m.p&&m.fx.heal){m.fx=Object.assign({},m.fx,{drain:m.fx.heal});delete m.fx.heal;}}
const UTDR={p:'Fyzický',s:'Magický',x:'Podpora'},UTST={brn:'popálí',psn:'otráví',par:'ochromí',slp:'uspí'},UTPAD={atk:'Útok',def:'Obranu',mag:'Magii',spd:'Rychlost'};
function utPopis(k){const m=MV[k],f=m.fx,L=[],pc=v=>Math.round(v*100)+' %';if(f.ult)return'Záře se nabíjí v souboji. Použít se dá jednou a nikdy nemine.';
 if(f.prot)L.push('Na jedno kolo tě schová před útoky. Dvakrát po sobě se může rozpadnout.');if(f.pri&&!f.prot)L.push('Útočí vždycky první.');if(f.multi)L.push('Zasáhne dvakrát až pětkrát za sebou.');if(f.crit)L.push('Často dá kritický zásah.');if(f.snu)L.push('Na spícího soupeře je mnohem silnější.');
 if(f.drain)L.push(`Vrátí ti ${pc(f.drain)} způsobeného zranění.`);if(f.heal)L.push(`Doplní ti ${pc(f.heal)} zdraví.`);if(f.rec)L.push(`Tebe zraní za ${pc(f.rec)} toho, co způsobí.`);if(f.fl)L.push(`Šance ${pc(f.fl)}, že soupeř ztratí tah.`);
 if(f.st)L.push(f.ch?`Šance ${pc(f.ch)}, že soupeře ${UTST[f.st]}.`:`Soupeře ${UTST[f.st]}.`);if(f.foe)L.push(f.ch?`Šance ${pc(f.ch)}, že soupeři klesne ${SN[f.foe]}.`:`Sníží soupeři ${UTPAD[f.foe]}${f.by<-1?' o dva stupně':''}.`);
 if(f.self){const a=f.self.map(q=>UTPAD[q]);L.push(`Zvýší ti ${a.length>1?a.slice(0,-1).join(', ')+' a '+a[a.length-1]:a[0]}${f.by>1?' o dva stupně':''}.`);}
 return L.length?L.join(' '):m.p>=110?'Obrovská rána. Žádné triky, jen síla.':'Poctivá rána bez vedlejších účinků.';}
/* karta útoku: o.m = kdo ho používá, o.tit = štítek, o.vs = síla k porovnání, o.pp = zbývající PP */
function utKarta(k,x,y,w,h,o){o=o||{};const m=MV[k],X=x+15,P=x+w-14,W_=w-29,sv=o.m&&m.p&&tOf(o.m).includes(m.t);win(x,y,w,h);if(tw(m.n)>w-86)small(m.n,X,y+12,'#303848');else txt(m.n,X,y+9,'#303848',{sh:'#d8dce8'});badge(m.t,P-49,y+11,50);
 small(`${UTDR[m.k]} · ${m.a?'přesnost '+m.a:'nemine'} · PP ${o.pp!=null&&!(o.tit&&w<260)?o.pp+'/':''}${m.pp}`,X,y+29,'#5868a0');if(o.tit){const a=tw(o.tit,'fonts')+8;rr(P-a+1,y+29,a,15,'#d85838');small(o.tit,P-a/2+1,y+29,'#fff6e4',{al:'center'});}
 if(m.p){small('Síla',X,y+44,'#687088');r(X+27,y+49,56,6,'#c8ccd8');r(X+27,y+49,56*Math.min(1,m.p/130),6,m.p>=95?'#e85838':m.p>=65?'#f0a030':'#78b848');small(m.p+(m.fx.multi?'×':''),X+88,y+44,'#303848');if(o.vs!=null&&o.vs!=m.p)small((m.p>o.vs?'+':'')+(m.p-o.vs),X+114,y+44,m.p>o.vs?'#2c9858':'#c05040');if(sv)small(w>260?'sedí mu typ, +50 %':'svůj typ',P,y+44,'#2c9858',{al:'right'});}else small('Nezraňuje, pomáhá.',X,y+44,'#687088');
 wrap(utPopis(k),W_,'fonts').slice(0,3).forEach((l,n)=>small(l,X,y+60+n*14,'#303848'));}
/* tabulka útoků: ids = seznam, nov = nově učený útok, id v řádku, kurzor q */
function utKres(m,ids,q,o){o=o||{};pozadi();head(o.t||'Útoky',nm(m)+' · Lv'+m.lv);win(8,34,146,166);podium(m.id,16,42,130,128,{top:6,mon:{sh:SH(m)}});{const t=tOf(m);t.forEach((z,k)=>badge(z,81-t.length*26+k*52,177,50));}
 win(158,34,314,166);const R_=5,top=clamp(q-R_+1,0,Math.max(0,ids.length-R_)),n0=Math.max(o.top||0,0),tp=clamp(n0>q?q:n0<top?top:n0,0,Math.max(0,ids.length-R_));o.top=tp;
 for(let n=0;n<R_;n++){const i=tp+n,k=ids[i];if(k==null)break;const v=MV[k],y=43+n*30,nv=o.nov!=null&&i==o.nov;if(i==q)rr(168,y-1,294,29,'#fff0c0');else if(nv)rr(168,y-1,294,29,'#f8e4d8');if(i==q)arrow(172,y+8);badge(v.t,186,y+7,50);const mx=nv?126:150;if(tw(v.n)>mx)small(v.n,242,y+7,'#303848');else txt(v.n,242,y+4,'#303848',{sh:'#d8dce8'});if(nv){rr(392,y+6,38,15,'#d85838');small('nový',411,y+6,'#fff6e4',{al:'center'});}else if(o.pp)small(`${o.pp[i]}/${v.pp}`,428,y+7,'#8890a8',{al:'right'});txt(v.p||'–',456,y+4,v.p?'#5868a0':'#8890a8',{al:'right',sh:'#d8dce8'});}
 if(ids.length>R_){const s=148*R_/ids.length;r(464,43+(148-s)*tp/(ids.length-R_),3,s,'#a87840');}}
const utVl=m=>{const v=VL[vl(m)];win(242,204,230,112);txt(v[0],257,213,'#303848',{sh:'#d8dce8'});small('vloha',458,216,'#8890a8',{al:'right'});const L=wrap(v[1],200,'fonts').slice(0,2);L.forEach((l,n)=>small(l,257,234+n*14,'#303848'));if(m.it){const y=234+L.length*14+4;small('Drží: '+ITEMS[m.it].n,257,y,'#a05818');wrap(ITEMS[m.it].d.replace(/^Drží Milmon: /,''),200,'fonts').slice(0,L.length>1?1:2).forEach((l,n)=>small(l,257,y+14+n*14,'#606878'));}else small('Nic nedrží.',257,234+L.length*14+4,'#8890a8');};
/* prohlížení útoků z karty Milmona, nebo výběr z cizího seznamu (polepšovna) */
async function utProhl(m,ids,t){const o={t:t||'Útoky',top:0};let i=0;for(;;){const L=ids||m.mv.map(q=>q.id);if(!ids)o.pp=m.mv.map(q=>q.pp);i=await choose(L,{i,rows:99,draw:q=>{utKres(m,L,q,o);utKarta(L[q],8,204,230,112,{m,pp:ids?null:m.mv[q].pp});utVl(m);}});if(i<0)return -1;if(ids)return i;AU.sfx('sel');}}
{const f=choose;choose=function(items,o){if(o&&o.draw===drawMoves){o.info=1;o.inf=UTI;}return f(items,o);};}
/* ---------- učení ---------- */
let UTN=null;
{const f=drawMsg;drawMsg=function(){if(UTN&&ui.msg)utKarta(UTN.k,8,mode=='battle'?114:112,300,114,{m:UTN.m,tit:'nový útok'});f();};}
learn=async function(m,k){if(m.mv.some(q=>q.id==k))return;const n=MV[k].n,N=nm(m);
 if(m.mv.length<4){m.mv.push({id:k,pp:MV[k].pp});AU.sfx('item');UTN={k,m};try{await say(`${N} se naučil ${n}!`);}finally{UTN=null;}return;}
 UTN={k,m};try{await say(`${N} se chce naučit ${n}. Umí ale už čtyři útoky.`);}finally{UTN=null;}
 for(;;){let c;UTN={k,m};try{show(`Má kvůli útoku ${n} jiný zapomenout?`);c=await choose(['Ano, ukaž','Ne'],mode=='battle'?{x:330,y:252,w:142}:{x:330,y:164,w:142});}finally{UTN=null;ui.msg=null;}
  if(c==0){const ids=[...m.mv.map(q=>q.id),k],o={t:'Který útok nahradit?',nov:4,pp:m.mv.map(q=>q.pp)},kr=q=>{utKres(m,ids,q,o);if(q<4)utKarta(ids[q],8,204,230,112,{m,pp:m.mv[q].pp,tit:'teď'});else{win(8,204,230,112);wrap(`Vyber výš útok, který má ${N} zapomenout. Když ${n} učit nechceš, zmáčkni A tady.`,200,'fonts').forEach((l,z)=>small(l,23,216+z*15,'#303848'));}utKarta(k,242,204,230,112,{m,tit:'nový',vs:q<4&&MV[ids[q]].p&&MV[k].p?MV[ids[q]].p:null});};let i=0;
   for(;;){i=await choose(ids,{i,rows:99,draw:kr});if(i<0||i>3)break;const z=MV[ids[i]].n,a=await choose([`Zapomenout: ${z}`,'Vybrat jiný'],{draw:(j,u)=>{kr(i);sub(u,j,166,118,300);}});if(a!=0)continue;m.mv[i]={id:k,pp:MV[k].pp};AU.sfx('item');await say(`Raz, dva… ${N} zapomněl ${z}.`);UTN={k,m};try{await say(`${N} se naučil ${n}!`);}finally{UTN=null;}return;}}
  show(`Opravdu se ${n} nemá učit?`);const x=await choose(['Neučit','Ještě vybrat'],mode=='battle'?{x:310,y:252,w:162}:{x:310,y:164,w:162});ui.msg=null;if(x==0||x<0&&c!=0){await say(`${N} se ${n} nenaučil.`);return;}}};
/* ---------- trenér posílá dalšího: vystřídat, nebo nechat ---------- */
async function stridej(o,nx){if(pref('vym')=='0'||!B||B.me.hp<=0||!G.party.some(q=>q.hp>0&&q!==B.me))return false;show(`Další na řadě: ${nm(nx)}, Lv${nx.lv}. Vystřídáš?`);const c=await choose([`Nechat: ${nm(B.me)}`,'Vystřídat'],{x:232,y:252,w:240});ui.msg=null;if(c!=1)return false;const i=await partyMenu({pick:q=>q.hp>0&&q!==B.me,title:'Koho pošleš?',hint:`Proti němu nastoupí ${nm(nx)}, Lv${nx.lv}.`});if(i<0)return false;
 await say(`${nm(B.me)}, zpátky!`,{auto:1});const f=B.fx.me;AU.sfx('open');await anim(260,t=>{f.w=t;f.s=1-t*.95;});f.hide=true;await sendOut(G.party[i]);return true;}
/* ---------- kritický zásah: hvězdice, nápis a zlaté jiskry; platí ve všech soubojích ---------- */
{const f=dNum;dNum=function(s,v,h){f(s,v,h);if(!h.cr||!B)return;const p=pos(s);B.krz={t:tick,s,x:p[0],y:p[1]-48};B.flash=Math.max(B.flash||0,.5);anim(220,t=>{if(B)B.flash=.5*(1-t);});AU.sfx('see');for(let i=0;i<18;i++){const a=i*.349+R()*.2,q=2.4+R()*2.6;part({x:p[0],y:p[1]-48,vx:Math.cos(a)*q,vy:Math.sin(a)*q*.8,l:24+R()*12,c:i%3?'#ffd84a':'#ffffff',star:i%2==0,s:i%2?4:7,shr:1});}};}
{const f=drawNum;drawNum=function(){const q=B&&B.krz;if(q){const t=tick-q.t;if(t>70)B.krz=null;else{const k=Math.min(1,t/7),z=t>54?1-(t-54)/16:1,R_=70*k;if(t<22){g.save();g.globalAlpha=(1-t/22)*.9;g.fillStyle=q.s=='me'?'#ff7048':'#ffe070';g.beginPath();for(let i=0;i<24;i++){const a=i*Math.PI/12+t*.02,u=i%2?R_*.42:R_*1.15;g.lineTo(q.x+Math.cos(a)*u,q.y+Math.sin(a)*u*.8);}g.fill();g.restore();}
   const s=k<1?2.5-k*1.1:1.4+.05*Math.sin(t*.4),T_='KRITICKÝ ZÁSAH!',w=bigW(T_,s),x=clamp(q.x-w/2,8,472-w),y=q.y-6-Math.min(12,t*.4);g.globalAlpha=z;for(const[a,b]of[[-2,0],[2,0],[0,-2],[0,2],[2,3]])big(T_,x+a,y+b,s,'#381008');big(T_,x,y,s,q.s=='me'?'#ff8a5a':'#ffe25a');g.globalAlpha=1;}}f();};}
/* svitky v batohu řeknou, co útok dělá */
for(const k in ITEMS)if(ITEMS[k].tm){const m=MV[ITEMS[k].tm];ITEMS[k].d=`${TYPES[m.t].n}, ${m.p?'síla '+m.p:'podpora'}. ${utPopis(m.id)} Vydrží napořád.`;}
GUIDE.push(['Útoky',['V Přehledu Milmona zmáčkni A a uvidíš, co každý jeho útok dělá. V souboji popis ukáže SELECT.','Útok stejného typu jako Milmon je o polovinu silnější. Kritický zásah přidá další polovinu.','Když trenér posílá dalšího, můžeš vystřídat. Nechceš se nechat ptát? Vypni to v Nastavení.']]);
/* ---------- jed bere zdraví i při chůzi: každý čtvrtý krok, na posledním životě vyprchá ---------- */
let JED=0;
function jedKrok(){if(!G||!G.party.length||G.map=='sen'||G.map=='tron'||G.steps%4)return false;const L=G.party.filter(m=>m.st=='psn'&&m.hp>0);if(!L.length)return false;JED=tick;AU.sfx('weak');const ko=[];for(const m of L){m.hp=Math.max(1,m.hp-Math.max(1,Math.round(stats(m).hp/60)));if(m.hp<=1){m.st=null;ko.push(m);}}
 const c=cam();for(let i=0;i<9;i++)part({x:(fol?fol.tx:G.x)*T-c.cx+4+R()*20,y:(fol?fol.ty:G.y)*T-c.cy-R()*22,vy:-.5-R()*.4,vx:R()*.6-.3,l:26,c:i%2?'#b860d0':'#e0a0f0',s:ri(2,4),shr:1});
 if(!G.f.jed1&&!ko.length){G.f.jed1=1;run(()=>say(`${nm(L[0])} má v sobě jed a při chůzi ztrácí zdraví! Pomůže Bylinka, postel nebo Milmoncentrum.`));return true;}
 if(ko.length){run(async()=>{for(const m of ko)await say(`${nm(m)} má poslední 1 HP, ale jed vyprchal. Teď honem něco na posilněnou!`);save();});return true;}return false;}
{const f=megaStep;megaStep=function(){return jedKrok()||f();};}
{const f=drawWorld;drawWorld=function(){f();const t=tick-JED;if(JED&&t<14){const o=OY;for(let y=0;y<VE;y+=6)for(let x=(y/6%2)*6;x<480;x+=12)r(x,o+y,6,6,`rgba(168,72,200,${.24*(1-t/14)})`);}};}
/* ---------- evoluce, která se nestihla: kdo na ni má level, vyvine se hned, jak je klid (po prohraném souboji, po návratu z boxu, po omdlení) ---------- */
{const f=idleTick;idleTick=function(){if(!busy&&G&&mode=='world'&&!mv&&!ui.menu&&!ui.msg&&!fade&&tick%30==12){const m=G.party.find(evoMa);if(m){run(async()=>{await evoCheck(m);mode='world';SCR=null;mapMusic();await fadeTo(0,320);save();});return;}
 if(NEWV&&!NVT&&!NET.on){NVT=1;run(async()=>{AU.sfx('save');if(await novaVer(1))return;await say('Dobře, počká na tebe. Najdeš ji ve START pod zvonkem.');});return;}}f();};}
/* ---------- nová verze hry se nabídne i během hraní ---------- */
let NVT=0;
async function novaVer(sam){if(!await yes(sam?'Stáhla se nová verze MILMONu! Přepnout na ni hned? Postup se uloží.':'Přepnout na novou verzi? Postup se uloží a hra se sama otevře znovu.'))return false;save();AU.sfx('save');show('Ukládám a otvírám novou verzi…');await wait(700);UPD=true;try{NEWW&&NEWW.postMessage('hned');}catch(e){}await wait(6000);location.reload();return true;}
/* ---------- kolik má trenér Milmonů: řada míčků pod panelem soupeře, na začátku souboje i ta tvoje ---------- */
const TRMC={};
function trMic(x,y,z){let c=TRMC[z];if(!c){if(!IMG.balls)return;const k=document.createElement('canvas'),g0=g,q=OY;k.width=k.height=26;g=k.getContext('2d',{willReadFrequently:true});g.imageSmoothingEnabled=false;try{OY=0;drawBall(0,13,13);}finally{g=g0;OY=q;}if(!z){const X=k.getContext('2d'),I=X.getImageData(0,0,26,26),D=I.data;for(let i=0;i<D.length;i+=4)if(D[i+3]){const L=Math.round((D[i]*.3+D[i+1]*.59+D[i+2]*.11)*.62)+14;D[i]=L;D[i+1]=L;D[i+2]=L+10;}X.putImageData(I,0,0);}c=TRMC[z]=k;}g.drawImage(c,RP(x-13),RP(y-13));}
/* L = tým, x = kraj řady, s = směr, odkud přijedou (1 zleva, -1 zprava) */
function trRada(L,x,y,s,t){const u=i=>{const q=clamp((t-i*5)/14,0,1);return(1-q)*(1-q)*-260*s;},n=6,d=20,o=u(0);rr(x-12+o,y+8,n*d+4,5,'rgba(20,16,32,.55)');r(x-10+o,y+9,n*d,2,'#f4ecd8');for(let i=0;i<n;i++){const j=s>0?i:n-1-i,X=x+j*d+u(i),m=L[i];if(m){const hop=t<i*5+22?-Math.abs(Math.sin(clamp((t-i*5-14)/8,0,1)*Math.PI))*4:0;trMic(X,y+hop,m.hp>0?1:0);}else{r(X-4,y-1,8,4,'rgba(20,16,32,.55)');r(X-3,y,6,2,'rgba(255,255,255,.5)');}}}
{const f=drawVb;drawVb=function(){f();const b=B;if(!b||!b.tr||b.dv||b.cut||b.in>0||!Array.isArray(b.foes))return;if(b.trT==null){b.trT=tick;}const t=tick-b.trT;trRada(b.foes,36,26+OY*.94+66,1,t);const ja=b.fx.me.nohud||!(b.hud>0);if(ja&&b.pl<260&&!b.solo)trRada(b.mine||G.party,360,206,-1,t);};}
