'use strict';
/* MILMON 7.7: Zrcadlový sál na Cestě 2. Bludiště z vlastního pohledu, každý den jiné, zrcadla doopravdy odrážejí (paprsek se od skla odráží až osmkrát).
   Obrázky dělá zazitky77.py: bludiste.png = 13 stěn 64 × 64, pod nimi maska skla, bludveci.png = věci (ZAB). G.blu = {d: den, s: [sebrané střepy], k: klíč, t: truhla, m: Milmon vyřízený, v: vyšel ven, n: kolikrát celkem, vi: [prošlá políčka]} */
const blD=()=>{const d=G.blu=G.blu&&typeof G.blu=='object'?G.blu:{};if(d.d!=dayKey()){d.d=dayKey();d.s=[];d.k=d.t=d.m=d.v=d.vz=0;d.vi=[];}if(!(d.n>=0))d.n=0;if(!Array.isArray(d.s))d.s=[];if(!Array.isArray(d.vi))d.vi=[];return d;};
/* ---------- pavilon na mapě ---------- */
const BLX=27,BLY=8;
{const w=WORLDS.w1,P=(x,y,s)=>{const l=[...w.grid[y]];[...s].forEach((c,i)=>{l[x+i]=c;});w.grid[y]=l.join('');};w.trees=w.trees.filter(([a,b])=>!(a>=22&&a<=31&&b>=2&&b<=7));for(let y=2;y<=8;y++)for(let x=22;x<=31;x++)if(y<8||x>=24&&x<=30)P(x,y,'B');P(BLX,BLY,'D');w.doors[BLX+','+BLY]='zrcadla';P(31,8,'S');w.signs['31,8']='ZRCADLOVÝ SÁL PRINCIPÁLA ODRAZA\nKaždý den jiný! Vstup volný, východ se musí najít.';}
const BLSV=[[10,63],[26,60],[42,52],[58,40],[70,27],[86,34],[104,33],[122,28],[140,18],[154,24],[168,38],[184,46],[200,50],[214,50],[22,95],[40,101],[62,106],[84,106],[106,104],[128,100],[150,92],[172,88],[194,80],[210,74]];
{const f=prDeko;prDeko=function(L,cx,cy,x0,x1,y0,y1){f(L,cx,cy,x0,x1,y0,y1);if(G.map!='w1'||y0>10||x1<21||x0>32)return;L.push({y:9*T-8,x:BLX*T,d:()=>{const b=ZAZ.sal,X=BLX*T+14-31-cx,Y=9*T-1-cy,l=X-b[2]/2;zK('sal',X,Y);
  const S=BLSV;for(let i=0;i<S.length;i++)if(((tick>>4)+i)%3==0)glow(l+S[i][0],Y-b[3]+S[i][1],7+(noc()>.3?5:0),['255,240,170','255,190,120','170,255,220'][i%3],.62);
  if(tick%120<14)glint(l+30+(tick>>7)%4*44,Y-24);}});};}
