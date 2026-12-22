'use strict';
let WORLD=WORLDS.world;const VW=480,VH=320,T=28,Z=3;
const cv0=document.createElement('canvas');cv0.width=VW;cv0.height=VH;const g=cv0.getContext('2d');
const IMG={},FILES=['objects','mons','icons','chars','fx','battle','balls','font','fonts','lab','center','gym','gym2','gym3','h1','h2','cave','temple','stones'];
// země regionů se načítají až když jsou potřeba (šetří paměť telefonu)
const GN={world:'ground',w1:'g1_',w2:'g2_'},GL={};
function loadImg(f){if(IMG[f])return Promise.resolve();return GL[f]||(GL[f]=new Promise((res,rej)=>{const i=new Image();i.onload=()=>{IMG[f]=i;delete GL[f];res();};i.onerror=()=>{delete GL[f];rej(f);};i.src='assets/'+f+'.png';}));}
async function needGround(m,s){const n=GN[m]+s;for(let q=0;q<4;q++){try{await loadImg(n);break;}catch(e){await wait(500);}}for(const k in IMG)if(/^(ground|g\d_)\d$/.test(k)&&!k.startsWith(GN[m]))delete IMG[k];}
const CW=232,CH=136;
let tick=0,mode='load',G=null,B=null,SCR=null,fade=0,fadeC='10,12,24',busy=0,mv=null,stepN=0,parts=[],shake=0;
const R=Math.random,ri=(a,b)=>a+Math.floor(R()*(b-a+1)),clamp=(v,a,b)=>Math.max(a,Math.min(b,v)),pickW=(o)=>{let s=0;for(const k in o)s+=o[k];let r=R()*s;for(const k in o){r-=o[k];if(r<=0)return k;}return Object.keys(o)[0];};
/* ---------- text ---------- */
const FC={};
function fontCv(f,c){const k=f+c;if(FC[k])return FC[k];const im=IMG[f],q=document.createElement('canvas');q.width=im.width;q.height=im.height;const x=q.getContext('2d');x.drawImage(im,0,0);x.globalCompositeOperation='source-in';x.fillStyle=c;x.fillRect(0,0,q.width,q.height);return FC[k]=q;}
function tw(s,f){const m=META[f||'font'];let w=0;for(const c of String(s))w+=c==' '?m.sp:(m.g[c]||m.g['?'])[2];return w;}
function txt(s,x,y,c,o){o=o||{};const f=o.f||'font',m=META[f];s=String(s);if(o.al=='center')x-=tw(s,f)/2;if(o.al=='right')x-=tw(s,f);x=Math.round(x);y=Math.round(y);
 const run=(cv,dx,dy)=>{let X=x+dx;for(const ch of s){if(ch==' '){X+=m.sp;continue;}const q=m.g[ch]||m.g['?'];g.drawImage(cv,q[0],0,q[1],m.h,X-2,y+dy-4,q[1],m.h);X+=q[2];}};
 if(o.sh){const s2=fontCv(f,o.sh);run(s2,1,1);if(f=='font')run(s2,0,1),run(s2,1,0);}run(fontCv(f,c||'#303848'),0,0);}
