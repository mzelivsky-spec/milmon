"""Verze 4.5: nové půdorysy Arény pralesa a Arény žáru (hádanky v game/hadanky.js)"""
import json,re,cv2,numpy as np
from PIL import Image
KJ=open('game/rooms.json').read(); KEEP={f:open(f'game/assets/{f}.png','rb').read() for f in('lab','center','gym')}   # rooms2.py je při načtení přepisuje
src=open('rooms2.py').read(); ns={}; exec(src[:src.index('def bed(')],ns); a=src.index('def vn(h,w,c,seed)'); b=src.index('cave=["####'); exec(src[a:b],ns); rk,rooms=ns['rockroom'],ns['rooms']; rooms.clear()
j=["################","#####......#####","####........####","#####......#####","######.##.######","###....##....###","###.w..##..w.###","###ww......ww###","###.w..##..w.###","###....##....###","######.##.######","####....#......#","####.##.#.####.#","##...##...####.#","##.######......#","##....###.######","#####.....######","######....######","#######..#######","#######DD#######"]
rk('gym4',j,dict(f=(96,132,84),r=(92,112,64),t=(30,52,40),w=(64,156,150)),[('palm',4,3),('palm',11,3),('palm',3,9),('palm',12,5)],90,exit=[7,19],items={'2,13':['maxp',2]})
v=["################","######....######","####........####","####........####","####........####","######....######","########w#######","########w#######","####........####","###......#...###","###....#.....###","###..........###","#####......#####","#######w########","####........####","###..........###","###ww......ww###","#####......#####","######....######","#######DD#######"]
rk('gym5',v,dict(f=(104,78,82),r=(134,84,74),t=(40,24,32),w=(244,120,32)),[('rock',4,2),('rock',11,2)],90,exit=[7,19])
for f in('lab','center','gym'): open(f'game/assets/{f}.png','wb').write(KEEP[f])
J=json.loads(KJ)
for k in rooms: print(k,rooms[k]['w'],rooms[k]['h'],rooms[k].get('items')); J[k]=json.loads(json.dumps(rooms[k]))
json.dump(J,open('game/rooms.json','w'))   # do meta.js to zapíše mkmeta.py
S=Image.new('RGB',(910,560)); [S.paste(Image.open(f'game/assets/gym{k}.png').convert('RGB'),(n*460,0)) for n,k in enumerate((4,5))]; S.save('t/gy.png')
