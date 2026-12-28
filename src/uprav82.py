"""8.2: čtvrté podoby Amethyraxe a Magmatitana (gem82.py). python3 uprav82.py g82 (podklad je g81)"""
import re,sys,json
D=sys.argv[1]+'/'
s=open(D+'data.js').read(); assert 'Iridorax' not in s
a="const MV={\n"; assert s.count(a)==1
NM=dict(krsavle="['Křišťálové šavle','G',90,95,10,'p',{crit:1}]",lomsvet="['Lom světla','H',130,90,5,'s',{god:2}]",lavpesti="['Lávové pěsti','F',90,95,10,'p',{st:'brn',ch:.25}]",srdhory="['Srdce hory','G',130,90,5,'p',{god:2}]")
for k in NM: assert not re.search(r'[\s,{]'+k+r":\['",s),k
s=s.replace(a,a+' '+',\n '.join(f'{k}:{v}' for k,v in NM.items())+',\n')
NEW=[('Amethyrax','Iridorax','LG','krsavle lomsvet',29),('Magmatitan','Pyroclastor','LS.volc','lavpesti srdhory',123)]
SPN=[['G','H',[112,142,148,112,78],2,'Konečně se postavil a zjistil, že má místo rukou šavle. Drbání na zádech od té doby radši vynechává.','Čepelový'],
 ['F','G',[126,158,132,112,64],1,'Poprvé v životě se pořádně narovnal. Ruplo mu v zádech tak, že to v rádiu hlásili jako zemětřesení.','Vzpřímený']]
assert all(sum(p[2])==592 for p in SPN)
a="LS.c81_0="; i=s.index(a); j=s.index('\n',i)
s=s[:j+1]+''.join("LS.c82_%d=%s.concat([[55,'%s'],[55,'%s']]);"%(k,o,*u.split()) for k,(_,_,o,u,_) in enumerate(NEW))+'\n'+s[j+1:]
i=s.index("['Ostaregina',"); e=s.index("]];",i); assert e-i<400
s=s[:e+1]+''.join(f",\n ['{n[1]}','{p[0]}','{p[1]}',{json.dumps(p[2],separators=(',',':'))},0,280,15,{p[3]},LS.c82_{k},'{p[4]}','{p[5]}',2]" for k,(n,p) in enumerate(zip(NEW,SPN)))+s[e+1:]
for k,(z,*_) in enumerate(NEW):
    i=s.index("['"+z+"',"); m=re.compile(r"(\],)0,").search(s,i); assert m.start()-i<70,z; s=s[:m.start()]+f"],[55,{290+k}],"+s[m.end():]
open(D+'data.js','w').write(s)
f=open(D+'facts.js').read(); a="Všichni sousedé jsou ten den náhodou na chatě.'];"; assert f.count(a)==1
F=['Chleba krájí na jeden tah. I s prkýnkem, stolem a kouskem podlahy.','Ruku mu nikdo nepodává. Kdo to jednou zkusil, píše od té doby levou.']
f=f.replace(a,a[:-2]+''.join(",\n'"+x+"'" for x in F)+"];"); open(D+'facts.js','w').write(f)
h=open(D+'index.html').read(); a='<script src="ctvrte7.js"></script>'; assert h.count(a)==1; h=h.replace(a,a+'<script src="ctvrte8.js"></script>'); open(D+'index.html','w').write(h)
p=open(D+'plus.js').read(); p,n=re.subn(r"VER='8\.1'","VER='8.2'",p); assert n==1; open(D+'plus.js','w').write(p)
