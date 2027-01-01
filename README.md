# MILMON: Seasons of Legends

Retro pixel RPG pro mobil i počítač: chytání tvorů, evoluce, tahové souboje, arény a čtyři roční období, která mění svět. Běží v prohlížeči a dá se nainstalovat jako appka, která funguje i bez internetu.

**Hrát:** https://mzelivsky-spec.github.io/milmon/

## Novinky ve verzi 4

- **Efekty prostředních podob (8.6):** 54 prostředních podob má slabší živý efekt podle toho, co jsou zač (pár uhlíků, lístků, bublinek). Poslední podoby se nezměnily, základní zůstávají schválně čisté. Tabulka je `ZVS` v `efekty86.js`, kreslí je stejný kód v `zive.js`.
- **Hudba pro každé místo (8.5):** 35 nových skladeb a delší verze těch dosavadních. Vlastní hudbu mají města, cesty, ostrovy, jeskyně, arény i místnosti, divocí podle kraje, trenéři, Tým Zatmění a legendy. Ve druhém kole hraje jiný nástroj, po souboji hudba naváže tam, kde přestala, v domcích hraje tišeji a venku se v noci zklidní. Skladby a tabulky, co kde hraje, jsou v `hudba.js` (`HUD`, `HUZ`, `HUM`), přehrávač v `audio.js`.
- **Celá hra ve 3D (8.4):** přepínač 2D / 3D platí i uvnitř. Stěny domů, arén a jeskyní stojí, nábytek taky, schody, terasy a plošiny mají skutečnou výšku. V soubojích kamera pomalu chodí kolem bojiště a při útoku se srovná. Naplocho zůstává zařizování pokoje, zrcadlové bludiště a lanovka mají vlastní pohled. Kód je v `mistnosti3d.js` (výšky a stěny v tabulce `M3D`, souboje `bo3`), výřezy nábytku v `m3kusy.js` a `assets/m3_*.png` dělá `src/dum84.py`.
- **Pohled 3D při chození (8.3):** při chození venku jde přepnout mezi 2D a 3D (tlačítko 3D nahoře na konzoli nebo Nastavení → Pohled při chození). Kamera se skloní, domy mají boky, stromy a tráva stojí a všechno vrhá stín. Kód je v `pohled.js`.
- **Poslední dvě čtvrté podoby (8.2):** Amethyrax se od levelu 55 vyvine v Iridoraxe, který má místo rukou krystalové šavle, a Magmatitan v Pyroclastora s pěstmi z lávy. K tomu čtyři nové útoky, živé efekty, třpytivé barvy a dva filmy: Hodina fyziky a Ranní rozcvička. Celkem je teď 292 druhů.
- **Čtyři nové čtvrté podoby a dotažené linky (8.1):** Aethechron se od levelu 55 vyvine v Orlochrona, Symphoniel v Requiel, Ostarares v Ostareginu a Astronova od levelu 70 v Hypernovu. K tomu osm nových útoků, živé efekty, třpytivé barvy a čtyři filmy: Změna času, Příliš blízko, Poslední árie a Co bylo ve vejci. Sylvamil má nové tělo a stojí na čtyřech nohách. Přes osmdesát Milmonů dostalo souvislou tmavou linku kolem těla, takže se neztrácejí v pozadí. Celkem je teď 290 druhů.
- **Dalších šest čtvrtých podob (8.0):** Volcanomil se od levelu 55 vyvine v Cataclysmila, Tsunamil v Maelstromila, Thornamil v Sylvamila, Illusior ve Phantasmagora, Shishultan v Shishanshaha a Mothessa v Lunathessu. K tomu dvanáct nových útoků, živé efekty, třpytivé barvy a šest filmů: Demolice, Slyšíš moře?, Letos zdobí strom, Kouzlo bez návodu, Tři přání a Zhasni, prosím. Celkem je teď 286 druhů.
- **Dvanáct nových čtvrtých podob a sjednocený styl (7.9):** Librivore, Dramaturgon, Cannoncerto, Ragnurs, Hallowreap, Atropachne, Eschatron, Arsenoid, Zigguron, Ammonarch, Yetitan a Tsunamaki. Kdo dosud končil třetí podobou, může od levelu 55 dál (Kronoverse od 72). Každý má dva nové útoky, vlastní film Záře, živé efekty a třpytivé barvy. Všichni ostatní Milmoni mají klidnější kresbu, čistší plochy a barevné obrysy, takže k sobě ladí.
- **Dvě nové čtvrté podoby a uspořádaný Milmodex (7.8):** Pandemort se od levelu 55 vyvine v Nocturnivala, který má kosy místo rukou a na ocase vozí celý půlnoční průvod. Voltastrike se od levelu 55 vyvine v Pentavolta, protože čtyři ruce mu nestačily. Každý má dva nové útoky, vlastní film Záře, živé efekty a třpytivé barvy. V Milmodexu teď sedí celé rodiny hned za sebou, stejně se řadí i box podle čísla.
- **Výlety z vlastního pohledu (7.7):** po moři plave želva velká jako ostrov, každý den je jinde. Na krunýři je čaj pro tým, houpací síť, zvonkohra, vzkazy v lahvi, hnízdo s vejcem a kormidlo, kterým si vybereš, kam doplave. Z Hvězdova jezdí od třetího odznaku lanovka na Sněžný hřeben a z okna jde zahlédnout Milmona, který pak nahoře čeká. Na Cestě 2 stojí Zrcadlový sál, bludiště z vlastního pohledu, každý den jiné, se zrcadly, která doopravdy odrážejí. A ve vlastním pokoji stojí vitrína, ve které se trofeje otáčejí.
- **Míčky v Milmoncentru (7.6):** při léčení se na sametovém tácku ukážou míčky, do kterých jsi své Milmony opravdu chytil, zdraví se před očima doplní a Milmoni z nich na chvilku vykouknou. Cedulka s vlohou soupeře už nepřekrývá řadu míčků trenéra.
- **Nové útoky a Záře (7.5):** všech 287 útoků má nové efekty z ručně laděných pixelových kousků, každý živel i spousta útoků po svém. Měsíc už nevypadá jako sýr, lucerny jsou opravdové lucerny a z bublinkového útoku lítají bubliny. Osmnáct velkých Září je postavených znovu: Dech oceánu zatopí celé bojiště, Královna roje přivede včely i svoje kusadla, Oko cyklónu udělá tornádo. Filmové Záře posledních podob dostaly stejné kousky, takže mají skutečné vlny, meteory, tornáda, galaxie a výbuchy při zásahu.
- **Líheň a ohrada (7.4):** na Cestě 2 západně od Perlova stojí domek s obřím vejcem na střeše. V ohradě u něj necháš dva Milmony, a když si rozumí, časem se v hnízdě najde vejce. Malý zdědí vlohy po obou rodičích a někdy i útok. Každé vejce má vzhled podle typu, jednou denně ho můžeš zahřát, pohoupat nebo mu zazpívat. V domku jsou tři inkubátory, prosvěcovačka a kronika se 78 rody a odměnami. Ve dvou jde vejce darovat kamarádovi.
- **Vlastní pokoj a chytřejší souboje (7.3):** doma přibyly dveře s hvězdou a za nimi tvůj pokoj. Nábytek se kupuje za mince z katalogu (72 kusů, k tomu plyšák a obraz každého Milmona, kterého máš), rozestavíš si ho po políčkách a skoro každý kus něco umí. Nastěhovat se můžou čtyři Milmoni z boxu, za útulnost chodí dárky a kamarádův pokoj se dá ve dvou navštívit. V souboji je vidět, kolik má trenér Milmonů, před dalším soupeřem se hra zeptá na střídání a kritický zásah má vlastní efekt. Při učení útoku uvidíš porovnání starého s novým, popis je i v souboji přes SELECT. Jed bere zdraví i při chůzi, Milmodex ukazuje šutry a evoluce nepropadne, ani když Milmon v souboji omdlí. Do laboratoře se zase dá projít až k doktoru Lepičovi. Hra sama pozná novou verzi a nabídne přepnutí.
- **Nový svět a nabídky (7.2):** skoro každý kraj má vlastní domky, od doškové chalupy přes kovárnu až po chýši v džungli, a po cestách stojí přes sto nových věcí: mlýn, který se točí, fontány, vraky, gejzíry, totemy i věž, do které bijí blesky. Přibyl psí park, horská chata s horkým pramenem, krámek v Perlově, dům vynálezkyně, studna přání a patnáct věcí schovaných po kraji. Všechny nabídky mají stejný dřevěný rám a tapetu podle ročního období a mapa zase ukazuje všechny budovy.
- **Patnáct nových evolucí šutrem a nové logo (7.1):** Plumfinch, Thornbeetle, Voltasp, Toastik, Balloonie, Daggit, Truhlin, Foldle, Cactini, Muffink, Beamlet, Flurriball, Sheetle a Rollin se teď vyvinou i šutrem. Každá nová podoba má vlastní útoky, film Záře, živé efekty a třpytivé barvy. Přibyl bouřkový, krystalový a větrný šutr. Kdo umí vyrůst levelem i šutrem, má v Milmodexu obě cesty. Hra má nové pixelové logo ze čtyř ročních období a každý z 18 typů svůj znak.
- **Evoluce šutrem (7.0):** sezónní šutry mají novou podobu a přibyl mořský a měsíční. Capybo se vyvine v Capytida, nebo v Capyshrooma, Nebulap v Lunapira. Každý má vlastní útoky, film Záře a třpytivé barvy. Kdo chce jaký šutr, je v Průvodci.
- **Příroda, nové věci a nový START (6.9):** nabídka START je celá obrazovka s kartou hráče, odznaky a velkými ikonami, rám i pozadí se mění podle ročního období a stejný rám mají i zprávy na mapě. Každý kraj má vlastní stromy, kameny, trávu a drobnosti, na které jde zmáčknout A. Přibylo 12 předmětů s vlastní funkcí (kompas, mapa pokladu, píšťalka, pískací kachna, termoska, budík…) a svitky mají podobu podle typu včetně čtyř nových útoků.
- **Spolu do trávy, nové Milbally a pořádek v boxu (6.8):** když jeden ve hře ve dvou potká divokého Milmona, druhý se tlačítkem R přidá i uprostřed souboje. Milmon patří tomu, kdo ho potkal, pomocník ho jen zeslabuje, zkušenosti dostanou oba a výpadek spojení nic nepokazí. Všech 14 Milballů má novou podobu, točí se, kývou, otevírají a každý má při chycení vlastní efekt. Milmon vyskakuje z míčku, ve kterém se chytil. V boxu jde řadit podle levelu, typu, jména a čísla a hledat podle typu, jména, třpytu, vzhledu a opakování.
- **Klidné nabídky (6.7.5):** při přepínání kapes v batohu, v týmu, v boxu ani v souboji už neproblikne mapa a zprávy se píšou přímo přes otevřenou nabídku.
- **Zkušenosti si musí zasloužit (6.7.4):** zbytek týmu už jen pomalu odkoukává (10 %, jde vypnout v Nastavení). Polovinu dostane, kdo se v souboji vystřídal, nebo kdo nese nový Učební batůžek. Opravené zasekávání filmu Ledová stopa u Shiblizzarda (a stejného filmu u Borealiska).
- **Stín se nedává zadarmo (6.7.3):** stínovou podobu jde získat až od tří odznaků a levelu 30, stín má o třetinu víc HP a neměkne, na noc jsou tři pokusy a za úplněk jde přemoct jediný stín. Měsíční střep je vzácnější. Kdo podobu už má, tomu zůstává.
- **Levely podle postupu (6.7.2):** žádný obyčejný Milmon se neobjeví vyvinutý dřív, než na to má level (ani v Randomizeru a v Koloseu), a u Hvozdína jsou divocí o něco silnější, takže levely před první arénou rostou plynule.
- **Oprava směrů (6.7.1):** na titulní obrazovce jdou všichni tam, kam se koukají, a v čele jsou Milan s Tayou a DomiDick s Kimi. Deset Milmonů, kteří v souboji stáli zády k soupeři, je otočených správně.
- **Každý odznak otevře další cestu (6.7):** Milmoni se s odznaky učí Kácení, Plavbu, Světlo, Sílu, Chůzi po lávě a Proud. Překážky stojí i na hlavní cestě: trní, potok v jeskyni, temná Hvězdná štola pod Vrcholem šampionů, balvany, láva a rozvaděč u Zlaté síně. Po moři i jezerech se dá jezdit na Milmonovi, v kráteru i po lávě. Ve všech krajích je 25 tajných míst s odměnami. Ve hře ve dvou je kamarád vidět ve své skutečné postavičce, i když zrovna pluje.
- **Nová města a bojiště (6.6):** domky, laboratoř, hvězdárna a síň velmistryně mají nové budovy i vnitřky, nábytek něco řekne. Dvanáct nových pozadí soubojů s vlastním životem (déšť v elektrárně, láva, ohně v síni). Vůdci arén mají nové postavičky ve stejném stylu jako hráč.
- **Šest nových arén (6.5):** každá aréna má vlastní budovu, velký vnitřek a přestavěnou hádanku. Aurelia: velké pečeti a sochy sezón. Marína: ledová hala s kameny a mušlemi, které drží. Orion: devět komnat mezi hvězdami a po výhře hvězdný most. Liána: bludiště s trním dvou barev. Ignáta: balvany do lávopádů. Bořivoj: plošiny nad elektrárnou, tři páky a blesková bariéra.
- **Milmoncenter (6.4):** v každém městě stojí místo Léčebny nový Milmoncenter se zvonicí a zlatou tlapkou. Uvnitř je léčení, obchod, Koloseum, truhla s boxem a polepšovna, kde si Milmoni připomenou zapomenuté útoky a jednou denně trénují u pytle. Odznaky mají novou podobu.
- **Celá hra v pixelech (6.3):** filmy, evoluce, úvod i scény se kreslí v pixelové mřížce místo hladkých tvarů. Každá aréna, Léčebna, laboratoř i síň velmistrů má vlastní budovu, sedm jeskyní a arén je uvnitř nově namalovaných, odznaky jsou broušené drahokamy v novém pouzdře, titulní obrazovka má nové hory, kopce a vesničky. Nové kulisy má fitko, restaurace, večer na gauči i plavba a kapr Karel je konečně fešák.
- **Jeden styl pro všechny (6.2):** i starší Milmoni jsou převedení z předloh stejně jako ti noví, takže mají čistší kresbu. 34 mláďat a druhých podob je zezadu větší, tmaví jsou světlejší a u všech 248 jsou zkontrolované a dočištěné výřezy. V týmu poskakují malé pixelové ikony, i ve třpytivých, stínových a hvězdných barvách
- **Živější barvy (6.1):** 78 Milmonů z posledních várek je znovu převedených z předloh s vlastními barvami a sytostí sladěnou se zbytkem hry
- **Tři nové rodiny (6.0):** Mornie, Reaperaph a Mortangel (Stín/Světlo), Miralet, Phantoma a Illusior (List/Mysl), Voltpup, Sparkblitz a Voltastrike (Blesk/Boj). Devět nových útoků, tři filmy a druhý atlas, takže je zase místo na další
- **Fitko Desáté koleno (5.9.1):** jednou denně si s bratrancem zacvičíš. Osm opakování na přesnost, biceps, ramena nebo nohy, a tabule, která počítá dny bez nohou
- **Bratranci a Barča (5.9):** tři nové postavičky (Milan, DomiDick a Barča), na výběr v Jméno a vzhled. Barča doma v Kvítkově rozhoduje spory, vyzývá na souboj a posílá zprávy. S bratrancem se dá jednou denně zajít na jídlo a hra počítá, kdo komu kolik večeří dluží
- **Sváteční evoluce a střed kola (5.8):** Snowmil → Frostvale → Blizzagon, Pumpkeer → Jack-O-Ghoul → Harvesthorn, Bunnegg → Leporivort → Ostarares (level 24 a 44). Devět nových útoků, tři filmy (Kalamitní stav, Sladkosti došly, Hody, hody), vlastní třpytivé barvy a živé efekty: sníh, dýně s fialovým plamenem a skákající kraslice. Všichni Milmoni stojí v souboji uprostřed kola podle těla, ne podle kraje obrázku
- **Šnek s utopenci a čertík z kotle (5.7):** Utopling, Slimapeno, Tavernail (Jed/Oheň) a Cauldrimp, Stovimp, Bakemoth (Oheň/Zvěř), evoluce na levelu 20 a 42. Devět nových útoků od nakrájené cibule po čertí pec a dva filmy: Čtrnáct dní v nálevu a Upečeno do zlatova
- **Šest nových rodin, 24 Milmonů (5.6):** plamínek s převodovkou (Cogwisp až Aeonforge), skleněný šnek (Glimshell až Celestiathan), opálová vážka (Nymphlit až Seraphex), hlubinná svítící rodina (Krilling až Nyxiarch), papírový drak (Foldeye až Myriafold) a robot z kostek (Polybit až Prismagnon). Každá má čtyři podoby, zadní pohled, 3 nové útoky a na konci vlastní film. Živé efekty: ozubená kola, papíroví jeřábi a hologram
- **Kamenná rodina (5.5):** Cragling, Cragshell, Gemwyrm a Orogon mají novou podobu a konečně jsou čtyři. Cragling dostane na levelu 18 kamenné brnění a teprve z něj vyroste Gemwyrm
- **Každé místo má svou partu (5.3):** 32 míst a na každém jen tři až pět druhů. Další Milmoni přibývají cestou a s odznaky. Když vejdeš na louku, vyjede cedule se siluetami těch, které ještě nemáš, a v nabídce START je stránka Kdo kde žije
- **Mia už nerozdává všechno (5.3):** za začátek a za každý odznak si vybereš jednoho ze tří, legendy až ke konci
- **Velikosti dávají smysl (5.3):** 56 druhů je znovu převedených ve správné velikosti, čtvrté podoby jsou opravdu největší v souboji, na mapě i v Milmodexu
- **Každý útok vypadá podle svého jména (5.2):** všech 205 útoků má vlastní efekt. Letí tousty, lžičky i domácí pantofle, ze země rostou kořeny a varhany, padá opona a Modrá obrazovka je opravdu modrá
- **Šest nových rodin, 23 Milmonů (5.1):** bouřkové králíče, svítící cibulka, plamínek v kleci, spáč se lžičkami, kamenný hádek a housenka z lázní. Pět rodin má čtyři podoby, všechny končí božskou formou s vlastním filmem
- **Přefocení bohové (5.1):** Noctisol, Genesilith, Tiamaris a dalších 15 Milmonů má novou podobu zepředu i zezadu. Nové živé efekty: runy, ohýbající se lžičky, lucerničky, sluneční koróna a gejzíry
- **Nová podoba dalších 53 Milmonů (5.0):** startéři, šiby, masky, severní draci, dýmkaři, čajová rodinka, kapybara, dýňák, kobra a další, zepředu i zezadu
- **Devět úplně nových Milmonů (5.0):** ledoví vlci s uhlíkem v hrudi (Glacub, Rimane, Cryofernus), hvězdní pavouci (Silkit, Silkassin, Moirachne) a hudební stroje (Jinglet, Phonodrake, Orchestron). Tři nové filmy: Absolutní nula, Přestřižená nit osudu a Osudová symfonie
- **Efekty na míru (5.0):** poslední podoby mají vlastní bouřkové mráčky, sopečné bomby, stuhy, rostoucí krystaly, souhvězdí, pavučinu, notovou osnovu nebo padající kód
- **Větší obraz (4.9):** na mobilu drženém na výšku je obraz o čtvrtinu vyšší. V krajině je vidět dál, v souboji celé bojiště a malé pokoje jsou zvětšené. Od 4.9.1 jsou větší i křížek a tlačítka, velikost se řídí šířkou telefonu
- **Foldle, Originor a Terrorix (4.9):** papíroví ptáci mají novou podobu a Errorix se na levelu 50 vyvine v čtyřrukého Terrorixe, jubilejní 170. druh
- **Nová podoba 94 Milmonů (4.8):** osmdesát z nich je překreslených úplně, zepředu i zezadu, pejsci a startéři mají nová záda. Předlohy vznikly v generátoru obrázků, do pixelů a barev hry jsou převedené ručně laděnými skripty
- **Živé efekty (4.8):** poslední podoby, legendy a ti, kdo se nevyvíjejí, mají kolem sebe blesky, jiskry, bubliny, planety, karty, mince nebo polární záři. V Nastavení se dají ubrat i vypnout
- **Symphoniel (4.8):** nový, 169. Milmon a třetí podoba operní pěvkyně Operaphon, s vlastním filmem Symfonie nebes
- **Hezčí voda (4.8):** odráží se jen to, co stojí u břehu, odraz ztmavne do vody a zvlní se, měsíc je jen na hladině
- **Velký úklid celé hry (4.7):** modelovaní Milmoni mají nové světlo, větší oči a hlubší stíny (záda startérů, Tayi, Kimi a dalších jsou od 4.7.1 zase z verze 4.6). Domy dostaly komíny, květiny a velké znaky, pokoje, laboratoř, Léčebna i první tři arény jsou celé překreslené a mapa kraje ukazuje opravdovou krajinu
- **Svátky, které žijí (4.7):** každý z pěti svátků má v Kvítkově vlastní kulisy a drobné příhody – stánek, kapr Karel, oblouk z růží, košík vajíček, hrad z písku, bublající kotel. Vyzdobené jsou i domy a pokoje. A na Štědrý den se vyplatí zajít ke stromečku
- **Záda, která sedí (4.6):** přes 50 Milmonů má zezadu znovu udělané tělo, hlavu nebo ruce – dlaně jsou otočené od nás, hlava kouká na soupeře a pláště opravdu zakrývají záda
- **Prohlídka všech 168 Milmonů (4.5):** 55 druhů má v souboji nová záda (38 z nich předtím ukazovalo otočený obličej), Fogling, Daggit, Excalibrand, Grimoirex a Globelisk mají čitelný obličej a z kreseb zmizely dírky a osamocené pixely
- **Hádanka v každé aréně (4.5):** Aurelia pečeti sezón, Liána květy a liány, Ignáta balvany do lávy. K tomu dřívější klouzavý led u Maríny a teleporty u Oriona a Bořivoje. U vchodu tří nových hádanek stojí cedule s nápovědou
- **Filmové Záře (4.4):** poslední podoby mají místo obyčejného úderu krátký film ve 2D/3D s létající kamerou. 55 Milmonů má film i útok úplně vlastní. B ho zkrátí, v Nastavení jde omezit
- **Titán ve dvou (4.4):** s kamarádem naživo (nebo s bratránkem, kterého hraje hra) proti jednomu obrovi. Tři váhy se stropem levelu: Obr do 30, Kolos do 60, Prastarý do 100, takže to nikdo za druhého neodtáhne. Společný úder SPOLU a za deset srdíček legenda Duorion
- **Živá krajina (4.4):** odrazy ve vodě a na ledu, stopy ve sněhu a písku, louže a duha po dešti, měsíc v jezeře, světlušky, motýli, vír listí, polární záře a paprsky při východu slunce
- **Všech patnáct starších bojišť překreslených** ve dvojnásobném rozlišení a rozhýbaných: vodopád, láva, bouře, diváci, noční obloha podle hodin (4.4)
- **13 nových Milmonů (4.4):** duch s maskami, severní drak se šesti křídly, džin z vodnice, suši samuraj a suši obr, společná legenda
- **Večer u vodnice a suši (4.4):** bratranci z desátého kolene, Cheb proti Plzni
- **Stínová a hvězdná podoba (4.3):** každý Milmon ji může mít, s živou aurou na mapě i v souboji a s vlastním nástupem. Nedají se koupit ani vylosovat, musí se vybojovat
- **Úplněk podle skutečného měsíce (4.3):** po setmění ožije v Kvítkově měsíční studánka a tvůj Milmon v ní může vyzvat vlastní stín
- **Padající hvězdy (4.3):** v noci padají na mapu úlomky hvězd. Se sedmi pustí hvězdář Kosma tvého Milmona ke zkoušce: souhvězdí a Strážce hvězd. Víc jich padá při skutečných meteorických rojích a na Silvestra
- **Šatník v Milmodexu, mlžná vlčí řada Fogling, Howlmist, Cerbermist a mýtická Eluni**, po které zatím vedou jen stopy ve tmě (4.3)
- **Krásnější noc:** modré světlo, teplá okna, mlha za úplňku a silvestrovský ohňostroj (4.3)
- **Propracovaní Milmoni (4.2):** 78 druhů dostalo srst, šupiny, dřevo, praskliny s lávou, ozdoby a záře, zepředu i zezadu. Volcadrake a Magmatitan jsou úplně nově
- **Doktor Lepič a jeho Přenosomat:** přenese typ, vlohu nebo útok z jednoho Milmona na druhého. Oba zůstanou a vypadají pořád stejně
- **Verze 4.0 přidala 43 Milmonů**, hlavně věci a divnosti (hrnek, toustovač, kostka, pantofle, zeměkoule se sněhem, truhla) a šest nových legend včetně úplně prvního Milmona
- **Říše ztracených věcí:** nový kraj za skříní. Deka z ponožek, kuchyně, knihovna, herna, čtyři strážci a král Šuplík
- **Polštář snů:** Titán dne (každý den jiný obr, pro všechny hráče stejný), nekonečná Věž snů s výběrem odměn a výměna naslepo přes zrcadlo
- **Tři herní režimy:** Klasika, Randomizer a Tvrďák. **Tři pozice** pro tři hráče na jednom telefonu
- **Vejce**, která se líhnou chůzí, nové denní události a box s obrázky
- **Nové logo, filmové intro a živá titulní obrazovka**, hra se kreslí v trojnásobném rozlišení, čitelnější písmo a ostrý parťák na mapě
- **Nastavení:** písmo, rychlost textu a soubojů, ostrost, noc na mapě