/* žárovky v noci svítí i přes tmu */
{const f=nebeTop;nebeTop=function(cx,cy){f(cx,cy);const k=noc();if(G.map!='w1'||k<.3)return;const b=ZAZ.sal,l=BLX*T-17-cx-b[2]/2,t=9*T-1-cy-b[3];if(l>(PO.A?840:500)||l<-260||t>(PO.A?820:VE)||t<-220)return;g.save();g.globalCompositeOperation='lighter';na3(l+143,9*T-1-cy,()=>{BLSV.forEach((q,i)=>{const on=((tick>>4)+i)%3!=1,X=l+q[0],Y=t+q[1];if(on){glow(X,Y,13,['255,220,130','255,160,90','130,240,200'][i%3],.62*k);r(X-1,Y-1,2,2,'#fff4c8');}});glow(l+143,t+158,54,'255,190,110',.5*k);});g.restore();};}
{const f=doorGo;doorGo=async function(k){return k=='zrcadla'?blVstup():f(k);};}
/* ---------- bludiště na dnešní den ---------- */
const BLN=5,BLM=BLN*2+1,BLR={1:3,3:0,0:2,2:1},BLL={1:2,2:0,0:3,3:1},BLA=[Math.PI/2,-Math.PI/2,Math.PI,0];
function blMapa(den){const rn=rngOf('zrc'+den),ri_=(a,b)=>a+Math.floor(rn()*(b-a+1)),M=new Uint8Array(BLM*BLM).fill(1),F=new Uint8Array(BLM*BLM*4),k=(x,y)=>y*BLM+x,cs=[[1,BLM-2]];M[k(1,BLM-2)]=0;
 while(cs.length){const[x,y]=cs[cs.length-1],o=[0,1,2,3].filter(d=>{const X=x+DX[d]*2,Y=y+DY[d]*2;return X>0&&Y>0&&X<BLM&&Y<BLM&&M[k(X,Y)];});if(!o.length){cs.pop();continue;}const d=o[ri_(0,o.length-1)];M[k(x+DX[d],y+DY[d])]=0;M[k(x+DX[d]*2,y+DY[d]*2)]=0;cs.push([x+DX[d]*2,y+DY[d]*2]);}
 /* tři zkratky, ať se dá chodit dokola */
 for(let i=0,t=0;i<3&&t<200;t++){const x=ri_(1,BLM-2),y=ri_(1,BLM-2);if((x+y)%2==0||!M[k(x,y)])continue;M[k(x,y)]=0;i++;}
 const D=blVzd(M,1,BLM-2),R_=[];for(let y=1;y<BLM;y+=2)for(let x=1;x<BLM;x+=2)R_.push([x,y,D[k(x,y)],[0,1,2,3].filter(d=>!M[k(x+DX[d],y+DY[d])]).length]);
 const W_=[1,1,1,1,1,1,1,4,4,3,2,5,5,7,7,9,9,9];for(let y=0;y<BLM;y++)for(let x=0;x<BLM;x++)for(let f=0;f<4;f++)F[k(x,y)*4+f]=W_[ri_(0,W_.length-1)];
 const cil=R_.slice().sort((a,b)=>b[2]-a[2])[0],vy=[0,1,2,3].filter(d=>M[k(cil[0]+DX[d],cil[1]+DY[d])]),vd=vy[ri_(0,vy.length-1)];F[k(cil[0]+DX[vd],cil[1]+DY[vd])*4+[0,1,3,2][vd]]=8;
 F[k(1,BLM-1)*4]=6;const sd=[0,1,2,3].find(d=>!M[k(1+DX[d],BLM-2+DY[d])]);
 const vol=R_.filter(q=>q!==cil&&!(q[0]==1&&q[1]==BLM-2)),ko=vol.slice().sort((a,b)=>(b[3]==1)-(a[3]==1)||b[2]-a[2]),vem=l=>{const q=l.splice(ri_(0,l.length-1),1)[0];vol.splice(vol.indexOf(q),1);return q;};
 /* truhla je pevná, tak nesmí nikomu stát v cestě */const tr=ko.find(q=>{const N_=M.slice();N_[k(q[0],q[1])]=1;const Z=blVzd(N_,1,BLM-2);return R_.every(o=>o===q||Z[k(o[0],o[1])]>=0);})||ko[0];vol.splice(vol.indexOf(tr),1);const kl=vem(vol.filter(q=>q[2]>5).length?vol.filter(q=>q[2]>5):vol.slice()),mi=vem(vol.filter(q=>q[3]>1&&q[2]>4).length?vol.filter(q=>q[3]>1&&q[2]>4):vol.slice());
 const st=[];for(let i=0;i<6;i++)st.push(vem(vol.slice()));const oz_=['sasek','svicka','maska','klobouky','skrinka','oval','hodiny','dalek','lucerna'],de=[];for(const n of oz_)if(vol.length)de.push([n,...vem(vol.slice())]);
 return{M,F,D,st:st.map(q=>[q[0],q[1]]),kl:[kl[0],kl[1]],tr:[tr[0],tr[1]],mi:[mi[0],mi[1]],cil:[cil[0],cil[1],vd],de:de.map(q=>[q[0],q[1],q[2],ri_(0,3)]),sd};}
function blVzd(M,x0,y0){const D=new Int16Array(BLM*BLM).fill(-1),q=[[x0,y0]];D[y0*BLM+x0]=0;for(let i=0;i<q.length;i++){const[x,y]=q[i];for(let d=0;d<4;d++){const X=x+DX[d],Y=y+DY[d],j=Y*BLM+X;if(X>=0&&Y>=0&&X<BLM&&Y<BLM&&!M[j]&&D[j]<0){D[j]=D[y*BLM+x]+1;q.push([X,Y]);}}}return D;}
/* ---------- obrázky jako čísla ---------- */
let BLT=null;const blCist=(im,sx,sy,w,h)=>{const c=document.createElement('canvas');c.width=w;c.height=h;const X=c.getContext('2d',{willReadFrequently:true});X.imageSmoothingEnabled=false;X.drawImage(im,sx,sy,w,h,0,0,w,h);return X.getImageData(0,0,w,h).data;};
const blOrez=(d,w,h)=>{let a=w,b=0,c=h,e=0;for(let y=0;y<h;y++)for(let x=0;x<w;x++)if(d[(y*w+x)*4+3]>100){a=Math.min(a,x);b=Math.max(b,x);c=Math.min(c,y);e=Math.max(e,y);}if(b<a)return{d,w,h};const W_=b-a+1,H=e-c+1,o=new Uint8ClampedArray(W_*H*4);for(let y=0;y<H;y++)o.set(d.subarray(((y+c)*w+a)*4,((y+c)*w+a+W_)*4),y*W_*4);return{d:o,w:W_,h:H};};
function blPrip(){const t=blCist(IMG.bludiste,0,0,832,128),TX=new Uint8Array(13*4096*4);for(let i=0;i<13;i++)for(let y=0;y<64;y++)for(let x=0;x<64;x++){const a=(i*4096+y*64+x)*4,b=(y*832+i*64+x)*4,m=((y+64)*832+i*64+x)*4;TX[a]=t[b];TX[a+1]=t[b+1];TX[a+2]=t[b+2];TX[a+3]=t[m]>128?128:255;}
 const V={};for(const n in ZAB){const b=ZAB[n];V[n]={d:blCist(IMG.bludveci,b[0],b[1],b[2],b[3]),w:b[2],h:b[3]};}return{TX,V,me:null,ml:-1};}
