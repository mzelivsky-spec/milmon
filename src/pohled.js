'use strict';
/* MILMON 8.3: pohled při chození 2D / 3D. Mapa se kreslí pořád stejně, jen na větší plátno. To se pak po proužcích nakloní a všechno, co stojí
   (domy, stromy, tráva, lidé), se na něj postaví. V místnostech, jeskyních a soubojích zůstává 2D.
   Kde co měnit: sklon a přiblížení = poQ, stíny = poStin (směr a, b), hloubka domů = poBok, les za krajem mapy = poLes. */
const PO={u:0,c:0,A:0,F:'',L:0,W:820,H:800,R:560,cx:0,cy:0,q:null,B:null,O:null,S:null,D:null,X:null,ss:null,tr:[],kl:'',tab:null,bok:new Map(),les:{},vod:{}};
PO.c=pref('poh')=='3'?1:0;PO.u=PO.c;
function poQ(){const u=PO.u,th=(90-49*u)*Math.PI/180;return{sn:Math.sin(th),cs:Math.cos(th),D:560,k0:1+.20*u,Yc:VE/2+VE*.12*u};}
const poCv=(w,h,cpu)=>{const c=document.createElement('canvas');c.width=w;c.height=h;const x=c.getContext('2d',cpu?{willReadFrequently:true}:undefined);x.imageSmoothingEnabled=false;return x;};
/* bod na zemi (souřadnice širokého záběru) → bod na obrazu a zvětšení */
function poPr(X,Y){const q=PO.q,s=Y-PO.R,z=q.D-s*q.cs,k=q.k0*q.D/Math.max(60,z);return[240+(X-PO.W/2)*k,q.Yc+k*s*q.sn,k];}
function bod3(X,Y){return PO.A?poPr(X,Y):[X,Y,1];}
/* totéž pro bod počítaný z běžné kamery cam() */
function bod2(x,y){if(!PO.A)return[x,y,1];const c=cam();return poPr(x+c.cx-PO.cx,y+c.cy-PO.cy);}
function na3(X,Y,f){if(!PO.A)return f();const p=poPr(X,Y);g.save();g.translate(p[0],p[1]);g.scale(p[2],p[2]);g.translate(-X,-Y);try{f();}finally{g.restore();}}
const poVid=(X,Y)=>{const p=poPr(X,Y);return p[0]>-60&&p[0]<540&&p[1]>-10&&p[1]<VE+90;};
const padM=e=>{const p=bod2(PAD.X,PAD.Y);return[lerp(p[0]+PAD.x-PAD.X,p[0],e),lerp(p[1]+PAD.y-PAD.Y,p[1],e)];};
/* kamera: uprostřed je hráč, u kraje mapy se zastaví */
function poCam(){const vw=VW,ve=VE;VW=480;VE=PO.ve;const c=cam();VW=vw;VE=ve;const q=PO.q,u=PO.u,mw=WORLD.W*T,mh=WORLD.H*T,e=PO.ve-q.Yc,dol=e*q.D/(q.k0*q.D*q.sn+e*q.cs),lim=250/q.k0,X=lerp(c.cx+240,clamp(c.px+14+(KAMO?KAMO[0]:0),lim,mw-lim),u),Y=lerp(c.cy+PO.ve/2,Math.min(c.py+14+(KAMO?KAMO[1]:0),mh-dol),u);PO.cx=RP(X-PO.W/2);PO.cy=RP(Y-PO.R);return{px:c.px,py:c.py,cx:PO.cx,cy:PO.cy};}
/* za krajem mapy pokračuje stejná zem i les */
function poKraj(gi,cx,cy){const M=WORLD,w=M.W*T,h=M.H*T;if(cx>=0&&cy>=0&&cx+VW<=w&&cy+VE<=h)return;let V=PO.vod[G.map];if(V===undefined){V=null;for(let y=0;y<M.H-3&&!V;y++)for(let x=0;x<M.W-6&&!V;x++){let k=1;for(let b=0;b<3&&k;b++)for(let a=0;a<6&&k;a++)if(M.grid[y+b][x+a]!='w')k=0;if(k)V=[x,y];}PO.vod[G.map]=V;}
 const p=(v,n)=>((v%n)+n)%n,k=(v,n)=>clamp(v,0,n-1),x0=Math.floor(cx/T),y0=Math.floor(cy/T);for(let y=y0;y*T<cy+VE;y++)for(let x=x0;x*T<cx+VW;x++){if(x>=0&&y>=0&&x<M.W&&y<M.H)continue;const a=k(x,M.W),b=k(y,M.H),c=M.grid[b][a];let u=a,v=b;if(c=='w'&&V){u=V[0]+p(x,6);v=V[1]+p(y,3);}g.drawImage(gi,u*T,v*T,T,T,x*T-cx,y*T-cy,T+.5,T+.5);}}
