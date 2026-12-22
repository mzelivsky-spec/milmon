"""Region 1 (pobřeží, Perlov) a 2 (hory, Hvězdov). Vykreslení půjčuje z world.py."""
import numpy as np, json, cv2, random
from PIL import Image
src=open('world.py').read(); A0=src.index('g=[['); REN=src[src.index('# =================== rendering'):src.index("if __name__=='__main__'")]
HEAD=src[:A0]
# ---- úpravy vykreslení: písek, molo, skalní stěny
REN=REN.replace("SDP=sd('#D',3.0,1.7,3);","SDP=sd('#D',3.0,1.7,3); SDS=sd('sPykw' if any('s' in r for r in grid) else '~',2.0,2.2,17); SDR=sd('R',1.0,1.2,23);")
REN=REN.replace("    # path\n","""    # písek
    if SDS.max()>0:
        d=SDS; q=vnoise(PH,PW,5,61); q2=vnoise(PH,PW,28,62); B=[(246,230,178),(248,226,160),(240,218,166),(232,234,240)][s]; B2=[(232,212,152),(236,206,136),(224,196,140),(212,218,230)][s]
        o[(d>-2.5)&(d<=0)]=P['f']; o[(d>0)&(d<=2.4)]=P['s2']; o[d>2.4]=B; o[(d>3)&(q>.55)&(q2>-.1)]=B2
        for _ in range(PH*PW//5200):
            a,b=r.randint(4,PW-8),r.randint(4,PH-5)
            if d[b,a]>8 and SDW[b,a]<-10: 
                c_=[(255,250,236),(236,170,150),(206,180,130)][r.randint(3)]; o[b,a:a+3]=c_; o[b+1,a+1]=tuple(int(v*.8) for v in c_)
    # path
""")
REN=REN.replace("d=SDW; o[(d>-5)&(d<=-2.5)]=P['f'];","d=SDW; o[(d>-5)&(d<=-2.5)&(SDS<4)]=P['f']; o[(d>-9)&(d<=-1)&(SDS>=4)]=[(222,200,142),(226,196,128),(214,186,132),(204,212,226)][s];")
REN=REN.replace("    # ledges\n","""    # moře: hloubka a vlnky u břehu
    if BIGSEA:
        dp=np.clip((d-26)/60,0,1); cm=(d>4)&(s!=3); lv=(dp*3+vnoise(PH,PW,18,71)*.35).round(); 
        for k in(1,2,3): o[cm&(lv==k)]=tuple(int(P['w'][i]*(1-.07*k)-(2*k if i<2 else 0)) for i in range(3))
        wv=np.sin((np.mgrid[0:PH,0:PW][0]+vnoise(PH,PW,24,72)*9)*.42); 
        if s!=3: o[cm&(wv>.985)&(vnoise(PH,PW,10,73)>.25)]=P['wl']; o[(d>9)&(d<10.6)&(vnoise(PH,PW,12,74)>-.1)]=P['wl']
    # molo
    for y in range(H):
        for x in range(W):
            if g[y][x]=='P':
                X,Y=x*T,y*T; c0=np.array((190,142,92)) if s!=3 else np.array((206,190,178))
                for k in range(4): o[Y+k*7:Y+k*7+6,X:X+28]=(c0*(1-.05*((k+x)%3))).astype(np.uint8); o[Y+k*7+6,X:X+28]=(c0*.62).astype(np.uint8); o[Y+k*7,X:X+28]=(c0*1.14).clip(0,255).astype(np.uint8)
                for sx,dx in((-1,0),(1,26)):
                    if not(0<=x+sx<W) or g[y][x+sx]=='w': o[Y:Y+28,X+dx:X+dx+2]=(c0*.5).astype(np.uint8); o[Y+4:Y+10,X+(0 if sx<0 else 23):X+(5 if sx<0 else 28)]=(c0*.45).astype(np.uint8); o[Y+4:Y+6,X+(0 if sx<0 else 23):X+(5 if sx<0 else 28)]=(c0*1.1).clip(0,255).astype(np.uint8)
                if y<H-1 and g[y+1][x]=='w': o[Y+26:Y+28,X:X+28]=(c0*.45).astype(np.uint8); o[min(PH-1,Y+28):min(PH,Y+33),X:X+28]=P['wd']
    # skalní stěny
    if SDR.max()>0:
        d=SDR; yy=np.mgrid[0:PH,0:PW][0]; cell=vnoise(PH,PW,11,81)+vnoise(PH,PW,5,82)*.5; base=np.array([(142,128,122),(150,132,116),(148,124,108),(150,156,176)][s],float)
        a=np.array([[c=='R' for c in r_] for r_ in grid]); lim=np.zeros((PH,PW)); 
        top=np.zeros((PH,PW),bool); 
        for x in range(W):
            for y in range(H):
                if a[y,x] and (y==H-1 or not a[y+1,x] or (y>=2 and a[y-1,x] and a[y-2,x] and (y+2<H and not a[y+2,x]))): lim[y*T:(y+1)*T,x*T:(x+1)*T]=1
        lim=cv2.GaussianBlur(lim.astype(np.float32),(0,0),3)>.5; R_=d>0; face=R_&lim; up=R_&~lim
        rk=np.random.RandomState(5); vs=cv2.resize(rk.rand(PH//19+2,PW//7+2).astype(np.float32),(PW,PH),interpolation=cv2.INTER_NEAREST)*2-1+vnoise(PH,PW,6,84)*.5; tone=np.select([vs>.62,vs>.05,vs>-.55],[1.10,.96,.84],.70); 
        o[face]=(base[None]*(tone[face][:,None])).clip(0,255).astype(np.uint8)
        c3=vnoise(PH,PW,46,85)+vnoise(PH,PW,8,86)*.25; ut=np.select([c3>.35,c3>-.3],[1.27,1.22],1.17); o[up]=(base[None]*(ut[up][:,None])*np.array([[1.0,1.02,1.0]])).clip(0,255).astype(np.uint8)
        ed=R_&(d<=2.2); o[ed]=(base*.42).astype(np.uint8); br=up&~np.roll(up,-3,0); o[br&R_]=(base*1.45).clip(0,255).astype(np.uint8); o[(face&~np.roll(face,2,0))]=(base*.5).astype(np.uint8)
        sh_=(~R_)&np.roll(R_,5,0)&(SDW<0); o[sh_]=P['sh']
        if s==3: w_=up&(vnoise(PH,PW,9,83)>-.35); o[w_]=(240,246,252)
    # ledges
""")
REN=REN.replace("wpx=196 if b['w']==7 else 100","wpx={'light':0,'boat':0,'cave':0,'obs':86,'rockb':0}.get(b['img'],196 if b['w']==7 else 100)").replace("o[Y-4:Y+3,X+3:X+3+wpx]=P['sh']; o[Y-60:Y+1,X+wpx-6:X+wpx+3]=P['sh']","\n        if wpx: o[Y-4:Y+3,X+3:X+3+wpx]=P['sh']; o[Y-60:Y+1,X+wpx-6:X+wpx+3]=P['sh']")
REN=REN.replace("ell(x*T+27,(y+2)*T-8,22,8)","ell(x*T+27,(y+2)*T-8,SHR,8)").replace("if c in 'FfSbM': ","if c in 'FfSbMyoclk': \n                if c in 'yoclk': ell(x*T+14,y*T+24,{'y':12,'o':12,'c':12,'l':5,'k':12}[c],3)")
def region(W_,H_,design,pal=None,sea=False,shr=22):
    ns={}; exec(HEAD,ns); ns.update(W=W_,H=H_,BIGSEA=sea,SHR=shr); body=src[A0:src.index('# ---- roads')]; exec(body,ns)
    for nm in('F',): exec("def F(x0,y,x1):\n    for x in range(x0,x1+1):\n        if g[y][x]=='.': g[y][x]='f'",ns)
    exec("def tr(x0,y0,x1,y1):\n    for y in range(y0,y1,2):\n        for x in range(x0,x1,2):\n            if x+1<W and y+1<H and all(g[y+b][x+a]=='.' for a in(0,1) for b in(0,1)):\n                trees.append((x,y))\n                for a in(0,1):\n                    for b in(0,1): g[y+b][x+a]='T'",ns)
    S,I,X=design(ns); g=ns['g']
    for k in S:
        x,y=map(int,k.split(',')); 
        if g[y][x] not in '.fLgs': print('cedule na',k,g[y][x])
        g[y][x]='S'
    for k in I:
        x,y=map(int,k.split(','))
        if g[y][x] not in '.gsP': print('předmět na',k,g[y][x])
    ns['grid']=[''.join(r) for r in g]; ns['SIGNS']=S; ns['ITEMS']=I; exec(REN,ns)
    if pal: 
        for i,p in enumerate(pal): ns['PAL'][i].update(p)
    return ns,S,I,X
