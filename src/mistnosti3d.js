'use strict';
/* MILMON 8.4: domy, místnosti, jeskyně, arény a ostrovy ve 3D. Obrázek místnosti zůstává stejný. Tady je jen napsáno, co je na něm podlaha, co stěna
   a jak vysoko co leží; pohled.js to pak naklopí a postaví.
   Plocha = [x0, y0, x1, y1, výška nahoře, výška dole] v bodech obrázku. Když výška klesá stejně rychle jako řádky, je to svislá stěna.
   Kde co měnit: výšky a stěny = M3D, výřezy nábytku = m3kusy.js (dělá ho dum84.py). */
const M3D={},M3C=new Map();
/* bod obrázku (široký záběr) ve výšce v nad patou */
function poPv(X,Y,v){const d=((v||0)-PO.vk)*PO.u,p=poPr(X,Y+d);return[p[0],p[1]-d*p[2]*PO.hf,p[2]];}
const m3Sv=(P,r)=>P[4]+(P[5]-P[4])*clamp((r-P[1])/Math.max(1,P[3]-P[1]),0,1);
/* v jaké výšce leží bod obrázku; x může chybět */
function m3Vys(M,x,r){const L=M.pl;if(!L)return 0;for(let i=L.length;i--;){const p=L[i];if(p.jen)continue;if(r>=p[1]&&r<p[3]&&(x==null?p[2]-p[0]>M.w*.6:x>=p[0]&&x<p[2]))return m3Sv(p,r);}return 0;}
const poVy=(X,Y)=>PO.M?m3Vys(PO.M,X+PO.cx,Y+PO.cy):0;
/* kus plátna C (měřítko S, počátek ox, oy v bodech obrázku) položený podle plochy P */
function m3Pl(P,C,S,ox,oy,cx,cy,kr){const[x0,y0,x1,y1,v0,v1]=P,u=PO.u,q=PO.q,sv=v0-v1,st=sv&&Math.abs(sv-(y1-y0))<1e-6,D=(a,b,ra,rb)=>{const Y=a[1],V=b[1]-a[1];if(V<=0||b[1]<-2||Y>VE+2)return;const k=(a[2]+b[2])/2,X=240+(x0-cx-PO.W/2)*k;let sx=(x0-ox)*S,sw=(x1-x0)*S,dx=X,dw=(x1-x0)*k;if(sx<0){dx-=sx/S*k;dw+=sx/S*k;sw+=sx;sx=0;}const m=C.width-sx;if(sw>m){dw*=m/sw;sw=m;}if(sw<=0)return;let sy=(ra-oy)*S,sh=(rb-ra)*S;if(sy<0||sy+sh>C.height+.01)return;g.drawImage(C,sx,sy,sw,sh,dx,Y,dw,V+(kr||.6));};
 if(st&&u>=1){const ya=Math.max(y0,oy),yb=Math.min(y1,oy+C.height/S);if(yb<=ya)return;const v=r=>v0+(v1-v0)*(r-y0)/(y1-y0);D(poPv(0,ya-cy,v(ya)),poPv(0,yb-cy,v(yb)),ya,yb);return;}
 const n=2,ya=Math.max(y0,Math.ceil(oy)),yb=Math.min(y1,Math.floor(oy+C.height/S));let a=null;for(let r=ya;r<yb;r+=n){const e=Math.min(yb,r+n);if(!a)a=poPv(0,r-cy,m3Sv(P,r));const b=poPv(0,e-cy,m3Sv(P,e));if(a[1]>VE+4&&b[1]>VE+4&&!sv)break;if(b[1]>=-4)D(a,b,r,e);a=b;}}
