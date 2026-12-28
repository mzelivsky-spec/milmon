"""7.8: Nocturnival (z Pandemorta) a Pentavolt (z Voltastrika) do složky hry. python3 uprav78.py g78"""
import re,sys
D=sys.argv[1]+'/'
s=open(D+'data.js').read(); assert 'Nocturnival' not in s
a="const MV={\n"; assert s.count(a)==1
s=s.replace(a,a+""" zvonpul:['Půlnoční zvon','T',85,95,10,'s',{foe:'spd',by:-1,ch:.3}],posluc:['Poslední lucerna','S',130,90,5,'p',{god:2}],cervmod:['Červená, modrá','C',32,95,10,'p',{multi:1}],patapest:['Pátá pěst','E',130,90,5,'p',{god:2}],
""")
a="for(const k in LS)LS[k]=LS[k].split(' ')"; assert s.count(a)==1
s=s.replace(a,"LS.nocni=LS.ghost+' 55zvonpul 55posluc';LS.paty=LS.rohov+' 55cervmod 55patapest';\n"+a)
a="'Všichni spali'"; a="všichni spali.','Půlnoční']];"; assert s.count(a)==1
s=s.replace(a,a[:-2]+""",
 ['Nocturnival','S','T',[104,142,98,136,112],0,270,15,2,LS.nocni,'Půlnoční průvod teď vozí rovnou na ocase. Kdo jde poslední, zhasíná. Zatím se nikdo nevrátil, aby řekl, jaké to bylo.','Půlnoční',2],
 ['Pentavolt','E','C',[118,162,112,92,108],0,270,15,1,LS.paty,'Narostla mu pátá ruka. Čtyřmi boxuje a v páté drží tréninkový plán. Den nohou v něm chybí.','Pětiruký',2]];""")
# evoluce na levelu 55
for z,st,k in(("Pandemort","[82, 102, 76, 118, 92],0,","[55,266]"),("Voltastrike","[108,144,104,86,92],0,","[55,267]")):
    i=s.index("['"+z+"'"); j=s.index(st,i); assert j-i<60; s=s[:j]+st[:-2]+k+','+s[j+len(st):]
open(D+'data.js','w').write(s)
f=open(D+'facts.js').read(); a="'Sedmičku na něm nikdo nenašel, ale tvrdí, že tam je. Vespod.'];"; assert f.count(a)==1
f=f.replace(a,a[:-2]+",\n'Podávat mu ruku se nedoporučuje. Zkusil to jeden holič a odešel sám ostříhaný.',\n'Rukavice kupuje po párech, takže doma leží jedna navíc. Čeká, kdyby něco.'];"); open(D+'facts.js','w').write(f)
b=open(D+'battle.js').read(); a="if(sea!=null){const nw="; assert b.count(a)==1; b=b.replace(a,"if(sea!=null||to==ID.Nocturnival||to==ID.Pentavolt){const nw="); open(D+'battle.js','w').write(b)
k=open(D+'filmy.js').read(); a="finalF=id=>!SPR[id].ev&&"; assert k.count(a)==1; k=k.replace(a,"finalF=id=>(!SPR[id].ev||id==ID.Pandemort||id==ID.Voltastrike)&&"); open(D+'filmy.js','w').write(k)
h=open(D+'index.html').read(); a='<script src="ostrov.js"></script>'; assert h.count(a)==1; h=h.replace(a,'<script src="ctvrte.js"></script>'+a); open(D+'index.html','w').write(h)
p=open(D+'plus.js').read(); p,n=re.subn(r"VER='7\.7'","VER='7.8'",p); assert n==1; open(D+'plus.js','w').write(p)
