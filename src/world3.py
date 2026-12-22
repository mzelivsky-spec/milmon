"""Region 3: Ohnivé souostroví (4 ostrovy) + místnosti, pozadí soubojů a postavy pro verzi 3.0"""
import sys,json,random,numpy as np,cv2
from PIL import Image
import world2 as w2
from world2 import region,put,preview
W3,H3=76,60
def isles(n):
    g,R,tr,build,F=n['g'],n['R'],n['tr'],n['build'],n['F']; W,H=n['W'],n['H']; R(0,0,W-1,H-1,'w'); D=n['doors']
    L=[(6,38,30,52),(10,36,26,54),(4,8,30,26),(8,5,27,27),(42,8,71,26),(46,4,67,27),(42,38,71,54),(46,36,67,56)]
    for a,b,c,d in L: R(a-1,b-1,c+1,d+1,'s')
    for a,b,c,d in L: R(a,b,c,d,'.')
    # mosty a molo
    R(17,28,18,35,'P'); R(31,13,41,14,'P'); R(56,28,57,35,'P'); R(17,55,18,58,'P'); n['bl'].append(dict(img='boat',x=19,y=56,w=3,h=2))
    # Korálov
    R(17,34,18,54,'#'); R(8,44,28,45,'#'); R(10,50,24,50,'#'); build('center',9,41,7,3,1,'center'); build('kolo',20,41,7,3,1,'kolo'); build('house_y',9,47,4,3,1,'q1'); build('house_b',22,47,4,3,1,'q2')
    # Lianov
    R(17,14,18,28,'#'); R(9,13,31,14,'#'); build('gym4',8,9,7,3,1,'gym4'); R(9,12,9,13,'#'); build('house2',21,9,4,3,1,'q3'); R(22,12,22,13,'#'); build('center',20,17,7,3,1,'center'); R(18,20,21,20,'#')
    # Popelov
    R(41,13,66,14,'#'); R(48,3,66,10,'R'); build('cave',55,9,4,2); R(56,10,57,10,'D'); D.update({'56,10':'krater','57,10':'krater'}); R(56,11,57,13,'#'); R(49,14,50,21,'#'); R(43,21,66,22,'#'); build('center',51,18,7,3,1,'center'); build('gym5',59,18,7,3,1,'gym5'); build('house_p',43,18,4,3,1,'q4'); R(56,22,57,28,'#')
    # Hromov
    R(56,35,57,48,'#'); R(46,47,66,48,'#'); build('gym6',59,44,7,3,1,'gym6'); build('center',47,44,7,3,1,'center'); build('light',68,40,2,2)
    # tráva
    for r in [(7,39,8,40),(24,51,29,52),(7,51,9,52),(12,52,16,53),(5,16,15,25),(23,22,29,25),(27,8,29,11),(43,10,47,12),(62,11,70,12),(66,15,70,25),(43,23,54,26),(43,39,53,42),(59,37,66,42),(44,50,55,54),(59,50,70,54)]: R(*r,'g','.')
    for x,y in [(5,16),(15,25),(5,25),(66,15),(70,25),(43,26),(43,39),(53,42),(44,54),(70,54),(59,37)]: 
        if g[y][x]=='g': g[y][x]='.'
    put(g,'y',(7,41),(27,40),(28,48),(20,52),(7,49),(26,37),(6,12),(25,6),(12,6),(29,16),(20,7),(29,20)); put(g,'o',(5,30) if 0 else (30,46),(48,12),(60,12),(64,24),(45,16),(70,14),(44,48),(54,38),(58,52),(69,47)); put(g,'l',(16,46),(19,46),(16,43),(19,43),(16,15),(19,15),(48,16),(51,16),(55,24),(58,24),(55,43),(58,40),(55,50),(58,49)); put(g,'c',(43,44),(66,39),(46,52),(69,50),(63,16),(47,25))
    put(g,'k',(16,53),(19,53),(15,53)); put(g,'b',(14,47),(26,46),(12,16),(24,15),(46,24),(68,18),(50,50)); put(g,'n',(6,14),(14,7),(23,7),(26,20),(16,17),(19,23),(28,18),(11,7))
    tr(4,8,8,14); tr(10,5,20,7); tr(5,26,16,28); tr(25,25,30,27); tr(6,45,8,49); tr(10,37,16,40); tr(20,37,26,40); tr(67,4,71,10); tr(42,8,46,10); tr(68,20,72,20); tr(42,46,46,48); tr(66,42,71,46); tr(46,36,54,38); tr(58,24,64,28)
    S={'19,55' if 0 else '16,52':'KORÁLOV\nPřístav odvážných. Vítejte na souostroví! Opalovací krém s sebou.','28,42':'SÍŇ VELMISTRŮ\nJen pro držitele šesti odznaků. Kreslené neplatí.','16,12':'ARÉNA LIANOV\nVedoucí: Liána, dcera pralesa','19,16':'LIANOV\nTady rostou i lampy','66,20' if 0 else '58,23':'ARÉNA POPELOV\nVedoucí: Ignáta, kovářka z hlubin','54,12':'KRÁTER\nPozor, horké! Fakt. Nesahat.','58,46':'ARÉNA HROMOV\nVedoucí: Bořivoj, pán bouří','54,46':'HROMOV\nMěsto, kde se svítí zadarmo'}
    I={'7,43':['uball',5],'29,51':['maxp',2],'6,19':['tez',4],'28,24':['star',1],'70,17':['v_atk',1],'44,25':['revive',3],'69,53':['mist',1],'45,41':['ether',3],'13,53':['kolac',2],'65,38':['royal',1]}
    return S,I,{}
