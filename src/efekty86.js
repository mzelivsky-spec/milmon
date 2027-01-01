'use strict';
/* MILMON 8.6: slabší živé efekty prostředních podob. Kresba je stejná jako u posledních podob (ZVK v zive.js),
   jen je kousků asi třetina a jsou menší. Číslo druhu → efekty. Základní podoby zůstávají schválně čisté. */
const ZVS={
1:[['listi','#8cd85c','#c8f088','#5ca848']],4:[['ohen']],7:[['voda']],16:[['kvet','#fff8ec','#ffd84c'],['listi','#8cd85c','#ffc4dc','#6cb050']],19:[['ohen']],22:[['bubliny','#a8e4ff']],
25:[['blesk','#ffe45c']],28:[['krystal','#c88cff','#f0d8ff','#8048d0']],31:[['snezeni','#ffffff','#dfeaff']],34:[['ohen']],38:[['runy','#948868','#8cf8b8','92,240,170']],42:[['voda']],
46:[['kameny','#a08c64','#6c5c44']],49:[['bubliny','#9cf0a0']],52:[['kola','#c8a048','#f0d890','255,214,120']],55:[['svetylka','#a8f0ff']],58:[['vitr','#e8fbff']],61:[['svetylka','#8cffd8']],
64:[['duch','#5cf0cc']],67:[['blesk','#7cdcff']],70:[['bubliny','#7cf4e0']],73:[['vitr','#b8f8c0']],76:[['obeh']],79:[['duch','#ffdc82']],
87:[['listi','#ffc4e0','#fff0f6','#ff9ccc']],88:[['hvezdy','#ffe9b0'],['listi','#ffc4e0','#fff0f6','#ff9ccc']],90:[['ohen','#e070ff']],91:[['ohen','#e070ff'],['kameny','#d84c50','#7c2830']],
95:[['hvezdy','#fff0c0']],98:[['svetylka','#f0b0ff']],101:[['ohen']],109:[['para','255,250,240']],112:[['svetylka','#b8ff70']],119:[['karty','#fff4d8','#b890e8','#d8b878']],
122:[['ohen']],129:[['para','214,190,255']],152:[['duch','#a8e4ff']],156:[['konfety']],159:[['led']],162:[['krouz','236,220,255']],165:[['voda']],171:[['ohen'],['snezeni','#ffffff','#c8ecff']],
180:[['blesk','#ffec7c'],['listi','#5cc850','#a8e860','#2c8c50']],184:[['svetylka','#c8ff8c']],188:[['duch','#c070ff']],192:[['lzice','#ecc048','#dce0f0']],199:[['para','232,240,248'],['bubliny','#a8e8ff']],
202:[['krystal','#ffb850','#fff4d0','#b86820']],204:[['kola','#c08c48','#f0c880','150,100,255']],208:[['bubliny','#c8ecff'],['hvezdy','#e0f0ff']],212:[['krystal','#a8f0e8','#ffffff','#d0a0f0']],216:[['svetylka','#8ce8ff']],
220:[['jerabi','#fffcf0','#d0b884']],224:[['holo','#6cd8f8','#ff9cc0']]};
for(const k in ZVS)if(ZVT[k])delete ZVS[k];
Object.assign(ZVT,ZVS);
/* uvítání verze */
async function gift86(){G.f.p86=1;AU.sfx('see');await say('Jasana: Všimni si prostředních podob. Kolem někoho teď padá lístek, kolem někoho uhlík, někomu oběhne hlavu lžička.');await say('Jasana: Je toho schválně málo. To hlavní přijde až s poslední evolucí.');save();}
{const f=idleTick;idleTick=function(){if(!busy&&G&&mode=='world'&&!mv&&!G.f.p86&&G.f.p85&&tick%45==25&&G.party.length&&G.f.rival){run(gift86);return;}f();};}
{const f=newGame;newGame=function(...a){const q=f(...a);q.f.p86=1;return q;};}