const blPost=ch=>[0,1,2,3].map(d=>blOrez(blCist(IMG.chars,ch*256,CROW[d]*64,64,64),64,64));
function blMon(id,sh){const[s,X,Y]=monSrc(id,false,sh);const c=document.createElement('canvas');c.width=CW;c.height=CH;const x=c.getContext('2d',{willReadFrequently:true});x.drawImage(s,X,Y,CW,CH,0,0,CW,CH);return blOrez(x.getImageData(0,0,CW,CH).data,CW,CH);}
/* ---------- kreslení: paprsek pro každý sloupec, od zrcadel se odráží ---------- */
const BLB=[0,8,2,10,12,4,14,6,3,11,1,9,15,7,13,5];
function blPlatno(q){const w=480/q,h=Math.ceil(VE/q),c=document.createElement('canvas');c.width=w;c.height=h;const x=c.getContext('2d'),im=x.createImageData(w,h);return{q,w,h,c,x,im,b:new Uint32Array(im.data.buffer)};}
function blObraz(P,MP,TX,SP_,px,py,an,lite){const W=P.w,H=P.h,F=320/P.q,B_=P.b,M=MP.M,FC=MP.F,dx=Math.cos(an),dy=Math.sin(an),fx=-dy*.75,fy=dx*.75,ns=SP_.length;let vid=0;
 const RT=new Float32Array(H),RS=new Float32Array(H),RV=new Float32Array(H);for(let Y=0;Y<H;Y++){const v=(Y+.5-H/2)/F;RV[Y]=v;RT[Y]=v>0?.5/v:-.5/v;RS[Y]=Math.min(1,Math.exp(-RT[Y]*.17)*(v>0?1.05:.62)*lite);}
 const t1=new Float32Array(9),t0=new Float32Array(9),oX=new Float32Array(9),oY=new Float32Array(9),dX=new Float32Array(9),dY=new Float32Array(9),ty=new Int32Array(9),tu=new Int32Array(9),ss=new Float32Array(9),pr=new Uint8Array(9),st=new Float32Array(48),su=new Int32Array(48),si=new Array(48),sv=new Float32Array(48);
 for(let X=0;X<W;X++){const c=2*(X+.5)/W-1;let rx=dx+fx*c,ry=dy+fy*c,ox=px,oy=py,t=0,n=0,par=0;
  while(n<8){let cx=Math.floor(ox),cy=Math.floor(oy);const ix=rx?Math.abs(1/rx):1e9,iy=ry?Math.abs(1/ry):1e9,sx=rx<0?-1:1,sy=ry<0?-1:1;let tx=(rx<0?ox-cx:cx+1-ox)*ix,tz=(ry<0?oy-cy:cy+1-oy)*iy,side=0,d=0;for(let k=0;k<40;k++){if(tx<tz){d=tx;tx+=ix;cx+=sx;side=0;}else{d=tz;tz+=iy;cy+=sy;side=1;}if(cx<0||cy<0||cx>=BLM||cy>=BLM||M[cy*BLM+cx])break;}
   cx=cx<0?0:cx>=BLM?BLM-1:cx;cy=cy<0?0:cy>=BLM?BLM-1:cy;const typ=FC[(cy*BLM+cx)*4+(side?(sy>0?0:1):(sx>0?2:3))],hx=ox+rx*d,hy=oy+ry*d;let u=side?hx-Math.floor(hx):hy-Math.floor(hy);if(side&&sy<0||!side&&sx>0)u=1-u;if(!(par&1))u=1-u;
   t0[n]=t;t+=d;t1[n]=t;oX[n]=ox;oY[n]=oy;dX[n]=rx;dY[n]=ry;ty[n]=typ;tu[n]=Math.min(63,u*64|0);ss[n]=Math.min(1,Math.exp(-t*.15)*1.12*lite*(typ==8?1.25:1));pr[n]=par;n++;if(typ<1||typ>4||t>13)break;if(side)ry=-ry;else rx=-rx;ox=hx+rx*1e-4;oy=hy+ry*1e-4;par++;}
  let m=0;for(let i=0;i<n;i++)for(let j=0;j<ns&&m<48;j++){const q=SP_[j];if(q.r&&!i)continue;const qx=q.x-oX[i],qy=q.y-oY[i],dd=dX[i]*dX[i]+dY[i]*dY[i],tt=(qx*dX[i]+qy*dY[i])/dd,TT=t0[i]+tt;if(tt<0||TT>t1[i]||TT<.24)continue;let l=(qx*dY[i]-qy*dX[i])/Math.sqrt(dd);if(pr[i]&1)l=-l;let im=q.im;if(q.sm){/* která strana postavy je vidět: podle směru paprsku a natočení */const fa=q.fx*dX[i]+q.fy*dY[i],le=(q.fx*dY[i]-q.fy*dX[i])*(pr[i]&1?-1:1);im=q.sm[fa>Math.abs(le)?1:-fa>Math.abs(le)?0:le>0?2:3];}
   const wi=q.h*im.w/im.h,u=-l/wi+.5;if(u<0||u>=1)continue;if(q.r==2)vid++;let a=m++;while(a>0&&st[a-1]>TT){st[a]=st[a-1];su[a]=su[a-1];si[a]=si[a-1];sv[a]=sv[a-1];a--;}st[a]=TT;su[a]=u*im.w|0;si[a]=q;sv[a]=0;q._i=im;if(q.sm)sv[a]=im===q.sm[0]?1:im===q.sm[1]?2:im===q.sm[2]?3:4;}
  for(let Y=0;Y<H;Y++){const v=RV[Y],tf=RT[Y];let R0=0,G0=0,B0=0,left=1,k=0,done=0;
   for(let i=0;i<n&&left>.02&&!done;i++){const te=t1[i],hit=tf<te,tl=hit?tf:te;
    while(k<m&&st[k]<tl){const q=si[k],im=sv[k]?q.sm[sv[k]-1]:q._i,y=v*st[k]+.5,w=(y-(1-q.z-q.h))/q.h;if(w>=0&&w<1){const p=((w*im.h|0)*im.w+su[k])*4,D=im.d;if(D[p+3]>100){const s=left*Math.min(1,Math.exp(-st[k]*.13)*1.15*lite);R0+=D[p]*s;G0+=D[p+1]*s;B0+=D[p+2]*s;done=1;break;}}k++;}
    if(done)break;while(k<m&&st[k]<te)k++;
    if(hit){const hx=oX[i]+dX[i]*(tf-t0[i]),hy=oY[i]+dY[i]*(tf-t0[i]),p=((v>0?10:12)*4096+(((hy*64)&63)<<6)+((hx*64)&63))*4,s=RS[Y]*left;R0+=TX[p]*s;G0+=TX[p+1]*s;B0+=TX[p+2]*s;done=1;}
    else{let c_=(v*te+.5)*64|0;c_=c_<0?0:c_>63?63:c_;const p=(ty[i]*4096+c_*64+tu[i])*4,s=ss[i],r_=TX[p],g_=TX[p+1],b_=TX[p+2];if(TX[p+3]==128&&i<n-1){const L=(r_+g_+b_)/3,al=(ty[i]==3?.62:ty[i]==2&&L<118?.85:L>186?.42:.15)*left;R0+=r_*s*.9*al;G0+=g_*s*.95*al;B0+=b_*s*al;left-=al;}else{R0+=r_*s*left;G0+=g_*s*left;B0+=b_*s*left;done=1;}}}
   /* rastr místo hladkých přechodů */
   const e=(BLB[(Y&3)*4+(X&3)]-7.5)*.55;R0=R0+e;G0=G0+e;B0=B0+e;R0=R0<0?0:R0>255?255:R0;G0=G0<0?0:G0>255?255:G0;B0=B0<0?0:B0>255?255:B0;B_[Y*W+X]=0xff000000|(B0&0xf8)<<16|(G0&0xf8)<<8|(R0&0xf8);}}
 P.x.putImageData(P.im,0,0);return vid;}