## Co ve hře je


- 8 měst a vesnic, 5 krajů, jeskyně, chrám, sopečný kráter a **6 arén** s vlastní hádankou i odznakem, 65 trenérů, zlý Tým Zatmění, titul šampiona a po něm velmistryně Zora
- **Hra s kamarádem:** jeden založí místnost, druhý zadá čtyřpísmenný kód. Uvidíte se na mapě, můžete spolu bojovat a měnit si Milmony. Bez spojení jde vyzvat kamarádův tým přes kód týmu
- **248 Milmonů**, 18 typů, legendy, které se ukážou jen v jedné sezóně
- **Animace útoků** pro všech 18 typů, 276 útoků a **Záře**: nabije se během souboje a pustí jeden obrovský úder
- **Události:** každý den něco jiného (hejna, zlatý den, padající hvězdy…) a svátky podle kalendáře. O Vánocích svítí v Kvítkově stromeček a v trávě běhá Snowmil
- **Koloseum:** série soubojů za žetony a odměny
- Den, noc a počasí podle skutečného času
- **14 míčků**, každý s vlastním efektem, ukazatel šance a hod na přesnost: zmáčkni A, když se kruhy potkají
- **Vlohy:** každý typ má vlastní schopnost. V souboji tlačítko TYPY ukáže, co na soupeře platí, celá tabulka je v nabídce
- 96 předmětů: míčky, léky, toniky, vitamíny, 18 svitků s útoky, dárky, bobule a věci, které Milmon drží
- **Milmodex se zajímavostmi:** ke každému druhu vloha, slabiny, výška, váha a kde žije
- **Třpytiví Milmoni** ve vzácném zbarvení, 53 trofejí, denní dárek a každý den nová třpytivá místa
- **Šiba Shibble** se vyvíjí šutrem, každý sezónní kámen z ní udělá jinou podobu. Štěňata sedávají v Kvítkově u Sezónního kamene
- **Taya, Kimi a jejich páníčci:** dvě řady po čtyřech podobách podle skutečných šib. Taya (Taya, Tayaluna, Tayastella, Tayanova) se směje i na kliku, Kimi (Kimi, Kimirage, Kimifreak, Kimigeddon) je zlatá, jen se občas vzteká. Vyvíjejí se na levelu 18, 36 a 50. V úvodu si vybereš, který pes je tvůj, a ten druhý zůstane u bratránka, tvého věčného soupeře. Psi se nevyměňují, rodina se nevyměňuje
- **Humor na každém kroku:** úkol Pět pantoflí, zprávy od bratránka, psí kousky při chůzi a hlášky trenérů, které nikdo nečekal
- **Pouto:** parťáka pohladíš, on pak ustojí ránu navíc a hledá pro tebe věci
- **Výpravy:** Milmoni z boxu sbírají zkušenosti a předměty, i když je hra zavřená
- **Deník úkolů**, rybaření, bobule a přelety po mapě
- **Sezóny mění svět:** v zimě zamrzne moře a dojdeš až na ostrov

