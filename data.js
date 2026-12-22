'use strict';
const TYPES={N:{n:'Zvěř',c:'#b8a088'},L:{n:'List',c:'#58b050'},F:{n:'Oheň',c:'#f07838'},W:{n:'Voda',c:'#4890e8'},E:{n:'Blesk',c:'#f0c828'},I:{n:'Led',c:'#80d0e0'},G:{n:'Země',c:'#c09048'},A:{n:'Vítr',c:'#98a0e8'},S:{n:'Stín',c:'#7858a8'},H:{n:'Světlo',c:'#f0a8c0'},D:{n:'Drak',c:'#5860d8'},P:{n:'Jed',c:'#a850b8'},K:{n:'Ocel',c:'#8c9ab0'},M:{n:'Mysl',c:'#e85890'},B:{n:'Hmyz',c:'#98b028'},C:{n:'Boj',c:'#c45038'},O:{n:'Kosmos',c:'#5848b0'},T:{n:'Čas',c:'#48a898'}};
const EFF={F:{L:2,I:2,W:.5,G:.5,F:.5,D:.5,K:2,B:2},W:{F:2,G:2,W:.5,L:.5,D:.5},L:{W:2,G:2,F:.5,L:.5,A:.5,D:.5,P:.5,K:.5,B:.5},E:{W:2,A:2,G:0,L:.5,E:.5,D:.5},I:{L:2,A:2,G:2,D:2,F:.5,W:.5,I:.5,K:.5},G:{F:2,E:2,L:.5,A:0,P:2,K:2,B:.5},A:{L:2,E:.5,B:2,C:2,K:.5},S:{H:2,S:.5,M:2,T:2},H:{S:2,D:2,H:.5,F:.5,C:2,P:.5,K:.5},N:{K:.5},D:{D:2,K:.5},
 P:{L:2,H:2,P:.5,G:.5,S:.5,K:0},K:{I:2,H:2,F:.5,W:.5,E:.5,K:.5},M:{C:2,P:2,M:.5,K:.5,S:.5},B:{L:2,M:2,F:.5,A:.5,C:.5,P:.5,K:.5,H:.5},C:{N:2,I:2,K:2,A:.5,P:.5,M:.5,B:.5,H:.5,S:.5},O:{M:2,T:2,D:2,O:.5,K:.5},T:{G:2,K:2,L:2,T:.5,O:.5}};