/* ---------- hra ---------- */
let BLU=null,BLQ=1;
const BLMI=()=>[ID.Miralet,ID.Maskling,ID.Mornie,ID.Fogling,ID.Wickling,ID.Beamlet,ID.Miralet];
function blMilmon(){const rn=rngOf('zrm'+dayKey()),L=BLMI().filter(i=>i!=null),lv=clamp(Math.round(topLv()*.88),14,52);let id=L[Math.floor(rn()*L.length)];const e=SP[id].ev;if(e&&lv>=e[0]+3&&rn()<.4)id=e[1];return{id,lv,sh:rn()<1/14?1:0};}
async function blVstup(){const d=blD();if(!G.party.some(m=>m.hp>0)){await say('Principál Odraz: S unaveným týmem dovnitř nepouštím. Zrcadla by se jim smála.');return;}
 if(!d.n&&!G.f.blu1){G.f.blu1=1;AU.sfx('see');await say('Principál Odraz: Vstupte, vstupte! Zrcadlový sál, každý den jiný! Východ je jen jeden, odrazů tisíce!');await say('Principál Odraz: Sbírej střepy, najdi klíč od truhly a hlavně zlatě zářící dveře. A kdyby v zrcadle někdo stál za tebou…');await say('Principál Odraz: …tak tam opravdu stojí. Jen ho jinak než v zrcadle neuvidíš!');}
 else if(d.v&&d.t&&d.m&&d.s.length>5){if(!await yes('Dneska už máš všechno. Projít se jen tak?'))return;}else if(!await yes('Vejít do Zrcadlového sálu?'))return;
 await blHra();}
