"""6.4: cesta ke dveřím Milmoncentra o dvě políčka vedle (dveře jsou uprostřed). Bere podklady z game_v63."""
import sys; from PIL import Image
D=sys.argv[1]
for p,x,y0,y1 in(('ground',9,16,18),('g1_',39,14,16),('g2_',15,12,14)):
    for s in range(4):
        a=Image.open(f'game_v63/assets/{p}{s}.png'); im=a.convert('RGB'); bx=lambda c:(c*28-8,y0*28,c*28+36,y1*28+9); u,v=im.crop(bx(x)),im.crop(bx(x+2)); im.paste(v,bx(x)); im.paste(u,bx(x+2)); q=im.quantize(palette=a,dither=0) if a.mode=='P' else im; q.save(f'{D}/assets/{p}{s}.png')