const SEASONS=[{n:'JARO',c:'#f48fb1',b:'LHAB',d:'Vše kvete. Sílí List, Světlo, Vítr a Hmyz.'},{n:'LÉTO',c:'#f5b301',b:'FEC',d:'Slunce pálí. Sílí Oheň, Blesk a Boj.'},{n:'PODZIM',c:'#e07a28',b:'GSNP',d:'Padá listí. Sílí Země, Stín, Zvěř a Jed.'},{n:'ZIMA',c:'#6fc3ee',b:'IWOK',d:'Voda zamrzla, dá se po ní chodit! Sílí Led, Voda, Ocel a Kosmos.'}];
// n,typ,síla,přesnost,PP,k(p/s/x),efekt
const MV={
 naraz:['Náraz','N',40,100,35,'p'],skrab:['Škrábnutí','N',40,100,35,'p'],rychly:['Rychlý útok','N',40,100,30,'p',{pri:1}],kousnuti:['Kousnutí','S',60,100,25,'p'],drtiv:['Drtivý úder','N',80,95,15,'p'],
 vrceni:['Vrčení','N',0,100,40,'x',{foe:'atk',by:-1}],osvih:['Mávnutí ocasem','N',0,100,30,'x',{foe:'def',by:-1}],rust:['Růst','L',0,0,20,'x',{self:['atk','mag'],by:1}],tanec:['Dračí tanec','D',0,0,20,'x',{self:['atk','spd'],by:1}],zotav:['Zotavení','N',0,0,10,'x',{heal:.5}],
 trn:['Trnový bič','L',45,100,25,'p'],vysati:['Vysátí','L',45,100,20,'s',{drain:.5}],pyl:['Uspávací pyl','L',0,75,15,'x',{st:'slp'}],list:['Listová čepel','L',65,100,20,'p',{crit:1}],kvet:['Květinová bouře','L',90,100,10,'s'],
 jiskra:['Jiskra','F',40,100,25,'s',{st:'brn',ch:.1}],zar:['Žhavý pohled','F',0,85,15,'x',{st:'brn'}],kolo:['Ohnivé kolo','F',65,100,20,'p',{st:'brn',ch:.1}],plamen:['Plamenomet','F',90,100,12,'s',{st:'brn',ch:.1}],
 bublina:['Bublinky','W',40,100,30,'s',{foe:'spd',by:-1,ch:.15}],vodni:['Vodní dělo','W',65,100,20,'s'],priboj:['Příboj','W',90,100,12,'s'],
 blato:['Bahenní hod','G',50,100,15,'s'],zemetres:['Zemětřesení','G',95,100,10,'p'],drak:['Dračí dech','D',70,100,15,'s',{st:'par',ch:.2}],
 poryv:['Poryv','A',40,100,30,'s'],kridlo:['Úder křídlem','A',60,100,25,'p'],vichr:['Vichr','A',85,95,12,'s'],
 vyboj:['Výboj','E',45,100,25,'s',{st:'par',ch:.1}],hrom:['Hromobití','E',85,95,12,'s',{st:'par',ch:.15}],
 hypno:['Hypnóza','S',0,65,15,'x',{st:'slp'}],drap:['Stínový dráp','S',65,100,20,'p',{crit:1}],temna:['Temná koule','S',80,100,12,'s'],
 ledh:['Ledový dech','I',60,95,15,'s',{foe:'spd',by:-1,ch:.3}],vanice:['Vánice','I',95,85,8,'s'],jedhrot:['Jedový hrot','P',45,100,25,'s',{st:'psn',ch:.3}],toxin:['Toxický oblak','P',0,85,12,'x',{st:'psn'}],kyselina:['Kyselina','P',70,100,15,'s',{foe:'def',by:-1,ch:.2}],morvlna:['Jedová vlna','P',95,95,8,'s',{st:'psn',ch:.3}],
 ozubi:['Ozubené kolo','K',50,100,25,'p'],ocel:['Ocelová pěst','K',75,95,15,'p',{crit:1}],laser:['Ocelový paprsek','K',95,95,8,'s'],pancir:['Pancíř','K',0,0,15,'x',{self:['def'],by:2}],
 mysl:['Úder mysli','M',50,100,25,'s'],psych:['Psychická vlna','M',80,100,12,'s',{foe:'mag',by:-1,ch:.2}],medit:['Meditace','M',0,0,15,'x',{self:['mag','def'],by:1}],oko:['Třetí oko','M',95,95,8,'s'],
 hryz:['Hryzadla','B',50,100,25,'p'],srpy:['Křížový srp','B',75,100,15,'p',{crit:1}],roj:['Smrtící roj','B',95,90,8,'p'],pest:['Rychlá pěst','C',45,100,25,'p',{pri:1}],kop:['Rotační kop','C',75,95,15,'p'],uder:['Úder mistra','C',95,90,8,'p'],
 hvezda:['Hvězdný prach','O',50,100,25,'s'],mlhov:['Mlhovina','O',80,100,12,'s'],supern:['Supernova','O',110,85,5,'s',{god:1}],tik:['Zpomalení','T',50,100,25,'s',{foe:'spd',by:-1,ch:.3}],pisek:['Písek času','T',80,100,12,'s'],konec:['Konec času','T',110,85,5,'s',{god:1}],
 zatmeni:['Zatmění','S',100,95,8,'s',{st:'brn',ch:.3,god:1}],soumrak:['Soumrak bohů','F',130,90,5,'s',{god:2}],runy:['Runový soud','H',100,95,8,'s',{foe:'def',by:-1,ch:.3,god:1}],geneze:['Genesis','G',130,90,5,'s',{god:2}],
 maelstrom:['Maelstrom','W',100,95,8,'s',{foe:'spd',by:-1,ch:.3,god:1}],potopa:['Potopa světa','D',130,90,5,'s',{god:2}],stek:['Štěkot','N',0,100,30,'x',{foe:'atk',by:-1}],preclik:['Preclíkový výpad','N',60,100,20,'p'],zoomies:['Šílený úprk','N',0,0,15,'x',{self:['spd'],by:2}],rev:['Šibí řev','N',70,100,10,'s',{foe:'def',by:-1,ch:.5}],kost:['Zakopaná kost','N',0,0,10,'x',{heal:.5}],sakura:['Sakurová vánice','L',85,100,10,'s',{drain:.25}],slunkolo:['Sluneční kolo','F',90,95,10,'p',{st:'brn',ch:.2}],amonit:['Valivý amonit','G',90,95,10,'p',{crit:1}],polar:['Polární záře','I',85,100,10,'s',{foe:'spd',by:-1,ch:.3}],
 srpek:['Srpek měsíce','H',65,100,20,'s'],galaxie:['Galaktický ocas','O',90,95,8,'s',{crit:1}],prani:['Přání hvězdě','H',0,0,8,'x',{heal:.5}],nebesa:['Nebeská záře','H',110,85,5,'s',{god:1}],jiskradr:['Dračí jiskra','D',50,100,25,'s'],noclet:['Noční let','S',65,100,20,'p',{crit:1}],rafani:['Zběsilé rafání','S',90,90,10,'p',{crit:1}],runahn:['Rudý plamen','F',85,100,10,'s',{st:'brn',ch:.2}],perladr:['Dračí perla','D',110,85,5,'s',{god:1}],brana:['Hvězdná brána','O',130,90,5,'s',{god:2}],zkaza:['Kruh zkázy','F',130,90,5,'s',{god:2}],
 zablesk:['Záblesk','H',45,100,25,'s'],svato:['Svatozář','H',85,100,10,'s']};
