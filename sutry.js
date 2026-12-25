'use strict';
/* MILMON 7.0: evoluce šutrem i pro další Milmony. Které šutry co dělají, je v data.js (SP[...].sv), obrázky dělají sutry70.py a gem70.py. */
{const f=stoneEvo;stoneEvo=async function(k,m){const a=m.id;await f(k,m);if(m.id!=a)N1('sutr');};}
TROF.push(['sutr','Kamenář','Proměň šutrem 3 Milmony.',()=>[NC('sutr'),3],[['strip',3],['candy',10]]]);
/* kdo se šutrem vyvíjí: přehled do Průvodce, sám se rozšíří s dalšími druhy */
const SUTRY=()=>SP.filter(s=>s.sv).map(s=>`${s.n}: ${Object.keys(s.sv).map(k=>ITEMS[k].n.toLowerCase().replace(' šutr','')).join(', ')}.`);
GUIDE.push(['Šutry',['Některé Milmony nevyvine level, ale šutr. Dej jim ho z batohu, kapsa Různé.','Když má Milmon víc možností, vybíráš jen jednou. Zpátky už to nejde.','Sezónní šutry prodává každý obchod od prvního odznaku. Mořský mají v Perlově, měsíční v Hvězdově a oba na Ohnivém souostroví.','Všechny má i obchodník Bazil za Hvězdné střípky.']],['Kdo chce šutr',SUTRY()]);
async function gift70(){G.f.p70=1;AU.sfx('see');await say('Jasana: Našla jsem ve sklepě bednu šutrů! Teda, ona si našla mě. Spadla mi na nohu.');await say('Jasana: Umí teď proměnit i Capyba a Nebulapa. Capybo má dokonce na výběr. Vybírej dobře, zpátky to nejde.');
 show('Jasana: Jeden ti dám. Který to bude?');const L=['k_more','k_podzim','k_mesic'],c=await choose(['Mořský (Capybo)','Podzimní (Capybo)','Měsíční (Nebulap)'],{x:262,y:128,w:208,cancel:false});ui.msg=null;await rew([[L[Math.max(0,c)],1]]);await say('Jasana: Další koupíš v obchodě. A co se s kým stane, najdeš v Průvodci.');save();}
{const f=idleTick;idleTick=function(){if(!busy&&G&&mode=='world'&&!mv&&!G.f.p70&&G.f.p69&&(G.badge||0)>0&&tick%45==15&&G.party.length&&G.f.rival){run(gift70);return;}f();};}
