"""8.5: přehrávač v audio.js – části skladeb, valčíky, další nástroje, druhý hlas, navázání po souboji"""
import re
def uprav(s):
    a=s.index(" function parse(sg){"); b=s.index(" const seq=(ns,st,o)=>")
    novy=r''' /* ---- přehrávač skladeb (od 8.5): hraje staré SONG i nové HUD z hudba.js ---- */
 const PC={C:0,D:2,E:4,F:5,G:7,A:9,B:11},mi=n=>{const m=/^([A-G])([#b]?)(\d)$/.exec(n);return m?PC[m[1]]+(m[2]=='#'?1:m[2]=='b'?-1:0)+12*(+m[3]+1):0;},mh=m=>440*Math.pow(2,(m-69)/12),
  QU={'':[0,4,7],m:[0,3,7],7:[0,4,7,10],m7:[0,3,7,10],'^':[0,4,7,11]},HOT={},POS={},FIL={k:'k',s:'s'};
 const akord=(c,tr)=>{const m=/^([A-G][#b]?)(.*)$/.exec(c),r=mi(m[1]+'4')+tr;return QU[m[2]].map(x=>((r+x)%12+12)%12);};
 const stare=s=>({b:s.bpm,o:'A',ld:.5,A:{c:s.ch,l:s.lead},ar:s.arp=='0'?'':'0.1.2.1.0.2.1.2.',bs:s.bass=='8'?'r.o.f.o.r.o.f.t.':'r.....r.f.....r.',bd:s.bass=='8'?1.7:3.2,dr:s.dr});
 function parse(n){if(HOT[n])return HOT[n];let d=typeof HUD=='object'&&HUD[n];if(d&&d.z)d=Object.assign({},HUD[d.z],{z:0,vse:Object.assign({},d,{z:0,b:0,tr:0})},{b:d.b||HUD[d.z].b,tr:d.tr||0});if(d&&d.old)d=Object.assign(stare(SONG[d.old]),d);if(!d)d=SONG[n]&&stare(SONG[n]);if(!d)return null;
  const M=d.m||16,tr=d.tr||0,S={n,M,st:60/d.b/4,fi:d.fi,T:[],L:{},len:0};
  for(const k of d.o.split(' ')){const q=Object.assign({},d,d[k],d.vse&&{ld:d.vse.ld||d[k].ld||d.ld,ar:d.vse.ar||d[k].ar||d.ar,dr:d.vse.dr||d[k].dr||d.dr}),C=q.c.trim().split(/\s+/);let p=S.len,l=4;
   const bs=[...(q.bs||'')].map((c,i,a)=>{if(c=='.')return 0;let e=1;while(i+e<a.length&&a[i+e]=='.')e++;return{c,d:Math.min(q.bd||99,e*.86)};}),V={ld:q.ld||.5,hm:q.hm,ec:q.ec,ar:q.ar||'',bs,dr:q.dr||''};
   for(const x of q.l.replace(/\|/g,' ').trim().split(/\s+/)){const[a,b]=x.split(':');if(b)l=+b;if(a!='R')S.L[p]={m:mi(a)+tr,l};p+=l;}
   C.forEach((c,i)=>S.T.push({c:akord(c,tr),V,e:i==C.length-1}));S.len+=C.length*M;}
  return HOT[n]=S;}
 /* nástroje melodie */
 function hlas(v,m,t,d,k){const f=mh(m);if(v=='tri')tone(f,t,d,{tri:1,v:.3*k,g:mus,hold:.8,vib:d>.5});
  else if(v=='zv'){tone(f,t,Math.max(d,.34),{tri:1,v:.34*k,g:mus,hold:.04});tone(f*2,t,.16,{duty:.5,v:.045*k,g:mus,hold:.05});}
  else if(v=='var'){tone(f,t,d,{duty:.5,v:.12*k,g:mus,hold:.86});tone(f*2,t,d,{duty:.5,v:.045*k,g:mus,hold:.86});}
  else tone(f,t,d,{duty:v,v:(v==.5?.2:v==.25?.19:.17)*k,g:mus,hold:.72,vib:d>.5});}
 /* bicí: k kopák, s virbl, h hi-hat, w šejkr, c dřívko, m tichý virbl, t tom, a kovadlina */
 function buch(d,t,k){if(d=='k')tone(150,t,.1,{tri:1,to:45,v:.4*k,g:mus});else if(d=='s')nz(t,.13,{v:.17*k,f:900,g:mus});else if(d=='h')nz(t,.035,{v:.06*k,f:6000,g:mus});else if(d=='w')nz(t,.05,{v:.03*k,f:7500,g:mus});
  else if(d=='c'){tone(1650,t,.022,{duty:.5,v:.06*k,g:mus});nz(t,.03,{v:.05*k,f:2500,g:mus});}else if(d=='m')nz(t,.07,{v:.075*k,f:1500,g:mus});else if(d=='t')tone(190,t,.17,{tri:1,to:78,v:.36*k,g:mus});
  else if(d=='a'){tone(2093,t,.16,{duty:.125,v:.045*k,g:mus,hold:.05});tone(2794,t,.11,{duty:.125,v:.035*k,g:mus,hold:.05});}}
 function tick(){if(!cur||!ac)return;const S=cur.S,M=S.M;if(cur.t<ac.currentTime-.4)cur.t=ac.currentTime+.05;
  while(cur.t<ac.currentTime+.16){const i=cur.i%S.len,b=i%M,q=S.T[(i-b)/M],V=q.V,c=q.c,t=cur.t,ti=cur.ti,st=S.st*(ti==2?1.05:1),e=S.L[i],li=cur.k%2,k=ti==1?.72:ti==2?.86:1;
   /* druhé kolo zní jinak: melodii převezme jiný nástroj a přidá se druhý hlas */
   if(e){const v=li?(V.ld==.5?.25:V.ld=='tri'?'zv':V.ld=='zv'?'tri':V.ld=='var'?.25:.5):V.ld,d=e.l*st*.96;hlas(ti==1&&typeof v=='number'?'tri':v,e.m,t,d,k);
    if((V.hm?1:0)^li&&e.l>1){let h=0;for(let x=3;x<10&&!h;x++)if(c.includes((e.m-x)%12))h=e.m-x;if(h)tone(mh(h),t,d,{duty:.25,v:.062*k,g:mus,hold:.6});}
    else if(e.l>=4)tone(mh(e.m-12),t+st,e.l*st*.8,{duty:.125,v:.05*k,g:mus});
    if(V.ec)tone(mh(e.m),t+st*3,Math.min(d,.3),{duty:.125,v:.034*k,g:mus,hold:.2});}
   const a=V.ar[b];if(a=='x')for(const x of c.length>3?c.slice(1):c)tone(mh(60+x),t,st*1.9,{duty:.125,v:.046*k,g:mus,hold:.3});else if(a>='0')tone(mh(60+c[a%c.length]+(+a>=c.length?12:0)),t,st*1.7,{duty:.125,v:.082*k,g:mus,hold:.3});
   const B=V.bs[b];if(B){let m=36+(B.c=='f'?c[2]:B.c=='t'?c[1]:c[0]);if(m<40)m+=12;if(B.c=='o')m+=12;tone(mh(m),t,B.d*st,{tri:1,v:.34*(ti==1?.8:1),g:mus,hold:.8});}
   let d=V.dr[b];if(ti!=1&&d){if(S.fi&&q.e&&b>=M-4)d='smss'[b-M+4];if(ti==2)d=d=='s'?'c':d;if(d!='.')buch(d,t,ti==2?.55:1);}
   cur.t+=st;cur.i++;if(cur.i>=S.len){cur.i=0;cur.k++;}}}
 /* o.m = hudba mapy (po souboji naváže, kde přestala), o.t = 0 normálně, 1 uvnitř domku, 2 v noci */
 let wo=null;
 function play(n,o){o=o||{};want=n;wo=o;if(!ac||!on)return;if(cur&&cur.n==n){cur.ti=o.t||0;return;}const S=parse(n),z=cur&&cur.m&&o.m;stop(true,z);if(!S)return;const p=o.m&&POS[n],na=p&&Date.now()-p.w<18e4;
  cur={n,S,m:o.m,ti:o.t||0,i:na?Math.max(0,p.i-p.i%S.M-S.M):0,k:na?p.k:0,t:ac.currentTime+(z?.34:.06)};mus.gain.cancelScheduledValues(ac.currentTime);mus.gain.setValueAtTime(.26,ac.currentTime);if(!timer)timer=setInterval(tick,50);}
 function stop(k,z){if(!k)want=null;if(cur&&cur.m)POS[cur.n]={i:cur.i,k:cur.k,w:Date.now()};cur=null;if(mus&&ac){const m=mus;m.gain.setTargetAtTime(0,ac.currentTime,z?.12:.03);mus=ac.createGain();mus.gain.value=.26;mus.connect(out);setTimeout(()=>{try{m.disconnect();}catch(e){}},z?900:400);}}
'''
    s=s[:a]+novy+s[b:]
    def r(x,y):
        nonlocal s
        assert s.count(x)==1,(s.count(x),x); s=s.replace(x,y)
    r("if(want)play(want);}\n","if(want)play(want,wo);}\n")
    r("else if(want){cur=null;play(want);}}","else if(want){cur=null;play(want,wo);}},mapa:()=>!!(cur&&cur.m),tich(t){if(cur)cur.ti=t;if(wo)wo.t=t;},skladba:()=>cur&&cur.n")
    s=s.replace(",FIL={k:'k',s:'s'}","")
    return s
