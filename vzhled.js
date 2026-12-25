'use strict';
/* MILMON 7.2: všechny nabídky ve stejném kabátě jako START. Dřevěný rám podle období, papír, tapeta z Milanových obrázků.
   Obrazovky zůstaly, jak byly napsané: win, gold, head a pozadí se tu kreslí nově a tmavé proužky se přebarví přes tabulky SVR (plochy) a SVT (písmo) v core.js. */
const VZD=[/* tmavá linka, světlo, dřevo, stín, vnitřní linka */['#6c3440','#f8c8b0','#dc9478','#b4685c','#8c4848'],['#5c3814','#f8d078','#dc9c40','#b07428','#7c4c1c'],['#4c1c14','#f0a070','#c8603c','#983c28','#642418'],['#34405c','#f0f4fa','#b4c0d4','#8090b0','#505f80']],
 VZH=[['#a85c68','#8c4854','#c87c80'],['#b87c30','#986020','#d8a04c'],['#9c4428','#7c301c','#bc6040'],['#5c7098','#48587c','#7c90b8']],
 obd=()=>G?G.season||0:[3,0,1,2][Math.floor(((new Date().getMonth()+1)%12)/3)],TBS=()=>['#d87898','#e0983c','#b85c30','#7c98c0'][obd()],
 /* ozdoba do rohu 7×7: květ, slunce, list, sníh */
 VZR=[['.pp.pp.','ppPpPpp','pPPyPPp','.pyYyp.','pPPyPPp','ppPpPpp','.pp.pp.'],['.g.y.g.','ggyyygg','.yyYyy.','yyYYYyy','.yyYyy.','ggyyygg','.g.y.g.'],['...r...','.r.r.r.','rrRrRrr','.rRRRr.','rrRrRrr','.r.r.r.','...b...'],['.wwwww.','wwwwwww','wwWWWww','wwWWww.','wwWw...','www....','.w.....']],
 VZB=[{p:'#f8a0c0',P:'#ffc8dc',y:'#f8d060',Y:'#fff0a0'},{g:'#4c9c3c',y:'#f8c030',Y:'#fff0a0'},{r:'#e0502c',R:'#f89048',b:'#7c4420'},{w:'#e8f4ff',W:'#ffffff'}];
function ramik(x,y,w,h,pap,roh){const S=obd(),q=kus('rm'+[S,w,h,pap||'',roh?1:0].join(),w+4,h+4,()=>{const[D,H,M,B_,N]=VZD[S],R_=(a,b,c,d,e)=>{g.fillStyle=e;g.fillRect(a+2,b+2,c,d);};
  R_(1,0,w-2,h,D);R_(0,1,w,h-2,D);R_(1,1,w-2,h-2,M);R_(1,1,w-2,1,H);R_(1,1,1,h-2,H);R_(1,h-2,w-2,1,B_);R_(w-2,1,1,h-2,B_);
  for(let i=6;i<w-10;i+=9){const k=HB(i*1.7+w);R_(i+Math.floor(k*4),2+Math.floor(k*3),3+Math.floor(k*4),1,k>.5?B_:H);R_(i+Math.floor(k*5),h-5+Math.floor(k*3),3+Math.floor(k*3),1,k>.45?B_:H);}for(let i=7;i<h-9;i+=10){const k=HB(i*2.3+h);R_(2+Math.floor(k*3),i,1,3+Math.floor(k*3),k>.5?B_:H);R_(w-5+Math.floor(k*3),i+2,1,3+Math.floor(k*3),k>.5?B_:H);}
  R_(5,5,w-10,h-10,N);R_(6,6,w-12,h-12,pap||'#fbf7ea');R_(6,6,w-12,2,'rgba(120,90,60,.16)');
  if(roh&&w>50&&h>34)for(const[a,b,fx,fy]of[[-2,-2,0,0],[w-5,-2,1,0],[-2,h-5,0,1],[w-5,h-5,1,1]])VZR[S].forEach((L,j)=>{for(let i=0;i<7;i++){const c=VZR[S][S==3&&fy?j:j][i];if(c=='.')continue;R_(a+(fx?6-i:i),b+(fy?6-j:j),1,1,VZB[S][c]);}});});g.drawImage(q,x-2,y-2,w+4,h+4);}
/* bílé okno a vyskakovací nabídka */
{const f=win;win=function(x,y,w,h){if(RAMZ&&IMG.menu&&G)return f(x,y,w,h);ramik(x+1,y,w-2,h,null,1);};}
gold=function(x,y,w,h){ramik(x,y,w,h,null,0);};
/* hlavička jako prkno */
head=function(t,rt){if(OY<0)FSC=2;const[a,b,c]=VZH[obd()];g.drawImage(kus('hd'+obd(),480,30,()=>{const R_=(x,y,w,h,q)=>{g.fillStyle=q;g.fillRect(x,y,w,h);};R_(0,0,480,28,a);R_(0,0,480,1,c);R_(0,26,480,2,b);for(let i=0;i<70;i++){const k=HB(i*3.1),y=3+Math.floor(HB(i*1.3)*21);R_(Math.floor(k*480),y,5+Math.floor(HB(i*7)*13),1,i%3?b:c);}R_(0,28,480,1,'#f0cc80');R_(0,29,480,1,VZD[obd()][0]);}),0,0,480,30);txt(t,12,6,'#fffaf0',{sh:VZD[obd()][0]});if(rt)txt(rt,468,6,'#fff0b8',{al:'right',sh:VZD[obd()][0]});};
/* přebarvení tmavých proužků na papír */
const SV_R=()=>{const t=TBS();return{'#1a2038':t,'#184450':t,'#284858':t,'#4a5880':'#f8f4e4','#44608c':'#f8f4e4','#23535f':'#ece4cc','#78b8d0':'#f8f4e4','#a8d8f0':'#fff2b8','#5a6a98':'#fff2b8','#fffaf0':'#fff2b8','#38425e':'#ece4cc','#363e5c':'#ece4cc','#2c3450':'#e6dcc4','#46507a':'#f8f4e4','#5a6c34':'#dcecb8','#4c7848':'#dcecb8','#28304c':'#d8ccb0','#eef6f4':'#fdfaf0','#f6fbfa':'#fdfaf0','#305060':'#806850','#fff0d0':'#a87c50','#f8d060':'#f8b820','#e8bc68':'#c08848'};},
 SV_T={'#f8f8f8':'#40404c','#ffffff':'#40404c','#fff':'#40404c','#f4f4ff':'#40404c','#1a2038':'#e4dcc4','#305060':'#e4dcc4','#c8d4f0':'#807058','#d8def0':'#807058','#a8b4d8':'#8c7c64','#8894bc':'#8c7c64','#8890b0':'#a09478','#f8e8b0':'#a85c18','#ffe890':'#a85c18','#f8e890':'#a85c18','#a8f0b0':'#3c8c4c','#f8f0d8':'#807058','#8cc0c8':'#8c7c64','#d8f0f0':'#6c5c44','#fff0d0':'#7c5c3c'};
let SVK=-1;const SVC={};function papir(){const S=obd();if(!SVC[S])SVC[S]=SV_R();SVR=SVC[S];SVT=SV_T;}
function pozadi(){tapeta(obd());papir();}
bgNight=function(){if(typeof tapeta=='function'&&IMG.menu)pozadi();else r(0,0,480,320,'#28304c');};bgTeal=function(){pozadi();};
/* textové pole v souboji: stejný rám, uvnitř zůstává modré */
navy=function(x,y,w,h){r(x,y,w,h,VZD[obd()][0]);ramik(x+1,y+1,w-2,h-2,'#2c5068',0);};