def put(g,c,*ps):
    for x,y in ps:
        if g[y][x] in '.sF': g[y][x]=c
        else: print('objekt',c,'na',x,y,g[y][x])
# ================= POBŘEŽÍ 66×46
def coast(n):
    g,R,tr,build,F=n['g'],n['R'],n['tr'],n['build'],n['F']; W,H=n['W'],n['H']
    R(0,33,W-1,H-1,'w'); R(2,29,37,33,'s'); R(6,34,16,35,'s'); R(24,34,33,34,'s'); R(38,31,63,32,'s')
    R(0,20,13,21,'#'); R(12,20,13,27,'#'); R(12,26,27,27,'#'); R(26,16,27,27,'#'); R(26,16,40,17,'#')          # Cesta 2
    R(40,16,62,17,'#'); R(46,2,47,17,'#'); R(46,17,47,32,'#'); R(40,24,62,25,'#')                                # Perlov
    build('center',38,11,7,3,1,'center'); R(39,14,39,16,'#')
    build('gym2',50,11,7,3,1,'gym2'); R(51,14,51,16,'#')
    build('house_b',40,20,4,3,1,'p1'); R(41,23,41,24,'#'); build('house',50,20,4,3,1,'p2'); R(51,23,51,24,'#'); build('house_y',57,20,4,3,1,'p3'); R(58,23,58,24,'#')
    build('cave',45,0,4,2); R(46,1,47,1,'D'); n['doors'].update({'46,1':'cave','47,1':'cave'})
    # přístav
    R(46,33,47,41,'P'); R(40,37,45,38,'P'); R(48,36,56,37,'P'); R(55,38,56,41,'P'); n['bl'].append(dict(img='boat',x=49,y=39,w=3,h=2)); n['bl'].append(dict(img='boat',x=39,y=40,w=3,h=2)); n['bl'].append(dict(img='boat',x=58,y=36,w=3,h=2))
    R(60,29,61,30,'.'); build('light',60,29,2,2); 
    # ostrov v moři (v zimě pěšky)
    R(16,39,24,44,'s'); R(18,40,22,42,'.')
    for r in [(3,23,9,27),(15,20,23,24),(17,29,17,29),(29,20,36,25),(15,12,23,17),(29,10,35,14),(4,12,10,17)]: R(*r,'g','.')
    for x,y in [(3,23),(9,27),(15,20),(23,24),(29,20),(36,25),(23,12),(15,17),(35,10),(4,17),(10,12)]: g[y][x]='.'
    for x in range(14,25): 
        if g[25][x]=='.': g[25][x]='L'
    for x in range(28,37):
        if g[18][x]=='.': g[18][x]='L'
    for x in range(2,12):
        if g[19][x]=='.': g[19][x]='L'
    F(38,18,45); F(48,18,61); F(38,26,45); F(48,26,61); F(48,10,49)
    put(g,'y',(4,30),(9,32),(14,31),(20,33),(27,30),(32,32),(36,30),(39,31),(43,31),(52,31),(57,31),(17,40),(23,43)); put(g,'o',(7,30),(23,31),(34,30),(2,32),(20,39))
    put(g,'l',(45,18) if g[18][45]=='.' else (45,19),(48,19),(45,23),(48,23)); put(g,'k',(44,30),(45,30),(49,30),(44,29)); put(g,'b',(39,23),(44,20),(49,22),(54,22),(56,19),(62,19))
    tr(0,0,W,4); tr(0,4,4,12); tr(4,4,14,10); tr(14,4,24,10); tr(24,4,38,8); tr(48,2,W,9); tr(0,12,2,20); tr(0,22,2,34); tr(62,8,W,28); tr(28,12,28,12); tr(24,18,26,24); tr(14,18,24,20); tr(4,28,10,29); tr(38,6,44,10)
    tr(14,28,24,29); tr(29,27,37,29); tr(57,9,62,15)
    S={'11,22':'CESTA 2\nPobřežní stezka. Na východ: Perlov','44,15':'PERLOV\nMěsto, kde i vítr chutná po moři. Zmrzlina bohužel taky.','53,16':'ARÉNA PERLOV\nVedoucí: Marína, paní přílivu' if False else '','45,28':'PŘÍSTAV PERLOV\nLodě dnes nevyplouvají. Prý kvůli lidem v černém.','45,4':'KŘIŠŤÁLOVÁ JESKYNĚ\nNa druhém konci začínají hory.','59,31':'MAJÁK\nSvítí i ve dne, kdyby se někdo ztratil. Vypínač se ztratil taky.'}
    S={k:v for k,v in S.items() if v}; S['57,15']='ARÉNA PERLOV\nVedoucí: Marína, paní přílivu' 
    I={'8,31':['ether',1],'30,33':['cball',3],'36,22':['hyper',2],'20,41':['royal',1],'22,16':['xatk',2],'32,11':['revive',1],'5,14':['repel',2],'56,41':['uball',3],'41,38':['zub',1],'15,34':['star',1]}
    X={'0,20':['world',60,18,2],'0,21':['world',60,19,2]}
    return S,I,X