/* obdélník obrázku natažený na rovnoběžník: levý horní, pravý horní, levý dolní bod */
function m3Pas(I,sx,sy,sw,sh,A,B,C){g.save();g.transform((B[0]-A[0])/sw,(B[1]-A[1])/sw,(C[0]-A[0])/sh,(C[1]-A[1])/sh,A[0],A[1]);g.drawImage(I,sx,sy,sw,sh,0,0,sw*1.12,sh);g.restore();}
/* boční zeď: x = pata, xo = vnější kraj trámu, y0–y1 = odkud kam, H = výška, t = [x0,x1,y0,y1] kus zadní stěny, který se na ní opakuje */
function m3Bok(M,b,cx,cy){const I=b.im||M.zem,{y0,y1,H}=b,fx=typeof b.x=='function',[tx0,tx1,ty0,ty1]=b.t,tw=tx1-tx0,v=b.v||0,s=4,vy=d=>{const e=y1-d,z=b.z==null?.16:b.z;return H*PO.u*(e>90?1:z+(1-z)*Math.sin(Math.max(0,e)/90*Math.PI/2));},F=[],U=[];let a=null;
 for(let d=y0;d<=y1;d+=s){const x=fx?b.x(d):b.x,xo=fx?x+b.sir:b.xo,p=poPr(x-cx,d-cy+(v-PO.vk)*PO.u),dz=(v-PO.vk)*PO.u*p[2]*PO.hf,h=vy(d),f=[p[0],p[1]-dz],w=[p[0],p[1]-dz-h*p[2],p[2]];if(a&&!(a.f[1]<-10&&f[1]<-10)&&!(a.w[1]>VE&&w[1]>VE)){const o=(d-s-y0),n=Math.floor(o/tw),m=n%2,q=m?tw-s-o%tw:o%tw,sh=(ty1-ty0)*Math.min(1,h/(H||1))||1;if(m)m3Pas(I,tx0+Math.max(0,q),ty1-sh,s,sh,w,a.w,f);else m3Pas(I,tx0+Math.min(tw-s,q),ty1-sh,s,sh,a.w,w,a.f);
   F.push(f);U.push(w);if(xo!=null){const z=(xo-x)*w[2],z0=(xo-x)*a.w[2],T1=[a.w[0]+z0,a.w[1]],l=Math.min(x,xo),W=Math.abs(xo-x),B=b.hr;if(B){g.fillStyle=B;g.beginPath();g.moveTo(a.w[0],a.w[1]);g.lineTo(w[0],w[1]+.7);g.lineTo(w[0]+z,w[1]+.7);g.lineTo(T1[0],T1[1]);g.fill();}else{const J=b.im?M.zem:I,L=b.cap||[l,l+W],e=L[1]-L[0];if(x<xo)m3Pas(J,L[0],d-s,e,s,a.w,T1,[w[0],w[1]+.8]);else m3Pas(J,L[0],d-s,e,s,T1,a.w,[w[0]+z,w[1]+.8]);}}}
  else if(a){F.push(f);U.push(w);}else{F.push(f);U.push(w);}a={f,w};}
 if(F.length>1){g.fillStyle=b.st||'rgba(16,10,26,.30)';g.beginPath();F.forEach((p,i)=>i?g.lineTo(p[0],p[1]):g.moveTo(p[0],p[1]));for(let i=U.length;i--;)g.lineTo(U[i][0],U[i][1]);g.closePath();g.fill();}}
/* místnost podle mřížky: '#' s podlahou pod sebou je stojící stěna vysoká F bodů, ostatní '#' leží nahoře ve výšce F */
function m3Mrizka(q,I,F,o){const w=q.w*T,h=q.h*T,M=140,c=(x,y)=>x<0||y<0||x>=q.w||y>=q.h?'#':q.grid[y][x],ven=o.ven||(()=>false),sk=(x,y)=>c(x,y)=='#'&&!ven(x,y),K=poCv(w+2*M,h+M),X=K,cel=[],bez=[];X.drawImage(I,M,M);
 for(let y=0;y<q.h;y++)for(let x=0;x<q.w;x++)if(!sk(x,y))X.clearRect(x*T+M,y*T+M,T,T);if(o.y1)X.clearRect(0,o.y1+M,w+2*M,h);
 for(let y=0;y<q.h;y++){let a=-1,b=-1;for(let x=0;x<=q.w;x++){const f=x<q.w&&sk(x,y)&&!sk(x,y+1)&&y+1<q.h;if(f&&a<0)a=x;if(a>=0&&(!f||sk(x,y-1)!=sk(a,y-1))){const v=y>0&&!sk(a,y-1)?T:F;cel.push([a*T,(y+1)*T-v,x*T,(y+1)*T,v,0]);X.clearRect(a*T+M,(y+1)*T-v+M,(x-a)*T,v);a=f?x:-1;}const s=x<q.w&&sk(x,y);if(s&&b<0)b=x;if(!s&&b>=0){bez.push([b*T,y*T,(x-b)*T,T]);b=-1;}}}
 const kr=(sx,sy,sw,sh,dx,dy,fx,fy)=>{X.save();X.translate(dx+(fx?sw:0),dy+(fy?sh:0));X.scale(fx?-1:1,fy?-1:1);X.drawImage(I,sx,sy,sw,sh,0,0,sw,sh);X.restore();};
 if(!o.dv)for(let x=0;x<w;x+=56)kr(0,0,56,28,x+M,M-28,(x/56)%2,0);
 if(!o.dv)for(let i=0;i*46<M;i++){kr(0,0,46,h,M-(i+1)*46,M,i%2==0,0);kr(w-46,0,46,h,M+w+i*46,M,i%2==0,0);}if(!o.dv)for(let i=0;i*28<M-28;i++){const Z=K.canvas;X.save();X.translate(0,M-28-i*28);X.scale(1,i%2?1:-1);X.drawImage(Z,0,M-28,w+2*M,28,0,i%2?-28:0,w+2*M,28);X.restore();}
 return{cel,bez,horni:{C:K.canvas,M,F}};}
