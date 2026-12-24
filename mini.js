'use strict';
/* malé pixelové ikony do týmu jako na Game Boyi (assets/mini.png, dělá je ikony.py): dvoufázové poskakování, rychlost podle zdraví; třpytivý, stínový a hvězdný mají svoje barvy */
const MNW=46,MNH=38,MIKO=new Map();
function miniCv(id,sh){const k=id*4+sh;if(MIKO.has(k))return MIKO.get(k);const c=document.createElement('canvas');c.width=MNW;c.height=MNH;const x=c.getContext('2d',{willReadFrequently:true});x.drawImage(IMG.mini,id%16*MNW,Math.floor(id/16)*MNH,MNW,MNH,0,0,MNW,MNH);
 if(sh)try{const im=x.getImageData(0,0,MNW,MNH),d=im.data;if(sh==1)shinyPix(d,id);else{const N=MNW*MNH,L=[],V=[];for(let i=0;i<N;i++)if(d[i*4+3]>127){L[i]=lch3(d[i*4],d[i*4+1],d[i*4+2])[0];V.push(L[i]);}V.sort((a,b)=>a-b);const rk=v=>V.indexOf(v)/(V.length||1),at=(X,Y)=>X>=0&&Y>=0&&X<MNW&&Y<MNH&&L[Y*MNW+X]!=null;
  for(let i=0;i<N;i++){if(L[i]==null){d[i*4+3]=0;continue;}const X=i%MNW,Y=i/MNW|0,R=rk(L[i]),e=!at(X-1,Y)||!at(X+1,Y)||!at(X,Y-1)||!at(X,Y+1);let q;if(sh==2)q=R>.88&&!e?RS2[Math.round(clamp(.7+(R-.88)*2.4,0,1)*255)]:RS1[Math.round(clamp(.35*L[i]+.65*R,0,1)*255)];else{const l=Math.round(clamp(.45*L[i]+.55*(.12+.8*Math.pow(R,1.25)),0,1)*63),f=X/MNW;q=RH1[l].map((v,j)=>v+(RH2[l][j]-v)*f);}for(let j=0;j<3;j++)d[i*4+j]=q[j];}}
  x.putImageData(im,0,0);}catch(e){}
 MIKO.set(k,c);return c;}
/* svítící obrys stínových a hvězdných */
function miniGlow(id,sh){const k='g'+(id*4+sh);if(MIKO.has(k))return MIKO.get(k);const a=miniCv(id,sh),c=document.createElement('canvas');c.width=MNW+2;c.height=MNH+2;const x=c.getContext('2d');for(const[u,v]of[[0,1],[2,1],[1,0],[1,2]])x.drawImage(a,u,v);x.globalCompositeOperation='source-in';x.fillStyle=sh==2?'#38e8c0':'#ffb0f4';x.fillRect(0,0,MNW+2,MNH+2);MIKO.set(k,c);return c;}
function drawMik(m,cx,by,sel,z){z=z||4/3;const hp=m.hp/stats(m).hp,sp=hp<=0?0:hp>.5?9:hp>.2?17:30,f=sp?Math.floor(tick/sp)%2:0,sh=SH(m),im=miniCv(m.id,sh),x=RP(cx-MNW*z/2),y=RP(by-MNH*z)-(f&&sel?3*z:0);g.save();g.imageSmoothingEnabled=false;const A=hp<=0?.55:1;
 if(sh>1&&hp>0){g.globalAlpha=.45+.35*Math.sin(tick*.09);g.drawImage(miniGlow(m.id,sh),x-z,y-z+(f&&!sel?z:0),(MNW+2)*z,(MNH+2)*z);}g.globalAlpha=A;
 if(!f||sel)g.drawImage(im,x,y,MNW*z,MNH*z);else{const c=24;g.drawImage(im,0,0,MNW,c,x,y+z,MNW*z,c*z);g.drawImage(im,0,c+1,MNW,MNH-c-1,x,y+(c+1)*z,MNW*z,(MNH-c-1)*z);}
 if(sh==3&&hp>0)for(let i=0;i<4;i++){const t=(tick*.03+i*.77+m.id)%1,X=x+((i*17+m.id*7)%38+4)*z,Y=y+((i*11+m.id*5)%26+5)*z;if(t<.35){g.globalAlpha=1-t/.35;r(X,Y,z,z,'#ffffff');}}g.restore();}

/* malá ikona 1:1 pro box a seznamy */
function mikro(id,sh,cx,by){const im=miniCv(id,sh);if(!im)return;const k=g.imageSmoothingEnabled;g.imageSmoothingEnabled=false;g.drawImage(im,Math.round(cx-MNW/2),Math.round(by-MNH),MNW,MNH);g.imageSmoothingEnabled=k;}
