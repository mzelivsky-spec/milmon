"""7.9: dvanáct čtvrtých podob (gem79.py) do složky hry. python3 uprav79.py g79"""
import re,sys,json
D=sys.argv[1]+'/'
s=open(D+'data.js').read(); assert 'Librivore' not in s
a="const MV={\n"; assert s.count(a)==1
s=s.replace(a,a+""" sezrkap:['Sežraná kapitola','M',90,95,10,'s',{drain:.3}],konpri:['Konec příběhu','S',130,90,5,'s',{god:2}],smichpl:['Smích a pláč','S',90,95,10,'s',{foe:'atk',by:-1,ch:.3}],derniera:['Derniéra','M',130,90,5,'s',{god:2}],
 delostup:['Dělová stupnice','K',29,95,12,'s',{multi:1}],fortiss:['Fortissimo','K',130,90,5,'s',{god:2}],utrzret:['Utržený řetěz','F',90,95,10,'p',{st:'brn',ch:.25}],nebudmed:['Nebuď medvěda','C',130,90,5,'p',{god:2}],
 dynecel:['Dýňové čelisti','S',85,95,10,'p',{drain:.3}],dozinky:['Dožínky','F',130,90,5,'s',{god:2}],zlatnuz:['Zlaté nůžky','B',90,95,10,'p',{crit:1}],poslcvak:['Poslední cvaknutí','O',130,90,5,'s',{god:2}],
 vterin:['Vteřinová ručička','T',90,95,10,'p',{foe:'spd',by:-1,ch:.3}],poslzrn:['Poslední zrnko','G',130,90,5,'s',{god:2}],raketsal:['Raketová salva','K',29,95,12,'p',{multi:1}],pretizeni:['Přetížení','E',130,90,5,'s',{god:2}],
 proklhrob:['Prokletí hrobky','S',85,95,10,'s',{foe:'def',by:-1,ch:.3}],sedmydiv:['Sedmý div','G',130,90,5,'p',{god:2}],dvojvrt:['Dvojitý vrták','W',90,95,10,'p',{foe:'def',by:-1,ch:.3}],zhlubin:['Z hlubin','S',130,90,5,'s',{god:2}],
 ledvrt:['Ledový vrták','I',90,95,10,'p',{crit:1}],dobaled:['Doba ledová','I',130,90,5,'p',{god:2}],hulkstisk:['Hůlkový stisk','C',90,95,10,'p',{foe:'spd',by:-1,ch:.3}],vlnamaki:['Vlna tsunamaki','W',130,90,5,'p',{god:2}],
""")
NEW=[ # z, na, level, seznam útoků třetí podoby, nový seznam, útoky
 ('Grimoirex','Librivore',55,'book','knihoz','sezrkap konpri'),('Personarch','Dramaturgon',55,'mask','drama','smichpl derniera'),('Orchestron','Cannoncerto',55,'dech','delo','delostup fortiss'),('Ursamaul','Ragnurs',55,'bear','ragn','utrzret nebudmed'),
 ('Harvesthorn','Hallowreap',55,'pump','hallow','dynecel dozinky'),('Moirachne','Atropachne',55,'nit','atrop','zlatnuz poslcvak'),('Kronoverse','Eschatron',72,'chrono','eschat','vterin poslzrn'),('Titanoid','Arsenoid',55,'robot','arsen','raketsal pretizeni'),
 ('Colossherd','Zigguron',55,'clay','ziggu','proklhrob sedmydiv'),('Abyssarch','Ammonarch',55,'ammon','ammarch','dvojvrt zhlubin'),('Blizzagon','Yetitan',55,'snow','yetit','ledvrt dobaled'),('Omakaiju','Tsunamaki',55,'sushi','tsuna','hulkstisk vlnamaki')]