/* připraví místnost, ve které hráč zrovna je */
function m3Mist(){const q=ROOMS[G.map],n=q.img||G.map,I=IMG[n],d=M3D[G.map]||M3D[n],k=G.map+'|'+(d&&d.z?haDone(G.map):'');let M=M3C.get(k);if(M&&M.I===I)return M;const K=typeof M3K!='undefined'&&M3K[n]||null,S=K&&IMG['m3_'+n];if(K&&!S){loadImg('m3_'+n).catch(()=>{});return{I,w:q.w*T,h:q.h*T,pl:null,cel:[],bez:[],bok:[],ks:[],zem:I,hf:1,barva:'#101420'};}
 M={I,w:q.w*T,h:q.h*T,pl:null,cel:[],bez:[],bok:[],ks:[],zem:I,hf:1,...(d?d.f?d.f(q,I):d:{})};for(const P of[...M.cel,...(M.pl||[])])if(P[4]-P[5]==P[3]-P[1])M.bez.push([P[0],P[1],P[2]-P[0],P[3]-P[1]]);if(!M.barva){const x=poCv(1,1,1);x.drawImage(I,2,2,1,1,0,0,1,1);const c=x.getImageData(0,0,1,1).data;M.barva=c[3]?`rgb(${c[0]},${c[1]},${c[2]})`:'#101420';}
 if(K&&S)m3Kusy(M,K,S);if(M3C.size>5)M3C.delete(M3C.keys().next().value);M3C.set(k,M);return M;}
/* výřezy se začnou načítat už ve dveřích */
{const f=enter;enter=function(m,...a){const q=ROOMS[m],n=q&&(q.img||m);if(PO.c&&n&&M3K[n]&&!IMG['m3_'+n])loadImg('m3_'+n).catch(()=>{});return f(m,...a);};}
/* nábytek: obrázek m3_* má nahoře čistou podlahu a stěnu, dole mapu, který bod patří kterému kusu */
function m3Kusy(M,K,S){const w=M.I.width,h=M.I.height,Z=poCv(w,h),P=poCv(w,h,1),I=poCv(w,h,1);Z.drawImage(M.I,0,0);Z.drawImage(S,0,0,w,h,0,0,w,h);if(M.poz){M.pozC=Z.canvas;const E=poCv(w,h);E.drawImage(M.I,0,0);E.drawImage(S,0,h,w,h,0,0,w,h);M.zem=E.canvas;return;}M.zem=Z.canvas;P.drawImage(S,0,h,w,h,0,0,w,h);I.drawImage(M.I,0,0);const m=P.getImageData(0,0,w,h).data,D=I.getImageData(0,0,w,h);
 K.forEach(([x0,y0,x1,y1,f,v,o],i)=>{const W=x1-x0,H=y1-y0,c=poCv(W,H),J=c.createImageData(W,H),id=(i+1)*4;for(let y=0;y<H;y++)for(let x=0;x<W;x++){const a=((y+y0)*w+x+x0)*4;if(Math.abs(m[a]-id)>1||m[a+3]<200)continue;const b=(y*W+x)*4;J.data[b]=D.data[a];J.data[b+1]=D.data[a+1];J.data[b+2]=D.data[a+2];J.data[b+3]=255;}c.putImageData(J,0,0);M.ks.push({C:c.canvas,x0,y0,x1,y1,f,v:v||0,o:o||{},gl:[]});});}