function poLes(L,cx,cy,x0,x1,y0,y1){const w=WORLD;if(x0>=1&&y0>=1&&x1<w.W&&y1<w.H)return;let S=PO.les[G.map];if(!S)S=PO.les[G.map]=new Set(w.trees.map(q=>q[0]+','+q[1]));const m=(v,n)=>v<0?((v%4)+4)%4:v>=n?n-4+(v-n)%4:v;
 for(let y=y0-1;y<=y1;y++)for(let x=x0-1;x<=x1;x++){if(x>=0&&y>=0&&x<w.W&&y<w.H)continue;if(w.grid[clamp(y,0,w.H-1)][clamp(x,0,w.W-1)]!='T')continue;const a=m(x,w.W),b=m(y,w.H);if(!S.has(a+','+b))continue;const X=x*T+28-cx,Y=(y+2)*T-2-cy,pn=prStrom(G.map,a,b),s=x*3+y;if(pn){L.push({y:(y+2)*T-6,x:x*T+28,d:()=>prKres(pn,X,Y,s)});continue;}const n=druhStromu(w.tree[(x*5+y*3)%7==0?1:0],Math.abs(x),Math.abs(y)),q=ATLAS[n];L.push({y:(y+2)*T-6,x:x*T+28,d:()=>objS(n,X-(q[2]>>1),Y-q[3],s)});}}
/* tráva se nekreslí na zem, ale postaví se */
{const f=trava;trava=function(x,y,X,Y,o){if(!PO.A||PO.F!='zem')return f(x,y,X,Y,o);PO.tr.push({y:(y+1)*T-5,tr:1,d:()=>f(x,y,X,Y,o)});};}
/* jiskry a kapky: přepočítat tam, kde vznikly */
{const f=part;part=function(o){if(o.obr||!(PO.u>0)||(!PO.A&&(mode!='world'||!G||!W())))return f(o);if(PO.F=='stin')return;let p;if(PO.A&&PO.F=='veci'){const M=g.getTransform(),B=PO.B;p=[(M.a*(o.x||0)+M.e-B.e)/B.a,(M.d*(o.y||0)+M.f-B.f)/B.d];}else if(PO.A)p=poPr(o.x||0,o.y||0);else{if(!PO.q)return f(o);const c=cam();p=poPr((o.x||0)+c.cx-PO.cx,(o.y||0)+c.cy-PO.cy);}return f({...o,x:p[0],y:p[1]});};}
/* stíny: obrys položený na zem. Co se nehýbe, má stín uložený a překreslí se jen po kroku */
function poStin(V,cx,cy){const h=PO.S,a=.60,b=.34,ln=LGH.length,zn=ZRV.length,G0=g,W2=PO.W,H2=PO.H,kl=G.map+G.season+Math.round(cx/T)+','+Math.round(cy/T)+','+(tick>>6),un=(c,o)=>{const fy=(o.f3!=null?o.f3:o.y)+4-cy;c.save();c.transform(1,0,a,b,-a*fy,fy*(1-b));g=c;try{o.d();}catch(e){PO.e=e;}c.restore();c.globalAlpha=1;c.globalCompositeOperation='source-over';};PO.F='stin';
 if(PO.kl!=kl){PO.kl=kl;const c=PO.D;c.setTransform(1,0,0,1,0,0);c.clearRect(0,0,W2,H2);c.imageSmoothingEnabled=false;PO.dx=cx;PO.dy=cy;for(const o of V)if(o.fx==null&&!o.tr&&o.f3==null)un(c,o);}
 h.setTransform(1,0,0,1,0,0);h.globalCompositeOperation='source-over';h.clearRect(0,0,W2,H2);h.imageSmoothingEnabled=false;h.drawImage(PO.D.canvas,PO.dx-cx,PO.dy-cy);if(PO.L<1)for(const o of V)if(o.fx!=null)un(h,o);
 h.setTransform(1,0,0,1,0,0);h.globalCompositeOperation='source-in';h.fillStyle='#142440';h.fillRect(0,0,W2,H2);h.globalCompositeOperation='source-over';g=G0;LGH.length=ln;ZRV.length=zn;g.globalAlpha=.30*PO.u;g.drawImage(h.canvas,0,0);g.globalAlpha=1;}
