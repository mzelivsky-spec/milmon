'use strict';
/* MILMON 6.3: pixelové kulisy scén (fitko, restaurace, gauč, Štědrý večer, Karel, plavba, dárek). Obrázky dělá sceny.py a karel.py, kreslí se přes pixl(). */
const nactiSc=async(...L)=>{for(const n of L)try{await loadImg(n);}catch(e){}};
const kul=n=>{if(IMG[n])g.drawImage(IMG[n],0,88+OY,480,320-OY,0,OY,480,320-OY);else r(0,OY,480,320-OY,'#2c2440');};
/* dvojnásobné zvětšení, které drží tvary (Scale2x), výsledek se pamatuje */
const PX2=new Map();function px2(im,sx,sy,w,h,key){const k=key+'~'+sx+','+sy+','+w+','+h;let v=PX2.get(k);if(v)return v;const a=document.createElement('canvas');a.width=w;a.height=h;const x=a.getContext('2d',{willReadFrequently:true});x.drawImage(im,sx,sy,w,h,0,0,w,h);v=document.createElement('canvas');v.width=w*2;v.height=h*2;const y=v.getContext('2d');try{const s=new Uint32Array(x.getImageData(0,0,w,h).data.buffer),im2=y.createImageData(w*2,h*2),d=new Uint32Array(im2.data.buffer);for(let i=0;i<s.length;i++)if((s[i]>>>24)<100)s[i]=0;for(let j=0;j<h;j++)for(let i=0;i<w;i++){const e=s[j*w+i],b=j?s[(j-1)*w+i]:e,l=i?s[j*w+i-1]:e,f=i<w-1?s[j*w+i+1]:e,q=j<h-1?s[(j+1)*w+i]:e,c=b!=q&&l!=f,o=j*2*w*2+i*2;d[o]=c&&l==b?l:e;d[o+1]=c&&b==f?f:e;d[o+w*2]=c&&l==q?l:e;d[o+w*2+1]=c&&q==f?f:e;}y.putImageData(im2,0,0);}catch(e){y.imageSmoothingEnabled=false;y.drawImage(a,0,0,w*2,h*2);}if(PX2.size>90)PX2.delete(PX2.keys().next().value);PX2.set(k,v);return v;}
/* postavička 2×: x = střed, y = chodidla; sed = sedí (nohy dopředu) */
function osoba(ch,x,y,sed){const v=px2(IMG.chars,ch*256,0,64,64,'ch');x=Math.round(x-64);y=Math.round(y-118);if(sed){g.drawImage(v,0,0,128,92,x,y+10,128,92);g.drawImage(v,0,92,128,28,x,y+102,128,15);}else g.drawImage(v,x,y);}
const stinP=(x,y,w)=>{g.fillStyle=pxHalf('20,8,24',.34);g.beginPath();g.ellipse(Math.round(x),Math.round(y),w,Math.max(3,w*.2),0,0,7);g.fill();};
const pejsek=(id,x,y,fl)=>{const b=Math.sin(tick*.06+x)*.6;stinP(x,y-1,26);drawMon(dogForm(id,5),x,y+Math.round(b),{flip:fl,still:1});};
const vec2=(k,x,y)=>{const c=ITIX[k];if(c==null)return;const v=px2(IMG.items,c%10*24,Math.floor(c/10)*24,24,24,'it');g.drawImage(v,Math.round(x-24),Math.round(y-48));},vec1=(k,x,y)=>{const c=ITIX[k];if(c!=null)g.drawImage(IMG.items,c%10*24,Math.floor(c/10)*24,24,24,Math.round(x-12),Math.round(y-24),24,24);};
const mini2=(id,x,y)=>{const v=px2(IMG.mini,id%16*46,Math.floor(id/16)*38,46,38,'mi');g.drawImage(v,Math.round(x-46),Math.round(y-76));};
const dec2=(k,x,y)=>{const D=DECO[k],v=px2(IMG.deco,...D,'de');g.drawImage(v,Math.round(x-D[2]),Math.round(y-D[3]*2));};
/* světýlka na girlandě */
function svetylka(y0){const t=tick;for(let i=0;i<18;i++){const u=(i%6+.5)/6,k=Math.floor(i/6),x=Math.round(k*160+u*160),y=Math.round(y0+4*u*(1-u)*24),c=['255,196,90','255,110,130','120,200,255','140,240,140'][i%4],on=.5+.5*Math.sin(t*.06+i*2);pxGlow(x,y+5,15,c,.35+.4*on);r(x-1,y+2,3,5,`rgb(${c})`);r(x-1,y+3,1,2,'#ffffff');}}
/* hvězdy a sníh za oknem; kříž rámu se vynechá */
function zaOknem(x,y,w,h,n){for(let i=0;i<n;i++){const X=Math.round(x+((HB(i)*w+Math.sin(tick*.03+i)*5)%w+w)%w),Y=Math.round(y+((HB(i*7)*h+tick*.35*(1+HB(i)))%h));if(Math.abs(X-x-w/2)<4||Math.abs(Y-y-h*.44)<5)continue;r(X,Y,i%4?1:2,i%4?1:2,'#ffffff');}}
/* ---------- večer na gauči ---------- */
function kresVecer(){pixl(()=>{const t=tick;kul('s_obv');zaOknem(174,28,134,86,14);svetylka(10);const L=G.f.bar&&barOn()?[[G.look||0,156],[CHB,240],[CZC(),324]]:[[G.look||0,190],[CZC(),290]];L.forEach(([ch,x],i)=>osoba(ch,x,206+Math.round(Math.sin(t*.05+i*2)*.8),1));
 mini2(161,240,242);for(const[x,k]of[[206,'susi'],[274,'susi']])vec1(k,x,240);pejsek(MYD(),54,300,1);pejsek(HISD(),426,300);
 for(let i=0;i<6;i++){const q=((t*.0052+i/6)%1),x=240+Math.sin(q*7+i*2)*24+(i%2?-1:1)*q*34,y=162-q*130,k=Math.round(5+q*13);g.globalAlpha=(1-q)*.8;rg(Math.round(x)+.5,Math.round(y)+.5,k,Math.round(k*.8),['#a8e8ff','#ffc0dc','#fff0b0'][i%3],2);r(x-k*.5,y-k*.4,2,2,'#ffffff');g.globalAlpha=1;}
 pxGlow(240,190,190,'255,180,100',.16);drawParts();});}
