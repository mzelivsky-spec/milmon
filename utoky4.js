'use strict';
/* MILMON 7.5: filmové Záře ze stejných kousků jako útoky. Scény v filmy.js a sutry2.js zůstávají, tady se mění, z čeho jsou:
   plameny, hřebeny vln, meteory, měsíce, meče, mince, kola, tornádo, roj, pěsti, sloupy a výbuch při zásahu. */
const vKn=()=>PXD&&typeof B!='undefined'&&!!B&&!!B.kino;
/* kus, jehož delší strana má px bodů (nejvýš mx krát zvětšený) */
const kH=(n,px,c,mx)=>{const q=UTO[n];return kU(n,Math.min(mx||2.2,px/Math.max(q[2],q[3])),c);};
/* čáry a tvary v čistých bodech + výbuch v místě zásahu */
{const f=kinoF;kinoF=function(q,fn){const p=PXU;PXU=1;try{f(q,t=>{fn(t);if(K.bm)add3(-960,uBmk);});}finally{PXU=p;}};}
function uBmk(){const b=K.bm;if(!b)return;const u=(tick-b.t0)/34;if(u>=1||u<0||tick<b.t0){K.bm=null;return;}const p=p3(...b.p),n=b.l+'_vybuch0',k=u<.10?1:u<.24?1.6:2.2;uK(kH(n,86*k*b.k,b.c,2.4),p[0],p[1],{q:u>.5?(u-.5)*2:0,f:u<.2});if(u>.16){const v=(u-.16)/.84;for(let i=0;i<10;i++){const a=i/10*TAU+b.t0,d=(46+eOut(v)*150)*b.k;uK(kH(b.l+'_zablesk',b.l=='zeme'||b.l=='zver'?16:20),p[0]+Math.cos(a)*d*1.15,p[1]+Math.sin(a)*d*.8,{q:v,r:a});}}}
{const f=boom;boom=(X,v,c)=>{const t=UTY[X.bt||SP[X.id].t[0]]||UTY.N;K.bm=X.nb?null:{t0:tick,l:t.l,c:t.l=='voda'?null:t.c,k:clamp((v||12)/17,.72,1.15),p:X.bp||[0,52,-30]};return f(X,v,c);};}
/* ---------- plamen ---------- */
{const f=flameS;flameS=function(x,y,s,ph,C){if(!vKn())return f(x,y,s,ph,C);const h=35*s;if(h<4)return;const n=h>34?'ohen_plam2':h>19?'ohen_plam1':'ohen_plam0',hot=!C||C[0]=='#ffd84a'||C[2]=='#e8481a',R0=hot?null:uRada([C[2],C[0],C[1]]);uK(kH(n,h*(Math.floor(ph*.9)&1?1.08:.98),R0,2.4),x+Math.sin(ph)*1.4*s,y+2*s,{ay:1,f:Math.floor(ph*.7)&1});};}
/* ---------- moře: hřebeny z opravdových vln ---------- */
const VLR=new Map();function vlRada(C){const k=C.join();let v=VLR.get(k);if(!v){const s=C.map(uHx).sort((a,b)=>uLu(...a)-uLu(...b)),x=q=>'#'+q.map(z=>clamp(Math.round(z),0,255).toString(16).padStart(2,'0')).join(''),m=(a,b,t)=>a.map((q,i)=>q+(b[i]-q)*t),n=s.length-1;v=[x(s[0]),x(s[Math.round(n*.4)]),x(s[Math.round(n*.75)]),x(m(s[n],[255,255,255],.35)),x(m(s[n],[255,255,255],.86))];VLR.set(k,v);}return v;}
{const f=sea3;sea3=function(h,C,z0,z1,fm){f(h,C,z0,z1,fm);if(!vKn())return;const R0=vlRada(C),H=[];for(let z=z1;z>z0;z-=44)H.push([z-44,Math.max(h(-300,z-44),h(0,z-44),h(300,z-44))]);
 H.forEach(([z,m],i)=>{const hr=m>64&&m>=(H[i-1]||[0,-1e9])[1]&&m>(H[i+1]||[0,-1e9])[1],q=p3(0,m,z);if(q[3]<-K.d+70)return;
  if(hr){const px=clamp(m*.62*q[2],20,170),st=px*.62/q[2],K0=kH('voda_vlna',px,R0,1.7),n=Math.ceil(930/st),of=(tick*1.1)%st;add3(q[3]-64,()=>{for(let j=-n;j<=n;j++){const x=j*st+of,p=p3(x,h(x,z),z);if(p[0]<-px||p[0]>480+px)continue;uK(K0,p[0],p[1]+px*.30+Math.sin(tick*.09+j*1.7)*px*.04,{});}});}
  else if(i%3==1&&m<=64){const px=clamp(20*q[2],7,24),K0=kH('voda_vlna',px,R0),q3=p3(0,0,z)[3];for(let j=0;j<4;j++){const x=((HB(i*7+j)*900+tick*(.5+HB(j+i)*.5))%900)-450,p=p3(x,h(x,z),z),lf=(tick*.012+HB(i+j*3))%1;add3(q3-22,()=>uK(K0,p[0],p[1]+1,{ay:.86,q:Math.abs(lf*2-1)*1.1-.1}));}}});};}
