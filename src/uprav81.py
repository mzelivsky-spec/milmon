"""8.1: čtyři čtvrté podoby (gem81.py) a nový Sylvamil. python3 uprav81.py g81 (podklad je g80)"""
import re,sys,json
D=sys.argv[1]+'/'
s=open(D+'data.js').read(); assert 'Orlochron' not in s
a="const MV={\n"; assert s.count(a)==1
NM=dict(rafsek="['Ručičkový sek','K',90,95,10,'p',{crit:1}]",dvanuder="['Dvanáctý úder','K',130,90,5,'s',{god:2}]",kometvl="['Kometí vlečka','O',90,95,10,'s',{st:'brn',ch:.25}]",zhrouhv="['Zhroucená hvězda','O',130,90,5,'s',{god:2}]",
 faltone="['Falešný tón','A',90,95,10,'s',{foe:'def',by:-1,ch:.3}]",vykrik="['Výkřik','S',130,90,5,'s',{god:2}]",vejsalva="['Vaječná salva','N',29,95,12,'p',{multi:1}]",velpond="['Velikonoční pondělí','H',130,90,5,'p',{god:2}]")
for k in NM: assert not re.search(r'[\s,{]'+k+r":\['",s),k
s=s.replace(a,a+' '+',\n '.join(f'{k}:{v}' for k,v in NM.items())+',\n')
LV4=lambda k:70 if k==1 else 55  # Astronova je až od 60
NEW=[('Aethechron','Orlochron','LS.clock','rafsek dvanuder',53),('Astronova','Hypernova','LS.cosmo','kometvl zhrouhv',77),('Symphoniel','Requiel','LS.symf','faltone vykrik',168),('Ostarares','Ostaregina','LS.bunny','vejsalva velpond',238)]
SPN=[['K','H',[102,112,142,138,98],3,'Král všech orlojů. Každou celou se mu klaní i budíky. Čtyřma rukama stíhá všechno, kromě oběda.','Korunní'],
 ['O','H',[112,96,106,162,116],3,'Šest křídel, šest galaxií. Když jimi zamává, astronomové si musí koupit nové mapy.','Hvězdorodý'],
 ['S','A',[108,88,98,168,130],0,'Zpívala tak krásně, že jí to nikdo nevěřil. Teď už křičí. V první řadě zůstává vždycky volno.','Kvílivý'],
 ['N','H',[118,132,112,112,118],0,'Vejce konečně puklo. Co v něm bylo, neprozradila, jen si z něj nechala křídla.','Koledový']]
assert all(sum(p[2])==592 for p in SPN)
a="for(const k in LS)LS[k]=LS[k].split(' ')"; i=s.index(a); j=s.index('\n',i); j=s.index('\n',j+1) if s[j+1:j+7]=='LS.c80' else j
s=s[:j+1]+''.join("LS.c81_%d=%s.concat([[%d,'%s'],[%d,'%s']]);"%(k,o,LV4(k),u.split()[0],LV4(k),u.split()[1]) for k,(_,_,o,u,_) in enumerate(NEW))+'\n'+s[j+1:]
i=s.index("['Lunathessa',"); e=s.index("]];",i); assert e-i<400
s=s[:e+1]+''.join(f",\n ['{n[1]}','{p[0]}','{p[1]}',{json.dumps(p[2],separators=(',',':'))},0,280,15,{p[3]},LS.c81_{k},'{p[4]}','{p[5]}',2]" for k,(n,p) in enumerate(zip(NEW,SPN)))+s[e+1:]
for k,(z,*_) in enumerate(NEW):
    i=s.index("['"+z+"',"); m=re.compile(r"(\],)0,").search(s,i); assert m.start()-i<70,z; s=s[:m.start()]+f"],[{LV4(k)},{286+k}],"+s[m.end():]
a="||id==99||id==285||"; assert s.count(a)==1; s=s.replace(a,a+"id==77||id==287||id==288||id==289||"); assert s.count("|Lunathessa|")==2; s=s.replace("|Lunathessa|","|Lunathessa|Astronova|Hypernova|Requiel|Ostaregina|")
a='Postavil se, aby viděl přes vlastní les.'; assert s.count(a)==1; s=s.replace(a,'Narostl mu trup, aby viděl přes vlastní les.')
open(D+'data.js','w').write(s)
f=open(D+'facts.js').read(); a="a pokaždé je z toho trapas.'];"; assert f.count(a)==1
F=['Na letní čas nadává nejvíc ze všech. Dvakrát do roka ho z toho bolí celý ciferník.','Dalekohled ji nemá rád. Kdo se do něj podívá zblízka, vidí jen její oko.','Kašlat na jejím koncertě se nevyplácí. Šustit bonbonem taky ne.','Na Velikonoční pondělí chodí na pomlázku ona. Všichni sousedé jsou ten den náhodou na chatě.']
f=f.replace(a,a[:-2]+''.join(",\n'"+x+"'" for x in F)+"];"); open(D+'facts.js','w').write(f)
h=open(D+'index.html').read(); a='<script src="ctvrte5.js"></script>'; assert h.count(a)==1; h=h.replace(a,a+'<script src="ctvrte6.js"></script><script src="ctvrte7.js"></script>'); open(D+'index.html','w').write(h)
p=open(D+'plus.js').read(); p,n=re.subn(r"VER='8\.0'","VER='8.1'",p); assert n==1; open(D+'plus.js','w').write(p)