def tintground(im,ns,s):
    T=28; g=ns['grid']; P=ns['PAL'][s]; o=im.astype(np.float32); ok=np.kron(np.array([[c not in 'w#sPR' for c in r] for r in g],np.uint8),np.ones((T,T),np.uint8)); ok=cv2.dilate(ok,np.ones((15,15),np.uint8))>0
    gt=np.array([P['g'],P['f'],P['td'],P['tl'],P['sh']],np.float32); st=np.array([P['s'] if 's' in P else (240,220,170),P['s2'],P['w'],P['wl'],P['wd'],(246,230,178),(232,212,152),(190,142,92),(224,196,140),(206,190,178)],np.float32); d=lambda q:np.min(((o[:,:,None]-q[None,None])**2).sum(3),2); m=ok&(d(gt)<d(st)*1.05)
    h=cv2.cvtColor(im,cv2.COLOR_RGB2HSV).astype(np.float32); X=np.mgrid[0:im.shape[0],0:im.shape[1]][1]//T; Y=np.mgrid[0:im.shape[0],0:im.shape[1]][0]//T
    def f(z,H_,S_,V_,add=0): k=m&z; h[...,0][k]=H_ if H_ is not None else h[...,0][k]; h[...,1][k]=h[...,1][k]*S_+add; h[...,2][k]*=V_
    if s!=3: f((X>38)&(Y<31),13,.30,.80,12); f((X>38)&(Y>=31),128,.22,.86,34); f((X<=38)&(Y<31),58 if s!=2 else 34,1.0,.90)
    else: f((X>38)&(Y<31),13,.5,.80,18); f((X>38)&(Y>=31),128,.8,.94,16)
    return cv2.cvtColor(h.clip(0,255).astype(np.uint8),cv2.COLOR_HSV2RGB)