const small=(s,x,y,c,o)=>txt(s,x,y,c,Object.assign({f:'fonts'},o||{}));
function big(s,x,y,k,c,o){o=o||{};const w=tw(s)+4,h=34,q=document.createElement('canvas');q.width=w;q.height=h;const og=g,m=META.font,cx=q.getContext('2d');let X=2;for(const ch of s){if(ch==' '){X+=m.sp;continue;}const r=m.g[ch];cx.drawImage(fontCv('font',c),r[0],0,r[1],m.h,X-2,0,r[1],m.h);X+=r[2];}g.drawImage(q,0,0,w,h,Math.round(x-w*k/2),y,w*k,h*k);}
function wrap(t,w,f){const out=[];for(const p of String(t).split('\n')){let l='';for(const a of p.split(' ')){const n=l?l+' '+a:a;if(tw(n,f)>w&&l){out.push(l);l=a;}else l=n;}out.push(l);}return out;}
/* ---------- okna ---------- */
const r=(x,y,w,h,c)=>{g.fillStyle=c;g.fillRect(Math.round(x),Math.round(y),Math.round(w),Math.round(h));};
function rr(x,y,w,h,c){r(x+2,y,w-4,h,c);r(x,y+2,w,h-4,c);}
function win(x,y,w,h){rr(x,y,w,h,'#3a4258');rr(x+2,y+2,w-4,h-4,'#e8bc68');rr(x+4,y+4,w-8,h-8,'#6a7088');rr(x+8,y+6,w-16,h-12,'#ffffff');r(x+8,y+6,w-16,2,'#dfe4ee');}
function navy(x,y,w,h){r(x,y,w,h,'#30343c');rr(x+4,y+4,w-8,h-8,'#c8a048');rr(x+8,y+8,w-16,h-16,'#e4e0ec');r(x+12,y+12,w-24,h-24,'#2c5068');r(x+12,y+12,w-24,2,'#24425a');}
function gold(x,y,w,h){r(x,y,w,h,'#5a4028');r(x+2,y+2,w-4,h-4,'#d8a860');r(x+4,y+4,w-8,h-8,'#a87840');r(x+6,y+6,w-12,h-12,'#f8f8fc');r(x+6,y+6,w-12,2,'#dcdce8');for(const[a,b]of[[x,y],[x+w-10,y],[x,y+h-10],[x+w-10,y+h-10]]){r(a,b,10,10,'#5a4028');r(a+2,b+2,6,6,'#f0cc80');r(a+4,b+4,2,2,'#a87840');}}
function hudBox(x,y,w,h,side){r(x+(side?-14:10),y+h-4,w+4,8,'#50585c');for(let i=0;i<6;i++)r(side?x-14-i*2:x+w+14+i*2-2,y+h-2+i-2,2,6-i,'#50585c');rr(x,y,w,h,'#2c4020');rr(x+2,y+2,w-4,h-4,'#d8d0a8');rr(x+4,y+4,w-8,h-8,'#f8f4d8');}
function arrow(x,y,c){for(let i=0;i<5;i++)r(x+i*2,y+i,2,10-i*2,c||'#303848');}
function hpBar(x,y,w,f,num){rr(x,y,w+26,10,'#485860');small('HP',x+4,y-3,'#f8b040');r(x+20,y+2,w+4,6,'#ffffff');r(x+22,y+3,w,4,'#485058');const c=f>.5?'#58d080':f>.2?'#f8c830':'#f05838',c2=f>.5?'#38a860':f>.2?'#d09818':'#b83820';const p=f<=0?0:Math.max(1,Math.round(w*clamp(f,0,1)));r(x+22,y+3,p,4,c);r(x+22,y+6,p,1,c2);}
function badge(t,x,y,w){w=w||48;rr(x,y,w,14,'#38405a');rr(x+1,y+1,w-2,12,TYPES[t].c);r(x+3,y+2,w-6,2,'rgba(255,255,255,.35)');small(TYPES[t].n,x+w/2,y-1,'#ffffff',{al:'center',sh:'#38405a'});}
function stBadge(s,x,y){if(!s)return;rr(x,y,28,12,STN[s][1]);small(STN[s][0],x+14,y-2,'#fff',{al:'center'});}
/* ---------- vstup ---------- */
const keys={},pressed={},hold={},DK=['down','up','left','right'],DX=[0,0,-1,1],DY=[1,-1,0,0];
function press(k){AU.init();AU.resume();if(!keys[k]){pressed[k]=true;hold[k]=0;}keys[k]=true;}
function release(k){keys[k]=false;}
/* ---------- async UI ---------- */
const ui={msg:null,menu:null},anims=[];
function anim(ms,fn){return new Promise(res=>anims.push({ms,fn,t:0,res}));}
const wait=ms=>anim(ms,()=>{});
const MW=()=>mode=='battle'?440:434;
function say(t,o){t=femT(t);return new Promise(res=>{const L=wrap(t,MW()),p=[],n=mode=='battle'?3:3;for(let i=0;i<L.length;i+=n)p.push(L.slice(i,i+n));ui.msg=Object.assign({p,i:0,n:0,res},o||{});});}
function show(t){t=femT(t);const w=mode=='battle'?200:MW();ui.msg={p:[wrap(t,w).slice(0,3)],i:0,n:1e9,res:null};}
function choose(items,o){return new Promise(res=>{ui.menu=Object.assign({items,i:0,top:0,x:300,y:8,w:172,cols:1,rows:Math.min(items.length,8),cancel:true,res},o||{});if(ui.menu.i>=ui.menu.rows)ui.menu.top=ui.menu.i-ui.menu.rows+1;});}
async function yes(q){show(q);const i=await choose(['Ano','Ne'],{x:380,y:172,w:90});ui.msg=null;return i==0;}
async function run(f){busy++;try{await f();}catch(e){console.error(e);}finally{busy--;if(!busy)ui.msg=null;}}
async function fadeTo(a,ms,c){fadeC=c||'10,12,24';const f=fade;await anim(ms||260,t=>{fade=f+(a-f)*t;});}
function drawMsg(){const m=ui.msg;if(!m)return;const bt=mode=='battle';const L=m.p[m.i];let n=m.n;let x,y,c,sh;if(bt){x=22;y=247;c='#f8f8f8';sh='#685870';}else{win(8,234,464,80);x=24;y=242;c='#303848';sh='#d0d4e0';}
 L.forEach((l,i)=>{if(n>0)txt(l.slice(0,Math.floor(n)),x,y+i*21,c,{sh});n-=l.length;});
 if(m.res&&n>=0&&!m.auto&&(tick>>4)&1){const X=bt?452:446,Y=bt?298:296;for(let i=0;i<4;i++)r(X+i,Y+i*2,8-i*2,2,'#e05858');}}
