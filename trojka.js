'use strict';
/* MILMON 5.9: Milan, DomiDick a Barča jako opravdové postavičky. Barča bydlí v Kvítkově a rozhoduje spory. */
/* postavičky v chars.png: CHM Milan, CHD DomiDick, CHB Barča (postavy.py) */
/* barOn = Barča je ve světě jako postava; když za ni někdo hraje sám, doma nečeká */
const barOn=()=>(G.look||0)!=CHB&&!/^(barč|barc|barb|bára|bara)/i.test(G.name||''),BA=t=>'Barča: '+t,KZ=()=>QN(CZ());
const BCH=()=>VR(...TK2([
 'Vy dva zase řešíte, kdo je lepší trenér. Já mezitím vyvenčila oba psy a vyhrála tři souboje.',
 'DomiDick říkal, že přijde na pět minut. Přines mu polštář.',
 'DomiDick mi vysvětloval typy. Za tři minuty jsem je vysvětlovala já jemu.',
 'Milane, v batohu máš tři jahody, dva šutry a moji gumičku. Tu gumičku chci zpátky.',
 'Říkáš, že jdeš jen do trávy a hned zpátky. To bylo v úterý.'],[
 'Když přijedeš z Chebu, je u nás dvakrát víc smíchu a o dvě židle míň.',
 'Kimi je u nás vítaná kdykoliv. Ty taky. Ale ona po sobě aspoň vylíže talíř.',
 `${KZ()} tvrdí, že tě nechává vyhrávat. Ty tvrdíš to samé o něm. A nevyhrává nikdo.`,
 `Přijel jsi v pět, jak bylo domluveno? ${KZ()} je z toho úplně mimo.`,
 'Naučila jsem se po chebsku. Stačí vynechat jedno písmenko a tvářit se, že nic.']),
 'Kimi na mě nevrčí. Domluvily jsme se. Podrobnosti jsou tajné.',
 'Taya se směje na každého. Ale na mě se směje první. Mám to změřené.',
 'Pověsila jsem vám na lednici rozpis nádobí. Zmizela lednice.',
 'Kdybyste se vy dva hádali potichu, byl by to skoro hezký večer.',
 'Našla jsem pátou pantofli. A šestou. Nechci vědět, čí je ta sedmá.',
 'Kdo prohraje odvetu, myje nádobí. Kdo vyhraje, ten ho utírá. Já hodnotím.',
 'V kabelce mám lektvar, náplast a náhradní kliku. Znám vás.');
/* spory: m = co tvrdí Milan, d = co tvrdí DomiDick, v = jak je to doopravdy */
const SPOR=[
 {q:'Kdo snědl poslední suši?',m:'On! Má rýži ve vousech!',d:'To není rýže, to je móda!',v:'Snědla jsem ho já. Bylo výborné.'},
 {q:'Kdo dneska myje nádobí?',m:'Já myl včera! Hrnek!',d:'Já jsem návštěva! Už třetí den!',v:'Umyjete ho oba. Já budu ukazovat, kde je ještě špína.'},
 {q:'Kdo zabloudil v jeskyni?',m:'Já ne. Já šel podle mapy.',d:'Byla to mapa zoologické zahrady!',v:'Zabloudili jste oba, jen každý jinam. Našly vás Taya s Kimi.'},
 {q:'Kdo usnul u filmu první?',m:'On. A chrápal!',d:'To byla filmová hudba!',v:'Oba. Mám fotku. Mám i video se zvukem.'},
 {q:'Kdo je silnější?',m:'Unesu tři tašky s nákupem!',d:'Já unesu Kimi! Jednou až ke dveřím!',v:'Tašky i Kimi jsem nakonec donesla já. A dveře taky otevřela.'},
 {q:'Kdo má lepší čepici?',m:'Kšiltovka dozadu. Klasika.',d:'Já mám vlasy! To je taky čepice!',v:'Nejlepší čepici má Snowmil. O tom se nehlasuje.'},
 {q:'Kde je hezčí výhled?',m:'V Plzni! Z věže je vidět půl republiky.',d:'V Chebu! Od nás je vidět ta druhá půlka.',v:'Nejhezčí výhled mám já, když jste oba zticha.'},
 {q:'Kdo porazil posledního titána?',m:'Já mu dal poslední ránu!',d:'A já předposlední! Bez ní by žádná poslední nebyla!',v:'Titán se přišel omluvit mně. Vám dvěma ne. To jsou fakta.'},
 {q:'Čí je ta pantofle?',m:'Moje. Byla celá.',d:'Moje. Byla taky celá.',v:'Obě jsou Kimi. Vy je jen občas nosíte.'},
 {q:'Kdo líp vaří?',m:'Umím míchaná vajíčka!',d:'Já umím suši! Bez ryb!',v:'Hasiči nás už zdraví jménem. Vařím já.'},
 {q:'Kdo dneska platí večeři?',m:'On! Je bohatý! Má dvoje stejné ponožky!',d:'Já platil včera! A předevčírem! A vlastně od narození!',v:`Platí DomiDick. A ${QN('Milan')} dá spropitné. Opravdové. Ne knoflík.`},
 {q:'Kdo koho pozval na oběd?',m:'On nás! Stačilo stát před restaurací a koukat.',d:'Koukali jste dvě hodiny! A Taya funěla na sklo!',v:'Pozval nás DomiDick. Jen o tom ještě nevěděl.'},
 {q:'Kolik stála ta poslední večeře?',m:'Nevím. Na účet se nedívám, není můj!',d:'Já taky ne. Zavírám u toho oči!',v:'Dvacet tři suši, dva dezerty a jeden lustr. Ten lustr byla Kimi.'},
 {q:'Kdo umí líp řídit loď?',m:'Já! Kapitán mi podal kormidlo.',d:'Protože Kimi snědla to jeho!',v:'Kormidlovala Taya. Vy dva jste mávali na břeh.'}];
