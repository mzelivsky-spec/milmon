"""7.1: data patnácti evolucí šutrem do g71"""
import re
D='g71/'
s=open(D+'data.js').read()
NM=""" kvetvej:['Květový vějíř','L',80,100,12,'s',{heal:.25}],jarprulet:['Jarní průlet','A',110,90,6,'s',{fl:.15}],fazmes:['Fáze měsíce','O',26,95,12,'s',{multi:1}],mespero:['Měsíční pera','A',85,95,10,'s',{foe:'spd',by:-1,ch:.3}],
 slunroh:['Sluneční roh','B',95,95,10,'p',{crit:1}],seminka:['Palba semínek','L',26,95,14,'p',{multi:1}],mrakkap:['Mrak na krku','E',95,95,8,'s',{st:'par',ch:.2}],bourust:['Bouřkové uštknutí','E',80,100,12,'p',{st:'par',ch:.2}],
 zkrat:['Zkrat ocasem','E',75,100,14,'p',{st:'par',ch:.2}],salva:['Toustová salva','F',28,95,12,'p',{multi:1}],kosik:['Košík na hlavu','N',70,100,15,'p',{fl:.2}],vetprou:['Větrný proud','A',95,95,8,'s',{foe:'spd',by:-1,ch:.25}],
 krysmec:['Krystalový meč','K',95,95,10,'p',{crit:1}],stitodr:['Křišťálový štít','K',0,0,10,'x',{self:['def','mag'],by:1}],geoda:['Výbuch geody','G',95,95,8,'p',{foe:'def',by:-1,ch:.3}],jazyk:['Olíznutí','N',60,100,18,'p',{st:'par',ch:.25}],
 slozen:['Složit a uklidit','M',80,100,12,'s',{foe:'atk',by:-1,ch:.3}],papkrid:['Papírová křídla','A',90,95,10,'p',{crit:1}],kvetplam:['Hořící květ','F',95,95,8,'s',{st:'brn',ch:.3}],pozobj:['Pozdní objetí','L',85,95,12,'p',{drain:.3}],
 pirueta:['Růžová pirueta','L',90,100,10,'s',{foe:'mag',by:-1,ch:.25}],trnvalc:['Trnový valčík','H',90,95,8,'s',{heal:.25}],klepeto:['Klepetem o stůl','W',85,95,12,'p',{crit:1}],majak:['Maják do očí','H',80,100,12,'s',{foe:'atk',by:-1,ch:.4}],
 trojzub:['Ledový trojzubec','I',85,95,12,'p',{crit:1}],pytel:['Pytlem po hlavě','C',90,95,10,'p',{fl:.25}],dvojmura:['Strašidlo za strašidlem','S',95,95,8,'s',{st:'slp',ch:.2}],stinruka:['Ruce ze stínu','S',70,100,14,'p',{foe:'def',by:-1,ch:.3}],
 pulhod:['Půlnoční hod','T',30,95,12,'p',{multi:1}],cepice:['Čepice přes oči','S',70,100,14,'p',{foe:'atk',by:-1,ch:.3}],
"""
a="const MV={\n"; assert s.count(a)==1 and 'kvetvej' not in s
for k in re.findall(r"(?:^|,|\s)(\w+):\['",NM): assert not re.search(r"\b"+k+r":\['",s),k
s=s.replace(a,a+NM)
LS="""const LS={pavobl:'poryv trn 7rychly 11vysati 16zotav 22kvetvej 28kridlo 34sakura 42vichr 48jarprulet',eclip:'poryv hypno 7zablesk 11noclet 16zotav 22fazmes 28mespero 34temna 42vichr 48zatmeni',helian:'naraz osvih 7trn 12seminka 18hryz 24rust 30slunroh 36kvet 43slunkolo 50slunpap',nimbasp:'skrab vrceni 7vyboj 12kousnuti 18bourust 24nabiti 30drap 36mrakkap 43hrom 50bleskoule',
 toaster:'naraz stek 7jiskra 11kousnuti 16zoomies 22zkrat 28salva 34ocel 42hrom 48toustv',mantal:'naraz bublina 7poryv 11osvih 16zotav 22kosik 28vodni 34vetprou 42priboj 48tornado',crystib:'drap ozubi 7zablesk 11rychly 16stitodr 22srpy 28ocel 34krysmec 42temna 48msek',krystr:'naraz vrceni 7blato 11jazyk 16pancir 22kousnuti 28geoda 34poklad 42zemetres 48zlomsv',
 origrus:'poryv mysl 7papir 11skladani 16zotav 22slozen 28jerabi 34papkrid 42psych 48vichr',cactor:'naraz trn 7jiskra 11jehlici 16rust 22pozobj 28kolo 34kvetplam 42slunpap 48vyhen',baller:'osvih trn 7vysati 11zablesk 16zotav 22pirueta 28sakura 34trnvalc 42svato 48kvet',pharoc:'naraz bublina 7osvih 11vodni 16pancir 22klepeto 28majak 34drtiv 42priboj 48virvoda',
 yetik:'snehkoule vrceni 7ledh 11uder 16zotav 22trojzub 28pytel 34drtiv 42vanice 48krystbou',shroud:'hypno skrab 7mlzskok 11drap 16posmech 22stinruka 28temna 34dvojmura 42psych 48nejhlub',midnic:'naraz tik 7mysl 11kostky 16hypno 22cepice 28pisek 34pulhod 42temna 48konec',
 capvod:"""