/* ---------- měsíc: stříbrný, s moři a pár krátery (žádný sýr) ---------- */
const LNR={s:['#4c5890','#8c9ccc','#b4c4e8','#dce6fc','#ffffff'],z:['#8c6c50','#d0a878','#ecd0a0','#fcecc8','#fffbec'],o:['#642818','#b85c28','#e0903c','#f8bc68','#ffe4a8'],m:['#141c4c','#24306c','#34448c','#4458a8','#5468bc']},LNC=new Map();
function lunaR(R0,c){R0=Math.max(4,Math.round(R0));const k=R0+(c||'s');let v=LNC.get(k);if(v)return v;const D=R0*2+2,o=uKv(D,D),x=o.getContext('2d'),im=x.createImageData(D,D),d=im.data,P=LNR[c||'s'].map(uHx),s=R0/40,MO=[[-14,-12,13],[-2,-18,9],[12,-6,11],[-20,8,8],[6,14,7],[20,10,5]],KR=[[-6,24,5],[24,-20,4],[-27,-6,3.4],[14,27,3],[2,4,2.6],[-16,20,2.4]],nz=(a,b)=>Math.sin(a*.31+b*.17)*1.7+Math.sin(a*.13-b*.37+2)*2.1;
 for(let j=0;j<D;j++)for(let i=0;i<D;i++){const X=(i+.5-D/2)/s,Y=(j+.5-D/2)/s,r0=Math.hypot(X,Y);if(r0>40)continue;let l=3.75-(X*.55+Y*.75)/40*1.35-(r0>31?(r0-31)*.10:0);const w=nz(X,Y);for(const[a,b,q]of MO){const z=Math.hypot(X-a,(Y-b)*1.15)+w;if(z<q){l-=.85*Math.min(1,(q-z)/3+.35);break;}}if(R0>13)for(const[a,b,q]of KR){const z=Math.hypot(X-a,Y-b);if(z<q)l-=X-a+Y-b<0?.75:.15;else if(z<q+1.5/Math.max(.6,s))l+=X-a+Y-b>0?.5:.15;}l=clamp(Math.floor(l+(BAY[(j&7)*8+(i&7)]-.5)*.62+.35),1,4);if(r0>40-1.25/s)l=0;const e=(j*D+i)*4,C=P[l];d[e]=C[0];d[e+1]=C[1];d[e+2]=C[2];d[e+3]=255;}
 x.putImageData(im,0,0);if(LNC.size>70)LNC.delete(LNC.keys().next().value);LNC.set(k,o);return o;}
