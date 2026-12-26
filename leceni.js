'use strict';
/* MILMON 7.6: léčení v Milmoncentru. Na tácku se ukážou míčky, do kterých jsi své Milmony opravdu chytil, pak je sestra rozsvítí a Milmoni z nich vykouknou. */
let LEC=null;
const LEW=300,LEH=118,LEX=(480-LEW)>>1,LEY=101,LEM=i=>LEX+30+i*48,LEB=LEY+72;
/* jeden důlek v sametu */
function lecDul(x,y){for(const[w,h,c]of[[38,12,'#4c1020'],[34,14,'#4c1020'],[28,16,'#4c1020'],[34,10,'#340814'],[26,13,'#340814']])r(x-w/2,y-h/2,w,h,c);r(x-14,y+7,28,1,'#b84860');}
function lecKresli(){const L=LEC,t=L.t,k=eOut(Math.min(1,t/170))*(L.kon?1-eIn(clamp((t-L.kon)/200,0,1)):1);if(k<=.02)return;
 r(0,OY,480,VE,`rgba(16,10,24,${.34*k})`);g.save();g.beginPath();g.rect(0,LEY-52,480,LEH+110);g.clip();g.translate(0,Math.round((1-k)*(LEH+60)));
 ram(LEX,LEY,LEW,LEH,null,'#6c1c30');
 /* samet s prošíváním */
 const X=LEX+4,Y=LEY+4,W=LEW-8,H=LEH-8;r(X,Y,W,H,'#7c2038');for(let j=0;j<H;j+=8)for(let i=(j>>3)%2*8;i<W;i+=16){r(X+i,Y+j,2,2,'#94304c');r(X+i+2,Y+j+2,2,2,'#641428');}r(X,Y,W,2,'#50101f');r(X,Y+2,W,1,'#641428');
 const sv=L.sv?(t-L.sv)/L.svd:-1;
 for(let i=0;i<6;i++){const x=LEM(i),m=L.p[i];lecDul(x,LEB+17);if(!m){r(x-18,LEY+102,36,6,'#50101f');continue;}
  const q=(t-m.z)/300,mc=MICT[m.k];
  /* ukazatel zdraví */
  const u=sv<0?m.h0:m.h0+(m.h1-m.h0)*clamp(sv*1.5-i*.08,0,1);r(x-19,LEY+101,38,8,'#280810');r(x-18,LEY+102,36,6,'#50383c');if(q>1){const w=Math.max(u>0?1:0,Math.round(36*u)),c=u>.5?['#58d080','#a8f0b8']:u>.2?['#f8c830','#fff0a0']:['#f05838','#ffb098'];r(x-18,LEY+102,w,6,c[0]);r(x-18,LEY+102,w,2,c[1]);}
  if(q<=0)continue;
  if(q<1){/* přiletí obloukem a dosedne */const e=q,bx=x+(1-e)*(150-i*14),by=LEB-Math.sin(e*Math.PI)*46+(1-e)*44;drawMic(m.k,bx,by,Math.floor((1-e)*-14)&7,0,1);continue;}
  const dop=clamp((q-1)/.7,0,1),by=LEB-Math.abs(Math.sin(dop*Math.PI*1.5))*7*(1-dop);
  if(sv>=0&&sv<1.05){const a=clamp(Math.sin(clamp(sv*1.35-i*.06,0,1)*Math.PI),0,1);glow(x,LEB,34,mc[0],.75*a);}
  let o=0;const w=L.ven?(t-L.ven-i*45)/760:-1;if(w>=0&&w<1)o=w<.07||w>.93?1:2;
  if(o)glow(x,LEB,o*22,mc[0],.6);drawMic(m.k,x,by,0,o,1);
  if(sv>=0&&sv<1){const v=clamp(sv*1.35-i*.06,0,1),y0=LEB+16-Math.round(v*36);if(v>0&&v<1){r(x-15,y0,30,2,'#ffffff');r(x-15,y0+2,30,2,mc[1][0]);}}
  if(w>=0&&w<1){const s=w<.18?eOut(w/.18):w>.86?1-(w-.86)/.14:1,hop=Math.abs(Math.sin(w*Math.PI*3))*9*s;if(s>.05)drawMik(m.m,x,LEB+4-14*s-hop,0,Math.max(.25,Math.round(s*4)/3));if(w>.12&&w<.8){const c=(w-.12)/.68;heart(Math.round(x+10+Math.sin(c*7+i)*3),Math.round(LEB-34-c*18),'#ff6090',1);}}}
 g.restore();}
{const f=drawWorld;drawWorld=function(){f();if(LEC)lecKresli();};}
healAnim=async function(){const P=G.party.slice(0,6);if(!P.length){healAll();return;}
 const L=LEC={t:0,p:P.map((m,i)=>({m,k:MICT[m.bl||0]?m.bl||0:0,h0:clamp(m.hp/stats(m).hp,0,1),h1:1,z:190+i*230})),sv:0,svd:900,ven:0,kon:0};
 /* B drží: rychleji */
 const krok=async(do_,fn)=>{while(L.t<do_){await anim(16,()=>{});L.t+=keys.b?46:16.667;if(fn)fn();}L.t=do_;};
 try{let n=0;await krok(L.p[P.length-1].z+560,()=>{const c=L.p.filter(q=>L.t>=q.z+300).length;if(c>n){n=c;healB=c;AU.sfx('shake');}});
  AU.stop();AU.sfx('heal');L.sv=L.t;let i=0;await krok(L.t+L.svd,()=>{healB=(++i>>3)&1?P.length:-P.length;});
  healB=P.length;healAll();AU.sfx('open');L.ven=L.t;await krok(L.t+760+P.length*45);L.kon=L.t;await krok(L.t+200);}
 finally{LEC=null;healB=0;healAll();mapMusic();}};
