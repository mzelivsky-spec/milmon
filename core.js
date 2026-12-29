'use strict';
let WORLD=WORLDS.world;let VW=480;const T=28,Z=3;/* EX = výška navíc na mobilu drženém na výšku, VE = výška celého obrazu, OY = jeho vršek, když se kreslí nabídky */let EX=0,VE=320,OY=0,BZ=1,FSC=0,LBX=0;
const cv0=document.getElementById('c');let g=cv0.getContext('2d',{alpha:false});
/* kreslí se rovnou ve vyšším rozlišení (KS bodů na jeden herní bod), aby bylo písmo i figurky ostré */
let KS=3;function setRes(k){KS=k;cv0.width=VW*k;cv0.height=VE*k;g.setTransform(k,0,0,k,0,0);g.imageSmoothingEnabled=false;if(typeof WKC!='undefined')WKC.clear();}
function setEx(e){if(e==EX)return;EX=e;VE=320+e;BZ=1+.08*e/88;if(typeof WRP!='undefined')WRP=null;setRes(KS);}
const plno=()=>g.fillRect(0,OY,480,VE);
const RP=v=>Math.round(v*KS)/KS;
const IMG={},FILES=['objects','mons','monsb','monsc','monsd','mini','chars','fx','battle','balls','lab','center','home','h3','h4','obs','gym','gym2','gym3','h1','h2','cave','temple','stones','items','deco','odznaky','kraj4','gym4','gym5','gym6','krater','kolo','sen','tron','lost','logo','logo2','typy','studna'];
// země regionů se načítají až když jsou potřeba (šetří paměť telefonu)
const GN={world:'ground',w1:'g1_',w2:'g2_'},GL={};
function loadImg(f){if(IMG[f])return Promise.resolve();return GL[f]||(GL[f]=new Promise((res,rej)=>{const i=new Image();i.onload=()=>{IMG[f]=i;delete GL[f];res();};i.onerror=()=>{delete GL[f];rej(f);};i.src='assets/'+f+'.png';}));}
async function needGround(m,s){const n=GN[m]+s;for(let q=0;q<4;q++){try{await loadImg(n);break;}catch(e){await wait(500);}}for(const k in IMG)if(/^(ground|g\d_)\d$/.test(k)&&!k.startsWith(GN[m]))delete IMG[k];}
const CW=236,CH=164;
/* druhý atlas: od druhu 240 (monsc předek, monsd záda) */
const M2=240,monA=(id,back)=>{const j=id<M2?id:id-M2;return[id<M2?(back?IMG.monsb:IMG.mons):back?IMG.monsd:IMG.monsc,j%MC*CW,Math.floor(j/MC)*CH];};
let tick=0,mode='load',G=null,B=null,SCR=null,fade=0,fadeC='10,12,24',busy=0,mv=null,stepN=0,parts=[],shake=0;
const R=Math.random,ri=(a,b)=>a+Math.floor(R()*(b-a+1)),clamp=(v,a,b)=>Math.max(a,Math.min(b,v)),pickW=(o)=>{let s=0;for(const k in o)s+=o[k];let r=R()*s;for(const k in o){r-=o[k];if(r<=0)return k;}return Object.keys(o)[0];};
/* ---------- text ---------- */
/* písmo: Baloo 2 (čitelné), nebo Jersey (retro, volba v Nastavení). hs = zúžení, by = účaří od horního okraje řádku */
const FNTS={cit:{font:["600 16.8px Baloo",.93,16],fonts:["600 13.6px Baloo",.94,11.9]},retro:{font:["20px Jersey",1,16.1],fonts:["15.5px Jersey",1,11.9]}};let FNT=FNTS.cit;
const mcx=document.createElement('canvas').getContext('2d'),TWC=new Map();
function tw(s,f){s=String(s);const q=FNT[f||'font'],k=q[0]+s;let w=TWC.get(k);if(w==null){mcx.font=q[0];w=mcx.measureText(s).width*q[1];if(TWC.size>4000)TWC.clear();TWC.set(k,w);}return w;}
function txt(s,x,y,c,o){if(PXD)return pxTxt(()=>txt(s,x,y,c,o));o=o||{};if(SVT){c=SVT[c]||c;if(o.sh&&SVT[o.sh])o=Object.assign({},o,{sh:SVT[o.sh]});}const f=o.f||'font',q=FNT[f];s=String(s);if(o.al=='center')x-=tw(s,f)/2;if(o.al=='right')x-=tw(s,f);g.save();g.font=q[0];g.translate(RP(x),RP(y+q[2]));g.scale(q[1],1);
 if(o.sh){g.fillStyle=o.sh;g.fillText(s,.9/q[1],.9);}g.fillStyle=c||'#303848';g.fillText(s,0,0);g.restore();}