/* ---------- restaurace ---------- */
function kresJidlo(q){pixl(()=>{const t=tick;kul('s_jid');for(const x of[104,240,376])pxGlow(x,84,94,'255,196,110',.42+.03*Math.sin(t*.05+x));small('MENU',59,84,'#f8e8b0',{al:'center'});
 const L=barOn()?[[G.look||0,154],[CHB,240],[CZC(),326]]:[[G.look||0,182],[CZC(),298]];L.forEach(([ch,x],i)=>{const b=Math.sin(t*(q>0&&q<2?.22:.05)+i*2)*(q>0&&q<2?2:.8);const v=px2(IMG.chars,ch*256,0,64,64,'ch');g.drawImage(v,0,0,128,98,Math.round(x-64),Math.round(94+b),128,98);});
 if(IMG.s_stul)g.drawImage(IMG.s_stul,0,182);[[96,'susi'],[172,'kolac'],[240,'susi'],[308,'kolac'],[384,'jahoda']].forEach(([x,k],i)=>{if(q<1||(q<2&&(tick>>4)%6>i))vec2(k,x,226);});
 pejsek(MYD(),46,310,1);pejsek(HISD(),434,310);
 /* účtenka, která nekončí: odvíjí se shora přes celou restauraci */if(q>=2){const h=Math.round(Math.min(1,q-2)*(196-OY)),x=338,y=OY-4,w=54;g.fillStyle=pxHalf('20,6,10',.4);g.fillRect(x+4,y+4,w,h);r(x-1,y,w+2,h+1,'#8c7c70');r(x,y,w,h,'#fffdf4');r(x+w-4,y,4,h,'#e8dccc');for(let i=0;i<9;i++)r(x+i*6,y+h,3,3,'#fffdf4');for(let i=0;i<Math.floor(h/9)-1;i++){r(x+6,y+8+i*9,Math.round(14+HB(i)*13),2,'#8890a0');r(x+38,y+8+i*9,9,2,i%5==4?'#d84048':'#8890a0');}}
 drawParts();});}