async function spor(){const n=G.f.spi=G.f.spi==null?ri(0,SPOR.length-1):(G.f.spi+1)%SPOR.length,s=SPOR[n],M=CZ()=='Milan',ja=M?s.d:s.m,on=M?s.m:s.d;
 await say(BA('Ticho v soudní síni! '+s.q));await say('Ty: '+ja);await say(CS(on));show(BA('Takže. Kdo má pravdu?'));const c=await choose(['Já',CZ(),'Barča'],{x:330,y:134,w:142,cancel:false});ui.msg=null;
 if(c==2){AU.sfx('lvl');await say(BA(VR('Správná odpověď. Vždycky.','Konečně má někdo rozum!','Vidíš, že to jde. Hned je tu líp.')));}else{AU.sfx('bump');await say(BA(c==0?VR('Zajímavé. Ale vedle.','Hezký pokus. Zapsala jsem si ho.','Sebevědomí deset, pravda nula.'):VR('Loajální. A úplně špatně.','Kolik ti za to dal? Suši?','Drží spolu. Dojemné. Ale vedle.')));}
 await say(BA(s.v));if(c==2){N1('spor');if(G.f.spd!=dayKey()){G.f.spd=dayKey();await rew([['srdceb',1],['jahoda',2]],'Za moudrý rozsudek dostáváš: ');}}save();}
/* souboj: roztomilá parta, která má o kousek vyšší level než DomiDick */
const barTeam=()=>{const top=Math.max(...G.party.map(m=>m.lv)),L=['Muffink','Nymphlit','Shibloom','Bunnegg'].slice(G.f.champ?0:G.badge>2?1:G.badge?2:3).map(n=>ID[n]);return L.map((b,i)=>{const lv=clamp(top-L.length+2+i,4,100);return mk(dogForm(b,lv),lv);});};
async function barDuel(){const top=Math.max(...G.party.map(m=>m.lv));if(!await yes(BA(VR('Souboj? Kdo prohraje, myje nádobí.','Troufneš si? Kabelku odložím, ať je to fér.','Dobře. Ale žádné brečení, máme vytřeno.')))){await say(BA('Moudré. Nádobí je dneska obzvlášť hodně.'));return;}
 const w=await battle(barTeam(),{tr:{n:'Barča',ch:CHB},pay:400+top*20,safe:1,boss:1,lose:BA(VR('No teda! Dobře. Tak nádobí umyje '+KZ()+'.','Výborně! Tohle ti uznávám. Ale jen dneska.','Vyhráváš. Nikomu to neříkej, mám pověst.')),win:BA(VR('Houbička je pod dřezem.','Říkala jsem, že žádné brečení. Utěrka je tady.','A to jsem hrála jednou rukou. V druhé mám čaj.'))});
 if(w=='win'){N1('bard');if(G.f.bad!=dayKey()){G.f.bad=dayKey();await rew([['kolac',1],['srdceb',1]],'Barča ti podává: ');}}else await say(`Umyl jsi čtrnáct talířů. ${KZ()} fandil z gauče.`);save();}