const small=(s,x,y,c,o)=>txt(s,x,y,c,Object.assign({f:'fonts'},o||{}));
const bigW=(s,k)=>{mcx.font='20px Jersey';return mcx.measureText(s).width*k;};
function big(s,x,y,k,c){if(PXD)return pxTxt(()=>big(s,x,y,k,c));g.save();g.font=20*k+'px Jersey';g.textAlign='center';g.fillStyle=c;g.fillText(s,x,y+20*k);g.restore();}
function wrap(t,w,f){const out=[];for(const p of String(t).split('\n')){let l='';for(const a of p.split(' ')){const n=l?l+' '+a:a;if(tw(n,f)>w&&l){out.push(l);l=a;}else l=n;}out.push(l);}return out;}
/* ---------- okna ---------- */
/* přebarvení obrazovek, plní vzhled.js, platí jen po dobu jednoho snímku */
let SVR=null,SVT=null;
const r=(x,y,w,h,c)=>{if(SVR&&SVR[c])c=SVR[c];if(EX&&y<=0&&y+h>=320){if(OY<0&&w>=480&&c&&c[0]=='#')FSC=1;y+=OY;h+=EX;}g.fillStyle=c;g.fillRect(RP(x),RP(y),RP(w),RP(h));};
function rr(x,y,w,h,c){r(x+2,y,w-4,h,c);r(x,y+2,w,h-4,c);}
function win(x,y,w,h){rr(x,y,w,h,'#3a4258');rr(x+2,y+2,w-4,h-4,'#e8bc68');rr(x+4,y+4,w-8,h-8,'#6a7088');rr(x+8,y+6,w-16,h-12,'#ffffff');r(x+8,y+6,w-16,2,'#dfe4ee');}
function navy(x,y,w,h){r(x,y,w,h,'#30343c');rr(x+4,y+4,w-8,h-8,'#c8a048');rr(x+8,y+8,w-16,h-16,'#e4e0ec');r(x+12,y+12,w-24,h-24,'#2c5068');r(x+12,y+12,w-24,2,'#24425a');}
function gold(x,y,w,h){r(x,y,w,h,'#5a4028');r(x+2,y+2,w-4,h-4,'#d8a860');r(x+4,y+4,w-8,h-8,'#a87840');r(x+6,y+6,w-12,h-12,'#f8f8fc');r(x+6,y+6,w-12,2,'#dcdce8');for(const[a,b]of[[x,y],[x+w-10,y],[x,y+h-10],[x+w-10,y+h-10]]){r(a,b,10,10,'#5a4028');r(a+2,b+2,6,6,'#f0cc80');r(a+4,b+4,2,2,'#a87840');}}
function hudBox(x,y,w,h,side){r(x+(side?-14:10),y+h-4,w+4,8,'#50585c');for(let i=0;i<6;i++)r(side?x-14-i*2:x+w+14+i*2-2,y+h-2+i-2,2,6-i,'#50585c');rr(x,y,w,h,'#2c4020');rr(x+2,y+2,w-4,h-4,'#d8d0a8');rr(x+4,y+4,w-8,h-8,'#f8f4d8');}
function arrow(x,y,c){for(let i=0;i<5;i++)r(x+i*2,y+i,2,10-i*2,c||'#303848');}
function hpBar(x,y,w,f,num){rr(x,y,w+26,10,'#485860');small('HP',x+4,y-3,'#f8b040');r(x+20,y+2,w+4,6,'#ffffff');r(x+22,y+3,w,4,'#485058');const c=f>.5?'#58d080':f>.2?'#f8c830':'#f05838',c2=f>.5?'#38a860':f>.2?'#d09818':'#b83820';const p=f<=0?0:Math.max(1,Math.round(w*clamp(f,0,1)));r(x+22,y+3,p,4,c);r(x+22,y+6,p,1,c2);}
/* znaky typů: 15 bodů do štítků, 26 bodů samostatně (assets/typy.png) */
const ZNT='NLFWEIGASHDPKMBCOT';function znakT(t,x,y,v){const i=ZNT.indexOf(t),n=v?26:15;if(i>=0&&IMG.typy)g.drawImage(IMG.typy,i*26,v?17:0,n,n,RP(x-n/2),RP(y-n/2),n,n);}
function badge(t,x,y,w){const sv=[SVR,SVT];SVR=SVT=null;badge1(t,x,y,w||48);[SVR,SVT]=sv;}
function badge1(t,x,y,w){rr(x,y,w,14,'#38405a');rr(x+1,y+1,w-2,12,TYPES[t].c);r(x+3,y+2,w-6,2,'rgba(255,255,255,.35)');znakT(t,x+5.5,y+7);const n=TYPES[t].n,W_=w-16,q=Math.min(1,W_/tw(n,'fonts')),X=x+13.5+W_/2;if(q<1){g.save();g.translate(X,0);g.scale(q,1);g.translate(-X,0);}small(n,X,y-1,'#ffffff',{al:'center',sh:'#38405a'});if(q<1)g.restore();}
function stBadge(s,x,y){if(!STN[s])return;rr(x,y,28,12,STN[s][1]);small(STN[s][0],x+14,y-2,'#fff',{al:'center'});}
/* ---------- vstup ---------- */
const keys={},pressed={},hold={},DK=['down','up','left','right'],DX=[0,0,-1,1],DY=[1,-1,0,0];
function press(k){AU.init();AU.resume();if(!keys[k]){pressed[k]=true;hold[k]=0;}keys[k]=true;}
function release(k){keys[k]=false;}
/* ---------- async UI ---------- */
const ui={msg:null,menu:null},anims=[];
function anim(ms,fn){return new Promise(res=>anims.push({ms,fn,t:0,res}));}
const wait=ms=>anim(ms,()=>{});
const MW=()=>mode=='battle'?440:434;
const voc=n=>{if(/[aA]$/.test(n))return n.slice(0,-1)+'o';if(/[ei]e?$|[íýéoóuúy]$/i.test(n))return n;if(/ek$/.test(n)&&n.length>3)return n.slice(0,-2)+'ku';if(/el$/.test(n)&&/(Pav|Kar)el$/.test(n))return n.slice(0,-2)+'le';if(/tr$/.test(n))return n.slice(0,-1)+'ře';if(/[kgh]$|ch$/.test(n))return n+'u';if(/[šžčřjcďťň]$/.test(n))return n+'i';return n+'e';},nameT=t=>String(t).split('\u0001').map((s,i)=>i&1||!G||!G.name||G.name=='Milan'?s:s.replace(/Milane/g,voc(G.name)).replace(/Milan(?![a-zěščřžýáíéúů])/g,G.name)).join('');
function say(t,o){t=nameT(femT(t));return new Promise(res=>{const L=wrap(t,MW()),p=[],n=mode=='battle'?3:3;for(let i=0;i<L.length;i+=n)p.push(L.slice(i,i+n));ui.msg=Object.assign({p,i:0,n:0,res},o||{});});}
function show(t){t=nameT(femT(t));const w=mode=='battle'?200:MW();ui.msg={p:[wrap(t,w).slice(0,3)],i:0,n:1e9,res:null};}
function choose(items,o){return new Promise(res=>{ui.menu=Object.assign({items,i:0,top:0,x:300,y:8,w:172,cols:1,rows:Math.min(items.length,8),cancel:true,res},o||{});if(ui.menu.i>=ui.menu.rows)ui.menu.top=ui.menu.i-ui.menu.rows+1;});}
async function yes(q){show(q);const i=await choose(['Ano','Ne'],{x:380,y:172,w:90});ui.msg=null;return i==0;}
async function run(f){if(!busy&&G&&G.party&&G.party.length&&mode=='world'&&performance.now()-savAt>1500)autoSave(1);busy++;try{await f();}catch(e){console.error(e);}finally{busy--;if(!busy)ui.msg=null;}}
async function fadeTo(a,ms,c){fadeC=c||'10,12,24';const f=fade;await anim(ms||260,t=>{fade=f+(a-f)*t;});}
function drawMsg(){const m=ui.msg;if(!m)return;const bt=mode=='battle';const L=m.p[m.i];let n=m.n;let x,y,c,sh;if(bt){x=22;y=247;c='#f8f8f8';sh='#685870';}else{win(8,234,464,80);x=24;y=244;c='#303848';sh='#d0d4e0';}
 L.forEach((l,i)=>{if(n>0)txt(l.slice(0,Math.floor(n)),x,y+i*21,c,{sh});n-=l.length;});
 if(m.res&&n>=0&&!m.auto&&(tick>>4)&1){const X=bt?452:446,Y=bt?298:296;for(let i=0;i<4;i++)r(X+i,Y+i*2,8-i*2,2,'#e05858');}}