def rooms3():
    src=open('rooms2.py').read(); ns={}; exec(src[:src.index('# ---------- skalní prostory')].split('# ----')[0] if 0 else src[:src.index('def bed(')],ns); a=src.index('def vn(h,w,c,seed)'); b=src.index('cave=["####'); exec(src[a:b],ns); rk,rooms,pr=ns['rockroom'],ns['rooms'],ns['pr']; keep=dict(rooms); rooms.clear()
    try:
        im=np.array(Image.open('game/assets/palm.png'))
    except Exception: pass
    # prales: bludiště mezi stromy a tůňkami
    j=["################","#####......#####","####........####","####........####","######.##.######","###....##....###","###.w..##..w.###","###ww......ww###","###.w..##..w.###","###....##....###","######.##.######","####....#.......","####.##.#.####..","##...##...####..","##.######.......","##....###.######","#####.....######","######....######","#######..#######","#######DD#######"]; j=[r.ljust(16,'#')[:16] for r in j]; j=[r[:15]+'#' for r in j]
    rk('gym4',j,dict(f=(96,132,84),r=(92,112,64),t=(30,52,40),w=(64,156,150)),[('palm',4,3),('palm',11,3),('palm',3,9),('palm',12,5),('rock',5,16)],90,exit=[7,19],items={'13,12':['sv_kvet' if 0 else 'maxp',2]})
    # sopka: láva a kovárna
    v=["################","######....######","####........####","####........####","####........####","######....######","##....#..#....##","##.ww......ww.##","##.www.##.www.##","##..ww.##.ww..##","##.....##.....##","####..####..####","###....##....###","###.ww....ww.###","###.ww.##.ww.###","###....##....###","######.##.######","#####......#####","######....######","#######DD#######"]
    rk('gym5',v,dict(f=(104,78,82),r=(134,84,74),t=(40,24,32),w=(244,120,32)),[('rock',4,4),('rock',11,4),('rock',3,15),('rock',12,15)],90,exit=[7,19])
    # bouře: čtyři komory s teleporty
    b=["##################","#######....#######","######......######","######......######","######......######","##################","###....####....###","###....####....###","###....####....###","###....####....###","##################","###....####....###","###....####....###","###....####....###","###....####....###","##################","######......######","######......######","#######....#######","########DD########"]
    pads=[((11,17),(5,13),0),((3,11),(12,13),1),((14,11),(12,8),2),((14,6),(5,8),3),((3,6),(8,4),4),((6,17),(14,14),5)]
    warps={}; g=[list(r) for r in b]
    for p,q,k in pads: warps[f'{p[0]},{p[1]}']=['',q[0],q[1],0]; warps[f'{q[0]},{q[1]}']=['',p[0],p[1],0]; g[p[1]][p[0]]='p'; g[q[1]][q[0]]='p'
    b=[''.join(r) for r in g]; rk('gym6',b,dict(f=(86,80,132),r=(116,104,176),t=(26,22,52),w=(60,60,140)),[('cryst',7,2),('cryst2',10,2),('cryst2',3,14),('cryst',14,9)],90,exit=[8,19],warps=warps)
    im=np.array(Image.open('game/assets/gym6.png').convert('RGB')); C=[(255,206,64),(120,236,140),(255,112,120),(110,210,255),(236,140,255),(255,160,72)]
    for p,q,k in pads:
        for (x,y) in(p,q):
            X,Y=x*28+14,y*28+15
            for rr,c in((11,tuple(int(v*.35) for v in C[k])),(9,C[k]),(6,tuple(int(v*.5) for v in C[k])),(4,C[k]),(2,(255,255,240))): cv2.ellipse(im,(X,Y),(rr,int(rr*.8)),0,0,360,c,-1)
    Image.fromarray(im).quantize(90,dither=0).save('game/assets/gym6.png')
    # kráter: láva a hrdina
    k=["########################","##########....##########","########........########","#######..........#######","######...wwwwww...######","######..wwwwwwww..######","######..wwwwwwww..######","######...wwwwww...######","#######..........#######","########........########","##########....##########","###########..###########","#####......#......######","####...ww.....ww...#####","####..www..#..www..#####","####...w...#...w...#####","#####......#......######","#######..#####..########","#######....#....########","#########......#########","##########....##########","###########..###########","###########DD###########"]
    rk('krater',k,dict(f=(98,70,74),r=(140,80,66),t=(36,20,28),w=(250,132,30)),[('rock',8,9),('rock',15,9),('cryst2',5,12),('cryst2',18,16),('rock',7,18)],90,exit=[11,22],items={'5,16':['star',2],'18,12':['xvse',3],'16,18':['v_mag',1]})
    # Síň velmistrů: arénka s kobercem
    z=["##################","#####........#####","####..........####","####..........####","###............###","###............###","###............###","###............###","###............###","####..........####","######......######","########..########","########..########","########DD########"]
    rk('kolo',z,dict(f=(120,104,132),r=(150,118,96),t=(44,34,60),w=(0,0,0)),[('cryst',4,2),('cryst2',13,2),('cryst2',3,8),('cryst',14,8)],100,exit=[8,13])
    im=np.array(Image.open('game/assets/kolo.png').convert('RGB')); T=28; yy,xx=np.ogrid[:im.shape[0],:im.shape[1]]; cx,cy=9*T,5.4*T
    for y in range(3,13): im[y*T:(y+1)*T,8*T+2:10*T-2]=(126,34,56); im[y*T:(y+1)*T,8*T+7:10*T-7]=(166,50,70); im[y*T:(y+1)*T,8*T+2:8*T+4]=(236,196,96); im[y*T:(y+1)*T,10*T-4:10*T-2]=(236,196,96)
    for r_,c in((112,(236,196,96)),(108,(70,52,96)),(100,(136,112,176)),(70,(236,196,96)),(67,(108,86,150)),(26,(236,196,96)),(22,(250,236,190)),(12,(200,70,90))): im[((xx-cx)/(r_*1.12))**2+((yy-cy)/(r_*.78))**2<=1]=c
    Image.fromarray(im).quantize(100,dither=0).save('game/assets/kolo.png')
    out=dict(rooms); rooms.clear(); rooms.update(keep); return out