async function barca(){if(!G.f.bar){G.f.bar=1;
  for(const t of TK2(['Ahoj, Milane! Přišla jsem na kafe. Zůstala jsem jako rozhodčí.','Ty a DomiDick jste desáté koleno. Já jsem ta, co vás obě kolena udrží na židli.'],[`Ahoj, Milane! ${KZ()} říkal, že přijdeš na skok. Kufr vidím, skok ne.`,'Kdykoliv jste vy dva spolu, něco hoří. Tak tu radši sedím. S kbelíkem.']))await say(BA(t));
  await say(CS(TK2('Zmude, já ji mám rád, ale ona má vždycky pravdu! To je nefér výhoda!','Já to říkal první! Teda ona. Teda oba. Teda ona.')));await say(BA('Přesně tak. Když se vy dva nebudete moct dohodnout, přijď za mnou.'));await rew([['kolac',2],['srdceb',1]],'Barča ti podává: ');save();return;}
 show(BA(VR('Tak co zase provedli?','Poslouchám. Čaj mám, čas mám.','Kdo začal? …To byla řečnická otázka.')));const c=await choose(['Pokecat','Rozsoudit spor','Souboj','Zpět'],{x:282,y:110,w:190});ui.msg=null;if(c==0)return say(BA(BCH()));if(c==1)return spor();if(c==2)return barDuel();}
NPC.push({id:'barca',map:'home',x:3,y:4,ch:CHB,dir:0,when:()=>G.party.length>0&&barOn(),talk:()=>barca()});
/* výlety: k oběma bratrancům na pláž a na ostrov */
[['w1',37,32,['Hrad z písku hodnotím osmi body. Dva strhávám za to, že už neexistuje.',()=>`${KZ()} se namazal opalovacím krémem. Teda vypadá to jako krém. Voní to jako majonéza.`],'Opaluju se. Pes mi hlídá ručník. Před kým, to neřekl.',[['jahoda',3]]],
 ['w3',17,50,['Kapitán se ptal, jestli k nim patřím. Řekla jsem, že jsem tu služebně.','Tady máš něco na cestu. Vy dva si vždycky vezmete šest míčků a žádnou svačinu.'],'Sopka, láva a dva bratranci. Říkali tomu dovolená.',[['kolac',2]]]].forEach(([m,x,y,L,a,g],i)=>NPC.push({id:'bav'+i,map:m,x,y,ch:CHB,dir:0,when:()=>!!G.f.tk&&barOn(),talk:async()=>{if(G.f['bav'+i])return say(BA(a));for(const t of L)await say(BA(typeof t=='function'?t():t));G.f['bav'+i]=1;await rew(g,'Barča ti podává: ');save();}}));
/* zprávy při chůzi */
const BSM=()=>['Kdy přijdete? Ptám se kvůli večeři. A kvůli hasičům.','Taya s Kimi se přetahují o deku. Já jsem v té dece.','Vyhrála jsem v Koloseu. Šla jsem tam jen pro kabelku.','Kdyby se někdo ptal, kde je poslední kousek koláče: nevíš.','Potkala jsem třpytivého Milmona. Neměla jsem Milball. Nechci o tom mluvit.','Uklidila jsem ti batoh. Máš v něm čtyřicet knoflíků a žádný plán.',`${KZ()} se ptal, kdo z vás je lepší trenér. Smála jsem se tak dlouho, že odešel.`,'V trávě je mokro. V jezeře taky. Jen se ptám předem, které to bude dneska.','Naučila jsem Kimi povel: vrať pantofle! Vrátila jich jedenáct.','Vezmi cestou chleba. Normální. Ne ten, co má rohy a komín.',`${KZ()} mi poslal zprávu o třiceti slovech a bez jediné čárky. Luštíme ji s Tayou.`,'Rozsoudila jsem dneska čtyři spory. Tři z nich vedla Kimi sama se sebou.',
 ...TK2(['DomiDick zase všechno zaplatil. Aspoň jsi mu podržel dveře?','V restauraci se ptali, kdo platí. Tak rychle jsem tě zavazovat tkaničky ještě neviděla.'],[`Zase jsi nás pozval ty. ${KZ()} slíbil, že ti za to podrží dveře. Bude to svátek.`,`V restauraci se ptali, kdo platí. ${KZ()} najednou studoval jídelák. Vzhůru nohama.`]),...BFIT()];