async function blHra(){const pm=mode,ps=SCR,um=ui.msg,d=blD(),MP=blMapa(dayKey());ui.msg=null;await fadeTo(1,300);if(!BLT)BLT=blPrip();if(BLT.ml!=(G.look||0)){BLT.me=blPost(G.look||0);BLT.ml=G.look||0;}
 const mi=blMilmon(),S=BLU={MP,d,x:1,y:BLM-2,s:MP.sd,ax:1.5,ay:BLM-1.5,an:BLA[MP.sd],mv:null,ak:null,ko:0,mi,mm:blMon(mi.id,mi.sh),P:null,vid:0,vd:0,mp:1,dt:1,ms:[],nk:0,ba:{}};
 const J=()=>{blD();blKresli(S);};mode='show';parts=[];fol=null;SCR=()=>G.map=='w1'?J():drawWorld();AU.play('bludiste');fadeTo(0,360);blNav(S);
 if(!G.f.blu2){G.f.blu2=1;await say('Nahoru jdeš dopředu, doleva a doprava se otáčíš, dolů couváš. A je na prohlížení, SELECT schová mapku.');ui.msg=null;}
 let v='';while(!S.ko){if(S.ak){const f=S.ak;S.ak=null;v=await f();ui.msg=null;if(v=='lose'){BLU=null;mode='world';SCR=ps;return;}S.dt=1;}else await anim(30,()=>{});}
 await fadeTo(1,320);BLU=null;mode=pm;SCR=ps;ui.msg=um;parts=[];G.dir=0;mapMusic();await fadeTo(0,320);save();if(S.po)await S.po();}
/* věci v bludišti pro kreslení */
function blVeci(S){const L=[],d=S.d,V=BLT.V,f=S.s,b=Math.sin(tick*.06)*.03;L.push({x:S.ax,y:S.ay,h:.62,z:0,r:1,sm:BLT.me,fx:Math.cos(S.an),fy:Math.sin(S.an)});
 S.MP.st.forEach((q,i)=>{if(!d.s.includes(i))L.push({x:q[0]+.5,y:q[1]+.5,h:.24,z:.2+b,im:V.strep});});if(!d.k)L.push({x:S.MP.kl[0]+.5,y:S.MP.kl[1]+.5,h:.26,z:.2-b,im:V.klic});L.push({x:S.MP.tr[0]+.5,y:S.MP.tr[1]+.5,h:.36,z:0,im:V.truhla});
 for(const[n,x,y,r_]of S.MP.de)L.push({x:x+(r_&1?.76:.24),y:y+(r_&2?.76:.24),h:{oval:.6,klobouky:.5,maska:.5,svicka:.44,lucerna:.3,sasek:.36,skrinka:.3,hodiny:.32,dalek:.26}[n],z:n=='sasek'&&S.ba.sasek>0?Math.abs(Math.sin(S.ba.sasek*.3))*.12:0,im:V[n]});
 if(!d.m)L.push({x:S.MP.mi[0]+.5,y:S.MP.mi[1]+.5,h:Math.min(.72,.3+S.mm.h/260),z:.02+Math.max(0,b),r:2,im:S.mm});return L;}