const m3Na=(M,x,y)=>{for(let i=M.ks.length;i--;){const k=M.ks[i];if(x>=k.x0-3&&x<k.x1+3&&y>=k.y0-4&&y<k.y1)return k;}return null;};
/* záře a jiskry, které hra kreslí na nábytek nebo na stěnu */
{const f=glow;glow=function(x,y,q,c,a){if(PO.A&&PO.M){if(PO.F=='zem'){const k=m3Na(PO.M,x+PO.cx,y+PO.cy);if(k){k.gl.push([x,y,q,c,a]);return;}}else if(PO.n){const p=poPv(x,y,poVy(x,y));return f(p[0],p[1],q*p[2],c,a);}}return f(x,y,q,c,a);};}
/* věci místnosti: stěny, vyvýšené plochy a nábytek. Klíč = skutečná hloubka paty */
function m3Veci(M,cx,cy){const V=[],S=PO.sv,O=PO.O.canvas,ok=(a,b)=>b>cy-260&&a<cy+PO.H;
 if(M.pl)for(const P of M.pl){if(P.vyr&&!P.vyr())continue;if(!ok(P[1],P[3]))continue;const st=P[4]-P[5]==P[3]-P[1];V.push({k:P.k!=null?P.k:st?P[3]+P[5]-1:P[4]||P[5]?P[1]+P[4]:-1e5,vyk:()=>m3Pl(P,O,S,cx,cy,cx,cy,1)});}
 for(const P of M.cel)if(ok(P[1],P[3])&&P[2]>cx-60&&P[0]<cx+PO.W+60)V.push({k:P[4]-P[5]==P[3]-P[1]?P[3]+P[5]-1:P[1]+P[4],vyk:()=>m3Pl(P,O,S,cx,cy,cx,cy,1)});
 for(const P of M.sik||[])if(ok(P[4],P[2]))V.push({k:Math.min(P[2],P[3])-1,vyk:()=>{for(let x=P[0];x<P[1];x+=2){const e=(x+1-P[0])/(P[1]-P[0]),f=lerp(P[2],P[3],e),t=lerp(P[4],P[5],e),p=poPr(x-cx,f-cy),k=p[2];g.drawImage(O,(x-cx)*S,(t-cy)*S,2*S,(f-t)*S,p[0],p[1]-(f-t)*k,2*k+.7,(f-t)*k+.7);}}});
 if(M.horni){const{C,M:m,F}=M.horni;for(let y=-m;y<M.h;y+=T){if(!ok(y,y+T))continue;V.push({k:y+F,vyk:()=>m3Pl([-m,y,M.w+m,Math.min(M.h,y+T),F,F],C,1,-m,-m,cx,cy)});}}
 if(M.bok.length)V.push({k:M.bok[0].y0+(M.bok[0].v||0)+1,vyk:()=>{for(const b of M.bok)m3Bok(M,b,cx,cy);}});
 for(const o of M.ks){if(!ok(o.y0,o.f))continue;const G_=o.gl;o.gl=[];V.push({y:o.f-4,v:o.v,k:o.f+o.v,x:o.o.b?null:(o.x0+o.x1)/2,xs:[o.x0,o.x1],zv:o.y1-o.y0,d:()=>{g.drawImage(o.C,o.x0-cx,o.y0-cy);if(PO.F=='veci')for(const q of G_)glow(...q);}});}
 return V;}
/* pokračování obrázku za krajem: zrcadlově opakovaný krajní pruh */
function m3Okraj(cx,cy){const M=PO.M,n=M.okraj,I=M.zem;if(!n)return;const w=M.w,h=M.h,K=(sx,sy,sw,sh,dx,dy,fx,fy)=>{if(dx-cx>VW||dx+sw<cx||dy-cy>VE||dy+sh<cy)return;g.save();g.translate(dx-cx+(fx?sw:0),dy-cy+(fy?sh:0));g.scale(fx?-1:1,fy?-1:1);g.drawImage(I,sx,sy,sw,sh,0,0,sw,sh);g.restore();};for(let i=0;i<8;i++){K(0,0,n,h,-n*(i+1),0,i%2==0,0);K(w-n,0,n,h,w+n*i,0,i%2==0,0);}for(let j=0;j<8;j++){for(let x=0;x<w;x+=n*8)K(x,0,Math.min(n*8,w-x),n,x,-n*(j+1),0,j%2==0);for(let i=0;i<8;i++){K(0,0,n,n,-n*(i+1),-n*(j+1),i%2==0,j%2==0);K(w-n,0,n,n,w+n*i,-n*(j+1),i%2==0,j%2==0);}}}
/* malá místnost se na výšku posune doprostřed obrazu */
function m3Stred(u){const M=PO.M,s=M.cel[0]||M.pl&&M.pl[0];if(!s||M.horni)return;const f=s[3],p=poPv(0,f-PO.cy,s[5]),h=p[1]-(f-s[1])*p[2],d=PO.ve-poPv(0,(M.dno||M.h)-PO.cy,0)[1];if(h>0)PO.q.Yc-=RP(Math.max(0,h-Math.max(0,d))/2*u);}
/* celá místnost: podlaha, stěny, věci */
function m3Kresli(cx,cy,L){const M=PO.M,A=L.concat(PO.tr).sort((a,b)=>a.y-b.y),V=[],N=[],o0=PO.O;L.length=0;for(const o of A){if(o.pr!=null&&M.pr){const w=M.pr[o.pr]??M.pr[0];if(w=='x')continue;o.f3=w-4;o.y=w-4;}if(o.y<-900)o.d();else if(o.y>1e5)N.push(o);else V.push(o);}
 for(const o of V){const r=(o.f3!=null?o.f3:o.y)+4;o.v=o.v!=null?o.v:m3Vys(M,o.fx!=null?o.fx:o.x!=null?o.x:null,r);o.k=o.k2!=null?o.k2:r+o.v;}
 for(const o of N)if(o.y>5e6){o.d();PO.tma=1;}
 V.push(...m3Veci(M,cx,cy));if(PO.L<2){PO.bez=M.bez;poStin(V,cx,cy);PO.bez=null;}g.fillStyle=M.barva;for(const[a,b,c,d]of M.tma||[])g.fillRect(a-cx,b-cy,c,d);PO.zpet();PO.F='veci';const q=PO.q,B0=PO.B;
 if(M.poz)M.poz(M,cx,cy);else{g.fillStyle=M.barva;g.fillRect(0,0,480,VE);}
 if(!M.pl||M.zaklad){if(PO.vk)m3Pl([0,0,M.w,M.h,0,0],PO.O.canvas,PO.sv,cx,cy,cx,cy);else poZem(PO.sv);}
 V.sort((a,b)=>a.k-b.k);const c0=cam(),HX=c0.px+14-cx,Hr=c0.py+26,[hx,hy,hk]=poPv(HX,Hr-cy,PO.vk),HK=Hr+PO.vk;
 for(const o of V){if(o.vyk){o.vyk(cx,cy);continue;}const fy=(o.f3!=null?o.f3:o.y)+4-cy,d=(o.v-PO.vk)*PO.u,p=poPr(0,fy+d),k=p[2],Y=p[1]-d*k*PO.hf;if(q.D-(fy+d-PO.R)*q.cs<200||Y<-30)continue;const ln=LGH.length,zn=ZRV.length;g.save();g.translate(240,Y);g.scale(k,k);g.translate(-PO.W/2,-fy);
  if(o.x!=null&&!o.tr&&o.k>HK+8&&o.k<HK+130){const w=o.xs?Math.max(0,o.xs[0]-cx-HX,HX-o.xs[1]+cx)+20:Math.abs(o.x-cx-HX),vz=(o.k-HK)*.787,pr=o.zv?clamp((o.zv-vz-4)/12,0,1):1;if(w<34)g.globalAlpha=1-.5*clamp((34-w)/12,0,1)*clamp((HK+130-o.k)/24,0,1)*pr;}
  try{o.d();}catch(e){PO.e=e;}poSv(ln,zn);g.restore();g.globalAlpha=1;}
 PO.F='po';if(PO.tma){PO.tma=0;g.fillStyle='rgba(8,8,44,.26)';g.fillRect(0,0,480,VE);}PO.n=1;for(const o of N)if(o.y<5e6)o.d();PO.n=0;}