const barSms=()=>{const L=BSM();G.f.bsi=((G.f.bsi==null?ri(0,L.length-1):G.f.bsi)+1)%L.length;toast('Barča',L[G.f.bsi]);};
/* komentáře k večeru u vodnice a suši */
const VECB=['Zapisuju skóre: Plzeň nula, Cheb nula, suši jedna.','Já jsem neutrální. A mám čokoládu.','Kdo řekne ještě jednou koleno, spí na pelíšku.','Kimi souhlasí se mnou. Taya souhlasí se všemi. Takže vedu.','Až se dohádáte, probuďte mě. Nebo radši ne.','Smějete se vlastním vtipům. Aspoň někdo.','Tohle už jsme slyšeli. Dvakrát. Pokaždé jinak.','Mám vás ráda oba. Ale teď ticho, mluví vodnice.'];
const barVec=async()=>{if(!G.f.bar||!barOn())return;G.f.bvi=((G.f.bvi==null?ri(0,7):G.f.bvi)+1)%VECB.length;await say(BA(VECB[G.f.bvi]));};
/* ---------- kdo platí: DomiDick zve, Milan slibuje, že příště ---------- */
const SM0={t:SMS.t.length,k:SMS.k.length};
SMS.t.push('Objednal jsem suši. Pro všechny. Zase. Kdo mě to naučil?','Zvu tě na oběd! …Počkat, to jsi psal ty mně. Zvláštní.','Kimi mi snědla bankovku. Prý byla moc slaná. Ta s vyšším číslem jí chutnala víc.','Číšník mě zdraví jménem. Tebe zdraví: á, to je ten, co jí!','Prý jsem bohatý. Byl jsem. Pak jsme šli na večeři.','Našel jsem lísteček: příště zvu já. Tvoje písmo. Je z předloňska.');
SMS.k.push('Mám hlad. Nechci nic naznačovat, píšu ti úplnou náhodou.','Rezervoval jsem stůl pro tři na tvoje jméno. Nemáš zač!','Zapomněl jsem peněženku. Jsem zatím doma, ale říkám to radši předem.','Dneska platím já! …Promiň, to psala Taya. Šlápla na telefon.','Hodil jsem si mincí, kdo platí. Byla to tvoje mince. Takže ty.','Nejsem hladový. Jsem jen dlouho nepozvaný.','Všude vyprávím, že mám bohatého bratránka. Teď se s tebou chce seznámit půlka Plzně.');
VEC.t.push('Kdybych měl minci za každé tvoje „příště zvu já“, koupím celý Cheb.','Prý jsem bohatý. Ano. Na zážitky, na bratránky a na účtenky.','Dneska platím já. Včera taky. Jen to říkám, kdyby si toho náhodou někdo všiml.');
VEC.k.push('Tvoje peněženka a můj žaludek. To je dokonalá fúze.','Příště zvu já! Neříkám kdy. Jen ať máš radost.','Říkám všem, že mám bohatého bratránka. A oni se ptají, jestli u stolu nezbylo místo.');
function kresJidlo(q){const t=tick;r(0,OY,480,320-OY,'#4c1c24');for(let i=0;i<14;i++)r(i*36,OY,18,206-OY,'#561f29');r(0,150,480,60,'#6c3820');for(let i=0;i<9;i++)r(i*56,150,2,60,'#54280f');r(0,148,480,5,'#a8683c');r(0,206,480,114,'#3c1c18');
 for(const x of[104,240,376]){ln(x,OY,x,52,'#2c0c10',2);glow(x,72,96,'255,196,110',.42+.04*Math.sin(t*.05+x));pg([[x-9,50],[x+9,50],[x+25,70],[x-25,70]],'#d8a040');r(x-25,69,50,3,'#ffe8a8');}
 rr(30,84,58,46,'#d8a848');rr(34,88,50,38,'#24323c');small('MENU',59,92,'#f8e8b0',{al:'center'});for(let i=0;i<3;i++)r(41,107+i*6,36-i*7,1.6,'#c8d0c0');
 rr(394,84,56,46,'#d8a848');rr(398,88,48,38,'#7cb8d8');dsk(422,112,9,'#f0c890');pg([[412,106],[415,97],[420,105]],'#f0c890');pg([[432,106],[429,97],[424,105]],'#f0c890');r(418,110,2,2,'#28202c');r(424,110,2,2,'#28202c');
 const L=barOn()?[[G.look||0,120],[CHB,206],[CZC(),292]]:[[G.look||0,148],[CZC(),264]];L.forEach(([ch,x],i)=>{const b=Math.sin(t*(q>0&&q<2?.22:.05)+i*2)*(q>0&&q<2?2:1);g.drawImage(IMG.chars,ch*256,0,64,48,x-14,120+b,96,72);});
 /* stůl s kostkovaným ubrusem */pg([[46,186],[434,186],[466,236],[14,236]],'#f8f0e8');for(let i=0;i<14;i++)if(i%2)pg([[46+i*27.7,186],[46+(i+1)*27.7,186],[14+(i+1)*32.3,236],[14+i*32.3,236]],'#d84048',.85);r(14,211,452,6,'rgba(216,64,72,.35)');r(14,236,452,16,'#e8dcd0');for(let i=1;i<14;i+=2)r(14+i*32.3,236,32.3,16,'#b83038');
 [[96,'susi'],[172,'kolac'],[240,'susi'],[308,'kolac'],[384,'jahoda']].forEach(([x,k],i)=>{g.fillStyle='rgba(60,20,20,.25)';g.beginPath();g.ellipse(x,222,30,8,0,0,7);g.fill();g.fillStyle='#ffffff';g.beginPath();g.ellipse(x,218,28,8,0,0,7);g.fill();g.fillStyle='#d8e0e8';g.beginPath();g.ellipse(x,218,20,5,0,0,7);g.fill();if(q<1||(q<2&&(tick>>4)%6>i))drawItem(k,x-16,190,3);});
 drawMon(dogForm(MYD(),20),44,306,{s:.5,flip:1});drawMon(dogForm(HISD(),20),438,306,{s:.5});
 /* účtenka, která nekončí: odvíjí se shora přes celou restauraci */if(q>=2){const h=Math.min(1,q-2)*(196-OY),x=338,y=OY-4,w=52;r(x+4,y+4,w,h,'rgba(20,6,10,.35)');r(x,y,w,h,'#fffdf4');for(let i=0;i<w/6;i++)pg([[x+i*6,y+h],[x+i*6+3,y+h+4],[x+Math.min(w,i*6+6),y+h]],'#fffdf4');for(let i=0;i<Math.floor(h/9)-1;i++){r(x+6,y+8+i*9,14+HB(i)*13,2,'#8890a0');r(x+38,y+8+i*9,8,2,i%5==4?'#d84048':'#8890a0');}}
 drawParts();}