function blKresli(S){const h=VE;if(!S.P||Math.ceil(h/S.P.q)!=S.P.h||S.P.q!=BLQ){S.P=blPlatno(BLQ);S.dt=1;}
 if(S.dt||S.mv||tick%5==0){const t=performance.now(),p=lucer(S);/* oko je kousek za středem políčka, ať je stěna před tebou vidět celá */S.vid=blObraz(S.P,S.MP,BLT.TX,blVeci(S),S.ax-Math.cos(S.an)*.33,S.ay-Math.sin(S.an)*.33,S.an,p);S.dt=0;const e=performance.now()-t;S.ms.push(e);if(S.ms.length>14){const a=S.ms.slice().sort((a,b)=>a-b)[7];S.ms.length=0;if(a>13&&BLQ<2)BLQ=2;}}
 g.imageSmoothingEnabled=false;g.drawImage(S.P.c,0,OY,480,S.P.h*S.P.q);
 /* ukazatele: střepy, klíč, mapka */
 const d=S.d,Y=OY+8;rr(8,Y,118,24,'rgba(24,14,20,.72)');for(let i=0;i<6;i++){const on=i<d.s.length,x=16+i*13;r(x+2,Y+5,3,14,on?'#c8f0fc':'#4c4048');r(x,Y+8,7,7,on?'#8cd4f0':'#3c3038');if(on)r(x+2,Y+7,2,5,'#ffffff');}const K=d.k&&!d.t;r(98,Y+8,8,8,d.t?'#5c5048':K?'#f0c050':'#4c4048');r(100,Y+10,4,4,'#241418');r(106,Y+11,12,3,d.t?'#5c5048':K?'#f0c050':'#4c4048');r(113,Y+14,2,3,d.t?'#5c5048':K?'#f0c050':'#4c4048');
 if(S.mp){const z=5,X=480-8-BLM*z-6;rr(X,Y,BLM*z+6,BLM*z+6,'rgba(24,14,20,.72)');for(let y=0;y<BLM;y++)for(let x=0;x<BLM;x++)if(!S.MP.M[y*BLM+x]&&d.vi.includes(y*BLM+x))r(X+3+x*z,Y+3+y*z,z,z,'#c8a878');const c=S.MP.cil;if(d.vi.includes(c[1]*BLM+c[0]))r(X+3+c[0]*z+1,Y+3+c[1]*z+1,3,3,'#ffe060');const u=S.MP.tr;if(d.vi.includes(u[1]*BLM+u[0])&&!d.t)r(X+3+u[0]*z+1,Y+3+u[1]*z+1,3,3,'#a04820');const a=X+3+(S.ax)*z,b=Y+3+(S.ay)*z;r(a-1.5,b-1.5,3,3,'#e83838');r(a+Math.cos(S.an)*3-1,b+Math.sin(S.an)*3-1,2,2,'#ffffff');}
 drawParts();}
const lucer=S=>1.08+Math.sin(tick*.11)*.03+Math.sin(tick*.27)*.015;
const blVol=(S,x,y)=>x>=0&&y>=0&&x<BLM&&y<BLM&&!S.MP.M[y*BLM+x]&&!(x==S.MP.tr[0]&&y==S.MP.tr[1]);
function blNav(S){const L=S.d.vi,P=(x,y)=>{const k=y*BLM+x;if(!L.includes(k))L.push(k);};P(S.x,S.y);let x=S.x+DX[S.s],y=S.y+DY[S.s];for(let i=0;i<3&&!S.MP.M[y*BLM+x];i++){P(x,y);x+=DX[S.s];y+=DY[S.s];}}
function blTick(dt){const S=BLU;if(!S||S.ko||S.ak||ui.msg||ui.menu||fade>.5||mode!='show')return;for(const k in S.ba)if(S.ba[k]>0){S.ba[k]--;S.dt=1;}
 if(S.mv){const m=S.mv;m.t=Math.min(1,m.t+dt/m.d);const t=m.t<.5?2*m.t*m.t:1-Math.pow(-2*m.t+2,2)/2,q=m.li?m.t:t;S.ax=m.x0+(m.x1-m.x0)*q;S.ay=m.y0+(m.y1-m.y0)*q;S.an=m.a0+(m.a1-m.a0)*t;if(m.t>=1){S.mv=null;S.an=BLA[S.s];S.dt=1;if(m.k)blKrok(S);}else return;}
 if(!S.d.m&&!S.d.vz&&S.vid>(24/BLQ)){S.d.vz=1;S.ak=async()=>{AU.sfx('see');AU.cry(S.mi.id);await say('V zrcadle se něco pohnulo! Otočíš se, ale za tebou nikdo není.');await say('Odraz neklame. Podívej se do zrcadla, kde stojí, a dojdi tam.');};return;}
 if(S.ak)return;
 if(pressed.e){S.mp=!S.mp;AU.sfx('sel');}if(pressed.a){S.ak=()=>blAkce(S);return;}
 const jdi=k=>{const s=k<0?[1,0,3,2][S.s]:S.s,x=S.x+DX[s],y=S.y+DY[s];if(!blVol(S,x,y)){if(!S.nk){AU.sfx('bump');S.nk=22;const o=S.ax,p=S.ay;S.mv=null;}return;}S.x=x;S.y=y;S.mv={t:0,d:keys.b?170:270,x0:S.ax,y0:S.ay,x1:x+.5,y1:y+.5,a0:S.an,a1:S.an,k:1,li:1};},toc=k=>{S.s=k<0?BLL[S.s]:BLR[S.s];S.mv={t:0,d:210,x0:S.ax,y0:S.ay,x1:S.ax,y1:S.ay,a0:S.an,a1:S.an+k*Math.PI/2};AU.sfx('sel');};
 if(S.nk>0)S.nk--;if(keys.up)jdi(1);else if(keys.down)jdi(-1);else if(keys.left||pressed.l)toc(-1);else if(keys.right||pressed.r)toc(1);if(S.mv&&!S.mv.k)blNav2(S);}
