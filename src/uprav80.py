"""8.0: šest čtvrtých podob (gem80.py) do složky hry. python3 uprav80.py g80 (podklad je g79)"""
import re,sys,json
D=sys.argv[1]+'/'
s=open(D+'data.js').read(); assert 'Cataclysmil' not in s
a="const MV={\n"; assert s.count(a)==1
s=s.replace(a,a+""" lavkrid:['Lávová křídla','F',90,95,10,'s',{st:'brn',ch:.25}],remdih:['Hořící řemdih','D',130,90,5,'p',{god:2}],muslpest:['Mušlový direkt','W',90,95,10,'p',{foe:'def',by:-1,ch:.3}],zlomvlna:['Zlomená vlna','W',130,90,5,'s',{god:2}],
 trndrap:['Trnité drápy','N',90,95,10,'p',{crit:1}],korles:['Koruna lesa','L',130,90,5,'p',{god:2}],ctyresa:['Čtyři esa','M',29,95,12,'s',{multi:1}],ctyrpotl:['Potlesk ve čtyřech','S',130,90,5,'s',{god:2}],
 zlathad:['Zlatí hadi','P',85,95,10,'p',{st:'psn',ch:.3}],pestdym:['Pěst z dýmu','A',130,90,5,'p',{god:2}],srpcep:['Srpové čepele','B',90,95,10,'p',{crit:1}],nococi:['Noc tisíce očí','M',130,90,5,'s',{god:2}],
""")
NEW=[('Volcanomil','Cataclysmil','LF','lavkrid remdih',99),('Tsunamil','Maelstromil','LW','muslpest zlomvlna',99),('Thornamil','Sylvamil','LL','trndrap korles',99),('Illusior','Phantasmagor','LS.iluze','ctyresa ctyrpotl',99),('Shishultan','Shishanshah','LS.shish','zlathad pestdym',99),('Mothessa','Lunathessa','LS.moth','srpcep nococi',99)]
SPN=[['F','D',[116,146,118,128,84],1,'Sopka, která se naučila létat. Na ocase má řemdih z jádra země a na přistání se radši ptá předem.','Pohromový'],
 ['W','D',[122,136,140,122,72],3,'Krunýř se mu rozlomil a přirostl k tlapám. Kdo si k němu přiloží ucho, uslyší moře. Kdo stojí blíž, ten ho i pocítí.','Mušlový'],
 ['L','N',[126,130,124,120,92],0,'Postavil se, aby viděl přes vlastní les. V koruně mu hnízdí tolik pěnkav, že ráno nemusí budit nikoho jiného.','Korunovaný'],
 ['L','M',[102,96,108,168,118],0,'Plášť mu obživl a má vlastní čtyři ruce. Tleskat si tak umí sám a dělá to po každém triku.','Arcikouzelný'],
 ['W','A',[132,118,122,144,76],1,'Král všech dýmů. Pěsti má z kouře, ale otisk po nich zůstává skutečný. Uhlíky už nepočítá.','Šáhanšáhský'],
 ['B','M',[106,128,104,144,110],0,'Ukradla kus měsíce a nosí ho na zádech. Když otevře oči na křídlech, noc se podívá zpátky.','Měsíční']]
a="for(const k in LS)LS[k]=LS[k].split(' ')"; i=s.index(a); j=s.index('\n',i)
s=s[:j+1]+''.join("LS.c80_%d=%s.concat([[55,'%s'],[55,'%s']]);"%(k,o,*u.split()) for k,(_,_,o,u,_) in enumerate(NEW))+'\n'+s[j+1:]
a="Pálivost wasabi měří na domy.','Přílivový',2]];"; assert s.count(a)==1
assert all(sum(p[2])==592 for p in SPN)
s=s.replace(a,a[:-2]+''.join(f",\n ['{n[1]}','{p[0]}','{p[1]}',{json.dumps(p[2],separators=(',',':'))},0,275,15,{p[3]},LS.c80_{k},'{p[4]}','{p[5]}',2]" for k,(n,p) in enumerate(zip(NEW,SPN)))+"];")
for k,(z,*_) in enumerate(NEW):
    i=s.index("['"+z+"',"); m=re.compile(r"(\],)0,").search(s,i); assert m.start()-i<70,z; s=s[:m.start()]+f"],[55,{280+k}],"+s[m.end():]
a="||id==273||"; assert s.count(a)==1; s=s.replace(a,a+"id==99||id==285||"); assert s.count("|Atropachne|")==2; s=s.replace("|Atropachne|","|Atropachne|Mothessa|Lunathessa|")
open(D+'data.js','w').write(s)
f=open(D+'facts.js').read(); a="a byl to fotbalový trávník.'];"; assert f.count(a)==1
F=['Horalové mu na zádech pořád pečou brambory. Teď už jsou ale hotové za vteřinu.','V pravé mušli bydlí krab. V levé taky, ale nebaví se spolu.','Na podzim opadá a stydí se. Do jara chodí jen v noci.','Karty s ním nikdo nehraje. Nejen že podvádí, ale ještě si podává sám sobě.','Suši k němu patří. Tsunamaki má u něj stálý účet a ještě nikdy ho nezaplatil.','Lampy nesnáší. Vždycky ji to k nim táhne a pokaždé je z toho trapas.']
f=f.replace(a,a[:-2]+''.join(",\n'"+x+"'" for x in F)+"];"); open(D+'facts.js','w').write(f)
h=open(D+'index.html').read(); a='<script src="ctvrte3.js"></script>'; assert h.count(a)==1; h=h.replace(a,a+'<script src="ctvrte4.js"></script><script src="ctvrte5.js"></script>'); open(D+'index.html','w').write(h)
p=open(D+'plus.js').read(); p,n=re.subn(r"VER='7\.9'","VER='8.0'",p); assert n==1; open(D+'plus.js','w').write(p)