function drawMenu(){const u=ui.menu;if(!u)return;if(u.draw){u.draw(u.i,u);return;}const h=u.rows*22+18;if(u.cols>1){return;}gold(u.x,u.y,u.w,h);
 for(let k=0;k<u.rows;k++){const it=u.items[u.top+k];if(it==null)break;const o=typeof it=='string'?{t:it}:it,Y=u.y+9+k*22,ox=u.ic?46:28;if(u.top+k==u.i){rr(u.x+8,Y-1,u.w-(u.items.length>u.rows?21:16),21,'#fff0c4');arrow(u.x+12,Y+5);}if(u.ic)u.ic(o.t,u.x+26,Y+2);txt(o.t,u.x+ox,Y,o.dim?'#a0a4b4':'#303848',{sh:'#d8d8e4'});if(o.r)txt(o.r,u.x+u.w-14,Y,o.dim?'#a0a4b4':'#5868a0',{al:'right',sh:'#d8d8e4'});}
 if(u.items.length>u.rows){const H=h-24,s=Math.max(10,H*u.rows/u.items.length);r(u.x+u.w-10,u.y+12+(H-s)*u.top/(u.items.length-u.rows),3,s,'#a87840');}}
/* předkreslený kus obrazu: fn kreslí do vlastního plátna w×h, podruhé už se jen kopíruje */
const PKC=new Map();function kus(k,w,h,fn){k+='@'+KS;let q=PKC.get(k);if(!q){if(PKC.size>60)PKC.clear();q=document.createElement('canvas');q.width=Math.ceil(w*KS);q.height=Math.ceil(h*KS);const g0=g;g=q.getContext('2d');g.scale(KS,KS);g.imageSmoothingEnabled=false;try{fn();}finally{g=g0;}PKC.set(k,q);}return q;}
/* ---------- kreslení tvorů ---------- */
const tc=document.createElement('canvas');tc.width=CW;tc.height=CH;const tg=tc.getContext('2d');
// dýchání: horní část spritu se posune o 1 px, žádné rozmazání
function monSrc(id,back,sh){if(sh>1)return[skinUp(skinS(id,back,sh)).bc,0,0];const c=sh&&shinyCv(id,back);return c?[c,0,0]:monA(id,back);}
function drawMon(id,cx,by,o){o=o||{};let[src,X,Y]=monSrc(id,o.back,o.sh);const sk=o.sh>1&&!(o.a<.5)&&!o.plain?skinS(id,o.back,o.sh):null,ka=sk?(1-(o.w||0)*.85)*(1-(o.dark||0)):0;const h=META.mons[id][o.back?3:1],ph=o.still?0:(Math.sin(tick*.055+id*1.7)+1)/2*(o.back?2:1.6),cut=Math.round(CH-h*.42);
 if(o.w>0||o.dark>0){tg.globalCompositeOperation='source-over';tg.clearRect(0,0,CW,CH);tg.drawImage(src,X,Y,CW,CH,0,0,CW,CH);tg.globalCompositeOperation='source-atop';tg.fillStyle=o.w>0?`rgba(${o.wc||'255,255,255'},${o.w})`:`rgba(16,20,40,${o.dark})`;tg.fillRect(0,0,CW,CH);src=tc;X=0;Y=0;}
 g.save();if(o.a!=null)g.globalAlpha=o.a;const s=o.s==null?1:o.s,x=RP(cx-CW/2*s),y=RP(by-CH*s);
 if(o.flip){g.translate(RP(cx)*2,0);g.scale(-1,1);}if(o.rot){g.translate(cx,by);g.rotate(o.rot);g.translate(-cx,-by);}
 const zv=ZVT[id]&&!o.plain&&!o.still&&!(o.a<.85)&&!(o.w>.25)&&!(o.dark>0)&&s>=.62&&src!=tc?[src,X,Y]:null;if(zv)zvE(id,o.back,cx,by,s,0,zv);
 if(sk)auraB(sk,x,y,s,ka);
 if(s!=1){g.imageSmoothingEnabled=s*KS!=Math.round(s*KS);g.drawImage(src,X,Y,CW,CH,x,y,CW*s,CH*s);}else{const p=RP(ph);g.drawImage(src,X,Y,CW,cut,x,y+p,CW,cut-p*.5);g.drawImage(src,X,Y+cut,CW,CH-cut,x,y+cut-(p?.34:0),CW,CH-cut+(p?.34:0));}if(sk)auraF(sk,x,y,s,ka);if(zv)zvE(id,o.back,cx,by,s,1,zv);g.restore();}
