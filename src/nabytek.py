"""Nábytek do domů, laboratoře a Léčebny (4.7) – stejná modelína a světlo jako Milmoni. x doprava, y nahoru, z k divákovi."""
import sys,json,numpy as np,os
from deco import *
PT=33
Wd=['#3c2014','#5c3420','#84502c','#b0743c','#d49c5c','#f0c88c']; Wt=['#2c1810','#442818','#643c24','#885434','#ac7448','#cc9864']; Mt=['#3c4258','#5c6480','#8890ac','#b0b8cc','#d4dae6','#f4f8ff']; Bi=['#8c8478','#b8b0a4','#dcd4c8','#f4eee4','#ffffff','#ffffff']
def B_(m,mt,g,x0,x1,y0,y1,z0,z1,e=.7,k=0):
    w,h=(x1-x0)/2,(y1-y0)/2; m.poly(mt,g,(-(x0+x1)/2,(y0+y1)/2,(z0+z1)/2),U,V,[(w,h),(-w,h),(-w,-h),(w,-h)],(z1-z0)/2,e,k=k)
def E_(m,mt,g,x,y,z,rx,ry,rz,**k): m.ell(mt,g,(-x,y,z),(rx,ry,rz),**k)
def C_(m,mt,g,a,b,r1,r2=None): m.cap(mt,g,(-a[0],a[1],a[2]),(-b[0],b[1],b[2]),r1,r2)
KN=[ram(.985,1.),ram(.60,1.),ram(.13,1.),ram(.40,.95),ram(.77,.8),Bi,ram(.07,1.05),ram(.50,.9)]
def knih(seed=1,w=54,h=52):
    m=base(w=Wd,t=Wt,**{f'k{i}':c for i,c in enumerate(KN)}); rs=np.random.RandomState(seed); W2=w/2
    B_(m,'t','zad',-W2+2,W2-2,1,h-2,-8,-6); [B_(m,'w',f's{s}',s*W2-(2.6 if s>0 else 0),s*W2+(0 if s>0 else 2.6),0,h,-8,5) for s in(-1,1)]; n=3
    for i in range(n+1): y=1+i*(h-4)/n; B_(m,'w',f'p{i}',-W2+1,W2-1,y,y+2.2,-8,5.4)
    B_(m,'w','vr',-W2-1,W2+1,h-1,h+2,-9,6.4)
    for i in range(n):
        y=3.2+i*(h-4)/n; x=-W2+3.4
        while x<W2-5:
            b=rs.uniform(2.6,4.6); hh=rs.uniform(8.6,12.2); q=rs.randint(8)
            if rs.rand()<.10: 
                if rs.rand()<.5: E_(m,'go','oz',x+3,y+3,1,2.8,3,2.8)
                else: C_(m,f'k{q}','oz',(x+3,y,1),(x+3,y+4,1),2,2.6); E_(m,'le','oz',x+3,y+6.4,1,3,2.6,3)
                x+=7; continue
            if x+b>W2-3: break
            B_(m,f'k{q}',f'b{len(m.ps)%5}',x,x+b-.4,y,y+hh,-3,3.4,.5); (rs.rand()<.7) and B_(m,'go','pr',x+.4,x+b-.8,y+hh*.62,y+hh*.62+1.1,3.2,3.7,.1); x+=b
    return m