const lunaK=(x,y,R0,c,a)=>uK(lunaR(R0,c),x,y,{q:a==null?0:1-a});
/* fáze: f 0 nov … .5 úplněk … 1 nov */
mes71=function(x,y,q,f,a,jen){q=Math.round(q);if(q<3)return;const al=a==null?1:a,F=lunaR(q,'z'),N=lunaR(q,'m'),o=1-al;x=Math.round(x);y=Math.round(y);const L=f<=.5,u=(L?f:1-f)*2;if(!jen)uK(N,x,y,{q:o});const W=F.width,x0=x-Math.round(W/2),y0=y-Math.round(F.height/2),S=o>0?uMiz(F,o):F;if(!S)return;for(let j=0;j<F.height;j++){const Y=j+.5-F.height/2,hw=Math.sqrt(Math.max(0,(q+.6)*(q+.6)-Y*Y)),t=Math.round(W/2+hw*(1-2*u)),e=Math.round(W/2+hw);const a0=L?t:Math.round(W-e),w=e-t;if(w>0)g.drawImage(S,a0,j,w,1,x0+a0,y0+j,w,1);}};
/* ---------- galaxie, kola, meče, mince ---------- */
{const f=galaxy3;galaxy3=function(x,y,z,R0,sp,a,tl){if(vKn()){const m=p3(x,y,z),px=clamp(R0*m[2]*1.35,60,330);add3(m[3]+R0*.5,()=>{glow(m[0],m[1],px*.62,'150,130,255',.35*(a||1));uK(kH('kosmos_galaxie',px,null,3.1),m[0],m[1],{q:a==null?0:clamp(.9-a,0,1)});});}f(x,y,z,R0,sp,(a==null?1:a)*.75,tl);};}
{const f=gear3;gear3=function(x,y,z,R0,n,a,c,c2){const q=p3(x,y,z),px=R0*q[2]*2.3;if(!vKn()||px<7||px>250||c[0]!='#')return f(x,y,z,R0,n,a,c,c2);const L=uHx(c).reduce((s,v)=>s+v,0)/3,R1=L<100?[mx71(c2,'#04040c',.55),mx71(c2,'#04040c',.2),mx71(c,c2,.35),c,mx71(c,'#ffffff',.18)]:uRada([c2,c,'#fff4c0']);add3(q[3],()=>uK(uOt(kH('ocel_ozub0',px<40?Math.round(px/6)*6:Math.round(px/18)*18,R1,4),a/TAU*(px<40?16:24),px<40?16:24),q[0],q[1],{}));};}
function mec3(x,y,z,dx,dy,dz,L){const n=Math.hypot(dx,dy,dz)||1,H=p3(x,y,z),T=p3(x+dx/n*L,y+dy/n*L,z+dz/n*L),l=Math.hypot(T[0]-H[0],T[1]-H[1]);if(l<6)return;add3((H[3]+T[3])/2,()=>{const vl=L>120,k=kH(vl?'svetlo_mec':'vec_dyka0',l/1.32,null,vl?2.4:1.6);uK(uRt(k,Math.atan2(T[1]-H[1],T[0]-H[0])+TAU/8),(H[0]+T[0])/2,(H[1]+T[1])/2,{});});}
{const f=coinS;coinS=(x,y,s,a,c)=>{if(!vKn())return f(x,y,s,a,c);const w=Math.max(.14,Math.abs(Math.cos(a)));if(s<2.4)return r(Math.round(x),Math.round(y),2,2,'#ffe07a');uK(kH(s*2>26?'vec_mince0':'vec_mince1',s*2.1,null,1.8),x,y,{sx:w});};}
/* ---------- jednotlivé scény ---------- */
/* padající meteor: letí shora zprava */
const met3=(p,s)=>uK(kH(s*5>46?'kosmos_meteor0':'kosmos_meteor1',s*5,null,2.4),p[0]+s*.9,p[1]-s*.9,{});
/* tornádo stojící na zemi */
function tor3(x,z,k,H){if(k<=0)return;const q=p3(x,0,z),px=H*k*q[2]*.96,w=px*.42;if(px<10)return;add3(q[3],()=>{uK(kH('vitr_tornado',px,null,2.9),q[0]+Math.sin(tick*.13)*5*k,q[1]+4,{ay:1,f:tick>>2&1});for(let i=0;i<9;i++){const v=(tick*.012+i/9)%1,a=tick*.22+i*2.4;uK(kH(i%3?'vitr_pero':'list_listek',i%3?18:13),q[0]+Math.cos(a)*w*(.35+v*.9),q[1]-v*px*.9+Math.sin(a)*w*.16,{r:a,q:Math.sin(a)<-.5?.5:0});}for(let i=0;i<3;i++){const v=(tick*.02+i/3)%1;uK(kH('vitr_krouzek',(30+v*70)*k*q[2]+14),q[0],q[1]-4-v*6,{q:v});}});}
/* včela v prostoru */
const vce3=(p,k,i,A)=>{const s=p[2]*k;s>1.05?uVce(p[0],p[1],Math.sin(A)>0,1):s>.55?uVce(p[0],p[1],Math.sin(A)>0,0):(r(p[0]-2,p[1]-1,4,3,'#2c1808'),r(p[0]-1,p[1]-1,2,2,i%3?'#f4b82c':'#ffe48c'));};
/* obří kusadla královny: ot = otevření */
function kus3(ot,q,yo){const p=p3(0,yo==null?56:yo,0),H=kH('hmyz_kusadlaH',176*p[2],null,2.4),D=kH('hmyz_kusadlaD',176*p[2],null,2.4),x=p[0]-H.width*.62;add3(-700,()=>{for(const[c,s]of[[H,-1],[D,1]]){g.save();g.translate(Math.round(x),Math.round(p[1]));g.rotate((ot*.42-.06)*s);uK(c,0,0,{ax:.14,ay:s<0?1:0,q});g.restore();}});}
/* sloup ohně ze země a sloup světla z nebe */
const slo3=(p,e,h,i)=>{if(e<=0)return;const c=kU('ohen_sloup',clamp(p[2]*.8,.4,1.5));uSloup(c,p[0],p[1]+6,h*p[2],Math.min(1,e*1.1),{f:tick+i*5>>3&1});};
const svs3=(b,k,e,c,q)=>{if(e<=0)return;uSloup(kU('svetlo_sloup',k,c),b[0],b[1]+8,b[1]+60,e,{sh:1,v:6,q:q||0});};
/* kovářské kladivo (násada dole v bodě q) */
const kla3=(q,k,a,h)=>{const K0=uRt(kH('vec_perlik2',Math.round(152*k/1.27/8)*8,null,2.2),a-TAU/8),x=q[0]+Math.sin(a)*54*k,y=q[1]-Math.cos(a)*54*k;glow(q[0]+Math.sin(a)*100*k,q[1]-Math.cos(a)*100*k,96*k,h?'255,150,70':'150,110,255',h?.75:.5);uK(K0,x,y,{});};
/* ohnivá stěna zleva, vodní zprava */
const ste3=(sg,x,h,C,k)=>{for(let j=0;j<3;j++){const z=(1-j)*70,p=p3(x+sg*(j*26-10),0,z),px=h*p[2]*(sg<0?1.05:1.15)*(1-.07*j);if(px<12)continue;add3(p[3],()=>{if(sg<0)for(let i=0;i<3;i++)uK(kH('ohen_sloup',Math.round(px*(1-i*.16)/6)*6,null,2.2),p[0]-i*px*.42,p[1]+5,{ay:1,f:(tick>>2)+i+j&1});else uK(kH('voda_vlna',Math.round(px*1.1/6)*6,null,2.2),p[0]+px*.30,p[1]+8+Math.sin(tick*.2+j*2)*3,{ay:1,f:1});});}};
/* první seznámení s novými útoky (jen rozehrané hry) a listy s kousky rozbalené dopředu, ať první útok neškubne */
async function gift75(){G.f.p75=1;AU.sfx('see');await say('Máma: Celou noc to venku lítalo! Všichni Milmoni v okolí se předháněli, kdo umí hezčí útok.');await say('Máma: Zkus si pár starých útoků znovu, nepoznáš je. A Záře už doma nikdo nezkouší, právě jsem vytřela.');save();}
{const f=idleTick;let n=0;idleTick=function(){if(n<6&&G&&mode=='world'&&tick%40==10){n++;try{const q=IMG['utoky'+n];if(q)uKv(1,1).getContext('2d').drawImage(q,0,0,2,2,0,0,1,1);}catch(e){}}if(!busy&&G&&mode=='world'&&!mv&&!G.f.p75&&G.f.p60&&(G.f.p74||(G.badge||0)<1)&&tick%45==30&&G.party.length&&G.f.rival){run(gift75);return;}f();};}