/* boky domu: stěna pokračuje za roh stejnou kresbou, jen ve stínu. n řezů do hloubky zvlášť pro levý a pravý bok */
const POB={vetrak:0,boat:0,gate:0,cave:0,kolo:0,light:0};
function poBok(o,fy,cx){const kl=G.map+G.season+o.im+o.bx[0]+','+Math.round(o.y);let B=PO.bok.get(kl);if(B){B.x0=B.wx-cx;return B;}if(PO.bok.size>40)PO.bok.clear();const W2=PO.W,H2=PO.H,t=PO.ss||(PO.ss=poCv(W2,H2,1)),G0=g,F0=PO.F,ln=LGH.length,zn=ZRV.length,wx=o.bx[0]*T-cx,bw=(o.bx[1]-o.bx[0])*T,tx=Math.round(400-wx-bw/2),ty=Math.round(700-fy);t.setTransform(1,0,0,1,0,0);t.globalAlpha=1;t.globalCompositeOperation='source-over';t.clearRect(0,0,W2,H2);t.imageSmoothingEnabled=false;PO.F='stin';g=t;t.save();t.translate(tx,ty);try{o.d();}catch(e){PO.e=e;}t.restore();g=G0;PO.F=F0;LGH.length=ln;ZRV.length=zn;
 const xa=Math.max(0,Math.floor(wx+tx-90)),xb=Math.min(W2,Math.ceil(wx+tx+bw+90)),ya=390,yb=Math.min(H2,708),IW=xb-xa,IH=yb-ya;const d=t.getImageData(xa,ya,IW,IH).data;let a=IW,b=-1,e=IH,f=-1;for(let y=0;y<IH;y++)for(let x=0;x<IW;x++)if(d[(y*IW+x)*4+3]>200){if(x<a)a=x;if(x>b)b=x;if(y<e)e=y;if(y>f)f=y;}if(b<0)return null;const w=b-a+1,h=f-e+1,hl=Math.min(64,(o.bh||2)*18),n=hl>>1,c=poCv(w,h*n*2),J=c.createImageData(w,h*n*2),v=[0,0];let sk=0;
 for(let y=0;y<h;y++){let l=-1,p=-1;const R0=(y+e)*IW+a;for(let x=0;x<w;x++)if(d[(R0+x)*4+3]>200){if(l<0)l=x;p=x;}if(l<0||p-l<w*.55||sk++<5)continue;for(const S of[0,1])if(S?p>w-24:l<23)for(let i=0;i<n;i++){if(!v[S])v[S]=h-y;const vz=4+i*2;let m=0,ok=0;for(let t=0;t<14&&!ok;t+=2){m=(R0+(S?Math.max(l,p-vz-t):Math.min(p,l+vz+t)))*4;ok=d[m]+d[m+1]+d[m+2]>150;}if(!ok&&y<h*.3)continue;const s=i==n-1||y>h-3?.35:.60-.10*i/n;for(let j=0;j<5;j++){const X=S?p-j:l+j;if(X<l||X>p)continue;const q=(((S?n:0)+i)*h+y)*w*4+X*4;J.data[q]=d[m]*s;J.data[q+1]=d[m+1]*s;J.data[q+2]=d[m+2]*(s+.06);J.data[q+3]=255;}}}
 c.putImageData(J,0,0);B={c:c.canvas,w,h,n,hl,v,wx:xa+a-tx+cx,x0:xa+a-tx,dy:ya+f+1-ty-fy};PO.bok.set(kl,B);return B;}