/* ---------- fitko ---------- */
function kresFit(S){pixl(()=>{const t=tick;kul('s_fit');for(const x of[80,240,400])pxGlow(x,18,86,'200,226,255',.26);
 if(OY<-50){const y=OY/2-6,fl=(t%240)<5||((t%240)>9&&(t%240)<12)?.35:1;pxGlow(240,y+6,120,'255,80,150',.34*fl);g.save();g.translate(240,y-14);g.scale(1.9,1.9);g.globalAlpha=fl;txt('DESÁTÉ KOLENO',0,0,'#ffd0e4',{al:'center',sh:'#ff4890'});g.restore();g.globalAlpha=fl;r(120,y+21,240,2,'#50e0ff');g.globalAlpha=1;small('fitko pro bratrance a přátele',240,y+25,'#a8e8ff',{al:'center'});}
 small('DNÍ BEZ NOHOU',70,26,'#f8e8b0',{al:'center'});const n=nohD();if(n=='∞'){for(let i=0;i<64;i++){const a=i/64*TAU,k=1+Math.sin(a)**2,x=70+Math.cos(a)*24/k,y=62+Math.sin(a)*Math.cos(a)*30/k;r(Math.round(x)-1,Math.round(y)-1,3,3,'#ff5058');r(Math.round(x)-1,Math.round(y)-1,1,1,'#ffb0b0');}}else{g.save();g.translate(70,46);g.scale(1.6,1.6);txt(n,0,0,'#ff5058',{al:'center',sh:'#50101c'});g.restore();}
 small('NOHY',242,32,'#8c2030',{al:'center'});small('TAKY!',242,50,'#8c2030',{al:'center'});
 const ma=S.gold,cy=.5-.5*Math.cos(t*.045),B2=barOn(),CU=S.po?{a:1.5,b:1.7}:{a:.18,b:cy*2.4,ck:{c:ma}};
 /* odraz bratránka v zrcadle */g.save();g.beginPath();g.rect(296,28,168,104);g.clip();g.globalAlpha=.40;panak(CZC(),396,178,2,CU);g.globalAlpha=1;g.restore();
 for(const x of[B2?124:-99,240,362])if(x>0)stinP(x,227,30);
 if(B2){const q=.5-.5*Math.cos(t*.03);if(S.po)panak(CHB,124,226,2,{a:1.5,b:1.7});else{const w=q*q;cinkaV(124,Math.round(226-(59-19+w*7)*2),64,4,1);panak(CHB,124,226,2,{a:2.55,b:.35,st:1.25+w*.62,af:1});}}
 panak(CZC(),362,226,2,CU);pejsek(MYD(),32,306,1);pejsek(HISD(),448,306);
 /* hráč uprostřed */const p=S.p,sh=S.sh?Math.round(Math.sin(t*1.9)*1.4):0,ch=G.look||0,x=240+sh;if(S.po)panak(ch,x,228,2,{a:1.5,b:1.7});
 else if(S.k==2){cinkaV(x,228-(59-33)*2+p*16,82,Math.min(4,1+(S.n>>1)),1.05);panak(ch,x,228,2,{sq:p,a:1.15,b:1.55});}
 else if(S.k==1)panak(ch,x,228,2,{a:.12+p*1.5,b:.05,ck:{c:'#d84048'}});else panak(ch,x,228,2,{a:.2,b:p*2.5,ck:{c:'#d84048'}});
 if(S.k==2&&S.hot){for(let i=0;i<2;i++)if(t%9==i*4)part({x:220+R()*40,y:128+R()*16,vx:R()*2-1,vy:-1,g:.12,l:22,c:'#a8e0ff',s:2.4});}
 drawParts();});
 if(S.fl){const q=S.ft;g.save();g.translate(240,82-q*12);g.scale(1.55,1.55);for(const[a,b]of[[-1,0],[1,0],[0,-1],[0,1]])txt(S.fl,a,b,'#101420',{al:'center'});txt(S.fl,0,0,S.fc,{al:'center'});g.restore();}
 if(S.on){rr(70,250,340,30,'#101420');rr(73,253,334,24,'#384058');const w=S.w*326,c=77+S.c*326;r(c-w,255,w*2,20,'#38b058');r(c-w*.36,255,w*.72,20,'#ffe068');const m=77+S.m*326;r(m-2.5,247,5,36,'#101420');r(m-1.5,248,3,34,'#ffffff');for(let i=0;i<8;i++){const v=S.H[i];rr(160+i*20.5,288,16,10,'#101420');rr(162+i*20.5,290,12,6,v==null?'#485068':v==2?'#ffe068':v?'#48c868':'#d84048');}}
 if(S.bl>0)r(0,OY,480,VE,`rgba(255,255,255,${S.bl})`);}
