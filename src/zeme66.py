"""6.6: pěšina k laboratoři o dvě políčka vedle. Bere podklady z game_v65."""
import sys; from PIL import Image
D=sys.argv[1]
for p,x,y0,y1 in(('ground',10,58,60),):
    for s in range(4):
        a=Image.open(f'game_v65/assets/{p}{s}.png'); im=a.convert('RGB'); bx=lambda c:(c*28-8,y0*28,c*28+36,y1*28+9); u,v=im.crop(bx(x)),im.crop(bx(x+2)); im.paste(v,bx(x)); im.paste(u,bx(x+2)); q=im.quantize(palette=a,dither=0) if a.mode=='P' else im; q.save(f'{D}/assets/{p}{s}.png')