for(const k in MV){const m=MV[k];MV[k]={id:k,n:m[0],t:m[1],p:m[2],a:m[3],pp:m[4],k:m[5],fx:m[6]||{}};}
const LL=[[1,'naraz'],[1,'vrceni'],[5,'trn'],[9,'vysati'],[13,'pyl'],[16,'list'],[22,'rust'],[28,'drtiv'],[36,'kvet'],[37,'zemetres']];
const LF=[[1,'skrab'],[1,'osvih'],[5,'jiskra'],[9,'rychly'],[13,'zar'],[16,'kolo'],[22,'kousnuti'],[28,'drtiv'],[36,'plamen'],[37,'zemetres']];
const LW=[[1,'naraz'],[1,'osvih'],[5,'bublina'],[9,'rychly'],[13,'zotav'],[16,'vodni'],[22,'kousnuti'],[28,'ledh'],[36,'priboj'],[37,'drak'],[42,'tanec']];
const LE=[[1,'naraz'],[1,'osvih'],[5,'vyboj'],[9,'rychly'],[13,'poryv'],[16,'kousnuti'],[22,'hrom'],[28,'drtiv'],[36,'vichr'],[37,'tanec']];
const LG=[[1,'naraz'],[1,'vrceni'],[5,'blato'],[9,'skrab'],[13,'zotav'],[16,'drtiv'],[22,'zablesk'],[28,'zemetres'],[36,'svato'],[37,'kousnuti']];
const LO=[[1,'skrab'],[1,'vrceni'],[5,'ledh'],[9,'zablesk'],[13,'hypno'],[16,'drap'],[22,'kridlo'],[28,'temna'],[36,'vanice'],[37,'zotav']];
const LP=[[1,'skrab'],[1,'osvih'],[5,'jiskra'],[9,'poryv'],[14,'zar'],[20,'kolo'],[26,'drap'],[30,'kridlo'],[38,'temna'],[46,'plamen'],[60,'zatmeni'],[80,'soumrak']];
const LM=[[1,'naraz'],[1,'vrceni'],[5,'blato'],[9,'zablesk'],[14,'zotav'],[20,'drtiv'],[30,'zemetres'],[40,'svato'],[60,'runy'],[80,'geneze']];
const LD=[[1,'naraz'],[1,'osvih'],[5,'bublina'],[9,'rychly'],[14,'zotav'],[20,'vodni'],[26,'kousnuti'],[30,'drak'],[38,'priboj'],[46,'tanec'],[60,'maelstrom'],[80,'potopa']];
const LS={clay:'naraz vrceni 5blato 9drap 13hypno 16drtiv 22zablesk 28temna 36zemetres 40zotav',slime:'naraz osvih 5jedhrot 9bublina 13toxin 16mysl 22kyselina 28psych 36morvlna 40zotav',clock:'naraz osvih 5ozubi 9zablesk 13pancir 16tik 22ocel 28svato 36laser 40pisek',jelly:'naraz osvih 5bublina 9vyboj 13zotav 16vodni 22ledh 28hrom 36priboj',djinn:'naraz vrceni 5poryv 9mysl 13medit 16kridlo 22hypno 28psych 36vichr 40oko',mush:'naraz vrceni 5trn 9mysl 13pyl 16vysati 22medit 28psych 36kvet 40oko',ghost:'skrab vrceni 5jedhrot 9drap 13toxin 16hypno 22kyselina 28temna 36morvlna',robot:'naraz vrceni 5ozubi 9vyboj 13pancir 16rychly 22ocel 28hrom 36laser',ammon:'naraz osvih 5bublina 9jedhrot 13toxin 16vodni 22kyselina 28temna 36priboj',mantis:'skrab osvih 5hryz 9pest 13rychly 16kop 22srpy 28drak 36uder 40roj',cosmo:'naraz osvih 5hvezda 9zablesk 14medit 20zotav 30mlhov 40svato 60supern',chrono:'naraz vrceni 5tik 9drap 14hypno 20zotav 30pisek 40temna 60konec',
 shiba:'naraz stek 5rychly 10preclik 15zoomies 20kousnuti 25kost 30rev 38drtiv',shjaro:'naraz stek 5trn 10zablesk 15zoomies 20list 26sakura 31kost 36svato 42kvet',shleto:'naraz stek 5jiskra 10pest 15zoomies 20kolo 26slunkolo 31kop 36uder 42plamen',shpodzim:'naraz stek 5blato 10ozubi 15pancir 20ocel 26amonit 31kost 36zemetres 42rev',shzima:'naraz stek 5ledh 10hvezda 15zoomies 20mlhov 26polar 31kost 36vanice 42rev',
 taya:'naraz stek 5hvezda 9zablesk 14zoomies 19srpek 24prani 30mlhov 36galaxie 42svato 46nebesa 50brana',kimi:'naraz vrceni 5jiskra 9kousnuti 14zoomies 19kolo 24zar 30rafani 36runahn 42temna 46plamen 50zkaza'};