/* zmenšené figurky (parťák na mapě, seznamy): z plné grafiky, hladce a s tmavým obrysem */
const WKC=new Map();
function smallCv(id,back,sh,s){const k=id+(back?'b':'f')+(sh||'')+Math.round(s*1000);let q=WKC.get(k);if(q)return q;const[src,X,Y]=monSrc(id,back,sh),z=s*KS,w=Math.ceil(CW*z),h=Math.ceil(CH*z);q=document.createElement('canvas');q.width=w+8;q.height=h+8;const a=document.createElement('canvas');a.width=w+8;a.height=h+8;const x=a.getContext('2d'),y=q.getContext('2d');x.imageSmoothingEnabled=true;x.imageSmoothingQuality='high';x.drawImage(src,X,Y,CW,CH,4,4,w,h);
 const o=document.createElement('canvas');o.width=w+8;o.height=h+8;const v=o.getContext('2d');v.drawImage(a,0,0);v.globalCompositeOperation='source-in';v.fillStyle='#201c34';v.fillRect(0,0,w+8,h+8);const e=Math.max(1,KS*.5);for(let i=0;i<8;i++)y.drawImage(o,Math.cos(i*.785)*e,Math.sin(i*.785)*e);y.drawImage(a,0,0);if(WKC.size>90)WKC.delete(WKC.keys().next().value);WKC.set(k,q);return q;}