/* ---------- Štědrý večer ---------- */
function kresStedry(sv){pixl(()=>{const t=tick;kul('s_obs');zaOknem(303,23,114,82,20);{const q=1+.18*Math.sin(t*.09);pxGlow(392,40,22*q,'255,236,170',.5);hvez(392,40,Math.round(6*q),'#fff6d0');}svetylka(10);
 /* oheň v krbu */for(const[x,s,p]of[[217,.8,0],[240,.82,3],[228,1.15,1.5]])pxFlame(x,206,s*(1+.06*Math.sin(t*.13+p)),t*.3+p*2,['#ffa030','#ffe890','#e84818']);pxGlow(230,190,104,'255,160,70',.26+.03*Math.sin(t*.17));
 /* stromeček */const X=84,B_=258;stinP(X,B_-2,58);dec2('xtree',X,B_);if(sv>0){for(let i=0;i<34;i++){const y=22+(i*41)%146,w=6+y*.30,x=((i*53)%100/50-1)*w,on=((t>>4)+i)%5,c=['255,220,120','255,110,110','130,200,255','150,255,140','255,150,230'][i%5];if(on)pxGlow(X+x,B_-192+y,12,c,.7*sv);r(Math.round(X+x)-1,Math.round(B_-192+y)-1,2,2,'#ffffff');}pxGlow(X,B_-184,34,'255,230,150',.8*sv);}
 dec2('gift0',42,272);dec2('gift1',130,276);dec2('gift2',88,288);
 for(const[ch,x]of barOn()?[[G.look||0,276],[CHB,344],[CZC(),412]]:[[G.look||0,300],[CZC(),384]]){stinP(x,265,26);osoba(ch,x,266+Math.round(Math.sin(t*.05+x)*.8));}
 pejsek(MYD(),206,306,1);pejsek(HISD(),444,308);pxGlow(120,170,170,'255,190,110',.12);drawParts();});}