function drawMenu(){const u=ui.menu;if(!u)return;if(u.draw){u.draw(u.i,u);return;}const h=u.rows*22+18;if(u.cols>1){return;}gold(u.x,u.y,u.w,h);
 for(let k=0;k<u.rows;k++){const it=u.items[u.top+k];if(it==null)break;const o=typeof it=='string'?{t:it}:it,Y=u.y+9+k*22;if(u.top+k==u.i)arrow(u.x+12,Y+5);txt(o.t,u.x+28,Y,o.dim?'#a0a4b4':'#303848',{sh:'#d8d8e4'});if(o.r)txt(o.r,u.x+u.w-14,Y,o.dim?'#a0a4b4':'#5868a0',{al:'right',sh:'#d8d8e4'});}
 if(u.items.length>u.rows){const H=h-24,s=Math.max(10,H*u.rows/u.items.length);r(u.x+u.w-10,u.y+12+(H-s)*u.top/(u.items.length-u.rows),3,s,'#a87840');}}
/* ---------- kreslení tvorů ---------- */
const tc=document.createElement('canvas');tc.width=CW;tc.height=CH;const tg=tc.getContext('2d');
// dýchání: horní část spritu se posune o 1 px, žádné rozmazání
function drawMon(id,cx,by,o){o=o||{};const sx=id%MC*CW,sy=(Math.floor(id/MC)+(o.back?MR:0))*CH,h=META.mons[id][o.back?3:1],ph=o.still?0:Math.round((Math.sin(tick*.055+id*1.7)+1)/2*(o.back?2:1)),cut=Math.round(CH-h*.42);
 let src=IMG.mons,X=sx,Y=sy;if(o.w>0||o.dark>0){tg.globalCompositeOperation='source-over';tg.clearRect(0,0,CW,CH);tg.drawImage(IMG.mons,sx,sy,CW,CH,0,0,CW,CH);tg.globalCompositeOperation='source-atop';tg.fillStyle=o.w>0?`rgba(${o.wc||'255,255,255'},${o.w})`:`rgba(16,20,40,${o.dark})`;tg.fillRect(0,0,CW,CH);src=tc;X=0;Y=0;}
 g.save();if(o.a!=null)g.globalAlpha=o.a;const s=o.s==null?1:o.s;const x=Math.round(cx-CW/2*s),y=Math.round(by-CH*s);
 if(o.flip){g.translate(Math.round(cx)*2,0);g.scale(-1,1);}
 if(s!=1)g.drawImage(src,X,Y,CW,CH,x,y,CW*s,CH*s);else{g.drawImage(src,X,Y,CW,cut,x,y+ph,CW,cut);g.drawImage(src,X,Y+cut,CW,CH-cut,x,y+cut,CW,CH-cut);}g.restore();}