function drawSmall(id,cx,by,s,o){o=o||{};const q=smallCv(id,o.back,o.sh,s),w=q.width/KS,h=q.height/KS;g.save();g.translate(RP(cx),RP(by));if(o.rot)g.rotate(o.rot);g.scale((o.flip?-1:1)*(o.sx||1),o.sy||1);g.imageSmoothingEnabled=!!(o.rot||o.sx||o.sy);if(o.a!=null)g.globalAlpha=o.a;g.drawImage(q,-w/2,-h+4/KS,w,h);g.restore();}
const walkS=(id,back)=>{const M=META.mons[id],h=M[back?3:1],w=M[back?2:0];return Math.min(clamp(20+h*.27,32,64)/h,82/w);};
/* parťák na mapě: vpřed je vidět zepředu, nahoru zezadu, při chůzi poskakuje */
function drawWalk(id,cx,by,dir,go,sh,ph){const back=dir==1,s=walkS(id,back),t=tick*.36+(ph||0),hop=go?Math.abs(Math.sin(t))*4:0,b=go?Math.sin(t*2)*.035:Math.sin(tick*.06+(ph||0))*.018,w=Math.min(33,META.mons[id][back?2:0]*s*.34);g.fillStyle='rgba(18,34,22,.28)';g.beginPath();g.ellipse(cx,by-1,w*(1-hop*.04),4.2,0,0,7);g.fill();const sk=sh>1?skinS(id,back,sh):null;if(sk)walkAura(sk,cx,by-hop,s,dir==3||(back&&id%2),0);drawSmall(id,cx,by-hop,s,{back,sh,flip:dir==3||(back&&id%2),rot:go?Math.sin(t)*.07:0,sx:1-b,sy:1+b});if(sk)walkAura(sk,cx,by-hop,s,dir==3||(back&&id%2),1);if(sh==1&&tick%24<2)part({x:cx-16+R()*32,y:by-10-R()*34,l:22,c:'#fff4b0',star:1,s:5});}
function drawIcon(id,x,y,flip,ph,sh){const M=META.mons[id],s=Math.min(54/M[0],46/M[1],.62);drawSmall(id,x+28,y+47+(ph||0),s,{flip,sh});}
function monThumb(c,id){const x=c.getContext('2d'),[src,X,Y]=monSrc(id),M=META.mons[id],s=Math.min(c.width/M[0],c.height/M[1]);x.imageSmoothingEnabled=true;x.imageSmoothingQuality='high';x.drawImage(src,X,Y,CW,CH,c.width/2-CW*s/2,c.height-CH*s,CW*s,CH*s);}
function drawBall(k,x,y,rot){g.drawImage(IMG.balls,((Math.round(rot||0)%8)+8)%8*24,k*24,24,24,RP(x-12),RP(y-12),24,24);}
/* ---------- částice ---------- */
function part(o){parts.push(Object.assign({x:0,y:0,vx:0,vy:0,g:0,l:30,t:0,c:'#fff',s:2},o));}
function stepParts(){for(const p of parts){p.t++;p.x+=p.vx;p.y+=p.vy;p.vy+=p.g;}parts=parts.filter(p=>p.t<p.l);}
function drawParts(f){for(const p of parts){if(f!=null&&(p.star?1:0)!=f)continue;const s=p.shr?Math.max(1,p.s*(1-p.t/p.l)):p.s;if(p.star){const k=Math.round(p.s*(1-Math.abs(p.t/p.l*2-1)));r(p.x-k,p.y,k*2+1,1,p.c);r(p.x,p.y-k,1,k*2+1,p.c);if(k>2)r(p.x-1,p.y-1,3,3,'#fff');}else if(p.leaf){const f=(p.t>>2)&3;r(p.x,p.y,f&1?4:2,f&1?2:4,p.c);r(p.x+1,p.y+1,1,1,'rgba(255,255,255,.4)');}else if(p.ring){g.strokeStyle=p.c;g.lineWidth=1;g.beginPath();g.arc(Math.round(p.x),Math.round(p.y),p.s,0,7);g.stroke();}else r(p.x,p.y,s,s,p.c);}}
/* ---------- pouto ---------- */
const bond=m=>m.bo==null?40:m.bo,hearts=m=>clamp(Math.floor(bond(m)/50),0,5),addBo=(m,n)=>{if(n>0&&(dev('pouto')||(evNow()||{}).k=='valentyn'))n*=2;m.bo=clamp(bond(m)+n,0,255);};
function heart(x,y,c,s){s=s||1;['.##.##.','#######','#######','.#####.','..###..','...#...'].forEach((l,j)=>[...l].forEach((q,i)=>{if(q=='#')r(x+i*s,y+j*s,s,s,c);}));}
function drawHearts(m,x,y){const n=hearts(m);for(let i=0;i<5;i++)heart(x+i*13,y,i<n?'#f05878':'rgba(40,40,60,.25)',1.5);}
/* ---------- pravidla ---------- */
const xpAt=L=>Math.floor(.8*L*L*L);
function stats(m){const s=stats0(m);if(m.tt)s.hp=Math.round(s.hp*m.tt);if(m.hx)s.hp=Math.round(s.hp*m.hx);if(RUN&&RUN.on&&G.party.includes(m))for(const k in RUN.b)s[k]=Math.round(s[k]*RUN.b[k]);return s;}
function stats0(m){const b=SP[m.id].b,L=m.lv,q=m.bs||1,f=(v,i)=>Math.floor((2*v*q+(m.iv?m.iv[i]:8))*L/100)+5;return{hp:Math.floor((2*b.hp*q+(m.iv?m.iv[0]:8))*L/100)+L+10,atk:f(b.atk,1),def:f(b.def,2),mag:f(b.mag,3),spd:f(b.spd,4)};}
function mk(id,lv){const m={id,lv,xp:xpAt(lv),iv:[0,0,0,0,0].map(()=>ri(0,15)),mv:[],st:null,sl:0};const l=SP[id].ls.filter(x=>x[0]<=lv).map(x=>x[1]);[...new Set(l)].slice(-4).sort((p,q)=>{const v=k=>MV[k].p*(SP[id].t.includes(MV[k].t)?1.5:1);return v(q)-v(p);}).forEach(k=>m.mv.push({id:k,pp:MV[k].pp}));m.hp=stats(m).hp;return m;}
const nm=m=>m.nn||SP[m.id].n;
function eff(t,x){let e=1;for(const d of typeof x=='object'?tOf(x):SP[x].t){const v=EFF[t][d];e*=v==null?1:v;}return e;}
const sm=n=>n>=0?(2+n)/2:2/(2-n);
function newGame(){return{v:1,map:'world',x:10,y:51,dir:0,season:0,steps:0,money:1000,party:[],box:[],bag:{},seen:{},got:{},beat:{},items:{},f:{p48:1,p50:1,p51:1,p52:1,p53:1,p54:1,p55:1,p56:1,p57:1,p58:1,p59:1,p60:1,p75:1},q:{},bu:{},vis:{},exp:[],rep:0,badge:0,name:'Milan',mus:true,t:0};}
const SLOT=(()=>{try{const n=+localStorage.getItem('milmon_slot');return n==2||n==3?n:1;}catch(e){return 1;}})(),SAVE='milmon_gba_v1'+(SLOT>1?'_s'+SLOT:''),IK=SLOT>1?'s'+SLOT+'_':'';let RUN=null,SPX=1;
/* ---------- ukládání: hlavní uložení, kopie v druhém úložišti a pět starších záloh ---------- */
let savT=0,savAt=0,savOk=true,idb=null;
const okG=o=>!!(o&&typeof o=='object'&&Array.isArray(o.party)&&o.bag&&o.got&&typeof o.map=='string');
/* fúze z verze 4.0 se při načtení rozdělí zpátky na dva Milmony */
function noFuse(o){const sp=m=>{if(!m||!(m.id>=100000))return[m];const a=Math.floor((m.id-100000)/1000),b=(m.id-100000)%1000,d=m.fa&&m.fb?Math.max(0,m.lv-Math.round((m.fa.lv+m.fb.lv)/2)):0;return[[a,m.fa],[b,m.fb]].map(([id,q],i)=>{const c=q?JSON.parse(JSON.stringify(q)):mk(id,m.lv);c.id=id;if(q&&d){c.lv=Math.min(100,c.lv+d);c.xp=xpAt(c.lv);}delete c.it;if(!i&&m.it)c.it=m.it;if(!q&&!i&&m.sh)c.sh=1;c.st=null;c.hp=stats(c).hp;return c;});};
 if(![...o.party,...(o.box||[]),...(o.exp||[]).map(e=>e.m),...(o.eggs||[])].some(m=>m&&m.id>=100000)&&!o.fus)return o;o.box=o.box||[];const P=[];for(const m of o.party){const q=sp(m);P.push(q[0]);if(q[1])o.box.push(q[1]);}o.party=P;o.box=o.box.flatMap(sp);for(const e of o.exp||[]){const q=sp(e.m);e.m=q[0];if(q[1])o.box.push(q[1]);}for(const e of o.eggs||[])if(e.id>=100000)e.id=Math.floor((e.id-100000)/1000);for(const m of[...o.party,...o.box])o.got[m.id]=o.seen[m.id]=1;delete o.fus;if(o.rz&&o.rz.m==2)o.rz.m=1;return o;}