const blNav2=S=>blNav(S);
{const f=update;update=function(dt){if(BLU)blTick(dt);f(dt);};}
function blKrok(S){const d=S.d,x=S.x,y=S.y;blNav(S);if((S.st=(S.st||0)+1)%2)AU.sfx('grass');const i=S.MP.st.findIndex((q,i)=>q[0]==x&&q[1]==y&&!d.s.includes(i));
 if(i>=0){d.s.push(i);AU.sfx('item');for(let k=0;k<14;k++)part({x:240+R()*60-30,y:170+R()*40,vx:R()*4-2,vy:-1.5-R()*2,g:.08,l:30,c:k%2?'#c8f0fc':'#ffffff',star:1,s:4});if(d.s.length==6)S.ak=async()=>{await say('Šest střepů, to jsou všechny! Principál z nich prý skládá nové zrcadlo.');};else if(d.s.length==1&&!G.f.blu3){G.f.blu3=1;S.ak=async()=>{await say('Sebral jsi zrcadlový střep! Celkem jich tu dneska leží šest.');};}return;}
 if(!d.k&&S.MP.kl[0]==x&&S.MP.kl[1]==y){d.k=1;AU.sfx('caught');S.ak=async()=>{await say('Stříbrný klíč! Někde tu musí stát truhla, do které pasuje.');};return;}
 if(!d.m&&S.MP.mi[0]==x&&S.MP.mi[1]==y){S.ak=()=>blSouboj(S);return;}
 const q=S.MP.de.find(q=>q[1]==x&&q[2]==y);if(q&&!S.ba['v'+q[0]]){S.ba['v'+q[0]]=0;if(S['b_'+q[0]])return;S['b_'+q[0]]=1;if(q[0]=='sasek'){S.ba.sasek=80;AU.sfx('see');S.ak=async()=>{await say('BAF! Z krabičky vyskočil šašek. Vyskočil jsi taky.');};}}}