/* nakloněná zem */
function poZem(S){const q=PO.q,f=q.k0*q.D,st=(PO.L?3:2)/KS,kl=[PO.u,VE,KS,st].join();if(!PO.tab||PO.tab.kl!=kl){const A=[];for(let y=0;y<VE;y+=st){const e=y-q.Yc,s=e*q.D/(f*q.sn+e*q.cs),e2=e+st,s2=e2*q.D/(f*q.sn+e2*q.cs),k=f/(q.D-(s+s2)/2*q.cs),w=480/k;A.push(PO.W/2-w/2,PO.R+s,w,s2-s,y);}PO.tab={kl,A};}
 const A=PO.tab.A,C=PO.O.canvas;g.imageSmoothingEnabled=true;for(let i=0;i<A.length;i+=5)g.drawImage(C,A[i]*S,A[i+1]*S,A[i+2]*S,Math.max(.5,A[i+3]*S),0,A[i+4],480,st+.02);g.imageSmoothingEnabled=false;}
{const kp=kraPod,kd=drawWorld0;
drawWorld0=function(){const jde=G&&W()&&(PO.c||PO.u>0);if(!jde){PO.u=PO.c;return kd();}
 if(PO.u!=PO.c){const d=clamp(tick-(PO.tk||tick),0,6)/44;PO.v=clamp((PO.v==null?PO.u:PO.v)+(PO.c?d:-d),0,1);PO.u=PO.v*PO.v*(3-2*PO.v);if(PO.v==PO.c)PO.u=PO.c;}else PO.v=PO.u;PO.tk=tick;if(!(PO.u>0))return kd();
 const S=KS>=3&&!PO.L?2:1.5;if(!PO.O){PO.O=poCv(PO.W*S,PO.H*S);PO.S=poCv(PO.W,PO.H);PO.D=poCv(PO.W,PO.H);}if(PO.O.canvas.width!=PO.W*S){PO.O.canvas.width=PO.W*S;PO.O.canvas.height=PO.H*S;}
 const o=PO.O;o.setTransform(S,0,0,S,0,0);o.globalAlpha=1;o.globalCompositeOperation='source-over';o.imageSmoothingEnabled=false;PO.G0=g;PO.B=g.getTransform();PO.ve=VE;PO.ex=EX;PO.sv=S;PO.q=poQ();PO.tr=[];PO.F='zem';PO.A=1;VW=PO.W;VE=PO.H;EX=VE-320;g=o;try{kd();}finally{if(PO.F=='zem')poZpet();PO.A=0;PO.F='';}};
const poZpet=()=>{VW=480;VE=PO.ve;EX=PO.ex;g=PO.G0;PO.F='po';};
kraPod=function(cx,cy,L){if(!PO.A||PO.F!='zem')return kp(cx,cy,L);kp(cx,cy,L);const A=L.concat(PO.tr).sort((a,b)=>a.y-b.y),V=[],N=[];L.length=0;for(const o of A)if(o.y<-900)o.d();else if(o.y>1e5)N.push(o);else V.push(o);
 if(KRA()){kraVoda(cx,cy);if(WPA&&noc()&&!wxNow()&&G.season!=3&&WMO&&WMO[5]>.02){const p=poPr(WMO[0],WMO[1]),r2=poPr(WMO[0],WMO[1]+46);LGH.push([p[0],p[1],64*p[2],.95*WMO[5]],[r2[0],r2[1],70*r2[2],.7*WMO[5]]);}mraky(cx,cy);g.globalAlpha=1;g.imageSmoothingEnabled=false;}WPA=null;if(PO.L<2)poStin(V,cx,cy);poZpet();PO.F='veci';const q=PO.q,B0=PO.B;poZem(PO.sv);
 const c0=cam(),HX=c0.px+14-cx,HY=c0.py+24-cy,[hx,hy,hk]=poPr(HX,HY);let pr=null;
 for(const o of V){const fy=(o.f3!=null?o.f3:o.y)+4-cy,[,Y,k]=poPr(0,fy),s=fy-PO.R;if(q.D-s*q.cs<200||Y<-30)continue;if(!pr||pr.fy!=fy)pr={fy,Y,k};const pos=(x,Y2,k2,sy)=>{x.translate(240,Y2);x.scale(k2,k2*sy);x.translate(-PO.W/2,-fy);};
  if(o.bx){const B=PO.u>.04&&POB[o.im]!==0?poBok(o,fy,cx):null;let al=1,G1=g;
   if(B){const l=240+(B.x0-PO.W/2)*k,p=l+B.w*k,v=Y-B.h*k;if(fy>HY+8&&hx>l-6&&hx<p+6&&hy-26*hk>v){al=1-.58*clamp(Math.min(hx-l+6,p+6-hx,hy-26*hk-v)/16,0,1);}}
   if(al<1){if(!PO.X)PO.X=poCv(4,4);const x=PO.X,cv=G1.canvas;if(x.canvas.width!=cv.width||x.canvas.height!=cv.height){x.canvas.width=cv.width;x.canvas.height=cv.height;}x.setTransform(1,0,0,1,0,0);x.clearRect(0,0,cv.width,cv.height);x.setTransform(B0);x.imageSmoothingEnabled=false;g=x;}
   if(B){const hl=B.hl*PO.u,n=B.n,st=B.x0+B.w/2-PO.W/2>0?0:1,v=st*n,vh=B.v[st]||B.h;for(let i=n;i>0;i--){const[,Yb,kb]=poPr(0,fy-hl*i/n),sy=Math.min(1,(Yb-(Y-vh*k))/(vh*kb));g.save();pos(g,Yb,kb,sy);g.drawImage(B.c,0,(v+i-1)*B.h,B.w,B.h,B.x0,fy-B.h+B.dy,B.w,B.h);g.restore();}}
   const ln=LGH.length,zn=ZRV.length;g.save();pos(g,Y,k,1);try{o.d();}catch(e){PO.e=e;}poSv(ln,zn);g.restore();if(al<1){g=G1;g.save();g.setTransform(1,0,0,1,0,0);g.globalAlpha=al;g.drawImage(PO.X.canvas,0,0);g.restore();}g.globalAlpha=1;continue;}
  const ln=LGH.length,zn=ZRV.length;g.save();pos(g,Y,k,1);if(o.x!=null&&!o.tr&&fy>HY+8&&fy<HY+130){const d=Math.abs(o.x-cx-HX);if(d<34)g.globalAlpha=1-.45*clamp((34-d)/12,0,1)*clamp((HY+130-fy)/24,0,1);}try{o.d();}catch(e){PO.e=e;}poSv(ln,zn);g.restore();g.globalAlpha=1;}
 PO.F='po';if(PO.u>0){const m=g.createLinearGradient(0,0,0,96),c=noc()?'60,72,120':wxNow()?'190,200,214':'206,232,250';m.addColorStop(0,`rgba(${c},${(noc()?.35:.60)*PO.u})`);m.addColorStop(1,`rgba(${c},0)`);g.fillStyle=m;g.fillRect(0,0,480,96);}for(const o of N)o.d();};}