const parseG=t=>{try{const o=JSON.parse(t);return okG(o)?noFuse(o):null;}catch(e){return null;}};
const save=()=>{let ok=false;try{G.sv=Date.now();const t=JSON.stringify(G);try{localStorage.setItem(SAVE,t);ok=true;}catch(e){}if(idbPut(IK+'main',t))ok=true;}catch(e){}savOk=ok;savAt=performance.now();if(ok)savT=50;return ok;};
const load=()=>{try{return parseG(localStorage.getItem(SAVE));}catch(e){return null;}};
function idbOpen(){return new Promise(res=>{try{const q=indexedDB.open('milmon',1);q.onupgradeneeded=()=>q.result.createObjectStore('s');q.onsuccess=()=>{idb=q.result;res(true);};q.onerror=q.onblocked=()=>res(false);setTimeout(()=>res(false),1500);}catch(e){res(false);}});}
function idbPut(k,v){if(!idb)return false;try{idb.transaction('s','readwrite').objectStore('s').put(v,k);return true;}catch(e){return false;}}
function idbGet(k){return new Promise(res=>{if(!idb)return res(null);try{const q=idb.transaction('s').objectStore('s').get(k);q.onsuccess=()=>res(q.result||null);q.onerror=()=>res(null);setTimeout(()=>res(null),1500);}catch(e){res(null);}});}
const backups=()=>{const o=[];for(let i=0;i<5;i++)try{const q=JSON.parse(localStorage.getItem(SAVE+'_b'+i));if(q&&parseG(q.d))o.push(Object.assign(q,{i}));}catch(e){}return o.sort((a,b)=>b.t-a.t);};
function backup(o,n){if(!okG(o)||!o.party.length)return false;try{const L=backups(),d=JSON.stringify(o),free=[0,1,2,3,4].find(i=>!L.some(q=>q.i==i)),i=free!=null?free:L[L.length-1].i,v=JSON.stringify({t:Date.now(),n,d});localStorage.setItem(SAVE+'_b'+i,v);idbPut(IK+'b'+i,v);return true;}catch(e){return false;}}
async function loadBest(){let a=load();const b=parseG(await idbGet(IK+'main'));if(b&&(!a||(b.sv||0)>(a.sv||0)))a=b;if(!a){for(let i=0;i<5;i++){const v=await idbGet(IK+'b'+i);try{if(v&&!localStorage.getItem(SAVE+'_b'+i))localStorage.setItem(SAVE+'_b'+i,v);}catch(e){}}const L=backups();if(L.length)a=parseG(L[0].d);}return a;}
/* ---------- třpytivé zbarvení ---------- */
/* třpytivá barva stejná pro celou sváteční rodinu */
/* sněhulákům led zesmaragdoví a kabát zčervená, číslo = posun odstínu, funkce = nový odstín */
const SHV=(h,q,M)=>h>.572&&q>.30&&M<.86?.985:.44,SHO={233:SHV,234:SHV,235:.28,236:.28,237:.72,238:.72,239:.25,240:.25,241:.25,242:.5,243:.5,244:.5,245:.86,246:.86,247:.86,248:h=>h>.3&&h<.75?.90:.24,249:.76,250:h=>h>.5&&h<.90?.975:.13};const SHC=new Map();
function shinyPix(d,id){const h0=SHO[id]!=null?SHO[id]:[.5,.36,.62,.44,.28,.72][id%6];
  for(let i=0;i<d.length;i+=4){if(!d[i+3])continue;const R0=d[i]/255,G0=d[i+1]/255,B0=d[i+2]/255,M=Math.max(R0,G0,B0),m=Math.min(R0,G0,B0),c=M-m;let h=0;if(c>0)h=M==R0?((G0-B0)/c+6)%6:M==G0?(B0-R0)/c+2:(R0-G0)/c+4;h=typeof h0=='function'?h0(h/6,M?c/M:0,M)*6:(h/6+h0)%1*6;const s2=Math.min(c*1.12+(M>.75&&c<.12?.05:0),M),lo=M-s2,X=s2*(1-Math.abs(h%2-1)),t=h<1?[s2,X,0]:h<2?[X,s2,0]:h<3?[0,s2,X]:h<4?[0,X,s2]:h<5?[X,0,s2]:[s2,0,X],y0=.3*R0+.59*G0+.11*B0,y1=.3*(t[0]+lo)+.59*(t[1]+lo)+.11*(t[2]+lo),k2=(y0-y1)*.55;for(let j=0;j<3;j++)d[i+j]=clamp(Math.round((t[j]+lo+k2)*255),0,255);}}
function shinyCv(id,back){const k=id+(back?'b':'f');if(SHC.has(k))return SHC.get(k);let q=null;try{q=document.createElement('canvas');q.width=CW;q.height=CH;const x=q.getContext('2d',{willReadFrequently:true});x.drawImage(...monA(id,back),CW,CH,0,0,CW,CH);const im=x.getImageData(0,0,CW,CH);shinyPix(im.data,id);
  x.putImageData(im,0,0);}catch(e){q=null;}if(SHC.size>10)SHC.delete(SHC.keys().next().value);SHC.set(k,q);return q;}
const give=(k,n)=>{G.bag[k]=(G.bag[k]||0)+n;if(G.bag[k]<=0)delete G.bag[k];};
const healAll=()=>G.party.forEach(m=>{m.hp=stats(m).hp;m.st=null;m.mv.forEach(q=>q.pp=MV[q.id].pp);});
const seen=id=>{G.seen[id]=1;},got=id=>{G.seen[id]=1;G.got[id]=1;};