def bgs():
    src=open('bg2.py').read(); ns={}; exec(src[:src.index("# jeskyně\n")],ns); vn,C,grad,pads,shift,r,H,W=(ns[q] for q in('vn','C','grad','pads','shift','r','H','W')); out=[]
    # sopka
    o=np.zeros((H,W,3)); o[:46]=grad(0,46,C(60,24,44),C(196,84,52),7)
    for x in range(W): h=int(max(8,34-abs(x-150)*.62)+3*np.sin(x*.4)+2*np.sin(x*.13)); o[46-h:46,x]=C(58,34,48); o[46-h:46-h+2,x]=C(112,58,62)
    o[8:13,138:163]=C(255,176,60); o[13:16,142:158]=C(255,110,40)
    for k,(x0,w) in enumerate(((150,3),(144,2),(157,2))):
        x=float(x0)
        for y in range(12,46): x+=np.sin(y*.5+k*2)*.7+(k-1)*.35; o[y,int(x)-w//2:int(x)+w//2+1]=C(255,150,50) if y%5 else C(255,220,120)
    for _ in range(50): a,b=r.randint(0,W-1),r.randint(0,44); o[b,a]=C(255,170,90)
    for cx,cy,w in((60,10,26),(90,6,18),(200,8,24)): cv2.ellipse(o,(cx,cy),(w,4),0,0,360,(92,44,60),-1)
    o[46:]=grad(46,H,C(112,82,86),C(78,54,64),6); m=vn(24,31); o[46:][m[46:]>.42]*=1.09
    for i in range(7):
        x,y=float(r.randint(0,W)),float(r.randint(52,150))
        for _ in range(r.randint(8,20)): o[int(y)%H if y<H else H-1,max(0,int(x)):int(x)+3]=C(255,140,50); x+=2; y+=r.randint(-1,2); y=min(max(y,50),H-1)
    o[46:48]=C(140,100,100); pads(o,C(255,176,80),C(122,60,60),C(90,40,48),C(46,28,38)); out.append(shift(o))
    # prales
    o=np.zeros((H,W,3)); o[:46]=grad(0,46,C(60,140,120),C(168,214,150),6)
    for k,(col,a) in enumerate(((C(48,110,84),20),(C(34,84,66),13),(C(24,62,52),7))):
        for x in range(W): h=int(a+5*np.sin(x*(.09+k*.03)+k*2)+3*np.sin(x*.31+k)); o[46-h:46,x]=col
        for _ in range(16): cv2.circle(o,(r.randint(0,W),46-a+r.randint(-3,4)),r.randint(4,9),tuple(col*1.06),-1)
    for x in range(8,W,30): 
        L=r.randint(10,26); 
        for y in range(L): o[y,x+int(2*np.sin(y*.4+x)):x+2+int(2*np.sin(y*.4+x))]=C(30,78,56)
        cv2.circle(o,(x,L),2,(240,130,160),-1)
    o[46:]=grad(46,H,C(110,166,84),C(66,120,66),6); m=vn(20,33); o[46:][m[46:]>.4]*=.93
    for _ in range(90): x,y=r.randint(0,W-3),r.randint(50,H-3); o[y:y+3,x]=C(56,108,58); o[y+1,x+1]=C(150,200,100)
    pads(o,C(176,214,110),C(84,146,80),C(58,118,66),C(44,86,56)); out.append(shift(o))
    # bouře
    o=np.zeros((H,W,3)); o[:46]=grad(0,46,C(34,30,72),C(98,88,150),6)
    for cx,cy,w,h in((30,8,40,9),(90,5,46,8),(160,9,50,10),(220,6,36,8),(120,14,30,6)): cv2.ellipse(o,(cx,cy),(w,h),0,0,360,(58,54,104),-1); cv2.ellipse(o,(cx-4,cy-3),(int(w*.8),int(h*.55)),0,0,360,(84,80,138),-1)
    for x0 in(70,190):
        x=x0
        for y in range(12,46): x+=r.randint(-2,3); o[y,x-1:x+1]=C(255,244,170); o[y,x+1]=C(190,170,255)
    for x in range(W): h=int(8+5*np.sin(x*.07)+3*np.sin(x*.23+2)); o[46-h:46,x]=C(44,40,84); o[46-h,x]=C(120,112,180)
    o[46:]=grad(46,H,C(132,124,178),C(88,80,136),6); m=vn(28,35); o[46:][m[46:]>.4]*=1.07; o[46:48]=C(164,156,206)
    for _ in range(70): x,y=r.randint(4,W-1),r.randint(0,H-6); cv2.line(o,(x,y),(x-2,y+5),(170,180,230),1)
    pads(o,C(255,226,120),C(108,98,170),C(80,70,140),C(56,50,100)); out.append(shift(o))
    # síň velmistrů
    o=np.zeros((H,W,3)); o[:46]=C(44,32,66)
    for y in range(6,40,5):
        for x in range(0,W,4): c=[(214,150,120),(120,140,210),(220,200,130),(150,210,160),(200,120,170)][r.randint(5)]; o[y:y+3,x:x+3]=C(*c)*(.35+.4*(y/40)); 
    for x in(20,88,152,220): o[:46,x:x+5]=C(150,112,70); o[:46,x:x+1]=C(214,170,100); o[4:9,x-3:x+8]=C(236,196,96)
    for x in(54,120,186): cv2.fillPoly(o,[np.array([(x-3,0),(x+3,0),(x+22,46),(x-22,46)])],(255,240,190)) if 0 else None; o[0:4,x-7:x+7]=C(255,246,210)
    o[40:46]=C(90,66,110); o[40]=C(236,196,96); o[46:]=grad(46,H,C(196,150,110),C(150,104,86),6)
    for x in range(-200,440,26): cv2.line(o,(int(120+(x-120)*.55),46),(int(120+(x-120)*1.9),H),(168,120,92),1)
    for y in(54,66,84,108,138): o[y]=C(168,120,92)
    pads(o,C(255,226,130),C(170,60,84),C(130,38,66),C(98,66,64)); out.append(shift(o))
    P=np.array(Image.open('game_v27/assets/battle.png').convert('RGB')); P=np.concatenate([P[:,:2160]]+out,1); Image.fromarray(P).save('game/assets/battle.png'); return P[:,2160:]
def chars():
    src=open('rooms2.py').read(); ns=dict(np=np,cv2=cv2); a=src.index('def tint(o,f):'); b=src.index('def gr(h,m)'); exec(src[a:b],ns); tint,hue=ns['tint'],ns['hue']; C=np.array(Image.open('game_v27/assets/chars.png').convert('RGBA'))[:,:4096]; ch=lambda i:C[:,i*256:i*256+256]
    to=lambda t,s=1.,v=1.,sat=40:hue(0,s,v,sat,t)
    ex=[tint(ch(5),to(6,1.25,1.0)),      # 16 Ignác / ohnivé vlasy
        tint(ch(13),to(38,1.1,.95)),     # 17 Liána
        tint(ch(6),to(136,.95,1.0)),     # 18 Bořena / bouře
        tint(ch(12),to(112,1.3,.62)),    # 19 kapitán
        tint(ch(2),to(22,1.35,1.12,14)), # 20 velmistryně
        tint(ch(0),to(106,1.1,.95)),     # 21 hráč modrý
        tint(ch(8),to(150,1.0,1.05)),    # 22 hráčka růžová
        tint(ch(1),to(80,.9,.95)),       # 23 hráčka tyrkys
        tint(ch(9),to(178,1.2,.95))]     # 24 vánoční
    Image.fromarray(np.concatenate([C]+ex,1)).save('game/assets/chars.png'); return np.concatenate(ex,1)
if __name__=='__main__':
    R3=rooms3(); r=json.load(open('game_v27/rooms.json')); r.update(R3); json.dump(r,open('game/rooms.json','w')); bg=bgs(); ch=chars()
    import objs; A,pos,rowh=w2.objects2(); names4=dict(gym4=objs.big(56,'star',1.0,.9),gym5=objs.big(0,'star',1.2,.86),gym6=objs.big(132,'star',1.05,.86),kolo=objs.big(20,'star',1.15,1.12)); x=A.shape[1]; B=np.zeros((rowh*4,sum(o.shape[1]+2 for o in names4.values()),4),np.uint8); x0=0
    for k,o in names4.items():
        pos[k]=[x+x0,0,o.shape[1],o.shape[0]]
        for s in range(4): q=objs.snowroof(o) if s==3 else o; B[s*rowh:s*rowh+q.shape[0],x0:x0+q.shape[1]]=q
        x0+=o.shape[1]+2
    A=np.concatenate([A,B],1); Image.fromarray(A).save('game/assets/objects.png')
    ns,S,I,X=region(W3,H3,isles,None,True,22); g=ns['g']; random.seed(9)
    for _ in range(80):
        x,y=random.randrange(2,W3-2),random.randrange(2,H3-2)
        if g[y][x]=='.' and all(g[y+b][x+a]=='.' for a,b in((1,0),(-1,0),(0,1),(0,-1))): g[y][x]='F' if random.random()<.6 and x<38 else 'n' if x<38 else '.'
    ns['grid']=[''.join(r) for r in g]; gs=[tintground(ns['ground'](s),ns,s) for s in range(4)]
    for s in range(4): Image.fromarray(gs[s]).quantize(72,dither=0).save(f'game/assets/g3_{s}.png')
    reg=dict(T=28,W=W3,H=H3,grid=ns['grid'],trees=ns['trees'],buildings=ns['bl'],doors=ns['doors'],signs=S,items=I,warps=X,name='Ohnivé souostroví',tree=('tree','tree2'),tz=[[38,0,76,31,'pine','pine'],[38,31,76,60,'pine2','pine']])
    json.dump(dict(region=reg,atlas=pos,rowh=rowh),open('game/world3.json','w'),ensure_ascii=False)
    for s in(1,3): preview(ns,A,pos,rowh,gs,s,('tree','tree2')).resize((W3*14,H3*14)).save(f't/map3_{s}.png')
    q=Image.new('RGB',(1060,1230),(120,170,120)); x=0
    for k in R3: i=Image.open(f'game/assets/{k}.png').convert('RGB'); i=i.resize((i.width//2,i.height//2)); q.paste(i,(x%1000,(x//1000)*330)); x+=i.width+6
    b=Image.fromarray(bg); q.paste(b,(0,680)); c=Image.fromarray(ch); 
    for i in range(c.width//256): t=c.crop((i*256,0,i*256+64,64)).resize((96,96),0); q.paste(t,(i*100,860),t)
    q.save('t/r3.png'); print(A.shape,list(R3))