/* ---------- kapr Karel ---------- */
function kresKarla(i,x,y){const im=IMG.karel;if(im)g.drawImage(im,i%5*128,Math.floor(i/5)*120,128,120,Math.round(x-64),Math.round(y-60),128,120);}
async function karelFilm(){const pm=mode,ps=SCR;let t=0;await fadeTo(1,400);await nactiSc('s_jez','karel');mode='show';ui.msg=null;AU.play('sea');
 SCR=()=>pixl(()=>{kul('s_jez');for(let i=0;i<26;i++){const x=Math.round(HB(i)*480),y=Math.round(OY+HB(i*3)*(200-OY)*.8),k=Math.abs(Math.sin(tick*.035+i*9));if(k>.8)hvez(x,y,2,'#fff6d8');}
  for(let i=0;i<30;i++){const y=192+HB(i)*126,x=((HB(i*3)*540+tick*.28*(1+HB(i)))%540)-30,w=6+HB(i*9)*22*(y-170)/90;r(x,y,w,1,i%3?'#6c84d0':'#a8bcf0');}
  /* skok: každý úhel je nakreslený zvlášť */const W0=228;if(t<.42){const j=t/.42,x=66+j*186,y=W0+14-Math.sin(j*Math.PI)*138,a=Math.atan2(-Math.cos(j*Math.PI)*138*Math.PI,186)/Math.PI*180,f=clamp(Math.round((a+52)/14),0,8);g.fillStyle=pxHalf('8,12,40',.4*Math.max(.2,1-Math.sin(j*Math.PI)));g.beginPath();g.ellipse(Math.round(x),W0+10,40,6,0,0,7);g.fill();kresKarla(f,x,y);if(tick%3==0)part({x:x-20+R()*20,y:y+R()*20,vx:-.6,vy:.6,g:.1,l:26,c:'#c8e4ff',s:ri(1,3)});if(j<.16)for(let i=0;i<3;i++)rg(70,W0+8,Math.round(14+j*160+i*13),Math.round(4+j*36+i*3),i%2?'#8ca4e8':'#e4f0ff',1,1-j*5);}
  else{const q=(t-.42)/.58;for(let i=0;i<4;i++){const p=q*1.9-i*.16;if(p>0&&p<1)rg(252,W0+10,Math.round(18+p*130),Math.round((18+p*130)*.24),i%2?'#8ca4e8':'#e4f0ff',2,1-p);}
   /* sloup vody po žbluňknutí */if(q<.2){const u=q/.2,h=Math.sin(u*Math.PI)*46;for(let i=-4;i<=4;i++){const k=1-Math.abs(i)/5,H1=Math.round(h*k*(.7+.3*HB(i+9)));r(252+i*7*(1+u*.6),W0+10-H1,3,H1,'#e4f0ff');r(254+i*7*(1+u*.6),W0+12-H1,3,Math.max(0,H1-2),'#8cacec');}}
   if(q>.26){const u=clamp((q-.26)/.14,0,1),X=252+clamp((q-.56)/.44,0,1)*150,b=Math.round(Math.sin(tick*.1)*2),hl=W0+16;g.save();g.beginPath();g.rect(0,OY,480,hl-OY);g.clip();kresKarla(9+((tick>>3)&3),X,hl+30-u*30+b);g.restore();r(X-50,hl,96,1,'#e4f0ff');r(X-42,hl+2,78,1,'#8ca4e8');if(q>.5)for(let i=1;i<4;i++)r(X-52-i*16-(tick%16),hl+i,14-i*2,1,'#c0d0f8');
    if(q>.36&&q<.62){g.save();g.translate(X+4,hl-8);g.rotate(-.9+Math.sin(tick*.24)*.5);r(-5,-24,11,24,'#2a160e');r(-4,-23,9,22,'#c85c24');for(const k of[-3,0,3])r(k,-22,1,20,'#f08838');g.restore();}}}
  for(let i=0;i<44;i++){const X=((i*53+Math.sin(tick*.02+i)*12)%500+500)%500-10,H=330-OY,Y=OY-8+((i*37+tick*(.7+i%3*.3))%H+H)%H;r(X,Y,i%4?1:2,i%4?1:2,'#ffffff');}drawParts();});
 await fadeTo(0,400);AU.sfx('thr');let zb=0;await anim(5600,x=>{t=x;if(x>.42&&!zb){zb=1;AU.sfx('hit');AU.sfx('ball');for(let i=0;i<46;i++)part({x:252+R()*50-25,y:236,vx:R()*6-3,vy:-3-R()*4.4,g:.17,l:46,c:i%3?'#c8dcff':'#ffffff',s:ri(1,4)});}});await say('Karel vystrčil hlavu, chvíli přemýšlel a pak ti zamával ploutví.');await fadeTo(1,400);mode=pm;SCR=ps;mapMusic();await fadeTo(0,400);}