# ================= HORY 62×54
def mount(n):
    g,R,tr,build,F=n['g'],n['R'],n['tr'],n['build'],n['F']; W,H=n['W'],n['H']
    R(27,40,28,51,'#'); R(27,40,41,41,'#'); R(40,32,41,41,'#'); R(18,32,41,33,'#'); R(18,24,19,33,'#'); R(18,24,31,25,'#'); R(30,16,31,25,'#')       # Cesta 3
    R(12,14,52,15,'#'); R(30,2,31,15,'#')                                                                                                          # Hvězdov + cesta na vrchol
    build('cave',26,50,4,2); R(27,50,28,51,'.'); R(26,50,26,51,'R'); R(29,50,29,51,'R'); n['bl'].pop()                                              # jeskyně je tu tunel dolů
    build('center',14,9,7,3,1,'center'); R(15,12,15,13,'#'); build('gym3',36,9,7,3,1,'gym3'); R(37,12,37,13,'#')
    build('house_p',23,10,4,3,1,'m1'); R(24,13,24,13,'#'); build('house_b',8,17,4,3,1,'m2') ; R(9,16,9,16,'#'); R(9,15,12,15,'#'); build('obs',46,9,4,3,1,'obs'); R(47,12,47,13,'#'); n['bl'][-1]['cx']=47.5
    build('gate',52,28,4,3); R(53,30,54,30,'D'); n['doors'].update({'53,30':'temple','54,30':'temple'}); R(53,31,54,41,'#'); R(41,40,54,41,'#')
    # skály
    for r in [(0,34,17,39),(20,34,38,39),(20,28,38,31),(43,30,51,39),(33,18,51,22),(4,24,16,29),(33,24,48,27),(0,44,25,53),(30,44,40,53),(41,44,61,53),(56,28,61,43)]: R(*r,'R','.')
    for r in [(29,42,38,43),(43,42,53,43),(20,26,29,27),(4,30,16,33),(33,16,44,17),(20,18,28,22),(50,23,55,27),(8,40,24,42)]: R(*r,'g','.')
    for x,y in [(29,43),(43,42),(53,43),(20,26),(4,30),(16,33),(44,17),(20,18),(28,22),(8,42)]: g[y][x]='.'
    for x in range(20,30):
        if g[23][x]=='.': g[23][x]='L'
    R(5,21,9,23,'w'); R(24,3,28,6,'w')
    F(12,16,17); F(32,13,35); F(20,16,29)
    put(g,'c',(26,42),(39,42),(17,31),(42,36),(29,17),(32,24),(55,33),(29,4),(34,4)); put(g,'o',(25,41),(42,34),(17,26),(32,19),(52,33),(55,37),(26,8)); put(g,'l',(29,12),(32,12),(22,13),(45,13),(29,8),(32,8))
    tr(0,0,W,2); tr(0,2,24,8); tr(33,2,W,8); tr(0,8,8,16); tr(52,8,W,28); tr(0,16,4,34); tr(10,17,10,17); tr(12,18,18,24); tr(0,40,8,44); tr(54,16,56,22); tr(46,16,52,18); tr(8,8,12,12); tr(10,20,12,24)
    for x,y in [(3,35),(8,36),(13,35),(22,35),(28,36),(34,35),(23,28),(33,28),(45,31),(48,33),(36,18),(42,19),(48,18),(36,24),(44,24),(6,24),(12,25),(3,45),(9,47),(15,45),(20,48),(32,46),(37,48),(46,46),(52,48),(57,45),(58,31),(59,37)]: n['trees'].append((x,y))
    S={'29,46':'CESTA 3\nHorská stezka. Pozor na padající hvězdy! A na horala Kryštofa.','29,13':'HVĚZDOV\nNejblíž nebi v celém Čtyřdobí. Zábradlí prosíme neolizovat!','43,13':'ARÉNA HVĚZDOV\nVedoucí: Orion, strážce hvězd','49,13':'HVĚZDÁRNA\nVstup volný, ticho prosím. Hvězdy spí ve dne.','52,32':'STARÝ CHRÁM\nVstup zakázán!','33,10':'VRCHOL ŠAMPIONŮ\nJen pro držitele tří odznaků'}
    I={'24,41':['maxp',2],'36,43':['ether',2],'14,31':['uball',3],'22,20':['star',1],'42,17':['revive',2],'52,25':['vejce',1],'4,33':['xdef',2],'29,6':['hyper',3],'46,43':['satek',1],'10,41':['candy',5]}
    X={'27,51':['cave',4,2,0],'28,51':['cave',5,2,0]}
    return S,I,X