a="for(const k in LS)LS[k]=LS[k].split(' ')"; assert s.count(a)==1
s=s.replace(a,''.join(f"LS.{n}=LS.{o}+' {l}{u.split()[0]} {l}{u.split()[1]}';" for _,_,l,o,n,u in NEW)+'\n'+a)
SPN=[['M','S',[102,104,104,166,116],2,'Nejdřív se začte do něj a pak si ho dá. Knihovna mu už průkaz neprodlouží.','Knihožravý'],
 ['S','M',[112,100,112,160,108],2,'Obří maska za ním hlídá, jestli se tleská. Kdo netleská, hraje příště hlavní roli.','Hlavní role'],
 ['K','A',[126,124,136,142,64],3,'Píšťaly se mu rozrostly na děla a klaviatura se naučila usmívat. Přídavek si nikdo nepřeje, a stejně ho dá.','Dělostřelecký'],
 ['C','F',[128,168,116,84,96],2,'Přetrhl řetěz, kterým ho chtěli uspat na zimu. Od té doby hoří a na zimu si netroufne ani zima.','Probuzený'],
 ['S','F',[114,138,100,146,94],2,'Kosa mu narostla do čtyř a dýně teď koušou samy. Na poli po něm zůstane čisto a trochu to křupe.','Dožínkový'],
 ['B','O',[110,130,112,144,96],2,'Nit osudu už nepřede, jen stříhá. Slibuje, že vezme jenom konečky.','Střihačský'],
 ['T','G',[116,112,120,144,100],2,'Přesýpací hodiny praskly a čas se z nich vysypal. Místo rukou má ručičky a chodí na vteřinu přesně.','Vysypaný'],
 ['K','E',[112,126,150,134,70],1,'Konečně ho někdo složil celého. Dva šroubky zbyly a on o nich nechce mluvit.','Složený'],
 ['G','S',[132,128,160,120,52],2,'Pyramida po čtyřech tisících letech vstala, protože ji bolela záda. Vstupenky platí jen tam.','Vzpřímený'],
 ['W','S',[126,136,138,126,66],3,'Ulitu nosí jako přilbu a z chapadel si stočil vrtáky. Mořské dno je po něm samá díra.','Hlubinný'],
 ['I','H',[136,152,126,104,74],3,'Kopí mu přimrzlo k ruce, tak ho přestal shánět. V druhé drží poslední kousek jara, zmrzlý na kost.','Doba ledová'],
 ['W','C',[134,160,126,92,80],'null','Je velký jako hora a hůlky má jako stromy. Pálivost wasabi měří na domy.','Přílivový']]
a="všichni spali.','Půlnoční'],"; i=s.index(a); j=s.index("]];",i)+1
XP=275
rows=''.join(f",\n ['{n[1]}','{p[0]}','{p[1]}',{json.dumps(p[2],separators=(',',':'))},0,{XP},15,{p[3]},LS.{n[4]},'{p[4]}','{p[5]}',2]" for n,p in zip(NEW,SPN))
assert all(sum(p[2])==592 for p in SPN); s=s[:j]+rows+s[j:]
for k,(z,_,l,*_r) in enumerate(NEW):
    i=s.index("['"+z+"',"); m=re.compile(r"(\],)0,").search(s,i); assert m.start()-i<70,z; s=s[:m.start()]+f"],[{l},{268+k}],"+s[m.end():]
a="FEMG=id=>FEMI(id)||id==261||"; assert s.count(a)==1; s=s.replace(a,a+"id==273||"); assert s.count("|Moirachne|")==2; s=s.replace("|Moirachne|","|Moirachne|Atropachne|")
open(D+'data.js','w').write(s)
f=open(D+'facts.js').read(); a="Čeká, kdyby něco.'];"; assert f.count(a)==1
F=['Kuchařky má nejradši. Říká, že jsou dvakrát lepší, protože se u nich dá číst i jíst.','Obří maska mu napovídá text. Občas mu schválně napoví z jiné hry.','Ladí ho kovář. Dirigent se bojí a řídí ho radši po telefonu.','V březnu se omlouvá celému lesu. V dubnu zapomene, za co.','Sousedům nechává za plotem dýně na polévku. Ty, co nekoušou.','Vlasy si sama nestříhá. Neumí si dozadu dosáhnout.',
 'Jednou přišel o vteřinu pozdě. Vrátil se a přišel o vteřinu dřív.','Návod k sestavení měl tři sta stran. Kočka si na něj lehla a dál se to dělalo od oka.','Uvnitř je pořád dusno. Mumie si nechávají na noc otevřené dveře.','Přítelkyni přinesl perlu. Vrtal ji sám, tak je z ní korálek.','Zmrzlinu si ohřívá. Jinak mu přijde teplá.','Prostírání nepoužívá. Jednou ho zkusil a byl to fotbalový trávník.']
f=f.replace(a,a[:-2]+''.join(",\n'"+x+"'" for x in F)+"];"); open(D+'facts.js','w').write(f)
b=open(D+'battle.js').read(); a="to==ID.Nocturnival||to==ID.Pentavolt"; assert b.count(a)==1; b=b.replace(a,"to>=266&&SP[to].lg==2"); open(D+'battle.js','w').write(b)
k=open(D+'filmy.js').read(); a="||id==ID.Pandemort||id==ID.Voltastrike)"; assert k.count(a)==1; k=k.replace(a,"||SPR[id].ev[1]>=266)"); open(D+'filmy.js','w').write(k)
h=open(D+'index.html').read(); a='<script src="ctvrte.js"></script>'; assert h.count(a)==1; h=h.replace(a,a+'<script src="ctvrte2.js"></script><script src="ctvrte3.js"></script>'); open(D+'index.html','w').write(h)
p=open(D+'plus.js').read(); p,n=re.subn(r"VER='7\.8'","VER='7.9'",p); assert n==1; open(D+'plus.js','w').write(p)
