"""8.5: hudba pro každé místo a méně vtipů o výslovnosti. Pouští se na čistou kopii g84 (post85.sh)."""
import shutil,sys,os
sys.path.insert(0,'src'); from audio85 import uprav
G='g85/'
def up(f,L):
    s=open(G+f).read()
    for a,b,*n in L:
        n=n[0] if n else 1
        assert s.count(a)==n,(f,s.count(a),a[:90]); s=s.replace(a,b)
    open(G+f,'w').write(s)
s=open(G+'audio.js').read(); open(G+'audio.js','w').write(uprav(s))
shutil.copy('src/hudba.js',G+'hudba.js')
up('plus.js',[("const VER='8.4'","const VER='8.5'")])
up('index.html',[('<script src="mistnosti3d.js"></script>','<script src="mistnosti3d.js"></script><script src="hudba.js"></script>')])
up('battle.js',[("AU.play(o.song||(o.boss?'boss':'battle'))","AU.play(hudBoj(o))")])
up('spolu.js',[("AU.play('battle')","AU.play(hudBoj())")])
up('dvojka.js',[("AU.play('boss')","AU.play('legenda')"),
 ("Kdo nám to vlezl do snu, zmude jeden přerostlá?! …No co. Víš, jak to myslím.","Kdo nám to vlezl do snu? A proč je to větší než můj dům?"),
 ("Nadechuje se! Klyj se! …Kryj. KRYJ! To je jedno, prostě uhni!","Nadechuje se! Kryj se! Já už se kryju. Za tebou!"),
 ("A máš to, ty zmude veliká!","A máš to, ty horo rozespalá!"),
 ("Řekni třikrát rychle: prastarý obr s trnitou přilbou. …Nic? Tak jdem na to.","Tak jo. Ty ho zabav a já zatím vymyslím, co budeme dělat."),
 ("Nadechuje se! Kryj se! A jestli ti nejde R, stačí zalehnout!","Nadechuje se! Kryj se! A schovej i Kimi, ta se sama krýt nebude!"),
 ("Vyhráli jsme! Teď řekni: porazili jsme prastarého obra. Pomalu. Máme čas.","Vyhráli jsme! Zapiš to do rodinné kroniky. Plzeň piš tučně.")])
# DomiDick: z osmnácti vtipů o písmenu R zůstaly dva, a jen v Milanově hře
up('bratranci.js',[("AU.play('center')","AU.play('pokoj')"),
 ("Že nevyslovím R? Vyslovím. Jen mu občas dávám volno.","Prý moc mluvím. Já nemluvím, já vyplňuju ticho."),
 ("Teď řeknu: třicet tři stříbrných stříkaček. …Řekl jsem, že to řeknu. Neřekl jsem kdy.","Naučil jsem Kimi dát pac. Ona naučila mě dát večeři. Kdo tu koho cvičí?"),
 ("A mně se směješ kvůli jednomu písmenku!","Měl bych na vás mít slovník."),
 ("Řekni: rybí rýžová rolka. …Já vím. Právě proto se ptám.","Tvoje suši má tvar, pro který matematika ještě nemá jméno."),
 ("Když mi chceš nadávat, piš mi to. Písemně ti R jde skvěle.","Dneska jsi ještě nic nezaplatil. Je ti dobře? Nemám někomu zavolat?"),
 ("Řekl jsi mi zmude. Mám to na tričku. Nosím ho s hrdostí.","Kimi na mě kouká, jako bych jí něco dlužil. Dlužím. Dva pamlsky a omluvu."),
 ("Trénuju R. Zatím umím vrčet. Kimi mi to opravuje.","Učím Kimi čekat na povel. Zatím čekám já. Ona večeří."),
 ("Napsal jsi mi zmude. Poprvé jsem ti rozuměl každé písmeno.","Poslal jsi mi fotku oběda. Taya olízla celý telefon."),
 ("Říkal: ten z Chebu, co vrčí na písmenka.","Říkal: ten z Chebu, co se tak hezky schovává."),
 ("'Zmude!',","'Kdo dneska platí?',")])
up('fitko.js',[("Jeden vynechává nohy, druhý vynechává R. Dohromady jeden celý sportovec.","Jeden vynechává nohy, druhý rozcvičku. Dohromady jeden celý sportovec.")])
up('trojka.js',[("AU.play('center')","AU.play('perlov')"),("'Zmude, já ji mám rád","'No jo, já ji mám rád")])
up('slavnosti.js',[("AU.play('center')","AU.play('xmas',{t:1})"),("Já dostal slovník. Písmeno R je v něm podtržené. Kdo to byl?!","Já dostal budík. Prý abych konečně přišel včas. Kdo to byl?!"),("Zmude. Pekař prý jen psal, co slyšel.","Tenhle už někdo ochutnal. Pekař o tom nechce mluvit.")])
up('bludiste.js',[("AU.play('cave')","AU.play('bludiste')",2)])
up('lanovka.js',[("SCR=()=>pixl(()=>laKresli(S));AU.sfx('shake');","SCR=()=>pixl(()=>laKresli(S));if(G.mus)AU.play('lanovka');AU.sfx('shake');")])
s=open(G+'kulisy.js').read(); i=s.rindex("AU.play('sea')"); assert s.count("AU.play('sea')")==2; open(G+'kulisy.js','w').write(s[:i]+"AU.play('plavba')"+s[i+len("AU.play('sea')"):])