## Ovládání

| Tlačítko | Klávesa | Co dělá |
|---|---|---|
| Kříž | šipky / WASD | chůze, výběr |
| A | Z, mezerník | potvrdit, mluvit, pohladit parťáka, nahodit udici |
| B | X | zpět, běh |
| START | Enter | nabídka |
| SELECT | M | mapa |
| L / R | Q / E | běh / tým |
| ikona vpravo nahoře | F | celá obrazovka |

## Appka a ukládání

- **Android (Chrome):** na titulní obrazovce klepni na „Nainstalovat jako appku“, nebo v nabídce Chromu zvol Přidat na plochu.
- **iPhone:** v Safari dej Sdílet → Přidat na plochu. Appka na ploše má vlastní uložený postup, rozehranou hru do ní přeneseš přes Zálohu.
- Hra se ukládá sama každých pár vteřin, po každém souboji a rozhovoru i při odchodu z hry. Drží si druhou kopii a pět starších záloh.
- START → Záloha vytvoří kód nebo soubor, kterým postup přeneseš do jiného telefonu.

## Hra s kamarádem

1. START → S kamarádem → Založit místnost. Ukáže se kód, pošli ho kamarádovi.
2. Kamarád dá START → S kamarádem → Zadat kód.
3. Až se na mapě potkáte, otoč se k němu a zmáčkni A: Souboj, Výměna, Zamávat, Psí dýchánek (když má každý jiného psa) nebo Titán ve dvou. Jde to i přes START.