for(const k in LS)LS[k]=LS[k].split(' ').map(q=>{const m=q.match(/^(\d*)(\w+)$/);return[+m[1]||1,m[2]];});
// jméno, typy, [hp,atk,def,mag,spd], evoluce[level,id], xp, chytatelnost, sezóna, learnset, popis, kategorie
const SPD=[
 ['Sproutlet','L','',[50,48,55,52,45],[16,1],64,90,0,LL,'Klíček v žaludové čepici. Když svítí slunce, lístek na hlavě se mu točí za světlem.','Žaludový'],
 ['Blossomaw','L','',[65,68,65,66,68],[36,2],142,50,0,LL,'Z klidného klíčku vyrostla hbitá liška. Trny na obojku používá, jen když brání květy.','Květinový'],
 ['Verdantyr','L','G',[92,98,96,84,72],0,215,25,0,LL,'Prastarý strážce lesa. V jeho paroží hnízdí ptáci a kde ulehne, vyroste háj.','Pralesní'],
 ['Embit','F','',[42,54,42,56,62],[16,4],64,90,1,LF,'Zvědavé liščí mládě. Ocásek mu hoří tím jasněji, čím větší má radost.','Jiskrový'],
 ['Pyroclaw','F','',[58,74,56,72,80],[36,5],142,50,1,LF,'Srst mu ztmavla popelem a mezi chlupy prosvítá žár. Běhá po stopách blesků.','Popelový'],
 ['Infernodon','F','G',[86,108,104,88,66],0,215,25,1,LF,'Obrněný obr z nitra sopky. Láva v puklinách krunýře mu nikdy nevychladne.','Sopečný'],
 ['Finlet','W','',[52,46,48,56,50],[16,7],64,90,3,LW,'Veselý mlok, který fouká bubliny. Každá nese ozvěnu jeho smíchu.','Bublinový'],
 ['Tidalisk','W','',[68,62,64,74,66],[36,8],142,50,3,LW,'Na hřbetě mu roste korálový útes. Dokáže plout celé dny bez odpočinku.','Útesový'],
 ['Abyssalor','W','D',[95,84,84,106,82],0,215,25,3,LW,'Vládce hlubin. Říká se, že příliv přichází, když se protáhne.','Mořský drak'],
 ['Capybo','N','',[78,56,60,40,36],0,88,120,2,[[1,'naraz'],[1,'osvih'],[7,'blato'],[11,'kousnuti'],[16,'zotav'],[22,'drtiv'],[30,'zemetres']],'Klidná kapybara. Nic ji nerozhodí, ani bouřka.','Pohodový'],
 ['Plumfinch','A','',[52,58,46,50,78],0,84,120,0,[[1,'naraz'],[1,'vrceni'],[4,'poryv'],[9,'rychly'],[14,'kridlo'],[21,'zablesk'],[29,'vichr']],'Pěnkava s křídly jako vějíř. Přilétá vždy den před změnou sezóny.','Vějířový'],
 ['Nebulap','S','H',[80,52,62,82,56],0,130,60,2,[[1,'naraz'],[1,'hypno'],[8,'zablesk'],[14,'drap'],[21,'temna'],[28,'svato']],'Tapír s hvězdnou srstí. Prý se živí špatnými sny.','Snový'],
 ['Voltasp','E','S',[62,80,58,76,84],0,138,55,1,[[1,'skrab'],[1,'vrceni'],[6,'vyboj'],[12,'kousnuti'],[19,'drap'],[26,'hrom']],'Had nabitý statikou. Za bouřky se šplhá na nejvyšší skály.','Bouřkový'],
 ['Thornbeetle','L','A',[70,86,76,52,72],0,140,55,1,[[1,'naraz'],[1,'osvih'],[6,'trn'],[12,'kridlo'],[19,'list'],[27,'drtiv']],'Brouk s listovými křídly. Rohem přetlačí i balvan.','Rohatý'],
 ['Frostelle','I','H',[96,84,92,118,110],0,250,12,3,[[1,'ledh'],[1,'zablesk'],[1,'zotav'],[20,'svato'],[28,'vanice']],'Legendární ledový jelen. Ukazuje se jen v zimě na ostrově uprostřed jezera.','Legendární'],
 ['Milbud','L','',[54,46,50,54,44],[16,16],64,90,0,LL,'Pupen s ušima z lístků. Schovává se v trávě a prozradí ho jen vůně jara.','Pupenový'],
 ['Floramil','L','',[66,64,60,72,72],[36,17],142,50,0,LL,'Pořád se směje a skáče. Kam šlápne, tam do rána vykvete kopretina.','Kopretinový'],
 ['Thornamil','L','N',[96,100,92,86,66],0,215,25,0,LL,'Král zvěře s korunou z větví. V jeho hřívě hnízdí pěnkavy.','Královský'],
 ['Milscorch','F','',[48,56,46,52,54],[16,19],64,90,1,LF,'Lvíče s plamínkem na čele. Když kýchne, přismahne si fousky.','Plamínkový'],
 ['Pyromil','F','',[62,76,58,70,78],[36,20],142,50,1,LF,'Běhá tak rychle, že za ním hoří tráva. Vyzve na závod každého, koho potká.','Žhářský'],
 ['Volcanomil','F','G',[94,110,110,82,54],0,215,25,1,LF,'Chodící sopka. Rohy mu vzplanou, než se rozhněvá, takže je čas utéct.','Magmatický'],
 ['Milfin','W','',[56,44,50,54,50],[16,22],64,90,3,LW,'Rád plave pozadu a naráží do kamenů. Pokaždé se tomu zasměje.','Ploutvičkový'],
 ['Aquamil','W','I',[66,64,60,72,82],[36,23],142,50,3,LW,'Klouže po vlnách jako po ledě. Ploutve ho chladí i v nejparnějším létě.','Vlnový'],
 ['Tsunamil','W','',[104,88,98,98,56],0,215,25,3,LW,'Na krunýři nese kus mořského dna. Jedním máchnutím ocasu zvedne vlnu.','Přílivový'],
 ['Puffolt','E','',[46,48,44,58,60],[16,25],64,90,1,LE,'Štěně, kterému se do kožichu zamotal mráček. Když se lekne, zajiskří.','Mráčkový'],
 ['Galevolt','E','A',[60,72,56,74,88],[36,26],142,50,1,LE,'Běží vždycky těsně před bouřkou. Blesk na čele mu ukazuje cestu.','Větrný'],
 ['Tempestrion','E','A',[88,102,84,104,86],0,215,25,1,LE,'Hříva je skutečný bouřkový mrak. Když zařve, na druhé straně hor zahřmí.','Bouřný'],
 ['Pebblit','G','',[54,50,62,46,38],[16,28],64,90,2,LG,'Malý pásovec, který sbírá lesklé kamínky. Ten nejhezčí mu vyrostl na zádech.','Kamínkový'],
 ['Geodillo','G','',[70,72,90,60,48],[36,29],142,50,2,LG,'Hřbet mu obrostl ametysty. Podle jejich zvonění poznáš, jakou má náladu.','Geodový'],
 ['Amethyrax','G','H',[108,98,128,84,40],0,215,25,2,LG,'V jeho krunýři se otevřela geoda stará milion let. V noci tiše svítí.','Krystalový'],
 ['Lunik','I','',[50,44,50,60,52],[16,31],64,90,3,LO,'Soví mládě s měsícem na čele. Usíná, až když vyjde slunce.','Měsíčkový'],
 ['Nightalon','I','S',[64,66,62,80,76],[36,32],142,50,3,LO,'Letí bez jediného zvuku. Pod křídly mu padá první sníh.','Půlnoční'],
 ['Selenarch','I','S',[86,84,82,114,96],0,215,25,3,LO,'Vládkyně zimní noci. V peří nosí celou hvězdnou oblohu.','Úplňkový'],
 ['Solkit','F','S',[50,50,44,64,60],[30,34],90,45,1,LP,'Kuře, které se vylíhlo z uhlíku při zatmění slunce. Kouř kolem něj nikdy nezmizí.','Zatmělý',1],
 ['Coronis','F','S',[70,78,62,92,84],[60,35],180,25,1,LP,'Černé peří pohlcuje světlo a na okrajích ho vrací jako plamen.','Koronový',1],
 ['Eclipseon','F','S',[92,104,84,126,108],[80,36],260,8,1,LP,'Kde roztáhne křídla, nastane poledne i půlnoc zároveň.','Zatmělý',1],
 ['Noctisol','F','S',[112,126,106,160,130],0,340,3,1,LP,'Bůh zatmění. Slunce i noc nosí na zádech a rozhoduje, co z nich vyjde.','Božský',2],
 ['Runite','G','H',[60,50,74,52,30],[30,38],90,45,2,LM,'Runový kámen starší než první sezóna. Když se ho dotkneš, slyšíš tep země.','Runový',1],
 ['Megalith','G','H',[84,88,112,66,38],[60,39],180,25,2,LM,'Kameny se kolem runy složily do těla. Drží je pohromadě jen světlo.','Strážný',1],
 ['Gaiathon','G','H',[112,120,144,92,50],[80,40],260,8,2,LM,'Kudy projde, tam vytrysknou prameny. Runy kolem něj vyprávějí dějiny světa.','Prastarý',1],
 ['Genesilith','G','H',[140,150,176,124,66],0,340,3,2,LM,'Bůh stvoření. Na ramenou mu rostou hory a lesy a z nich vznikají nové kraje.','Božský',2],
 ['Tideling','W','D',[56,52,50,60,52],[30,42],90,45,3,LD,'Dračí mládě z hlubin. Tykadla mu svítí, aby mezi vlnami našlo maminku.','Přílivový',1],
 ['Oceanus','W','D',[80,78,76,88,76],[60,43],180,25,3,LD,'Tančí s vodou, jako by to byla stuha. Námořníci mu zpívají na dobrou cestu.','Proudový',1],
 ['Leviathron','W','D',[106,112,100,116,92],[80,44],260,8,3,LD,'Když se vynoří, obloha zčerná a moře se zvedne, aby ho neslo.','Hlubinný',1],
 ['Tiamaris','W','D',[132,142,126,146,112],0,340,3,3,LD,'Bohyně oceánů. Jedna hlava pamatuje minulost, druhá vidí teď a třetí budoucnost.','Božský',2],
 ['Claymite','G','S',[52, 48, 62, 52, 40],[16,46],64,90,2,LS.clay,'Hliněná váza, ve které se usadil zvědavý duch. Když se lekne, rozklepe se víčko.','Hliněný'],
 ['Idolith','G','S',[70, 66, 86, 74, 48],[36,47],142,50,2,LS.clay,'Dvě tváře totemu se pořád hádají. Shodnou se, jen když jde do tuhého.','Totemový'],
 ['Colossherd','G','S',[96, 88, 122, 104, 54],0,215,25,2,LS.clay,'Létající pyramida, v níž spí celé ztracené město. V dlaních drží jeho duše.','Pyramidový'],
 ['Sloppy','P','W',[60, 44, 46, 54, 46],[16,49],64,90,1,LS.slime,'Usměvavý sliz. Projde každou škvírou a pokaždé tam po sobě nechá čisto.','Slizový'],
 ['Oozeling','P','M',[84, 62, 64, 78, 50],[36,50],142,50,1,LS.slime,'Oko, které mu létá u hlavy, vidí za roh. Slizem si pamatuje, kudy šel.','Sliznatý'],
 ['Amorphex','P','M',[112, 80, 84, 112, 66],0,215,25,1,LS.slime,'Změní se v cokoliv, na co pomyslí. Krystaly kolem něj jsou jeho sny.','Beztvarý'],
 ['Ticklet','K','H',[46, 48, 62, 56, 54],[16,52],64,90,3,LS.clock,'Hodinky, které utekly z hodinářství. Tikají rychleji, když mají radost.','Hodinkový'],
 ['Chronoset','K','H',[62, 68, 88, 76, 66],[36,53],142,50,3,LS.clock,'Natáhne se sám každé ráno. Umí opravit všechno kromě vlastního budíku.','Strojkový'],
 ['Aethechron','K','H',[84, 90, 118, 108, 80],0,215,25,3,LS.clock,'Jeho ručičky ukazují čas na místě, kde tě právě potřebují.','Orlojový'],
 ['Polypup','W','E',[50, 42, 46, 60, 56],[16,55],64,90,1,LS.jelly,'Malá medúza s lampičkou. Ve tmě se drží ostatních za chapadla.','Lampičkový'],
 ['Lumiphore','W','E',[68, 58, 62, 86, 70],[36,56],142,50,1,LS.jelly,'Na hlavě jí roste korálový les. Každé žárovičce říká jménem.','Korálový'],
 ['Voltentacle','W','E',[94, 76, 84, 120, 88],0,215,25,1,LS.jelly,'V hlubině svítí jako město. Lodě podle ní hledají cestu do přístavu.','Hlubinný'],
 ['Nimbo','A','M',[52, 40, 50, 62, 52],[16,58],64,90,0,LS.djinn,'Medituje na vlastním obláčku. Když usne, začne drobně mrholit.','Obláčkový'],
 ['Galejinn','A','M',[66, 58, 62, 86, 74],[36,59],142,50,0,LS.djinn,'Splní ti přání, ale jen taková, která se vejdou do turbanu.','Vánkový'],
 ['Zephyrlord','A','M',[86, 92, 78, 118, 96],0,215,25,0,LS.djinn,'Čtyřma rukama řídí čtyři větry. Kosami seká bouřky dřív, než dorostou.','Větrný'],
 ['Sporelet','L','M',[56, 46, 52, 56, 46],[16,61],64,90,0,LS.mush,'Poupě na hlavě rozkvete, když se zamiluje. Jedním okem vidí i v noci.','Poupátkový'],
 ['Mycopsych','L','M',[74, 60, 68, 82, 56],[36,62],142,50,0,LS.mush,'Moudrý houbař, který je sám houbou. Jeho hůl si pamatuje všechny stezky.','Houbový'],
 ['Gaiarchon','L','M',[108, 78, 98, 116, 54],0,215,25,0,LS.mush,'Sedí na kousku pralesa a poslouchá, jak roste svět.','Prastromový'],
 ['Fumeling','S','P',[44, 48, 42, 62, 60],[16,64],64,90,2,LS.ghost,'Bludička se usadila ve staré lucerně. Čepici si ušila z kouře.','Lucernový'],
 ['Vaporwraith','S','P',[60, 66, 58, 86, 76],[36,65],142,50,2,LS.ghost,'Nosí lucerny svých malých bratříčků, aby se nikdo z nich neztratil.','Mlžný'],
 ['Pandemort','S','',[82, 102, 76, 118, 92],0,215,25,2,LS.ghost,'Pán půlnočního průvodu. Kdo se s ním zasměje, tomu nic neudělá.','Půlnoční'],
 ['Orbitron','K','E',[44, 46, 64, 58, 54],[16,67],64,90,1,LS.robot,'Létající jádro dávného stroje. Prstencem si počítá, kolikrát obletělo svět.','Jádrový'],
 ['Magnecore','K','E',[60, 64, 92, 82, 60],[36,68],142,50,1,LS.robot,'Kostky drží pohromadě magnetismus. Klíče od domu radši schovej.','Magnetický'],
 ['Titanoid','K','E',[86, 96, 126, 108, 62],0,215,25,1,LS.robot,'Skládá se sám ze sebe. Když mu díl upadne, přiletí si pro něj blesk.','Titánový'],
 ['Tentapop','W','P',[54, 42, 52, 58, 50],[16,70],64,90,3,LS.ammon,'Kulatá hlava mu slouží jako bublina i jako polštář.','Bublinový'],
 ['Nautiblaze','W','P',[72, 60, 92, 78, 48],[36,71],142,50,3,LS.ammon,'V ulitě si schovává poklady z potopených lodí a nerad je ukazuje.','Ulitový'],
 ['Abyssarch','W','S',[98, 92, 118, 106, 54],0,215,25,3,LS.ammon,'Vládce propasti. Kolem něj se točí malé galaxie z mořské pěny.','Propastný'],
 ['Mantikid','B','C',[46, 60, 44, 38, 64],[16,73],64,90,0,LS.mantis,'Trénuje na stéblech trávy. Před každým bojem se zdvořile ukloní.','Kudlankový'],
 ['Scytheon','B','C',[64, 90, 68, 50, 82],[36,74],142,50,0,LS.mantis,'Mistr klidu a jediné rány. Šerpu dostal od učitele, kterého nikdy neporazil.','Bojový'],
 ['Kronomantis','B','D',[86, 124, 92, 72, 104],0,215,25,0,LS.mantis,'Z kudlanky se stal drak. Čepelemi prý rozřízne i minutu na dvě půlky.','Dračí'],
 ['Cosmite','O','H',[56, 44, 56, 64, 56],[30,76],90,45,3,LS.cosmo,'Vajíčko, které spadlo z hvězd. Uvnitř se tiše otáčí maličká planeta.','Vesmírný',1],
 ['Stellarius','O','H',[76, 68, 74, 98, 84],[60,77],180,25,3,LS.cosmo,'Tančí na vlastní oběžné dráze. Každý jeho krok je nové souhvězdí.','Hvězdný',1],
 ['Astronova','O','H',[102, 92, 98, 138, 102],0,300,5,3,LS.cosmo,'Křídla má ze dvou galaxií. Když jimi mávne, někde se rozsvítí slunce.','Galaktický',1],
 ['Chroni','T','S',[54, 50, 58, 60, 52],[30,79],90,45,2,LS.chrono,'Přesýpací hodiny, které se samy otáčejí. Nikdy nepřijdou pozdě.','Časový',1],
 ['Temporus','T','S',[74, 70, 76, 96, 80],[60,80],180,25,2,LS.chrono,'Duch ztracených hodin. Kdo se nudí, tomu nějakou vrátí.','Hodinový',1],
 ['Kronoverse','T','S',[104, 96, 104, 132, 96],0,300,5,2,LS.chrono,'Vládce času a prostoru. Jednou otočí hodinami a včerejšek je zase dnes.','Věčný',1],
 ['Shibble','N','',[55,55,52,50,66],0,72,90,2,LS.shiba,'Tvrdohlavé štěně s ocasem jako preclík. Když se mu nechce, lehne si a nikdo s ním nehne.','Štěněcí'],
 ['Shibloom','L','H',[88,72,78,104,84],0,190,45,0,LS.shjaro,'Kudy projde, tam rozkvete sakura. Na jaře se nechá hladit, jindy dělá, že tě nevidí.','Sakurový'],
 ['Shiblaze','F','C',[76,112,70,82,96],0,190,45,1,LS.shleto,'Ocas mu plane jako slunce. Posvátné lano nosí hrdě, i když ho ráno celé oslintal.','Sluneční'],
 ['Shiboulder','G','K',[96,106,118,56,56],0,190,45,2,LS.shpodzim,'Ocas mu zkameněl v amonit. Tvrdohlavější než on není ani skála, na které leží.','Kamenný'],
 ['Shiblizzard','I','O',[80,68,76,110,98],0,190,45,3,LS.shzima,'Ve sněhu ho poznáš jen podle šály z polární záře. Domů ho v zimě nedostaneš.','Polární'],
 ['Tayapup','H','N',[56,46,48,62,60],[18,87],75,60,0,LS.taya,'Nejhodnější štěně ze všech. Kvítek na obojku zvoní, kdykoliv se zasměje. Směje se pořád.','Kvítkový'],
 ['Tayaluna','H','O',[74,58,64,86,78],[36,88],155,45,0,LS.taya,'V paroží jí kvetou sakury a na boku nosí měsíc. Kudy projde, tam se lidem zdají hezké sny.','Měsíční'],
 ['Tayastella','H','O',[92,72,80,120,100],[50,92],235,30,0,LS.taya,'Chodí po obláčku, aby si nezamazala tlapky. Kdo se jí dotkne, celý den se usmívá.','Nebeský'],
 ['Kimipup','F','S',[52,70,40,48,62],[18,90],75,60,1,LS.kimi,'Vypadá nevinně. Od tlapek se jí ale kouří a ta pantofle byla ještě ráno celá.','Rošťácký'],
 ['Kimirage','F','S',[70,98,56,62,76],[36,91],155,45,1,LS.kimi,'Když se naštve, chytne jí ocas. Směje se u toho od ucha k uchu a hledá, co by kousla.','Zuřivý'],
 ['Kimifreak','F','S',[90,134,70,84,88],[50,93],235,30,1,LS.kimi,'V žilách jí teče láva. Korály má z vyhaslých sopek a každá její stopa ještě hodinu doutná.','Pekelný'],
 ['Tayanova','H','O',[118,84,108,158,126],0,320,3,0,LS.taya,'Postavila se na zadní a otevřela bránu ke hvězdám. Každý její ocas hlídá jednu sezónu.','Hvězdný',2],
 ['Kimigeddon','F','S',[116,162,98,118,108],0,320,3,1,LS.kimi,'Postavila se na zadní a nebe zčernalo. Kolem ní krouží žhavé balvany. A pořád chce podrbat.','Zkázonosný',2]];