/* světla, která si věci při kreslení nahlásily, přepočítat na obraz */
function poSv(ln,zn){if(LGH.length==ln&&ZRV.length==zn)return;const M=g.getTransform(),B=PO.B,k=M.a/B.a;for(const[A,n]of[[LGH,ln],[ZRV,zn]])for(let i=n;i<A.length;i++){const u=A[i];u[0]=(M.a*u[0]+M.e-B.e)/B.a;u[1]=(M.d*u[1]+M.f-B.f)/B.d;u[2]*=k;}}
/* ---------- přepínání ---------- */
function poTl(){const b=$('p3');if(b){b.classList.toggle('on',!!PO.c);b.setAttribute('aria-pressed',PO.c?'true':'false');}}
function poPrep(tise){PO.c=PO.c?0:1;pref('poh',PO.c?'3':'2');poTl();if(!tise)AU.sfx('ok');}
poTl();
GUIDE.push(['Pohled 3D',['Tlačítko 3D nahoře na konzoli přepíná, jak vidíš svět. Totéž jde v Nastavení jako Pohled při chození.','Domy mají boky, stromy i tráva stojí a všechno vrhá stín. Když zajdeš za dům, zprůhlední.','V domech, jeskyních a soubojích zůstává obraz stejný.','Když telefon nestíhá, hra si ve 3D sama ubere stíny a ostrost.']]);
/* uvítání nové verze */
async function gift83(){G.f.p83=1;AU.sfx('see');await say('Jasana: Novinka! Na svět se teď můžeš dívat i ve 3D. Domy mají boky, stromy stojí a všechno vrhá stín.');if(!PO.c&&await yes('Zkusit to hned?')){poPrep();await wait(900);await say('Jasana: Koukám, koukám! Kdyby se ti zatočila hlava, vrátíš to zpátky.');}await say('Přepíná se tlačítkem 3D nahoře na konzoli, nebo v Nastavení. V domech, jeskyních a soubojích zůstává všechno při starém.');save();}
{const f=idleTick;idleTick=function(){if(!busy&&G&&mode=='world'&&!mv&&!G.f.p83&&G.f.p82&&tick%45==25&&G.party.length&&G.f.rival){run(gift83);return;}f();};}
{const f=newGame;newGame=function(...a){const q=f(...a);q.f.p83=1;return q;};}