HILL=[dict(g=(158,190,140),f=(122,152,112),td=(118,154,108),tl=(186,212,150)),dict(g=(142,186,122),f=(104,146,92),td=(100,146,86),tl=(174,208,130)),dict(g=(206,168,108),f=(168,124,72),td=(172,128,68),tl=(230,196,132)),dict()]
def fill(ns,seed,n=60,wild='F'):
    g=ns['g']; random.seed(seed)
def objects2():
    from objs import house,rooftint,big,snowroof
    ns={}; exec(HEAD,ns); ns.update(W=62,H=66); exec(src[A0:src.index("if __name__=='__main__'")],ns)
    base=dict(tree=ns['tree'](),tree2=ns['tree'](),bush=ns['bush'](),fern=ns['fern'](),sign=ns['sign'](),tall=ns['tall'](),fence=ns['fence_h'](),house=house(),house2=rooftint(house(),52,.8,.92),lab=big(98,'flask',.85),center=big(0,'heart',1.0,1.08),gym=big(128,'star',.6,.92),
        gym2=big(84,'star',.95,1.0),gym3=big(116,'star',.9,.78),house_b=rooftint(house(),100,.85,1.05),house_y=rooftint(house(),18,.95,1.12),house_p=rooftint(house(),136,.62,.95))
    pr=np.load('props.npz'); nm=dict(palm='palm',pine='pine',pine2='pine_s',rock='rock',light='light',boat='boat',lamp='lamp',crate='crate',cryst='cryst',obs='obs',cave='cave')
    for k,v in nm.items(): base[k]=pr[v]
    base['cryst_b']=pr['cryst2']; pw=pr['pine_w']; gate=base['cave'].copy(); h=ns['hsv'](gate); h[...,0]=(h[...,0]*0+140); h[...,1]=np.clip(h[...,1]*.6+40,0,255); h[...,2]*=.62; base['gate']=ns['unhsv'](h,gate)
    names=list(base); pos={}; x=0; rowh=122
    for n in names: pos[n]=[x,0,base[n].shape[1],base[n].shape[0]]; x+=base[n].shape[1]+2
    A=np.zeros((rowh*4,x,4),np.uint8); recol=ns['recol']
    for s in range(4):
        for n in names:
            o=base[n]
            if n in('tree','tree2'): o=ns['snowtree'](o) if s==3 else (ns['pink'](o) if (s==0 and n=='tree2') else recol(o,s,'red' if n=='tree2' else 'gold') if s==2 else recol(o,s))
            elif n in('bush','fern'): o=recol(o,s,'leaf')
            elif n=='tall': o=recol(o,s,'grass')
            elif n in('pine','pine2') and s==3: o=pw
            elif n=='palm' and s in(1,2): o=recol(o,1)
            elif (n.startswith('house') or n in('lab','center','gym','gym2','gym3')) and s==3: o=snowroof(o)
            elif n in('rock','cave') and s==3: o=snowroof(o) if n=='rock' and 0 else o
            h_,w_=o.shape[:2]; A[s*rowh:s*rowh+h_,pos[n][0]:pos[n][0]+w_]=o
    return A,pos,rowh