/* lomená čára: řádek → x */
const m3Lom=P=>d=>{for(let i=1;i<P.length;i++)if(d<=P[i][0]||i==P.length-1)return lerp(P[i-1][1],P[i][1],clamp((d-P[i-1][0])/(P[i][0]-P[i-1][0]),0,1));};
/* namalovaná boční zeď (šikmý pruh obrázku od xo k patě x) narovnaná do obdélníku */
function m3Rov(I,x,xo,y0,y1,sk){const h=Math.abs(x-xo),D=y1-y0,c=poCv(D,h);for(let j=0;j<h;j++){const X=x<xo?xo-1-j:xo+j,o=Math.round((h-j)*sk);for(let d=0;d<D;d++)c.drawImage(I,X,clamp(y0+d-o,0,I.height-1),1,1,d,j,1,1);}return c.canvas;}
const jen=(...a)=>{a.jen=1;return a;},m3St=(x0,y0,x1,f)=>[x0,y0,x1,f,f-y0,0];
/* ---------- jeskyně ---------- */
for(const m of['cave','temple','stola','krater'])M3D[m]={f:(q,I)=>({...m3Mrizka(q,I,32,{}),barva:m=='krater'?'#1a0e12':'#100e18'})};
/* ---------- domy a pokoje ---------- */
const m3Dum=(a,b,y1)=>({cel:[m3St(14,14,490,112)],tma:[[0,112,28,260],[476,112,28,260]],bok:[{x:28,xo:14,y0:112,y1:336,H:84,t:[a,b,28,112]},{x:476,xo:490,y0:112,y1:336,H:84,t:[a,b,28,112],st:'rgba(16,10,26,.38)'}]});
for(const n of['home','h1','h3'])M3D[n]=m3Dum(386,408);for(const n of['h2','h4'])M3D[n]=m3Dum(96,118);for(const n of['byt','byt2','lihen'])M3D[n]=m3Dum(190,316);
M3D.lab={cel:[m3St(14,14,490,126),[449,141,476,277,14,14],[449,277,476,288,11,0]],tma:[[0,126,28,250],[476,126,28,250]],bok:[{x:28,xo:14,y0:126,y1:336,H:94,t:[329,338,32,126]},{x:476,xo:490,y0:126,y1:336,H:94,t:[329,338,32,126]}]};
M3D.center={cel:[m3St(17,17,543,113),[32,304,62,372,14,14],[32,372,62,386,14,0]],tma:[[0,113,28,320],[532,113,28,320]],bok:[{x:28,xo:17,y0:113,y1:400,H:79,t:[377,389,34,113]},{x:532,xo:543,y0:113,y1:400,H:79,t:[377,389,34,113]}]};
M3D.obs={cel:[m3St(92,2,412,128),[28,247,54,300,18,18],[28,300,54,320,18,0]],sik:[[28,92,168,128,58,14],[412,476,128,168,14,58]],tma:[[0,0,28,364],[476,0,28,364]],bok:[{x:28,xo:14,y0:168,y1:334,H:103,t:[357,365,34,128]},{x:476,xo:490,y0:168,y1:334,H:103,t:[357,365,34,128]}]};
{const a=m3Lom([[92,80],[118,70],[145,64],[180,64],[205,70],[236,78]]),o=m3Lom([[92,42],[118,33],[145,28],[176,29],[200,50],[236,74]]),b=d=>476-a(d),v=(I,z)=>{const D=144,h=40,c=poCv(D,h);for(let d=0;d<D;d++)for(let j=0;j<h;j++){const i=a(92+d),X=lerp(o(92+d),i,(j+.5)/h),Y=clamp(92+d-(i-X)*.55,40,235);c.drawImage(I,Math.floor(z?475-X:X),Math.floor(Y),1,1,d,j,1,1);}return c.canvas;};
 M3D.musle={f:(q,I)=>{const t=[[0,0,79,92],[397,0,79,92]];for(let y=92;y<250;y+=4){const x=Math.round(a(y+2));t.push([0,y,x,4],[476-x,y,x,4]);}return{cel:[m3St(79,25,397,93)],tma:t,bok:[{x:a,sir:-10,hr:'#a86c3e',y0:92,y1:220,H:54,z:.2,im:v(I,0),t:[0,144,0,40],st:'rgba(40,20,20,.16)'},{x:b,sir:10,hr:'#a86c3e',y0:92,y1:220,H:54,z:.2,im:v(I,1),t:[0,144,0,40],st:'rgba(40,20,20,.22)'}]};}};}