async function blSouboj(S){const m=mk(S.mi.id,S.mi.lv);m.iv=m.iv.map(v=>Math.max(v,ri(8,15)));if(S.mi.sh)m.sh=1;m.hp=stats(m).hp;const res=await battle([m],{bg:7,intro:`Vzduch před tebou se zavlnil. ${nm(m)} tu stál celou dobu!`});if(res=='lose')return'lose';AU.play('bludiste');if(res!='run'){S.d.m=1;N1('blm');S.dt=1;save();await say(res=='caught'?'V zrcadlech je teď o jeden odraz míň. A v týmu o jednoho kamaráda víc.':'Odraz se rozplynul jako pára na skle.');}else await say('Zase zmizel. V zrcadle ho ale pořád uvidíš.');}
/* A: co mám před sebou */
async function blAkce(S){const d=S.d,x=S.x+DX[S.s],y=S.y+DY[S.s],t=S.MP.tr;
 if(x==t[0]&&y==t[1]&&!S.MP.M[S.y*BLM+S.x]){if(d.t){await say('Truhla je prázdná. Na dně je zrcátko a v něm ty.');return;}if(!d.k){await say('Truhla se zrcadlem na víku. Je zamčená a klíč nikde.');return;}d.t=1;AU.sfx('open');await wait(300);AU.sfx('caught');await say('Klíč cvakl a truhla se otevřela!');const L=[[['royal',2]],[['star',2]],[['strepm',1]],[['uball',5],['ether',1]],[['listekz',1],['hyper',2]],[['strip',3]],[['v_mag',1],['v_spd',1]]];await rew(L[Math.floor(rngOf('blt'+dayKey())()*L.length)]);save();return;}
 const zed=S.MP.M[y*BLM+x],f=zed?S.MP.F[(y*BLM+x)*4+[0,1,3,2][S.s]]:-1;if(zed){if(f==8)return blVychod(S);if(f==6&&x==1&&y==BLM-1){if(await yes('Vrátit se ke vchodu a jít ven?')){S.ko=1;S.po=async()=>{await say('Principál Odraz: Zpátky vchodem? To se nepočítá! Bludiště tu na tebe počká do půlnoci.');};}return;}}
 const q=S.MP.de.find(q=>q[1]==S.x&&q[2]==S.y||q[1]==x&&q[2]==y);if(q){if(q[0]=='oval'){AU.sfx('stat');await say('Oválné zrcadlo ti místo tebe ukázalo celé bludiště shora!');for(let i=0;i<BLM*BLM;i++)if(!S.MP.M[i]&&!d.vi.includes(i))d.vi.push(i);return;}if(q[0]=='skrinka'){AU.sfx('heal');await say('Hrací skříňka zahrála tři tóny a zasekla se. Zato všechny lampy na chvilku poskočily do rytmu.');return;}
  await say({sasek:'Šašek na pružině. Pořád se usmívá. Možná i na tebe.',svicka:'Svícen. Svíčka hoří a neubývá jí. Odraz jí taky neubývá.',maska:'Karnevalová maska. Zkusíš ji? Radši ne, dívala by se ven místo tebe.',klobouky:'Věšák s klobouky. Všechny jsou o číslo větší než tvoje hlava. Nebo naopak.',hodiny:'Přesýpací hodiny. Písek padá nahoru.',dalek:'Dalekohled. Vidíš v něm sebe, jak koukáš do dalekohledu.',lucerna:'Lucerna. Postavil ji sem někdo, kdo se pak pro ni nevrátil.'}[q[0]]);return;}
 if(zed){await say(f==2?'Prasklé zrcadlo. Sedm let smůly má už někdo jiný.':f==3?'Zamlžené zrcadlo s otiskem dlaně. Přiložíš ruku. Ta druhá je o kousek větší.':f>=1&&f<=4?VR('Tvůj odraz mávne o chvilku dřív než ty.','Sluší ti to. Všem dvanácti.','Díváš se na sebe, jak se na sebe díváš. Radši jdeš dál.','V zrcadle máš cestu za sebou. Aspoň někde je vidět.'):f==5?'Závěs. Za ním je zeď. Závěs má prostě rád pozornost.':f==7?'Karty. Kříže, srdce, piky, káry. Každá se tváří jako ta správná.':f==9?'Lampa. Svítí, jak nejlíp umí.':'Dřevěná stěna. Konečně něco, co se nedívá zpátky.');return;}
 await say(VR('Chodba. A v ní spousta dalších chodeb.','Nic zvláštního. Tedy kromě dvanácti tvých kopií.'));}
async function blVychod(S){const d=S.d,n=d.s.length;if(!await yes(n<6?`Východ! Máš ${n} ze 6 střepů. Jít ven?`:'Východ! A máš všech šest střepů. Jít ven?'))return;S.ko=1;AU.sfx('open');S.po=async()=>{const uz=d.v||0,no=Math.max(0,n-(d.pl||0));await say(`Principál Odraz: ${uz?'Zase venku!':'Bravo! Ven správnými dveřmi!'} A co ty střepy?`);
  if(!uz){d.v=1;d.n++;N1('blu');}const c=(uz?0:80)+no*40;d.pl=n;if(c){G.money+=c;AU.sfx('item');await say(`Dostal jsi ${c} mincí!`);}else await say('Principál Odraz: Dneska už máš vyplaceno. Zítra to tu bude celé jinak!');if(n>5&&!d.b){d.b=1;await say('Principál Odraz: Všech šest! Za to je zvláštní cena.');await rew([[['noc','rychl','cball','tez','leci','srdce','sit'][zlDen()%7],4],['candy',3]]);}
  if(!d.m)await say('Principál Odraz: A toho za tebou jsi viděl? Ne? Tak to tam pořád stojí…');save();};}
NPC.push({id:'odraz',map:'w1',x:29,y:9,ch:18,dir:0,talk:async()=>{const d=blD();await say(d.v?VR('Principál Odraz: Dneska už jsi venku. Zítra všechny zdi přestavím. Mám silná záda.','Principál Odraz: Zrcadla si o tobě povídají. Samé hezké věci, jen pozpátku.'):VR('Principál Odraz: Zrcadlový sál! Uvnitř je šest střepů, jeden klíč, jedna truhla a mnoho a mnoho tebe.','Principál Odraz: Rada zdarma: zlaté dveře svítí. Všechno ostatní se jen leskne.'));}});