def preview(ns,A,pos,rowh,gs,s,TREE):
    T,g,W,H=28,ns['g'],ns['W'],ns['H']; im=Image.fromarray(gs[s]).convert('RGBA'); L=[]
    sp=lambda n: Image.fromarray(A[s*rowh:s*rowh+pos[n][3],pos[n][0]:pos[n][0]+pos[n][2]])
    for x,y in ns['trees']: i=sp(TREE[1] if (x*5+y*3)%7==0 else TREE[0]); L.append(((y+2)*T,i,x*T+28-i.width//2,(y+2)*T-i.height-2))
    for b in ns['bl']: i=sp(b['img']); L.append(((b['y']+b['h'])*T,i,int(b['x']*T+b['w']*14-i.width/2),(b['y']+b['h'])*T-i.height))
    M={'b':'bush','n':'fern','S':'sign','g':'tall','f':'fence','y':'palm','o':'rock','c':'cryst','l':'lamp','k':'crate'}
    for y in range(H):
        for x in range(W):
            n=M.get(g[y][x])
            if n: i=sp(n); L.append(((y+1)*T,i,x*T+(28-i.width)//2,(y+1)*T-i.height+(1 if n=='tall' else -2)))
    for _,i,x,y in sorted(L,key=lambda q:q[0]): 
        x0,y0=max(0,-x),max(0,-y); i=i.crop((x0,y0,i.width,i.height)); im.alpha_composite(i,(max(0,x),max(0,y)))
    return im.convert('RGB')
if __name__=='__main__':
    import sys
    A,pos,rowh=objects2(); Image.fromarray(A).save('game/assets/objects.png'); print('atlas',A.shape); out=[]
    for idx,(W_,H_,fn,pal,sea,shr,TREE,name) in enumerate(((66,46,coast,None,True,22,('tree','tree2'),'Pobřeží Perlov'),(62,54,mount,HILL,False,18,('pine','pine2'),'Hvězdné hory')),1):
        ns,S,I,X=region(W_,H_,fn,pal,sea,shr); g=ns['g']; random.seed(idx+3)
        for _ in range(70):
            x,y=random.randrange(2,W_-2),random.randrange(2,H_-2)
            if g[y][x]=='.' and all(g[y+b][x+a] in '.' for a,b in((1,0),(-1,0),(0,1),(0,-1))): g[y][x]='F' if random.random()<.7 else 'n'
        ns['grid']=[''.join(r) for r in g]; gs=[ns['ground'](s) for s in range(4)]
        for s in range(4): Image.fromarray(gs[s]).quantize(56,dither=0).save(f'game/assets/g{idx}_{s}.png')
        out.append(dict(T=28,W=W_,H=H_,grid=ns['grid'],trees=ns['trees'],buildings=ns['bl'],doors=ns['doors'],signs=S,items=I,warps=X,name=name,tree=TREE))
        for s in((0,1,2,3) if len(sys.argv)>1 else (1,3)): preview(ns,A,pos,rowh,gs,s,TREE).save(f't/map{idx}_{s}.png')
    json.dump(dict(regions=out,atlas=pos,rowh=rowh),open('game/world2.json','w'),ensure_ascii=False)