/* Říše ztracených věcí: hvězdy pokračují i za krajem obrázku */
for(const m of['sen','tron'])M3D[m]={okraj:26};
/* ---------- arény ---------- */
const m3Zr=(L,w)=>L.concat(L.map(p=>{const q=[w-p[2],p[1],w-p[0],...p.slice(3)];if(p.jen)q.jen=1;return q;}));
M3D.gym={f:(q,I)=>({zaklad:1,pr:[612],cel:[m3St(28,0,476,54)],tma:[[0,54,28,504],[476,54,28,504]],
 pl:[[192,54,312,136,22,22],[224,136,280,166,22,0],...m3Zr([jen(182,42,192,112,44,44),jen(182,112,224,158,46,0),jen(215,112,224,171,46,0),jen(0,574,222,612,0,-38),jen(222,571,231,612,41,0)],504)],
 bok:[{x:28,xo:20,y0:54,y1:558,H:52,im:m3Rov(I,28,8,54,558,1.25),t:[0,504,0,20],cap:[0,8],z:.3},{x:476,xo:484,y0:54,y1:558,H:52,im:m3Rov(I,476,496,54,558,1.25),t:[0,504,0,20],cap:[496,504],z:.3}]})};
M3D.gym2={f:(q,I)=>({zaklad:1,pr:[782],cel:[m3St(84,30,222,141),m3St(422,30,560,141),m3St(222,2,422,88)],tma:[[0,0,84,672],[560,0,84,672]],
 pl:[[224,88,420,168,24,24],[289,168,355,196,24,0],jen(294,104,349,121,40,24),[294,79,349,104,40,40],[308,104,336,129,40,24],...m3Zr([jen(224,78,232,144,52,52),jen(224,144,280,196,52,0),jen(280,144,289,203,52,0),jen(197,616,280,644,28,0),jen(197,644,205,684,24,24),jen(184,728,280,757,14,-15),jen(280,724,294,783,59,0)],644)],
 bok:[{x:84,xo:72,y0:140,y1:672,H:94,im:m3Rov(I,84,28,140,672,.98),t:[0,532,0,56],cap:[16,28]},{x:560,xo:572,y0:140,y1:672,H:94,im:m3Rov(I,560,616,140,672,.98),t:[0,532,0,56],cap:[616,628]}]})};
M3D.gym4={f:(q,I)=>{const o=m3Mrizka(q,I,24,{dv:1,y1:588,ven:(x,y)=>y<2||y>20||y<4&&x>5&&x<12});return{...o,zaklad:1,pr:[620,'x','x'],cel:[m3St(18,10,183,62),m3St(321,10,486,62),...o.cel],
 pl:[[193,48,311,84,20,20],[228,84,276,112,20,0],Object.assign(jen(196,252,224,288,24,24),{k:322}),Object.assign(jen(392,336,420,372,24,24),{k:402}),jen(183,0,321,50,62,12),...m3Zr([jen(183,38,193,66,39,39),jen(183,66,222,105,39,0),jen(218,64,228,113,39,0),jen(18,600,220,613,0,-13),jen(220,574,231,620,46,0)],504)]};}};