async function jidlo(){const C=CS,ja=myDog()=='t'||CZ()!='Milan';if(G.f.jid==dayKey()){await say(C(ja?'Dneska už jsme jedli. Moje peněženka je na rehabilitaci.':'Dneska už jsme jedli. Ale zítra mám čas! Jen tak mezi řečí.'));return;}
 const pm=mode,ps=SCR,top=Math.max(...G.party.map(m=>m.lv)),n=100*Math.round(clamp(top*16,300,1500)/100);let q=0;await say(C(ja?VR('Jdeme na jídlo? Dobře. Ať hádám, kdo platí.','Máš hlad? Zvláštní. Ty máš hlad vždycky, když mám u sebe peněženku.'):VR('Hele, bratránku… není ti taky smutno po jídle?','Taya říká, že bys nás měl pozvat. Já bych si to nedovolil.')));
 await fadeTo(1,350);mode='show';ui.msg=null;SCR=()=>kresJidlo(q);AU.play('center');await fadeTo(0,350);
 show('Co si dáte?');const c=await choose(['Suši','Něco velkého','To nejdražší'],{x:292,y:130,w:180,cancel:false});ui.msg=null;
 await say(C((ja?['Suši. Dobrá volba. Peněženka jen lehce zaplakala.','Něco velkého. Jako třeba tvůj dluh?','To nejdražší?! Kimi, hlídej mi ledvinku!']:['Suši! To jsem chtěl říct. Teda řekl jsem to. Nahlas. Třikrát.','Něco velkého! Vidíš, proto tě máme rádi. Mimo jiné.','To nejdražší! Já si dám totéž. A Taya taky. A ten vedlejší stůl taky.'])[c]));
 if(barOn())await say(BA(VR('Já si dám totéž. A dezert.','Nejdřív jíst. Potom vtipy o penězích.','Číšníku, prosím. Pro ty dva dětské židličky.')));
 q=1;for(let i=0;i<4;i++){AU.sfx('ball');await wait(330);}await say(ja?'Bylo ticho. Šest minut. Rekord.':'Tvoji společníci snědli i ozdobnou petržel.');AU.sfx('thr');await anim(1100,t=>{q=2+t;});await say(`Přišla účtenka. Je dlouhá jako cesta z Plzně do Chebu: ${n} mincí.`);let plat=1;
 if(ja){AU.sfx('item');await say(C(VR('Platím. Prý jsem bohatý. Byl jsem, do předkrmu.','Kartu! …Kimi, vyplivni tu kartu.','Platím! Číšník mi říká pane řediteli. A tobě: á, zase vy.')));if(barOn())await say(BA(VR('Děkujeme! Milane, poděkuj. A podrž mu dveře.','Vidíš, Milane? Takhle vypadá peněženka zevnitř.')));}
 else{show('Kdo to vezme?');const p=G.money>=n?await choose(['Zaplatit','Zavázat si tkaničky'],{x:262,y:142,w:210,cancel:false}):1;ui.msg=null;if(p==0){G.money-=n;AU.sfx('item');await say(C(VR('Ty jsi zlatý! Doslova. Proto tě všude bereme s sebou.','Příště zvu já! …Proč se všichni smějou?','Děkujeme! Podržím ti dveře. Oboje!')));}
  else{plat=0;await say(G.money>=n?'Zavazoval sis tkaničky jedenáct minut. Máš boty na suchý zip.':'Sáhl jsi do kapsy. Byl v ní knoflík a drobky.');await say(barOn()?BA('Nechte toho. Zaplatila jsem to já. A nádobí dneska umyjete oba.'):'Zaplatila Taya. Úsměvem. Číšník jí ještě něco vrátil.');}}
 if(plat)G.f.dluh=(G.f.dluh||0)+1;N1('jidlo');for(const m of G.party)addBo(m,plat?12:6);healAll();AU.sfx('heal');
 if(plat){const d=G.f.dluh,v=d==1?'večeři':d<5?'večeře':'večeří';await say(ja?`Dlužíš DomiDickovi ${d} ${v}. Úroky počítá Kimi.`:`${KZ()} ti dluží ${d} ${v}. Úroky počítá Taya. Umí počítat do dvou.`);}
 await rew(ja||plat?[['susi',2],['kolac',1]]:[['susi',1]],'Zabalili vám s sebou: ');G.f.jid=dayKey();await fadeTo(1,350);mode=pm;SCR=ps;mapMusic();await fadeTo(0,350);save();}
