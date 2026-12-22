# MILMON: Seasons of Legends

Retro pixel RPG pro mobil i počítač: chytání tvorů, evoluce, tahové souboje, arény a čtyři roční období, která mění svět. Běží v prohlížeči a dá se nainstalovat jako appka, která funguje i bez internetu.

**Hrát:** https://mzelivsky-spec.github.io/milmon/

## Co ve hře je (verze 3.0)

- 8 měst a vesnic, 4 kraje, jeskyně, chrám, sopečný kráter a **6 arén** s vlastní hádankou i odznakem, 61 trenérů, zlý Tým Zatmění, titul šampiona a po něm velmistryně Zora
- **Hra s kamarádem:** jeden založí místnost, druhý zadá čtyřpísmenný kód. Uvidíte se na mapě, můžete spolu bojovat a měnit si Milmony. Bez spojení jde vyzvat kamarádův tým přes kód týmu
- **108 Milmonů**, 18 typů, legendy, které se ukážou jen v jedné sezóně
- **Animace útoků** pro všech 18 typů, 136 útoků a **Záře**: nabije se během souboje a pustí jeden obrovský úder
- **Události:** každý den něco jiného (hejna, zlatý den, padající hvězdy…) a svátky podle kalendáře. O Vánocích svítí v Kvítkově stromeček a v trávě běhá Snowmil
- **Koloseum:** série soubojů za žetony a odměny
- Den, noc a počasí podle skutečného času
- **14 míčků**, každý s vlastním efektem, ukazatel šance a hod na přesnost: zmáčkni A, když se kruhy potkají
- **Vlohy:** každý typ má vlastní schopnost. V souboji tlačítko TYPY ukáže, co na soupeře platí, celá tabulka je v nabídce
- 86 předmětů: míčky, léky, toniky, vitamíny, 18 svitků s útoky, dárky, bobule a věci, které Milmon drží
- **Milmodex se zajímavostmi:** ke každému druhu vloha, slabiny, výška, váha a kde žije
- **Třpytiví Milmoni** ve vzácném zbarvení, 30 trofejí, denní dárek a každý den nová třpytivá místa
- **Šiba Shibble** se vyvíjí šutrem, každý sezónní kámen z ní udělá jinou podobu. Štěňata sedávají v Kvítkově u Sezónního kamene
- **Taya, Kimi a DomiDick:** dvě řady po čtyřech podobách podle skutečných šib. Taya (Tayapup, Tayaluna, Tayastella, Tayanova) je hodná duše z nebe, Kimi (Kimipup, Kimirage, Kimifreak, Kimigeddon) ohnivý raubíř. Vyvíjejí se na levelu 18, 36 a 50 a čtvrtá podoba stojí na zadních. Taya čeká doma v Kvítkově, Kimi patří DomiDickovi a musíš ji nejdřív porazit. Když jsou v týmu obě, dávají větší rány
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
3. Až se na mapě potkáte, otoč se k němu a zmáčkni A: Souboj, Výměna nebo Zamávat. Jde to i přes START.

Oba potřebují internet a stejnou verzi hry. Telefony seznámí veřejný server PeerJS, herní data pak jdou přímo mezi nimi. Když se spojení nepovede, zkuste být oba na wi-fi, nebo použijte Můj kód týmu a Souboj přes kód.

## Soubory

- `index.html` – konzole a tlačítka
- `core.js`, `battle.js`, `game.js` – jádro, souboje a svět
- `story.js` – kraje, výskyt Milmonů, trenéři, příběh a úkoly (tady se upravují texty a týmy)
- `extras.js` – pouto, výpravy, deník, rybaření, mapa, obchod a závěr
- `data.js` – Milmoni, útoky, předměty
- `plus.js` – chytání, vlohy, typy, trofeje, denní dárek, průvodce, zálohy a instalace
- `fx.js` – animace útoků, záře, VS obrazovka, počasí, den a noc
- `isles.js` – Ohnivé souostroví, odznaky, Koloseum a události
- `net.js`, `peerjs.min.js` – hra s kamarádem
- `facts.js` – zajímavosti do Milmodexu
- `audio.js` – hudba a zvuky
- `sw.js`, `manifest.json` – appka a hraní bez internetu (generuje `src/mkpwa.py`, spustit po každé změně)
- `meta.js` – mapy a rozměry obrázků (generované)
- `assets/` – obrázky a písmo
- `src/` – skripty, kterými vznikla grafika

## Poděkování

Postavy a efekty: scarloxy (MyPixelWorld Special Packs #01). Písma Jersey 10 a VT323 (SIL OFL). Spojení hráčů: PeerJS (MIT).