M3D.gym5={pr:[788],pl:[jen(0,0,644,112,240,128),[0,112,644,300,128,128],[0,300,644,364,128,64],[0,364,644,524,64,64],[0,524,644,588,64,0],[0,588,644,745,0,0],jen(0,745,276,788,0,-43),jen(367,745,644,788,0,-43),[290,728,354,788,0,0],[224,100,418,172,150,150],[284,172,356,206,150,128],
 ...m3Zr([jen(224,92,231,150,174,174),jen(224,150,284,196,174,128),jen(276,729,295,788,59,0),jen(0,112,52,300,152,152),jen(0,364,52,524,88,88),jen(0,588,52,745,24,24)],644)]};
M3D.gym6={poz:(M,cx,cy)=>{g.fillStyle='#10161f';g.fillRect(0,0,480,VE);if(M.pozC)m3Pl([0,0,M.w,M.h,-70,-70],M.pozC,1,0,0,cx,cy);},pr:[713],pl:[jen(0,0,588,97,82,-15),[197,82,391,228,0,0],jen(197,228,391,241,0,-13),jen(275,226,311,252,2,-24),[240,82,348,138,18,18],[274,138,314,168,18,0],[14,218,168,338,0,0],[420,218,574,338,0,0],[14,418,168,562,0,0],[420,418,574,562,0,0],[197,556,391,643,0,0],[0,643,588,660,0,0],[267,656,322,728,0,0],
 ...m3Zr([jen(0,97,14,643,60,60),jen(200,64,206,200,25,25),jen(200,200,272,225,25,0),jen(240,118,274,157,39,0),jen(241,66,246,118,39,39),jen(245,68,264,103,53,18),jen(14,338,168,352,0,-14),jen(18,200,73,227,27,0),jen(115,200,163,227,27,0),jen(18,313,77,338,25,0),jen(115,313,163,338,25,0),jen(157,226,163,271,25,25),jen(157,292,163,314,25,25),jen(124,180,135,203,38,15),jen(144,180,155,203,38,15),jen(168,270,181,314,0,0),jen(80,336,113,364,0,-28),
  jen(14,562,168,577,0,-15),jen(18,399,73,426,27,0),jen(115,399,163,426,27,0),jen(124,378,135,401,38,15),jen(144,378,155,401,38,15),jen(80,408,113,419,10,0),jen(157,425,163,468,25,25),jen(157,498,163,539,25,25),jen(18,538,163,562,24,0),jen(168,468,181,513,0,0),jen(200,538,265,564,26,0),jen(200,563,206,643,25,25),jen(0,660,252,713,0,-53),jen(252,660,268,713,53,0)],588),jen(275,546,313,557,11,0)]};
/* Orionova aréna: ostrovy ve hvězdách */
let M3H=null;function m3Hvezdy(cx,cy){if(!M3H){const c=poCv(560,480),z=c.createLinearGradient(0,0,0,480);z.addColorStop(0,'#131a38');z.addColorStop(.5,'#182148');z.addColorStop(1,'#131a38');c.fillStyle=z;c.fillRect(0,0,560,480);const G0=g;g=c;for(let i=0;i<9;i++){const q=60+HB(i*2.3)*60;glow(q+HB(i*3.7)*(560-2*q),q+HB(i*5.1+1)*(480-2*q),q,'60,90,190',.13);};for(let i=0;i<230;i++){const x=Math.floor(HB(i*1.7+3)*560),y=Math.floor(HB(i*2.9+7)*480),b=HB(i*7.3);r(x,y,1,1,b>.8?'#ffffff':b>.4?'#9cb4e8':'#5c70b0');if(b>.95){r(x-1,y,3,1,'#dce8ff');r(x,y-1,1,3,'#dce8ff');}}g=G0;M3H=c.canvas;}
 const x=-((((cx*.3)%560)+560)%560),y=-((((cy*.24)%480)+480)%480);for(const a of[0,560])for(const b of[0,480])if(x+a<480&&y+b<VE)g.drawImage(M3H,Math.round(x+a),Math.round(y+b));for(let i=0;i<7;i++){const t=(tick+i*43)%200;if(t<30){const s=(t<15?t:30-t)/5,X=HB(i*3+Math.floor((tick+i*43)/200))*480,Y=HB(i*5+Math.floor((tick+i*43)/200))*VE;r(X-s,Y,s*2+1,1,'#ffffff');r(X,Y-s,1,s*2+1,'#ffffff');}}}
{const P=[],os=(x,w,z0,zf,f0,f1,dv)=>{const b=x+w,l=x+6;P.push([l,zf-26,b-6,f0+12,0,0]);const s=(a,c,y0,y1,v)=>P.push(jen(a,y0,c,y1,v,v-(y1-y0)));
  if(dv&1){s(x-1,307,z0,zf+2,zf+2-z0);s(336,b+1,z0,zf+2,zf+2-z0);P.push([307,zf-16,336,zf+4,0,0]);}else s(x-1,b+1,z0,zf+2,zf+2-z0);
  P.push(jen(l,z0+16,l+7,f0+2,12,12),jen(b-13,z0+16,b-6,f0+2,12,12));
  if(dv&2){s(x-1,307,f0,f1,12);s(336,b+1,f0,f1,12);P.push([307,f0,336,f1-9,0,0]);}else s(x-1,b+1,f0,f1,12);};
 for(const x of[28,462])for(const[a,b,c,d]of[[43,84,183,227],[266,308,419,463],[503,546,657,700]])os(x,154,a,b,c,d,0);os(238,167,29,72,183,227,2);os(238,167,266,308,419,463,3);os(238,167,503,546,668,715,1);
 for(const[a,b]of[[215,308],[450,546]])P.push(Object.assign([307,a,336,b,0,0],{vyr:()=>haDone('gym3')}));
 M3D.gym3={poz:(M,cx,cy)=>m3Hvezdy(cx,cy),pl:P};}