function drawIcon(id,x,y,flip,ph){g.save();x=Math.round(x);y=Math.round(y);if(flip){g.translate(x*2+56,0);g.scale(-1,1);}g.drawImage(IMG.icons,id%MC*56,Math.floor(id/MC)*48,56,48,x,y+(ph||0),56,48);g.restore();}
function drawBall(k,x,y,rot){g.drawImage(IMG.balls,((Math.round(rot||0)%8)+8)%8*24,k*24,24,24,Math.round(x-12),Math.round(y-12),24,24);}
/* ---------- částice ---------- */
function part(o){parts.push(Object.assign({x:0,y:0,vx:0,vy:0,g:0,l:30,t:0,c:'#fff',s:2},o));}
function stepParts(){for(const p of parts){p.t++;p.x+=p.vx;p.y+=p.vy;p.vy+=p.g;}parts=parts.filter(p=>p.t<p.l);}
function drawParts(){for(const p of parts){const s=p.shr?Math.max(1,p.s*(1-p.t/p.l)):p.s;if(p.star){const k=Math.round(p.s*(1-Math.abs(p.t/p.l*2-1)));r(p.x-k,p.y,k*2+1,1,p.c);r(p.x,p.y-k,1,k*2+1,p.c);if(k>2)r(p.x-1,p.y-1,3,3,'#fff');}else if(p.leaf){const f=(p.t>>2)&3;r(p.x,p.y,f&1?4:2,f&1?2:4,p.c);r(p.x+1,p.y+1,1,1,'rgba(255,255,255,.4)');}else if(p.ring){g.strokeStyle=p.c;g.lineWidth=1;g.beginPath();g.arc(Math.round(p.x),Math.round(p.y),p.s,0,7);g.stroke();}else r(p.x,p.y,s,s,p.c);}}
/* ---------- pouto ---------- */
const bond=m=>m.bo==null?40:m.bo,hearts=m=>clamp(Math.floor(bond(m)/50),0,5),addBo=(m,n)=>{m.bo=clamp(bond(m)+n,0,255);};
function heart(x,y,c,s){s=s||1;['.##.##.','#######','#######','.#####.','..###..','...#...'].forEach((l,j)=>[...l].forEach((q,i)=>{if(q=='#')r(x+i*s,y+j*s,s,s,c);}));}
function drawHearts(m,x,y){const n=hearts(m);for(let i=0;i<5;i++)heart(x+i*13,y,i<n?'#f05878':'rgba(40,40,60,.25)',1.5);}
/* ---------- pravidla ---------- */
const xpAt=L=>Math.floor(.8*L*L*L);
function stats(m){const b=SP[m.id].b,L=m.lv,f=(v,i)=>Math.floor((2*v+(m.iv?m.iv[i]:8))*L/100)+5;return{hp:Math.floor((2*b.hp+(m.iv?m.iv[0]:8))*L/100)+L+10,atk:f(b.atk,1),def:f(b.def,2),mag:f(b.mag,3),spd:f(b.spd,4)};}
function mk(id,lv){const m={id,lv,xp:xpAt(lv),iv:[0,0,0,0,0].map(()=>ri(0,15)),mv:[],st:null,sl:0};const l=SP[id].ls.filter(x=>x[0]<=lv).map(x=>x[1]);[...new Set(l)].slice(-4).sort((p,q)=>{const v=k=>MV[k].p*(SP[id].t.includes(MV[k].t)?1.5:1);return v(q)-v(p);}).forEach(k=>m.mv.push({id:k,pp:MV[k].pp}));m.hp=stats(m).hp;return m;}
const nm=m=>SP[m.id].n;
function eff(t,id){let e=1;for(const d of SP[id].t){const v=EFF[t][d];e*=v==null?1:v;}return e;}
const sm=n=>n>=0?(2+n)/2:2/(2-n);
function newGame(){return{v:1,map:'world',x:10,y:51,dir:0,season:0,steps:0,money:1000,party:[],box:[],bag:{},seen:{},got:{},beat:{},items:{},f:{},q:{},bu:{},vis:{},exp:[],rep:0,badge:0,name:'Milan',mus:true,t:0};}
const SAVE='milmon_gba_v1';
const save=()=>{try{localStorage.setItem(SAVE,JSON.stringify(G));return true;}catch(e){return false;}};
const load=()=>{try{return JSON.parse(localStorage.getItem(SAVE));}catch(e){return null;}};
const give=(k,n)=>{G.bag[k]=(G.bag[k]||0)+n;if(G.bag[k]<=0)delete G.bag[k];};
const healAll=()=>G.party.forEach(m=>{m.hp=stats(m).hp;m.st=null;m.mv.forEach(q=>q.pp=MV[q.id].pp);});
const seen=id=>{G.seen[id]=1;},got=id=>{G.seen[id]=1;G.got[id]=1;};
