"""Listy pro Gemini: 3 sloupce × 6 řad, jedna řada = jeden obrázek. Barva řady = barva pozadí, kterou má Gemini použít."""
from PIL import Image,ImageDraw,ImageFont
import json
g,m=(0,255,0),(255,0,255)
L=[[(100,101,102,m),(97,98,99,g),(103,104,13,m),(111,112,113,m),(108,109,110,g),(24,25,26,g)],
[(27,28,29,g),(30,31,32,m),(151,152,153,g),(158,159,160,g),(155,156,157,g),(161,162,163,g)],
[(164,165,166,m),(114,115,167,g),(118,119,120,m),(121,122,123,m),(124,125,145,g),(126,127,141,g)],
[(128,129,130,g),(131,132,150,g),(133,134,148,g),(135,136,154,g),(137,138,107,g),(139,140,105,g)],
[(143,144,106,g),(81,82,83,g),(84,85,14,g),(9,11,12,g),(10,63,66,m),(75,77,73,m)],
[(34,35,36,g),(37,38,39,m),(45,46,47,g),(41,42,43,g),(40,44,22,m),(48,49,50,m)],
[(51,52,53,g),(54,55,56,g),(60,61,62,m),(67,68,59,g),(69,70,71,g),(74,78,80,g)],
[(1,2,17,m),(4,5,20,g),(7,8,23,g),(92,93,141,g)]]
if __name__=='__main__':
    al=[k for s in L for r in s for k in r[:-1]]; done={0,3,6,15,16,18,19,21,86,87,88,89,90,91,94,95,96,149,146,147,116,117,142,33,57,64,79,58,76,72,65}
    print(len(al),len(set(al)),'chybí',set(range(168))-set(al)-done,'navíc',set(al)&done)
    F,B=[Image.open(f'game/assets/{n}.png').convert('RGBA') for n in('mons','monsb')]; N=json.load(open('t/names.json')); nm=lambda k:(N[str(k)] if isinstance(N,dict) else N[k])['n']
    sp=lambda I,k:(lambda o:o.crop(o.getbbox()))(I.crop((k%10*236,k//10*140,k%10*236+236,k//10*140+140))); f=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf',54); cw,ch=1000,560
    for si,s in enumerate(L):
        S=Image.new('RGB',(3*cw,len(s)*ch),(255,255,255)); d=ImageDraw.Draw(S)
        for ri,r in enumerate(s):
            d.rectangle((0,ri*ch,3*cw,ri*ch+ch-1),fill=r[-1])
            for ci,k in enumerate(r[:-1]):
                x,y=ci*cw,ri*ch; d.rectangle((x,y,x+cw-1,y+ch-1),outline=(20,20,30),width=4); t=str(ri*3+ci+1); d.rectangle((x+4,y+4,x+100,y+72),fill=(255,255,255)); d.text((x+52,y+38),t,font=f,fill=(10,10,20),anchor='mm')
                for j,I in enumerate((F,B)): o=sp(I,k); z=min(462/o.width,490/o.height); z=int(min(z,7)) if z>=4 else z; o=o.resize((o.width*6,o.height*6),0).resize((round(o.width*z),round(o.height*z)),Image.BOX) if z<4 else o.resize((o.width*z,o.height*z),0); w=min(o.width,488); S.paste(o,(x+22+j*480+(476-o.width)//2,y+(ch-o.height)//2+10),o)
        S.save(f'gem/listy/List {si+1}.png'); print(si+1,S.size,[nm(k) for r in s for k in r[:-1]])
    T=Image.new('RGB',(4*610,2*690),(40,40,40))
    for i in range(8): a=Image.open(f'gem/listy/List {i+1}.png'); a.thumbnail((600,680)); T.paste(a,(i%4*610,i//4*690))
    T.save('t/listy.png')
