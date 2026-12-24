"""6.5: cesty ke dveřím arén o dvě políčka vedle (dveře jsou uprostřed). Bere podklady z game_v64."""
import sys; from PIL import Image
D=sys.argv[1]; F=Image.FLIP_TOP_BOTTOM
for p,x,y0,y1 in(('ground',26,14,18),('g1_',51,13,16),('g2_',37,11,14),('g3_',9,11,13)):
    for s in range(4):
        a=Image.open(f'game_v64/assets/{p}{s}.png'); im=a.convert('RGB')
        if p!='g3_': bx=lambda c:(c*28-8,y0*28,c*28+36,y1*28+9); u,v=im.crop(bx(x)),im.crop(bx(x+2)); im.paste(v,bx(x)); im.paste(u,bx(x+2))
        else:   # tady pěšina začínala v rohu silnice: roh i odbočka se složí z překlopených kousků téže silnice
            o=im.copy(); t=12*28+6; roh=o.crop((9*28-8,14*28+14,9*28+36,16*28-6)).transpose(F); im.paste(roh,(9*28-8,t)); im.paste(o.crop((10*28+4,11*28,11*28,t)),(9*28+2,11*28))
            L=o.crop((17*28-8,14*28+14,17*28+14,16*28-6)).transpose(F); R=o.crop((18*28+14,14*28+14,18*28+36,16*28-6)).transpose(F); im.paste(L,(11*28-8,t)); im.paste(R,(11*28+14,t))
        q=im.quantize(palette=a,dither=0) if a.mode=='P' else im; q.save(f'{D}/assets/{p}{s}.png')