M3D.kolo={zaklad:1,pr:['x'],cel:[m3St(20,18,540,148)],tma:[[0,148,28,420],[532,148,28,420]],pl:[[197,146,363,212,5,5],[197,212,363,217,5,0],[203,146,357,202,10,10],[203,202,357,207,10,5],[210,146,350,192,15,15],[210,192,350,197,15,10],[217,142,343,182,20,20],[217,182,343,187,20,15]],
 bok:[{x:28,xo:20,y0:148,y1:553,H:112,t:[70,96,36,148],st:'rgba(40,34,50,.18)'},{x:532,xo:540,y0:148,y1:553,H:112,t:[70,96,36,148],st:'rgba(40,34,50,.24)'}]};
/* ---------- souboje: scéna má hloubku a kamera kolem ní pomalu chodí. Při útoku se srovná, aby efekty seděly ----------
   Kde co měnit: jak daleko kamera chodí = BO3.d (blízko) a BO3.z (daleko), jak rychle = .0105 */
const BO3={k:0,tk:0,f:0,m:0,q:1,C:null,z:-8,d:15};
const bo3W=(y,a)=>{const t=clamp((y-100)/134,0,1.6);return[1+a*(.045+.05*t),a*Math.sin(tick*.0105)*lerp(BO3.z,BO3.d,t)];};
function bo3(b){const jde=(PO.c||PO.u>0)&&!b.lay.length&&!b.ball&&!b.aim&&!b.beam&&!b.cut&&!b.hit&&!KIN&&!b.dv&&PO.L<2&&(b.cz||1)==1&&!shake?1:0,d=clamp(tick-BO3.tk,0,6)*.035;BO3.tk=tick;BO3.k=clamp(BO3.k+(jde&&PO.c?d:-d*2),0,1);const w=(m,i)=>m&&META.mons[m.id]?META.mons[m.id][i]/2:40,vo=Math.min(pos('me')[0]-w(b.me,2)-240+krL(),240+krL()-pos('foe')[0]-w(b.foe,0));/* široká těla: kamera chodí míň, ať nic nezajede za kraj */BO3.q+=(clamp((vo-4)/34,.16,1)-BO3.q)*(BO3.k<.05?1:.08);const a=BO3.k*BO3.k*(3-2*BO3.k)*BO3.q;if(!a){BO3.f=BO3.m=0;return false;}
 const S=2,M=20,V=36,C=BO3.C||(BO3.C=poCv((480+2*M)*S,(320+V)*S)),G0=g;C.setTransform(1,0,0,1,0,0);C.clearRect(0,0,C.canvas.width,C.canvas.height);C.setTransform(S,0,0,S,M*S,V*S);C.imageSmoothingEnabled=false;g=C;try{bgB(b.bg);bgLive(b);}finally{g=G0;}
 const kr=(y,h)=>{const[w,x]=bo3W(y+h/2,a),W=480+2*M;g.drawImage(C.canvas,0,(y+V)*S,W*S,h*S,240-W/2*w+x,y,W*w,h+.5);};g.imageSmoothingEnabled=false;kr(-V,V+100);for(let y=100;y<320;y+=2)kr(y,2);
 const p=(X,Y)=>{const[w,x]=bo3W(Y,a);return(X-240)*(w-1)+x;};BO3.f=p(pos('foe')[0],137);BO3.m=p(pos('me')[0],pos('me')[1]-BGY);return true;}