Oba potřebují internet a stejnou verzi hry. Telefony seznámí veřejný server PeerJS, herní data pak jdou přímo mezi nimi. Když se spojení nepovede, zkuste být oba na wi-fi, nebo použijte Můj kód týmu a Souboj přes kód.

## Soubory

- `index.html` – konzole a tlačítka
- `core.js`, `battle.js`, `game.js` – jádro, souboje a svět
- `mista.js` – kdo kde žije, kolik je na to potřeba odznaků, cedule luk a koho nabízí Mia (tady se upravuje výskyt)
- `story.js` – kraje, trenéři, příběh a úkoly (tady se upravují texty a týmy)
- `extras.js` – pouto, výpravy, deník, rybaření, mapa, obchod a závěr
- `data.js` – Milmoni, útoky, předměty
- `plus.js` – chytání, vlohy, typy, trofeje, denní dárek, průvodce, zálohy a instalace
- `fx.js` – animace útoků, záře, VS obrazovka, počasí, den a noc
- `isles.js` – Ohnivé souostroví, odznaky, Koloseum a události
- `net.js`, `peerjs.min.js` – hra s kamarádem
- `fun.js` – Taya a Kimi, pantofle, zprávy od bratránka, psí kousky a hlášky na titulce (tady se přidávají vtipy)
- `mega.js` – Přenosomat, Polštář snů, Titán dne, Věž snů, vejce, randomizer, box, nastavení
- `utoky.js` – efekty útoků: nakreslené předměty (UTV), pohyby a tabulka, který útok má co (UTK)
- `lost.js` – Říše ztracených věcí: postavy, texty a legendy
- `title4.js` – filmové intro, titulní obrazovka, pozice a režimy hry
- `aura.js` – stínové a hvězdné podoby, úplněk, padající hvězdy
- `krajina.js` – živá krajina na mapě a pohyb na bojištích
- `kino.js`, `filmy.js` – malý 3D stroj a scény filmových Září
- `dvojka.js` – Titán ve dvou: váhy, výpočet kola, bratránek řízený hrou, hlášky
- `bratranci.js` – večer u vodnice a suši, průvodce a přivítání verze 4.4
- `facts.js` – zajímavosti do Milmodexu
- `audio.js` – hudba a zvuky
- `sw.js`, `manifest.json` – appka a hraní bez internetu (generuje `src/mkpwa.py`, spustit po každé změně)
- `meta.js` – mapy a rozměry obrázků (generované)
- `assets/` – obrázky a písmo
- `src/` – skripty, kterými vznikla grafika

## Poděkování

Postavy a efekty: scarloxy (MyPixelWorld Special Packs #01). Písma Baloo 2, Jersey 10 a Titan One (SIL OFL). Spojení hráčů: PeerJS (MIT).