a="const LS={capvod:"; assert s.count(a)==1; s=s.replace(a,LS)
SPD=""",
 ['Pavobloom','A','L',[84,80,72,100,102],0,192,45,0,LS.pavobl,'Rozkvetl uprostřed letu a od té doby nestíhá zametat. Jaro začíná tam, kde si zrovna sedne.','Kvetoucí'],
 ['Eclipavo','A','S',[80,84,70,106,102],0,192,45,3,LS.eclip,'Na ocase má úplněk i se všemi fázemi. Kalendář nepotřebuje, stačí mu otočit hlavu.','Zatmělý'],
 ['Helianthorn','L','B',[92,118,104,70,80],0,200,45,1,LS.helian,'Celý den se otáčí za sluncem. V poledne stojí rovně, večer ho bolí za krkem.','Slunečnicový'],
 ['Nimbasp','E','S',[84,104,78,112,98],0,204,45,1,LS.nimbasp,'Místo kápě nosí bouřkový mrak. Když syčí, zalezou psi pod postel. Když mlčí, zalezou i páníčci.','Bouřkový'],
 ['Toasterrier','K','E',[78,102,86,70,108],0,192,45,null,LS.toaster,'Hodný pes, jen mu ráno ze hřbetu vyskakuje snídaně. Aportuje všechno, nejradši příbory.','Vypečený'],
 ['Mantaloon','A','W',[102,72,76,92,96],0,192,45,0,LS.mantal,'Sešitý ze starého balonu a spousty trpělivosti. V košíku vozí svačinu, jednou i něčí babičku.','Vznášivý'],
 ['Crystalibur','K','S',[76,120,96,78,80],0,194,45,null,LS.crystib,'Léta čekal, kdo vytáhne meč ze skály. Pak ho to přestalo bavit a vytáhl si ho sám.','Křišťálový'],
 ['Krystruhl','G','M',[100,104,112,66,54],0,192,45,3,LS.krystr,'Truhla plná krystalů, kterou nikdo nevykradl. Zato ona vykradla spoustu lidí. Většinou o boty.','Krystalový'],
 ['Origrus','A','M',[78,72,68,108,114],0,192,45,0,LS.origrus,'Tisíckrát přeložený jeřáb, který plní přání. Uvnitř má pořád napsáno, že ve středu byl guláš.','Skládaný'],
 ['Cactorch','L','F',[86,112,88,82,74],0,192,45,1,LS.cactor,'Dřív nabízel objetí všem a nikdo nechtěl. Teď už se neptá.','Rozpálený'],
 ['Ballerosa','L','H',[78,76,70,110,104],0,192,45,0,LS.baller,'Z dortíku vyrostla růže a z růže tanečnice. Piruetu zvládne i v trní. Hlavně v trní.','Taneční'],
 ['Pharocrab','W','H',[98,92,110,84,50],0,190,45,1,LS.pharoc,'Maják si nosí na zádech, takže přístav je vždycky tam, kde se rozhodne zaparkovat.','Přístavní'],
 ['Yetiklaus','I','C',[110,114,88,76,56],0,194,45,3,LS.yetik,'Dárky nerozdává, on si pro ně chodí. Čepici prý dostal. Nikdo se radši neptal od koho.','Zasněžený'],
 ['Shroudmare','S','M',[78,80,66,118,100],0,194,45,2,LS.shroud,'Strašidlo, které má svoje vlastní strašidlo. To vzadu mu hlídá záda a zhasíná.','Přízračný'],
 ['Midnice','T','S',[80,84,82,96,98],0,192,45,null,LS.midnic,'O půlnoci se hodí sám sebou a ráno tvrdí, že padla šestka. Nikdo to neviděl, všichni spali.','Půlnoční']];
const SP=SPD.map("""
a="'Měsíční']];\nconst SP=SPD.map("; assert s.count(a)==1; s=s.replace(a,"'Měsíční']"+SPD)
a="SP[ID.Nebulap].sv={k_mesic:ID.Lunapir};"; assert s.count(a)==1
s=s.replace(a,a+"\nfor(const[z,k,na]of[['Plumfinch','k_jaro','Pavobloom'],['Plumfinch','k_mesic','Eclipavo'],['Thornbeetle','k_leto','Helianthorn'],['Voltasp','k_boure','Nimbasp'],['Toastik','k_boure','Toasterrier'],['Balloonie','k_vitr','Mantaloon'],['Daggit','k_krystal','Crystalibur'],['Truhlin','k_krystal','Krystruhl'],['Foldle','k_vitr','Origrus'],['Cactini','k_leto','Cactorch'],['Muffink','k_jaro','Ballerosa'],['Beamlet','k_more','Pharocrab'],['Flurriball','k_zima','Yetiklaus'],['Sheetle','k_mesic','Shroudmare'],['Rollin','k_mesic','Midnice']])(SP[ID[z]].sv=SP[ID[z]].sv||{})[k]=ID[na];")
a="p:2800,evo:6},"; assert s.count(a)==1
s=s.replace(a,a+"k_boure:{n:'Bouřkový šutr',d:'Brní v prstech a doma od něj blikají světla. Některé Milmony hned promění.',p:2800,evo:5},k_krystal:{n:'Krystalový šutr',d:'Roste. Pomalu, ale roste. Peněženka s ním je každý rok těsnější. Některé Milmony hned promění.',p:2800,evo:7},k_vitr:{n:'Větrný šutr',d:'Lehčí než vypadá. Když ho pustíš, chvíli si to rozmýšlí. Některé Milmony hned promění.',p:2800,evo:8},")
a="FEMG=id=>FEMI(id)||id==154"; assert s.count(a)==1; s=s.replace(a,"FEMG=id=>FEMI(id)||id==261||id==154")
s=s.replace("Moirachne|Ostarares|Barča/","Moirachne|Ostarares|Ballerosa|Barča/").replace("Moirachne|Ostarares|Barča)(?:","Moirachne|Ostarares|Ballerosa|Barča)(?:")
open(D+'data.js','w').write(s)
f=open(D+'facts.js').read(); a="'Souhvězdí na boku mu zůstalo po malém Nebulapovi. Kdo ho zná, pozná ho i ve tmě.'];"; assert f.count(a)==1
F=['Alergici ho poznají i se zavřenýma očima. Hlavně se zavřenýma očima.','Když složí ocas, je nov. Námořníci mu za to píšou naštvané dopisy.','Na krovkách nosí okvětní lístky. Má mě rád, nemá mě rád hraje radši o samotě.','Předpověď počasí umí na den dopředu. On ji totiž dělá.','Drobky vysypává na záhon. Ptáci mu říkají pane.','Klaustrofobii nemá, výšek se nebojí. Jen jehelníčky obchází obloukem.','Přilbu nenosí. Prý by mu zničila účes z plamenů.','Jazyk má dlouhý metr dvacet. Zbytek mu do truhly nevlezl.','V dešti nelétá. Jednou to zkusil a tři dny schnul na šňůře.','Šálu mu upletla babička. Je z vlny, takže hoří jako první.','Na špičkách chodí i pro rohlíky. Trny si před prodavačkou sklápí.','Žárovku mění jednou za deset let. Pokaždé u toho spadne ze žebříku.','Mrkev si dal na nos sám. Prý aby nevypadal tak přísně. Nepomohlo.','Spí se zhasnutým světlem. To jeho strašidlo potřebuje lampičku.','Sedmičku na něm nikdo nenašel, ale tvrdí, že tam je. Vespod.']
f=f.replace(a,a[:-2]+",\n"+",\n".join("'"+x+"'" for x in F)+"];"); open(D+'facts.js','w').write(f)
# rodiny přes šutr: vejce, náhodné souboje a nejnižší level
m=open(D+'mega.js').read()
a="while((p=SPR.find(s=>s.ev&&s.ev[1]==id)))id=p.id;return id;}"; assert m.count(a)==1; m=m.replace(a,"while((p=evoFrom(id)))id=p.id;return id;}")
a="if((MINL[s.ev[1]]||1)<v){MINL[s.ev[1]]=v;z=1;}}}}return MINL[id]||1;}"; assert m.count(a)==1; m=m.replace(a,"if((MINL[s.ev[1]]||1)<v){MINL[s.ev[1]]=v;z=1;}}}for(const s of SPR)if(s.sv)for(const v of Object.values(s.sv))MINL[v]=Math.max(MINL[v]||1,24);}return MINL[id]||1;}")
a="for(let p;lv<minLv(id)&&(p=SPR.find(s=>s.ev&&s.ev[1]==id));)id=p.id;return id;}"; assert m.count(a)==1; m=m.replace(a,"for(let p;lv<minLv(id)&&(p=evoFrom(id));)id=p.id;return id;}")
open(D+'mega.js','w').write(m)
x=open(D+'extras.js').read(); a="...(t=='w1'||t=='w3'?['k_more']:[]),...(t=='w2'||t=='w3'?['k_mesic']:[])"; assert x.count(a)==1; x=x.replace(a,"...(t=='w1'||t=='w3'?['k_more','k_vitr']:[]),...(t=='w2'||t=='w3'?['k_mesic','k_krystal']:[]),...(t=='w1'||t=='w2'||t=='w3'?['k_boure']:[])"); open(D+'extras.js','w').write(x)
i=open(D+'isles.js').read(); a="['k_mesic',7,1],"; assert i.count(a)==1; i=i.replace(a,a+"['k_boure',7,1],['k_krystal',7,1],['k_vitr',7,1],"); open(D+'isles.js','w').write(i)
p=open(D+'plus.js').read(); print(re.findall(r"VER='[^']+'",p))