/* káď u stánku: Karel vykukuje a občas mrkne */
const kadKarel=(x,y)=>{const im=IMG.karel;if(!im){if(!GL.karel)loadImg('karel').catch(()=>{});return;}const b=Math.round(Math.sin(tick*.05)*1.6),f=tick%170<9?14:13;g.save();g.beginPath();g.rect(x-30,y-70,60,46);g.clip();g.drawImage(im,f%5*128,Math.floor(f/5)*120,128,120,Math.round(x-69),Math.round(y-79+b),128,120);g.restore();if(tick%170<8)for(let i=0;i<2;i++)part({x:x-6+R()*18,y:y-26,vx:R()*2-1,vy:-1.6-R(),g:.13,l:20,c:'#d8f0ff',s:2});};
/* ---------- plavba ---------- */
async function sail(map,x,y,d){AU.sfx('open');const ps=SCR,pd=mode,tam=map=='w3';await fadeTo(1,300);await nactiSc('s_mor');mode='show';ui.msg=null;AU.play('plavba');
 SCR=()=>pixl(()=>{g.save();if(!tam){g.translate(480,0);g.scale(-1,1);}kul('s_mor');g.restore();const sg=tam?-1:1;for(let i=0;i<46;i++){const k=HB(i),y=154+k*k*164,v=.4+(y-150)*.012,x=((HB(i*3)*560+sg*tick*v)%560+560)%560-40,w=Math.round((5+HB(i*7)*24)*(.4+(y-150)/110));r(x,y,w,y>230?2:1,i%4==0?'#e8fbff':i%2?'#7cc8f0':'#4ca4e0');}
  for(let i=0;i<3;i++){const X=Math.round(((i*170+tick*.5*(1+i*.2))%560)-40),Y=Math.round(OY+60+i*26+Math.sin(tick*.03+i*2)*8),f=(tick>>4)+i&1;r(X-5,Y-(f?2:0),4,1,'#ffffff');r(X-1,Y,2,1,'#e0e8f0');r(X+1,Y-(f?2:0),4,1,'#ffffff');}
  const k=ATLAS.boat,v=px2(IMG.objects,k[0],0,k[2],k[3],'ob'),B=Math.round(Math.sin(tick*.07)*4),Y=212+B;g.fillStyle=pxHalf("8,40,90",.5);g.beginPath();g.ellipse(240,Y-4,k[2]*.86,10,0,0,7);g.fill();g.save();g.translate(240,Y);if(tam)g.scale(-1,1);g.drawImage(v,-k[2],-k[3]*2+20);g.restore();
  for(let i=0;i<14;i++){const u=((tick*.03+i/14)%1),X=240-sg*(-k[2]*.7)-sg*0+sg*(u*150-150)*-1*0,x0=240+sg*(-k[2]*.8-u*120);r(x0,Y-2+HB(i)*8,Math.round(14*(1-u))+2,2,i%2?'#ffffff':'#c8ecff');if(u<.3)r(240+sg*(k[2]*.8+u*20),Y-4-u*18+HB(i)*8,3,2,'#ffffff');}});
 await fadeTo(0,300);await say(tam?'Kapitán Racek: Drž si čepici! Za obzorem kouří sopka.':'Kapitán Racek: Zpátky na pevninu. Kotvy vzhůru!');await wait(900);mode=pd;SCR=ps;ui.msg=null;await enter(map,x,y,d);}
/* ---------- dárek ---------- */
const kresDarek=(t,op)=>pixl(()=>{const C=['#1c0c34','#5c2470','#e88848','#fff4c0'];evVir(C,tick,op*.8,1+op*.4,120);pxPapr(240,120,12,tick*.006,i=>pxHalf('255,236,170',(.05+.12*op)*(i%2?1:.6)));pxGlow(240,120,90+60*op,'255,226,150',.5);const j=op?0:Math.round(Math.sin(tick*.8)*t*6);g.fillStyle='rgba(0,0,0,.3)';g.beginPath();g.ellipse(240,170,48,9,0,0,7);g.fill();const D=DECO.gift0,v=px2(IMG.deco,...D,'de'),s=op>0&&op<1?1+.12*Math.sin(op*9):1;g.drawImage(v,Math.round(240-D[2]*2*s+j),Math.round(170-D[3]*4*s),Math.round(D[2]*4*s),Math.round(D[3]*4*s));if(op)pxGlow(240,110,150*op,'255,240,170',.8*(1-op*.5));drawParts();});