const SP=SPD.map((d,i)=>({id:i,n:d[0],t:d[2]?[d[1],d[2]]:[d[1]],b:{hp:d[3][0],atk:d[3][1],def:d[3][2],mag:d[3][3],spd:d[3][4]},ev:d[4]||null,xp:d[5],cr:d[6],s:d[7],ls:d[8],d:d[9],k:d[10],lg:d[11]||0}));
const ID={};SP.forEach(s=>ID[s.n]=s.id);
// evoluce kamenem (větvená jako u Eevee): předmět -> podoba
const KST=['k_jaro','k_leto','k_podzim','k_zima'];SP[ID.Shibble].sv={k_jaro:ID.Shibloom,k_leto:ID.Shiblaze,k_podzim:ID.Shiboulder,k_zima:ID.Shiblizzard};
const SHIB=id=>id>=ID.Shibble&&id<=ID.Kimigeddon,TAY=id=>id>=ID.Tayapup&&id<=ID.Tayastella||id==ID.Tayanova,KIM=id=>id>=ID.Kimipup&&id<=ID.Kimifreak||id==ID.Kimigeddon,FEMI=id=>TAY(id)||KIM(id);
// ženský rod: „Taya se vyvinul“ -> „vyvinula“
const femV=v=>/(^|[^a-z])(na|při|vy|za)?šel$/.test(v)?v.replace('šel','šla'):v+'a',femAll=s=>s.replace(/[\p{L}]+?(?:al|il|el|ěl|ul|yl|hl|ál|ítl|ízl)(?=[\s.,!?]|$)/gu,femV).replace(/ mu /g,' jí '),femT=t=>/Taya|Kimi/.test(t)?t.replace(/((?:Taya(?:pup|luna|stella|nova)?|Kimi(?:pup|rage|freak|geddon)?)(?: \([^)]*\))?(?: (?:se|si|ti|tě|to|už|teď|něco|na|nám|radostně|spokojeně|cestou))*) ([\p{L}]+l)(?=[\s.,!?])/gu,(_,a,v)=>a+' '+femV(v)):t;const evoFrom=b=>SP.find(s=>(s.ev&&s.ev[1]==b)||(s.sv&&Object.values(s.sv).includes(b)));
const ITEMS={
ball:{n:'Milball',d:'Základní míček na chytání Milmonů.',p:100,ball:1,k:0},super:{n:'Superball',d:'Chytá o polovinu líp než Milball.',p:300,ball:1.6,k:1},uball:{n:'Ultraball',d:'Chytá víc než dvakrát líp než Milball.',p:700,ball:2.3,k:3},season:{n:'Sezónní ball',d:'Třikrát účinnější na druhy, které jsou právě v sezóně.',p:350,ball:1,k:2},cball:{n:'Hlubinný ball',d:'Třikrát účinnější v jeskyni a na Milmony chycené na udici.',p:400,ball:1,k:5},royal:{n:'Královský ball',d:'Vzácný míček. Chytí skoro každého, i legendu.',p:0,ball:6,k:4},
potion:{n:'Lektvar',d:'Doplní 25 HP.',p:120,hp:25},hyper:{n:'Velký lektvar',d:'Doplní 80 HP.',p:380,hp:80},maxp:{n:'Plný lektvar',d:'Doplní všechna HP a vyléčí potíže.',p:1100,hp:999,cure2:1},bobule:{n:'Bobule',d:'Doplní 30 HP a zvedne pouto. Trhá se z keřů, chutná každému parťákovi.',p:0,hp:30,bo:6},cure:{n:'Bylinka',d:'Vyléčí spánek, popálení, paralýzu i otravu.',p:150,cure:1},revive:{n:'Oživovač',d:'Probere omdlelého Milmona s polovinou HP.',p:500,rev:1},ether:{n:'Éter',d:'Doplní PP všech útoků jednoho Milmona.',p:450,pp:1},
xatk:{n:'Tonik síly',d:'V souboji prudce zvedne útok a magii.',p:350,bst:['atk','mag']},xdef:{n:'Tonik obrany',d:'V souboji prudce zvedne obranu.',p:300,bst:['def']},xspd:{n:'Tonik rychlosti',d:'V souboji prudce zvedne rychlost.',p:300,bst:['spd']},
zub:{n:'Dračí zub',d:'Drží Milmon: častější kritické zásahy.',p:2400,held:1},satek:{n:'Pevný šátek',d:'Drží Milmon: s plným zdravím ustojí i smrtící ránu.',p:2800,held:1},vejce:{n:'Vejce štěstí',d:'Drží Milmon: o polovinu víc zkušeností.',p:3200,held:1},amulet:{n:'Amulet živlů',d:'Drží Milmon: útoky vlastního typu jsou o 15 % silnější.',p:2600,held:1},plast:{n:'Medový plást',d:'Drží Milmon: každé kolo se trochu uzdraví.',p:2200,held:1},boty:{n:'Křídlaté boty',d:'Drží Milmon: v souboji je o čtvrtinu rychlejší.',p:2200,held:1},
candy:{n:'Bonbon síly',d:'Zvedne level o 1.',p:60,lv:1},star:{n:'Hvězdný bonbon',d:'Zvedne Milmona rovnou na level příští evoluce a naučí ho nejlepší útoky.',p:3000,star:1},k_jaro:{n:'Jarní šutr',d:'Kámen, na kterém kvete sakura. Některé Milmony hned promění.',p:2500,evo:0},k_leto:{n:'Letní šutr',d:'Kámen, ve kterém hoří slunce. Některé Milmony hned promění.',p:2500,evo:1},k_podzim:{n:'Podzimní šutr',d:'Omšelý kámen s javorovým listem. Některé Milmony hned promění.',p:2500,evo:2},k_zima:{n:'Zimní šutr',d:'Kámen porostlý ledem, který netaje. Některé Milmony hned promění.',p:2500,evo:3},repel:{n:'Odpuzovač',d:'150 kroků na tebe nevyskočí žádný divoký Milmon.',p:250,use:'repel'},rope:{n:'Únikové lano',d:'Vytáhne tě z jeskyně nebo chrámu zpátky ven.',p:300,use:'rope'},rod:{n:'Udice',d:'Postav se k vodě a zmáčkni A. Až zabere, rychle zase A!',p:0,key:1},perla:{n:'Perla Rozálie',d:'Patří babičce Rozálii z Perlova.',p:0,key:1}};
const POCK=[['Míčky',k=>ITEMS[k].ball],['Léky',k=>ITEMS[k].hp||ITEMS[k].cure||ITEMS[k].rev||ITEMS[k].pp],['Souboj',k=>ITEMS[k].bst],['Nošené',k=>ITEMS[k].held],['Různé',k=>!(ITEMS[k].ball||ITEMS[k].hp||ITEMS[k].cure||ITEMS[k].rev||ITEMS[k].pp||ITEMS[k].bst||ITEMS[k].held)]];
const STN={psn:['JED','#a850b8'],slp:['SPÁ','#8890a8'],brn:['POP','#e86838'],par:['PAR','#d8a820']};
