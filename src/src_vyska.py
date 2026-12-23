"""4.9: vyšší obraz na výšku drženého mobilu. EX = herní body navíc (0 až 88), VE = celková výška, OY = kde začíná vršek obrazu v souřadnicích nabídek"""
import re,sys
D='g49/'
def sub(f,a,b,n=1):
    s=open(D+f).read(); c=s.count(a); assert c==n if n else c>0,(f,a[:60],c); open(D+f,'w').write(s.replace(a,b))
def rx(f,a,b,n=None):
    s=open(D+f).read(); s2,c=re.subn(a,b,s); assert c and (n is None or c==n),(f,a,c); open(D+f,'w').write(s2); print(f,a[:40],c)
# core
sub('core.js',"const VW=480,VH=320,T=28,Z=3;","const VW=480,T=28,Z=3;/* EX = výška navíc na mobilu drženém na výšku, VE = výška celého obrazu, OY = jeho vršek, když se kreslí nabídky */let EX=0,VE=320,OY=0,BZ=1,FSC=0,LBX=0;")
sub('core.js',"cv0.height=VH*k;","cv0.height=VE*k;")
sub('core.js',"const RP=v=>","function setEx(e){if(e==EX)return;EX=e;VE=320+e;BZ=1+.08*e/88;if(typeof WRP!='undefined')WRP=null;setRes(KS);}\nconst plno=()=>g.fillRect(0,OY,480,VE);\nconst RP=v=>")
sub('core.js',"const r=(x,y,w,h,c)=>{g.fillStyle=c;","const r=(x,y,w,h,c)=>{if(EX&&y<=0&&y+h>=320){if(OY<0&&w>=480&&c&&c[0]=='#')FSC=1;y+=OY;h+=EX;}g.fillStyle=c;")
for f,n in(('aura.js',1),('mega.js',2),('title4.js',1)): sub(f,"g.fillRect(0,0,480,320)","plno()",n)
# svět
s=open(D+'game.js').read(); s=re.sub(r'\bVH\b','VE',s); open(D+'game.js','w').write(s)
sub('game.js',"function drawWorld(){","function drawWorld(){const o=OY;g.save();g.translate(0,o);OY=0;try{drawWorld0();}finally{OY=o;g.restore();}}\nfunction drawWorld0(){")
sub('game.js',"-cy*.4)%320+320)%320;","-cy*.4)%VE+VE)%VE;")
sub('game.js',"if(WIPE>0)for(let i=0;i<10;i++)","if(WIPE>0)for(let i=0;i<Math.ceil(VE/32);i++)")
for f in('plus.js','hadanky.js','krajina.js','net.js'): s=open(D+f).read(); s=re.sub(r'\bVH\b','VE',s); open(D+f,'w').write(s)
sub('fx.js',"((i*71-cy)%320+320)%320","((i*71-cy)%VE+VE)%VE"); sub('fx.js',"%340+340)%340-10","%(340+EX)+340+EX)%(340+EX)-10"); sub('fx.js',"%350+350)%350-15","%(350+EX)+350+EX)%(350+EX)-15")
sub('fx.js',"y=40+i*58;glow","y=40+i*(58+EX*.2);glow")
sub('fx.js',"SKC.height=160;","SKC.height=204;"); sub('fx.js',"x.clearRect(0,0,240,160)","x.clearRect(0,0,240,204)"); sub('fx.js',"x.fillRect(0,0,240,160)","x.fillRect(0,0,240,204)"); sub('fx.js',"g.drawImage(SKC,0,0,480,320)","g.drawImage(SKC,0,0,480,408)"); sub('fx.js',"j<y0+16;","j<y0+19;"); sub('fx.js',"Y>-60&&Y<400","Y>-60&&Y<480")
# krajina
sub('krajina.js',"OPC.height=320","OPC.height=420"); sub('krajina.js',"WRC.height=320","WRC.height=408"); sub('krajina.js',"WR2.height=320","WR2.height=408"); sub('krajina.js',"c.width=480;c.height=320;return","c.width=480;c.height=408;return")
rx('krajina.js',r"(WRX|w2|W4)\.(clearRect|fillRect)\(0,0,480,320\)",r"\1.\2(0,0,480,408)",5)
sub('krajina.js',"Math.min(320,Math.ceil(b))","Math.min(VE,Math.ceil(b))"); sub('krajina.js',"fy<-40||fy>330","fy<-40||fy>VE+10"); sub('krajina.js',"Y>20&&Y<300","Y>20&&Y<VE-20"); sub('krajina.js',"x<480&&y<320)","x<480&&y<VE)"); sub('krajina.js',"g.drawImage(PPV,0,0,480,320)","g.drawImage(PPV,0,0,480,VE)")
s=open(D+'krajina.js').read(); n=0
def m1(m):
    global n; n+=1; v=m.group(1); return f"%({v}+EX)+{v}+EX)%({v}+EX)"