def kuchyn():
    m=base(w=Wd,t=Wt,q=Mt,b=Bi,r=ram(.985,1.),f=['#c83808','#f07818','#ffb830','#ffe878','#fffcd0'],v=ram(.56,.8)); 
    B_(m,'b','sk',-27,27,0,20,-8,9,1); B_(m,'w','de',-28,28,20,23,-9,10,.8); 
    for x in(-26,-9): B_(m,'b',f'd{x}',x,x+15.4,2.4,18.4,9,10.2,.5); C_(m,'go','kl',(x+4,16.4,10.6),(x+11,16.4,10.6),.8)
    B_(m,'q','tr',9,26,1.6,19.6,9,10.4,.6); B_(m,'bk','ok',11,24,5,14,10.2,10.9,.3); B_(m,'f','oh',12.6,22.4,6,8.6,10.8,11.1,.2); C_(m,'gr','dr',(11,17,11.4),(24,17,11.4),.9); [E_(m,'r','kn',x,21.6,10.6,1.1,1.1,.9) for x in(12,16,20,24)]
    B_(m,'bk','pl',8.6,26.6,23,23.8,-6,8,.3); [E_(m,'gr','pl2',x,24,z,4,.6,3.6) for x,z in((13,3),(22,3))]; C_(m,'r','hr',(13,24,2),(13,30,2),4.4,4.8); E_(m,'r','hr2',13,31,2,4.8,1.6,4.8); E_(m,'bk','hr3',13,33,2,1.2,1.2,1.2); C_(m,'q','kon',(22,24,2),(22,29,2),4,3.2); C_(m,'q','kon2',(24.6,26,2),(28,30,2),1,.7); E_(m,'q','kon3',22,30,2,2.4,1.4,2.4)
    B_(m,'q','dr1',-22,-8,22.6,23.6,-4,7,.3); B_(m,'v','dr2',-20.4,-9.6,23.4,23.9,-2.4,5.6,.2); m.chain('gr','bat',[(15,23,-5),(15,30,-5),(15,31.6,-2),(15,29.4,0)],[1,1,.9,.8],0)
    [E_(m,c,'ov'+c,x,25,z,2.3,2.2,2.3) for x,z,c in((-3,0,'r'),(.6,2,'le'),(-1.4,4,'go'))]; B_(m,'w','mis',-6,4,22.6,24,-3,7,.6); return m
def postel(c1,c2):
    m=base(w=Wd,a=c1,b=c2,p=Bi); B_(m,'w','ram',-13,13,0,7,-24,26,1); B_(m,'w','cel',-14,14,0,21,-27,-23,1.4); [E_(m,'w','kou',x,22,-25,2.2,2.2,2.2) for x in(-12.6,12.6)]; B_(m,'p','ma',-12,12,7,11,-23,25,1.6); E_(m,'p','pol',0,13.4,-15,9.4,3.2,5.4); B_(m,'a','dek',-13,13,9,13.4,-7,26,2)
    for i in range(3):
        for j in range(4): (i+j)%2 or B_(m,'b',f'z{i}{j}',-12.4+i*8.4,-4.4+i*8.4,12.6,13.8,-6+j*8,1.6+j*8,.6)
    B_(m,'p','lem',-13.2,13.2,12,14.2,-9.4,-5.6,1.2); B_(m,'w','no',-14,14,0,12,25,28,1); return m
def stul(c,v=0):
    m=base(w=Wd,c=c,b=Bi,r=ram(.985,1.),f1=ram(.93,.9),f2=ram(.14,1.),v=ram(.58,.8)); [B_(m,'w',f'n{x}{z}',x-1.6,x+1.6,0,17,z-1.6,z+1.6,.5) for x in(-22,22) for z in(-9,11)]; B_(m,'w','de',-26,26,17,20,-13,15,1.2); B_(m,'c','ub',-19,19,19.4,20.8,-13.4,15.4,.6); B_(m,'c','ub2',-19,19,11,20.4,14.8,16,.5)
    for i in range(7): x=-16+i*5.4; E_(m,'b','kr',x,12.4,16,1.1,1.1,.5)
    C_(m,'v','va',(-1,20.6,0),(-1,26,0),3,2.2); 
    for i,(x,y,z,k) in enumerate(((-6,33,0,'f1'),(-1,36,-1,'f2'),(4,33.4,1,'f1'),(-3.4,31,3,'f2'))): C_(m,'le','st',(-1,26,0),(x,y-1,z),.5); E_(m,k,f'q{i}',x,y,z,2.6,2.4,2.4); E_(m,'go' if k=='f1' else 'br',f'q{i}',x,y+.5,z+2,1,1,.8)
    if v==0: C_(m,'r','hr',(-13,20.6,4),(-13,24,4),2.6,2.9); E_(m,'br','hr',-13,24.4,4,2.3,.6,2.3); E_(m,'b','ta',13,21.2,5,5.4,.8,5); [E_(m,'br',f's{i}',12+i*2.4,22.4,4+(i%2)*2.4,1.9,1.1,1.9) for i in range(3)]
    else: B_(m,'v','kn',9,18,20.8,22.4,1,9,.4); B_(m,'b','kn2',9.4,17.6,22.2,22.8,1.4,8.6,.2); C_(m,'go','sv',(-14,20.8,3),(-14,21.8,3),2.8); C_(m,'b','sv2',(-14,22,3),(-14,26.6,3),1.2); E_(m,'f2','sv3',-14,28.6,3,.9,1.6,.9)
    return m
