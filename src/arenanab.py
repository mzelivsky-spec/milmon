"""Sloupy, sochy a kameny do prvních tří arén (4.7)"""
from nabytek import *
import nabytek
St=['#4c5470','#6c7694','#949eb8','#bcc4d6','#dde2ec','#f8faff']; Gd=['#6c3c08','#a86810','#dc9c20','#f8c848','#ffe890','#fffbd8']
def sloup(c,h=52):
    m=base(s=St,g=Gd,c=c); B_(m,'s','pa',-9,9,0,5,-7,8,1); B_(m,'g','pb',-8,8,5,7,-6,7,.6); C_(m,'s','dr',(0,7,0),(0,h-10,0),5.4,4.8); 
    for i in range(-2,3): C_(m,'s',f'z{i%2}',(i*2.1,8,4.2-abs(i)*.7),(i*1.9,h-11,3.8-abs(i)*.7),.8,.8)
    B_(m,'g','hl',-7,7,h-10,h-7.6,-6,7,.6); B_(m,'s','hl2',-9,9,h-7.6,h-2,-7,8,1); C_(m,'c','st',(0,h*.55,5),(0,h*.55,5.6),0.1,2.6); return m
def socha(k):
    """zlatý Milball na podstavci s barvou sezóny"""
    m=base(s=St,g=Gd,c=ram([.93,.13,.07,.55][k],1.)); B_(m,'s','p1',-12,12,0,5,-9,10,1.2); B_(m,'s','p2',-10,10,5,20,-7,8,1); B_(m,'g','p3',-11,11,20,22.4,-8,9,.7); B_(m,'g','ce',-6,6,8.6,16,7.6,8.8,.4); E_(m,'c','ce2',0,12.4,8.8,2.6,2.6,.7)
    C_(m,'g','no',(0,22,0),(0,26,0),3.4,2.6); E_(m,'g','ko',0,35,0,9.4,9.4,9.4); E_(m,'bk','ko',0,35,0,10,1.3,10,k=0) if 0 else E_(m,'s','ko',0,35,0,9.9,1.3,9.9); E_(m,'c','ku',0,35,9,3.2,3.2,1.6); E_(m,'s','ku2',0,35,10.4,1.7,1.7,.9)
    [m.blade('g',f'kr{i%2}',(-(-7+i*3.5),42.4,0),(-(-9+i*4.5),49+(i==2)*2.4-abs(i-2)*.8,0),2.6,1.1,side=(1,0,0)) for i in range(5)]; return m
def prap(k):
    m=base(g=Gd,c=ram([.93,.12,.06,.56][k],1.05),w=['#e8d8c8','#fff4e4','#ffffff','#ffffff']); C_(m,'g','ty',(-10,40,0),(10,40,0),1.3); [E_(m,'g','ty',x,40,0,2,2,2) for x in(-11,11)]; m.poly('c','lt',(0,24,0),U,V,[(8.6,15),(-8.6,15),(-8.6,-11),(0,-16),(8.6,-11)],1,.6)
    if k==0: [E_(m,'w','zn',5*math.cos(a),26+5*math.sin(a),1.6,2.7,2.7,.7) for a in np.linspace(.3,.3+math.tau,6)[:-1]]; E_(m,'g','zn2',0,26,2,2.2,2.2,.8)
    if k==1: E_(m,'w','zn',0,26,1.6,3.8,3.8,.8); [m.blade('w','zn2',(5*math.cos(a),26+5*math.sin(a),1.4),(8*math.cos(a),26+8*math.sin(a),1.4),1.3,.5,side=(-math.sin(a),math.cos(a),0)) for a in np.linspace(0,math.tau,9)[:-1]]
    if k==2: m.blade('w','zn',(-4,20,1.4),(4,32,1.4),4.6,.7,side=(1,-.6,0)); C_(m,'g','zn2',(4,19,2.2),(-4,31,2.2),.5)
    if k==3: [C_(m,'w','zn',(6.4*math.cos(a),26+6.4*math.sin(a),1.6),(-6.4*math.cos(a),26-6.4*math.sin(a),1.6),.9) for a in(0,math.pi/3,2*math.pi/3)]; [E_(m,'w','zn',4*math.cos(a),26+4*math.sin(a),1.7,1.5,1.5,.6) for a in np.linspace(0,math.tau,7)[:-1]]
    return m
def kamen(i):
    m=base(k=['#3c4058','#5c6280','#8088a4','#a8b0c4','#d0d6e2','#f4f8ff'],mo=ram(.36,.7)); m.rock('k','a',(0,8,0),(12,11,9),20+i,14,0); m.rock('k','b',(-7 if i%2 else 7,4,6),(6,5,5),30+i,12,0); E_(m,'mo','m',2,17,1,5,1.4,4); return m
def lekno():
    m=base(l=ram(.38,.9),l2=ram(.34,.8),f=ram(.93,.8)); E_(m,'l','a',0,2,0,12.6,1.8,10); E_(m,'l2','a',0,2.6,0,10,1.6,7.8); [C_(m,'l','z',(0,3.6,0),(10*math.cos(a),3.2,8*math.sin(a)),.5) for a in np.linspace(0,math.tau,9)[:-1]]; return m
PRA=dict(sloup1=lambda:sloup(ram(.77,.9)),sloup2=lambda:sloup(ram(.55,.9)),sloup3=lambda:sloup(ram(.13,1.)),**{f'soch{k}':(lambda k=k:socha(k)) for k in range(4)},**{f'prap{k}':(lambda k=k:prap(k)) for k in range(4)},**{f'kam{k}':(lambda k=k:kamen(k)) for k in range(4)},lekno=lekno)
if __name__=='__main__':
    O={k:render(f(),'f',yaw=0,pitch=26 if k[:4] in('soch','slou') else 8 if k[:4]=='prap' else 30,scale=1.,W=230,H=170,lines=1.2) for k,f in PRA.items()}; np.savez_compressed('/home/claude/m3/src/arenanab.npz',**O); print({k:v.shape[1::-1] for k,v in O.items()}); x=0; P=Image.new('RGB',(1700,240),(98,112,164))
    for k,o in O.items(): q=Image.fromarray(o); q=q.resize((q.width*3,q.height*3),0); P.paste(q,(x,236-q.height),q); x+=q.width+8
    P.save('/home/claude/m3/t/arn.png')