TROF.push(['jidlo','Štamgasti','Zajděte spolu pětkrát na jídlo.',()=>[NC('jidlo'),5],[['susi',3],['srdceb',2]]]);
SPLT.push('Dneska platí DomiDick!','Příště zvu já! Neříkám kdy!','Barča má vždycky pravdu!','Rozhodčí: Barča!','Kdo prohraje, myje nádobí!','Teď i s kšiltovkou dozadu!','Bratranci v hlavní roli!');
TROF.push(['spor','Moudrý rozsudek','Dej Barče pětkrát za pravdu.',()=>[NC('spor'),5],[['srdceb',2],['kolac',2]]]);
/* uvítání verze 5.9: noví hrdinové */
async function gift59(){G.f.p59=1;const L=G.look||0,mi=myDog()=='t'&&(L==0)&&/^mil/i.test(G.name||''),do_=myDog()=='k'&&(L==7||L==0)&&/^dom/i.test(G.name||'');AU.sfx('see');await say('Jasana: Počkat, stůj! Přijel krejčí i kadeřník a mají jen chvilku.');
 if(mi||do_){await fadeTo(1,350);G.look=mi?CHM:CHD;AU.sfx('evo');for(let i=0;i<3;i++){AU.sfx('click');await wait(160);}await fadeTo(0,350);await say(mi?'Jasana: Kšiltovka dozadu, kostkovaná košile… No konečně vypadáš jako ty!':'Jasana: Fialová mikina a sestřih na míru… No konečně vypadáš jako ty!');}
 else await say(`Jasana: Na výběr jsou tři nové postavičky: ${QN('Milan')}, ${QN('DomiDick')} a Barča.`);
 await say('Jasana: Vzhled si kdykoliv změníš. START, Karta a tam A.');if(barOn())await say('Jasana: A doma v Kvítkově máte návštěvu! Jmenuje se Barča a prý jí stačil jeden večer, aby vás dva srovnala.');if(NET.on)nSend(hello());save();}