def kvetina(k=0):
    m=base(t=ram(.045,.9),g=ram(.36,.9),f=ram(.93,.9)); C_(m,'t','k',(0,0,0),(0,9,0),5.4,7); E_(m,'t','k',0,10,0,8,1.6,8); E_(m,'br','k2',0,10.8,0,6.6,1,6.6); rs=np.random.RandomState(k)
    if k==0:
        for i in range(16): a=i*2.4; r=3+i%4*2.4; h=16+(i*7)%17; m.blade('g' if i%3 else 'le',f'l{i%4}',(0,11,0),(r*1.7*math.cos(a),h+10,r*1.5*math.sin(a)+2),3.6,1.2,side=(-math.sin(a),.2,math.cos(a)))
    else:
        for i in range(9): a=i*.7; y=14+(i*5)%16; E_(m,'le' if i%2 else 'g',f'l{i%3}',6*math.cos(a),y,5*math.sin(a),5,4.4,4.6)
        for i in range(8): a=i*1.7; E_(m,'f',f'f{i%2}',7*math.cos(a),14+(i*5)%18,4*math.sin(a)+4,2,1.9,1.8)
    return m
def pult(w,c,kind):
    m=base(w=Wd,c=c,b=Bi,q=Mt,s=ram(.42,.9),k=ram(.58,.9),r=ram(.985,1.)); W2=w/2; B_(m,'c','te',-W2,W2,0,19,-9,10,1); B_(m,'b','de',-W2-1,W2+1,19,22,-10,12,1); B_(m,'b','so',-W2,W2,0,2.6,9.6,11,.4)
    n=int(w//24)
    for i in range(n): x=-W2+w*(i+.5)/n; B_(m,'b',f'pa{i%3}',x-w/n*.38,x+w/n*.38,5,16.4,9.8,10.6,.4); B_(m,'c',f'pb{i%3}',x-w/n*.38+1.4,x+w/n*.38-1.4,6.4,15,10.4,11,.3); 
    if kind=='lec':
        for i in range(n): x=-W2+w*(i+.5)/n; B_(m,'b','kr',x-1,x+1,7.4,14,10.9,11.4,.2); B_(m,'b','kr',x-3.4,x+3.4,9.8,11.6,10.9,11.4,.2)
        E_(m,'go','zv',W2-16,23.6,4,3.4,2.4,3.4); E_(m,'go','zv',W2-16,26.2,4,.9,.9,.9); B_(m,'q','pc',-W2+8,-W2+26,22,24,-4,8,.5); B_(m,'q','pc2',-W2+9,-W2+25,24,35,-3,-1,.6); B_(m,'k','pc3',-W2+10.4,-W2+23.6,25.4,33.6,-1.2,-.6,.2)
        C_(m,'k','va',(W2-34,22,0),(W2-34,27,0),2.6,2); [E_(m,'r' if i%2 else 'go',f'kv{i}',W2-34+(-4+i*2.7),32+(i%2)*2,0,2.2,2,2) for i in range(4)]; [C_(m,'le','kv',(W2-34,27,0),(W2-34+(-4+i*2.7),31,0),.5) for i in range(4)]
    else:
        B_(m,'q','pk',-W2+10,-W2+26,22,27,-3,8,.8); B_(m,'q','pk2',-W2+12,-W2+24,27,33,-3,1,.6); B_(m,'s','pk3',-W2+13.4,-W2+22.6,28.2,32,.8,1.4,.2)
        for i in range(4): x=W2-36+i*9; E_(m,['r','k','go','s'][i],'mb',x,25.4,3,3.4,3.4,3.4); E_(m,'b','mb',x,23.4,3,3.5,2.4,3.5); E_(m,'bk','mb',x,24.8,3,3.5,.7,3.5,k=0) if 0 else None
    return m
def lecic():
    m=base(q=Mt,b=Bi,r=ram(.985,1.),g=ram(.46,.9),k=ram(.58,.9),c=['#30688c','#4c98bc','#80ccdc','#b8f0f0','#e4ffff','#ffffff']); B_(m,'q','te',-27,27,0,24,-9,9,1.6); B_(m,'b','pa',-24,24,3,19,8.6,10,.6); B_(m,'k','di',-20,2,8,16.4,9.8,10.6,.3); 
    for i,h in enumerate((2,5,3,7,4,6,2)): B_(m,'g','gr',-18.6+i*2.8,-17+i*2.8,9,9+h,10.5,10.9,.1)
    [E_(m,c,'tl'+c,x,y,10.4,1.7,1.7,.8) for x,y,c in((8,14,'r'),(14,14,'go'),(20,14,'g'))]; B_(m,'q','sl',6,22,6.4,8.6,9.8,10.6,.3)
    for i in range(3):
        for j in range(2): x=-15+i*15; z=-4+j*8.4; E_(m,'q','mi',x,24.4,z,5,1.2,4); E_(m,'c',f'ka{i}{j}',x,26.4,z,4.4,4.2,3.6)
    C_(m,'gr','an',(-23,24,-6),(-23,38,-6),1); E_(m,'r','an2',-23,39.4,-6,2.2,2.2,2.2); return m
def termin():
    m=base(q=Mt,g=ram(.46,.9),k=ram(.60,.9),r=ram(.985,1.),b=Bi); B_(m,'q','te',-11,11,0,22,-8,8,1.4); B_(m,'q','ho',-11,11,22,42,-8,3,1.6); B_(m,'bk','ob',-9,9,25,40,2.6,3.8,.5); B_(m,'g','ob2',-7.6,7.6,26.4,38.6,3.6,4.2,.2); B_(m,'b','bi',-5,5,30,35,4.1,4.5,.2); E_(m,'k','bi2',0,32.5,4.5,2.2,2.2,.5); B_(m,'k','kl',-9,9,21.6,23,3,9.4,.4)
    for i in range(4): B_(m,'b','kk',-7.4+i*4,-4.4+i*4,22.8,23.6,4.4,7.8,.2)
    B_(m,'bk','st',-6,6,8,10,7.8,8.6,.2); E_(m,'r','sv',7,15,8.4,1.3,1.3,.7); return m
def gauc(c):
    m=base(c=c,w=Wd,p=ram(.13,.9),r=ram(.985,.9)); B_(m,'c','se',-25,25,5,13,-8,11,2.6); B_(m,'c','op',-26,26,7,26,-12,-6,3); [B_(m,'c',f'r{s}',s*27-3.4,s*27+3.4,4,19,-11,11,2.8) for s in(-1,1)]; [B_(m,'c',f'p{s}',(-24 if s else .6),(-.6 if s else 24),12,16.4,-6,10.6,2) for s in(0,1)]
    [C_(m,'w','no',(x,0,z),(x,5,z),1.7) for x in(-25,25) for z in(-8,9)]; B_(m,'p','pol',-21,-11,15,24,-6,-3,2); B_(m,'r','pol2',12,21,15,23.4,-6,-3,2); return m
def stolek():
    m=base(w=Wd,b=Bi,k=ram(.58,.9),r=ram(.985,.9),p=ram(.13,.9)); [C_(m,'w','n',(x,0,z),(x,9,z),1.8) for x in(-22,22) for z in(-8,9)]; B_(m,'w','de',-27,27,9,12.6,-11,13,1.2); B_(m,'k','ca',-20,-8,12.6,13.6,-3,7,.3); B_(m,'b','ca2',-18,-10,13.4,13.9,-1,2,.1); B_(m,'r','cb',-9,2,12.6,13.4,1,10,.3); C_(m,'b','hr',(14,12.6,2),(14,16.4,2),2.9,3.2); E_(m,'br','hr',14,16.8,2,2.7,.6,2.7); E_(m,'p','ko',7,14.4,-4,3.6,1.4,3); return m
def pristroj(seed=0):
    m=base(q=Mt,b=Bi,r=ram(.985,1.),g=ram(.46,.9),k=['#0c2838','#144858','#1c7078','#2ca098','#60dcc0','#c0fff0'],o=ram(.10,1.),v=ram(.77,.9)); B_(m,'q','te',-27,27,0,20,-9,10,1.4); B_(m,'q','ho',-26,26,20,46,-9,1,1.8); B_(m,'bk','ra',-22,22,24,43,.6,2,.6); B_(m,'k','ob',-20.4,20.4,25.4,41.6,1.8,2.5,.2)
    ys=[31+5*math.sin(i*.9+seed*1.7)*(1 if i%3 else .3)+2 for i in range(14)]; m.chain('g','vl',[(18-i*2.8,y,2.8) for i,y in enumerate(ys)],[.8]*14,0); B_(m,'q','pu',-27,27,19,22,1,11.6,.8)
    for i in range(6): E_(m,['r','o','g','v','go','b'][i],f'tl{i}',-21+i*5,22.6,7,1.7,1.2,1.5)
    C_(m,'gr','pa',(14,22,6),(16,28,6),.8); E_(m,'r','pa2',16,29,6,2,2,2); [B_(m,'bk','ve',-20+i*4,-18+i*4,5,14,9.8,10.4,.2) for i in range(5)]; B_(m,'b','st',6,22,5,14,9.8,10.6,.4); E_(m,'g','bu',14,9.5,10.6,3.4,3.4,.6); C_(m,'r','bu2',(14,9.5,11.2),(16,11.6,11.2),.5); return m
def labstul():
    m=base(w=Wd,b=Bi,q=Mt,g=ram(.46,.9),r=ram(.985,1.),k=ram(.58,.9),v=ram(.77,.9),v2=ram(.42,.9)); B_(m,'w','te',-40,40,0,19,-12,12,1.2); B_(m,'b','de',-42,42,19,22,-14,15,1); [B_(m,'w',f'za{i}',-38+i*26,-14+i*26,3,16.6,11.8,12.8,.5) for i in range(3)]; [E_(m,'go','kn',-26+i*26,10,13.4,1.6,1.2,1) for i in range(3)]; B_(m,'v2','pl',-37,37,21.8,22.8,-9,10,.4); return m
def cedule():
    m=base(b=Bi,r=ram(.985,1.),w=Wd); B_(m,'w','ra',-16,16,0,26,0,2,1); B_(m,'b','pl',-14,14,2,24,1.6,2.8,.4); B_(m,'r','k',-2.8,2.8,5,21,2.6,3.6,.5); B_(m,'r','k',-8,8,10.2,15.8,2.6,3.6,.5); return m
def pelisek(c,d):
    m=base(a=c,b=Bi,k=d); m.chain('a','o',[(15*math.cos(t),4,10*math.sin(t)) for t in np.linspace(0,math.tau,25)],[4]*25,0); E_(m,'b','v',0,3.4,0,13,2,8.6); m.poly('k','srd',(0,7,11.4),U,V,[(x*.5,y*.5) for x,y in HEART],1,.6); return m
def miska():
    m=base(b=Bi,a=ram(.985,1.),k=['#5c3018','#8c5028','#b87840','#dca060','#f4c890']); E_(m,'a','m',0,2,0,8,3,7); E_(m,'b','m1',0,4.4,0,6.4,1,5.4); E_(m,'k','m2',0,4.8,0,5.4,1.2,4.6); [E_(m,'k','m3',x,6,z,1.7,1.2,1.6) for x,z in((-3,0),(2.4,1.4),(0,-2.2),(-.6,2.4),(3,-1.4))]; return m
def krb():
    m=base(k=['#3c2c34','#5c444c','#7c5c60','#9c7874','#bc988c','#dcbcac'],w=Wd,f=['#c83808','#f07818','#ffb830','#ffe878','#fffcd0'],b=Bi); 
    for y in range(6):
        for i in range(5): x=-26+i*11+(y%2)*5; x1=min(27,x+10); (abs((x+x1)/2)<14 and y<4) or B_(m,'k',f'c{(i+y)%3}',max(-27,x),x1,y*6.4,y*6.4+5.6,-8,7+((i*y)%2)*.8,.9)
    B_(m,'bk','di',-13,13,0,25,-7,3,.6); B_(m,'w','ri',-29,29,38,42,-9,10,1); [C_(m,'w','po',(-9+i*9,2,4),(-3+i*6,3.4,5),2) for i in range(3)]
    for x,h in((-7,12),(-3,18),(1,22),(5,16),(9,10)): m.blade('f','pl',(-x,2,5),(-x*.8,h,5),3.4,1.2)
    C_(m,'b','sv',(-20,42,0),(-20,48,0),1.6); E_(m,'f','sv2',-20,50,0,1,1.8,1); B_(m,'go','ho',14,24,42,53,-2,2,1); E_(m,'b','ho2',19,47.6,2,3.6,3.6,.6); return m
PR=dict(knih1=lambda:knih(1),knih2=lambda:knih(5),knih3=lambda:knih(9),knih4=lambda:knih(14),kuchyn=kuchyn,postel1=lambda:postel(ram(.60,.95),ram(.56,.6)),postel2=lambda:postel(ram(.97,.9),ram(.93,.6)),stul1=lambda:stul(ram(.985,.95)),stul2=lambda:stul(ram(.56,.8),1),kvet0=lambda:kvetina(0),kvet1=lambda:kvetina(1),pultl=lambda:pult(166,ram(.985,.95),'lec'),pulto=lambda:pult(138,ram(.60,.95),'obch'),lecic=lecic,termin=termin,gauc=lambda:gauc(ram(.56,.8)),stolek=stolek,pris1=lambda:pristroj(0),pris2=lambda:pristroj(2),labst=labstul,cedule=cedule,peli1=lambda:pelisek(ram(.93,.8),ram(.985,1.)),miska=miska,krb=krb)
if __name__=='__main__':
    ks=[a for a in sys.argv[1:] if a in PR] or list(PR); O={}; F='/home/claude/m3/src/nabytek.npz'
    for k in ks: O[k]=render(PR[k](),'f',yaw=0,pitch=PT,scale=1.,W=230,H=170,lines=1.2); print(k,O[k].shape[1::-1],end=' ',flush=True)
    np.savez_compressed(F,**{**(dict(np.load(F)) if os.path.exists(F) else {}),**O}); x=y=h=0; P=Image.new('RGB',(1600,1100),(206,170,120))
    for k,o in O.items():
        q=Image.fromarray(o); q=q.resize((q.width*3,q.height*3),0)
        if x+q.width>1600: x=0; y+=h+6; h=0
        P.paste(q,(x,y),q); x+=q.width+12; h=max(h,q.height)
    P.crop((0,0,1600,min(1100,y+h+6))).save('/home/claude/m3/t/nab.png')