s=re.sub(r"%(3[3-8]0|400)\+\1\)%\1",m1,s); print('krajina modulo',n); open(D+'krajina.js','w').write(s)
rx('krajina.js',r"HB\(i\*(3|7|9|5)\)\*(340|420|460|500|400)",r"HB(i*\1)*(\2+EX)")
# souboj: vidět je celé pozadí
sub('battle.js',"g.save();g.beginPath();g.rect(0,0,480,320);g.clip();g.translate(cf[0]+sh,cf[1]);","g.save();g.beginPath();g.rect(0,OY,480,VE);g.clip();batT();g.translate(cf[0]+sh,cf[1]);")
sub('battle.js',"function drawBattle(){","/* na vyšším obrazu je scéna posunutá nahoru a o kousek přiblížená */\nconst batT=()=>{if(EX){g.translate(0,OY+7);g.scale(BZ,BZ);g.translate(240/BZ-240,0);}};\nfunction drawBattle(){")
sub('battle.js',"r(-10,0,500,232,","r(-10,0,500,330,",2); sub('battle.js',"%4*.2))%236;","%4*.2))%(236+EX*.7);")
sub('battle.js',"x=22-o,y=26,","x=22-o,y=26+OY*.94,"); sub('battle.js',"drawEn();drawVb();drawNum();","drawEn();drawVb();g.save();batT();drawNum();g.restore();")
sub('fx.js',"F('foe',66,86,140)","F('foe',66,86+OY*.94,140)"); sub('fx.js',"r(0,0,480,232,'rgba(230,230,255,.35)')","r(-10,0,500,330,'rgba(230,230,255,.35)')"); sub('fx.js',"%4*.25))%240)","%4*.25))%(240+EX*.7))+EX*.7"); sub('fx.js',"y=(i*29+tick*9)%236;","y=(i*29+tick*9)%(236+EX*.7);"); sub('fx.js',"y=(i*37+tick*(.6+i%3*.2))%236;","y=(i*37+tick*(.6+i%3*.2))%(236+EX*.7);")
sub('plus.js',"y=v.s=='foe'?80:122","y=v.s=='foe'?80+OY*.94:122")
# titán ve dvou: lišta titána nahoře
s=open(D+'dvojka.js').read(); a=s.index("const f=b.foe,s=stats(f),h=dh(f)/s.hp,o=(1-b.hud)*40;"); e=s.index("\n for(const[q,y]of[['al',149]"); s=s[:a]+"g.save();g.translate(0,OY);"+s[a:e]+"g.restore();"+s[e:]; s=s.replace("const y=34+Math.sin(tick*.2)*2,X0=b.wind?400:240;","const y=34+OY+Math.sin(tick*.2)*2,X0=b.wind?400:240;"); open(D+'dvojka.js','w').write(s)
# filmy: širokoúhlé, s pruhy nahoře a dole
sub('kino.js',"SNP.getContext('2d').drawImage(cv0,0,0,480,320)","const e=LBX||EX;SNP.getContext('2d').drawImage(cv0,0,e/2*KS,480*KS,320*KS,0,0,480,320)")
sub('filmy.js',"g.drawImage(cv0,0,y*KS,","g.drawImage(cv0,0,(y+LBX/2)*KS,")
sub('kino.js',"const bars=t=>{const h=30*t;","const bars=t=>{if(LBX)return;const h=30*t;"); sub('title4.js',"bars=()=>{r(0,0,480,22,'#07060f');","bars=()=>{if(LBX)return;r(0,0,480,22,'#07060f');")
# VS
sub('fx.js',"g.save();g.beginPath();g.moveTo(0,0);g.lineTo(300,0);g.lineTo(180,320);g.lineTo(0,320);g.clip();","const XT=300-OY*.375;g.save();g.beginPath();g.moveTo(0,OY);g.lineTo(XT,OY);g.lineTo(180,320);g.lineTo(0,320);g.clip();")
sub('fx.js',"g.save();g.beginPath();g.moveTo(300,0);g.lineTo(480,0);g.lineTo(480,320);","g.save();g.beginPath();g.moveTo(XT,OY);g.lineTo(480,OY);g.lineTo(480,320);")
sub('fx.js',"(i*53)%320,120,3,","(i*53)%VE+OY,120,3,"); sub('fx.js',"(i*41+9)%320,120,3,","(i*41+9)%VE+OY,120,3,"); sub('fx.js',"ln(301,-4,179,324,","ln(XT+1,OY-4,179,324,")
sub('fx.js',"128,64,64,20,76,224,224)","128,64,64,20,76+OY*.3,224,224)"); sub('fx.js',"0,64,64,244,64,224,224)","0,64,64,244,64+OY*.5,224,224)"); sub('fx.js',"big('VS',240+a+j,160-17*z+b,z,'#2c1430');big('VS',240+j,160-17*z,z,'#ffe060');r(0,20,","const vy=160+OY/2;big('VS',240+a+j,vy-17*z+b,z,'#2c1430');"if 0 else "big('VS',240-OY*.19+a+j,160+OY/2-17*z+b,z,'#2c1430');big('VS',240-OY*.19+j,160+OY/2-17*z,z,'#ffe060');r(0,20+OY,"); sub('fx.js',"txt(N2,18,24,","txt(N2,18,24+OY,")
# titulka
sub('title4.js',"g.drawImage(SKY4.c,0,0,480,232)","g.drawImage(SKY4.c,0,OY,480,232-OY)"); sub('title4.js',"(i*47)%170,i%6","(i*47)%(170-OY)+OY,i%6"); sub('title4.js',"y=30+(i*41)%90;","y=30+(i*41)%90+(i%2?OY*.8:OY*.25);")
s=open(D+'title4.js').read(); i=s.index("if(dp==2){glow(400,52"); j=s.index("\n",i); L=s[i:j]; L="const sy=OY*.8;g.save();g.translate(0,sy);"+L+"g.restore();"; s=s[:i]+L+s[j:]; open(D+'title4.js','w').write(s)
sub('title4.js',"(.45+i%4*.12))%330)-6;","(.45+i%4*.12))%(330+EX))-6+OY;"); sub('title4.js',"logo(240,66+Math.sin","logo(240,66+OY*.55+Math.sin"); sub('title4.js',"y:66+Math.sin(q)*30","y:66+OY*.55+Math.sin(q)*30")
sub('title4.js',"let SKP=false;async function film(){mode='show';SKP=false;","let SKP=false,FILMOVE=0;async function film(){mode='show';SKP=false;FILMOVE=1;"); sub('title4.js'," }finally{TITLE=null;await anim(SKP?120:260,q=>{fadeC='255,255,255';fade=q;});"," }finally{TITLE=null;await anim(SKP?120:260,q=>{fadeC='255,255,255';fade=q;});FILMOVE=0;")
# malé pokoje se na vysokém obrazu zvětší (4/3 nebo 5/3, ať pixely sedí)
sub('game.js',"function drawWorld0(){","const pokZ=()=>{if(!EX||W())return 1;const q=ROOMS[G.map],w=q.w*T,h=q.h*T;return w*5/3<=490&&h*5/3<=VE-8?5/3:w*4/3<=490&&h*4/3<=VE+6?4/3:1;};\nfunction drawWorld0(){const pz=pokZ();if(pz>1){r(0,0,480,VE,'#101420');g.save();g.translate(240,VE/2);g.scale(pz,pz);g.translate(-240,-VE/2);}")
sub('game.js',"drawParts(1);}else drawParts();\n if(popup)","drawParts(1);}else drawParts();if(pz>1)g.restore();\n if(popup)")
# kreslení
s=open(D+'game.js').read(); i=s.index("function draw(){"); j=s.index("let loaded=0;",i)
s=s[:i]+'''/* film a kino: v původním poměru stran uprostřed obrazu, nahoře a dole černo */
function sirok(fn){const e=EX,o=OY;if(!e)return fn();g.save();g.fillStyle='#000';g.fillRect(0,o,480,VE);g.translate(0,o+e/2);g.beginPath();g.rect(0,0,480,320);g.clip();EX=0;VE=320;OY=0;LBX=e;try{fn();}finally{EX=e;VE=320+e;OY=o;LBX=0;g.restore();}}
/* pruh nad nabídkami přes celou obrazovku */
function pruh(){const h=EX;r(0,OY,480,h,'#1e3446');for(let y=0;y<h;y+=11)for(let x=(y/11&1)*11;x<480;x+=22)r(x,OY+y,11,11,'#223b4f');r(0,-3,480,3,'#e8bc68');r(0,-4,480,1,'#101e2a');const im=IMG.logo;if(im){const z=(h-26)/im.height;g.save();g.imageSmoothingEnabled=true;g.imageSmoothingQuality='high';g.drawImage(im,16,OY+11,im.width*z,im.height*z);g.restore();g.imageSmoothingEnabled=false;}
 const d=new Date();big(d.getHours()+':'+String(d.getMinutes()).padStart(2,'0'),430,OY+h/2-(G?21:13),1.3,'#f8f4d8');if(G&&G.party)small(G.money+' mincí',430,OY+h/2+9,'#f3cf62',{al:'center'});}
function draw(){g.imageSmoothingEnabled=false;FSC=0;g.save();g.fillStyle='#07060f';g.fillRect(0,0,480,VE);OY=-EX;g.translate(0,EX);try{draw0();}finally{OY=0;g.restore();}}
'''+s[i:j].replace("function draw(){g.imageSmoothingEnabled=false;","function draw0(){").replace("else if(SCR)SCR();","else if(SCR){if(typeof FILMOVE!='undefined'&&FILMOVE)sirok(SCR);else SCR();if(EX&&FSC==2)pruh();}").replace("drawMsg();drawMenu();if(ui.menu","drawMsg();FSC=0;drawMenu();if(EX&&FSC)pruh();if(ui.menu").replace("if(B&&B.kino)B.kino();","if(B&&B.kino)sirok(B.kino);")+s[j:]
open(D+'game.js','w').write(s)
sub('bratranci.js',"r(i*38,0,19,214,'#32203f')","r(i*38,OY,19,214-OY,'#32203f')"); sub('slavnosti.js',"r(i*38,0,19,214,'#3c2646')","r(i*38,OY,19,214-OY,'#3c2646')"); sub('slavnosti.js',"g.fillRect(0,0,480,190)","g.fillRect(0,OY,480,190-OY)")
sub('game.js',"function head(t,rt){","function head(t,rt){if(OY<0)FSC=2;")
# rozvržení
sub('game.js',"else{cw=Math.min(W,(H-(H<700?250:300))*1.5);ch=cw/1.5;}cw=Math.floor(cw);ch=Math.round(cw/1.5);","else{const vys=ih>iw*1.2,pd=vys?290:H<700?250:300;e=vys?clamp(Math.floor((H-pd)/(W/480)-320),0,88):0;cw=Math.min(W,(H-pd)*480/(320+e));}setEx(e);cw=Math.floor(cw);ch=Math.round(cw*VE/480);")
sub('game.js',"let cw,ch;\n if(full)","let cw,ch,e=0;\n if(full)")
sub('game.js',"M=full?clamp(m-14,Math.min(118,H*.34),Math.min(172,H*.44)):132","M=full?clamp(m-22,Math.min(104,H*.30),Math.min(150,H*.38)):112")
# menší ovladač
P=[(".sh{top:12px;width:78px;height:26px;",".sh{top:12px;width:70px;height:24px;"),("#dpad{--d:132px;left:18px;top:calc(50% - 72px);","#dpad{--d:112px;left:22px;top:calc(50% - 66px);"),
("#ab{right:16px;top:calc(50% - 76px);width:142px;height:128px}","#ab{right:18px;top:calc(50% - 66px);width:124px;height:110px}"),
("left:-3px;top:28px;width:148px;height:72px;border-radius:40px;","left:-3px;top:23px;width:130px;height:63px;border-radius:36px;"),
(".rb{position:absolute;width:60px;height:60px;border-radius:50%;color:#fff;font-size:28px;",".rb{position:absolute;width:53px;height:53px;border-radius:50%;color:#fff;font-size:25px;"),
("#ba{right:2px;top:12px}#bb{left:2px;top:54px}","#ba{right:2px;top:9px}#bb{left:2px;top:46px}"),
(".pl{width:60px;padding:8px 0;",".pl{width:56px;padding:8px 0;"),("width:46px;height:13px;margin:0 auto 5px;","width:40px;height:11px;margin:0 auto 5px;"),
("#bot{height:14px}","#bot{height:12px}")]
for a,b in P: sub('index.html',a,b)
sub('plus.js',"const VER='4.8'","const VER='4.9'")
print('hotovo')
