"""Verze 3.0: 14 nových Milmonů (94–107)"""
import sys
from wild import *
from wild import tuft,star,leg
def ring(m,mat,g,c,rx,rz,r,n=12,ty=0,mode=0,j=0,k=1):
    P=[(c[0]+rx*math.cos(a),c[1]+ty*math.cos(a),c[2]+rz*math.sin(a)) for a in np.linspace(0,math.tau,n+1)]
    for i in range(n): m.cap(mat,g,P[i],P[i+1],r+(j if i%2 else 0),r+(0 if i%2 else j),k,mode)
def eye(m,p,q,c,far=1,s=1,mad=0,hi='#ffffff',dk='#1a1020'):
    """dvě oči: velké na bližší straně, menší na vzdálenější"""
    e=dict(B=dk,I=hi,c=c[0],l=c[1])
    A_={1:[".BBB.","BIIBB","BIBcB","BBccB","BclcB",".BBB."],2:[".BBBB.","BIIBBB","BIIBcB","BBBccB","BBcclB","BcclcB",".BBBB."],0:["BBB","IBc","BcB"]}[s]; B_={1:[".BB.","BIBB","BBcB","BclB",".BB."],2:[".BBB.","BIBBB","BBBcB","BBclB","BcclB",".BBB."],0:["BB","Ic"]}[s]
    s=max(2,s) if mad else min(3,s+1)
    A_={0:["BBB","IBc","BcB"],2:[".BBBB.","BIIBBB","BIIBcB","BBBccB","BBcclB","BccllB",".BBBB."],3:[".BBBBB.","BBBBBBB","BIIBBcB","BIIBccB","BBBcclB","BccclIB","BcclllB",".BBBBB."]}[s]; B_={0:["BB","Ic"],2:[".BBB.","BIBBB","BIBcB","BBccB","BcclB",".BBB."],3:[".BBBB.","BBBBBB","BIIBcB","BIIccB","BBcclB","BcclIB","BcllB.",".BBB.."]}[s]
    if mad: A_=[r if i else r.replace('.','B',1)[:1]+'BBB'+r[4:] for i,r in enumerate(A_)]; A_[0]='B'*(len(A_[1])-2)+'..'; A_[1]='B'*len(A_[1]); B_=B_[:]; B_[0]='..'+'B'*(len(B_[1])-2); B_[1]='B'*len(B_[1])
    m.stamp(p,A_,e); m.stamp(q,B_,e)
def bearmats(m):
    m.mat('fu',['#241a2a','#46323e','#6c4c4e','#96705e','#c09a78','#e6cca4'],fur=.05); m.mat('cr',['#5c4438','#a08468','#d0b48c','#ecd8b0','#faf0d4','#ffffff'],fur=.03); m.mat('no',['#100c14','#201a24','#383040','#585062','#8c8496','#c8c0cc'],w=2); m.mat('ea',['#3a1c28','#6e3c44','#a05c5c','#c88478','#e4ac9c','#f6d0c0'])
    m.mat('re',['#4a0c1c','#8a1a2c','#c03038','#e4564a','#f88c70','#ffc8a8']); m.mat('wr',['#5a5468','#9a94a4','#ccc6cc','#ebe6e4','#fbf8f2','#ffffff']); m.mat('st',['#1c2034','#383f58','#5c667e','#8a96aa','#bcc6d4','#f0f6fa'],gloss=.93); m.mat('go',['#5a3408','#a06814','#d89c28','#f4c848','#ffe890','#fffbd8'],w=1.4); m.mat('cw',['#4a4438','#8c8470','#c4bca0','#e8e2cc','#faf8ec','#ffffff'],w=1.6)
def cubrawl():
    m=Mon(); bearmats(m)
    m.ell('fu','body',(0,20,0),(13.5,15.5,13.5)); m.ell('cr','body',(9,18,0),(9,12,9.6),None,0,mode=1)
    for z in(1,-1):
        m.cap('fu',f'l{z}',(1,10,z*7.4),(3,5,z*8.6),6.4,5.4,3); m.ell('fu',f'l{z}',(6,3.4,z*8.8),(7,3.6,5.2),None,2)
        m.cap('fu',f'a{z}',(4,28,z*12),(13,22 if z>0 else 29,z*16),5.2,4.8,3); m.ell('wr',f'a{z}',(16.4,21.6 if z>0 else 30.6,z*16),(5.8,5.6,5.6),None,1); m.cap('re',f'b{z}',(12.4,20+(0 if z>0 else 9),z*12.4),(12.4,24+(0 if z>0 else 9),z*20),1.6)
    m.ell('cr','tl',(-14,14,0),(4.4,4.4,4.4))
    m.at((4,34,0),(0,-18,0)); m.ell('fu','head',(6,43,0),(15.4,13.8,15)); m.ell('cr','head',(17,38.4,0),(8.4,6.6,8.4),None,4); m.ell('no','head',(24.6,41,0),(2.2,1.9,2.6),None,0)
    for z in(1,-1): m.ell('fu','head',(-1,55.4,z*10.4),(4.4,5.6,5),None,2); m.ell('ea',f'e{z}',(1.6,55.4,z*11.2),(2.6,3.6,3),None,0); m.ell('ea','head',(16,38,z*11),(4,2.4,3),None,0,mode=1)
    ring(m,'re','hb',(5.4,48.4,0),14.6,14.4,2.2,14,ty=.8); m.blade('re','hk',(-9,48,3),(-21,42,7),3,1.4,side=(0,1,.3)); m.blade('re','hk2',(-9,48,1),(-19,51,4),2.8,1.4,side=(0,1,.3))
    tuft(m,'fu','head',(4,43),(13,13.6),4,5,3,78,120,z=0,curl=.4); eye(m,(18.4,45,9.4),(20.6,45,-7.8),('#6a3a20','#c08050'),s=1); m.stamp((26,36.4,0),["B..B","BBBB"],dict(B='#3a2028')); m.home(); return m
def grizzlam():
    m=Mon(); bearmats(m)
    m.ell('fu','body',(-2,34,0),(17,22,17)); m.ell('fu','body',(2,48,0),(17,14,18.5)); m.ell('cr','body',(12,32,0),(10,18,11),None,0,mode=1)
    for z in(1,-1):
        m.cap('fu',f'l{z}',(-2,22,z*10),(3,12,z*12),9.6,7.4,4); m.cap('fu',f'l{z}',(3,12,z*12),(1,5,z*12),7,6,3); m.ell('fu',f'l{z}',(6,4,z*12.4),(9.4,4.4,6.6),None,2)
        for q in(-2.6,0,2.6): m.cap('cw',f'c{z}{q}',(14.6,3.4,z*12.4+q),(17.6,1.6,z*12.4+q),1.3,.5)
        y=34 if z>0 else 47; m.cap('fu',f'a{z}',(3,53,z*18),(9,44 if z>0 else 50,z*24),7.6,6.4,4); m.cap('fu',f'a{z}',(9,44 if z>0 else 50,z*24),(20,y+2,z*21),6.2,5.4,3); m.cap('wr',f'a{z}',(17,y+3,z*22),(20,y+2,z*21.4),6.6,6.8,1); m.ell('st',f'g{z}',(26,y,z*20.4),(8,7.6,7.6)); 
        for q in(-3.6,0,3.6): m.crystal('go',f'k{z}{q}',(31,y+2,z*20.4+q),(36.6,y+3,z*20.4+q),1.7,6,.8)
        m.ell('st',f'p{z}',(1,58,z*19),(8,6,7)); m.ell('go',f'p{z}',(2,63,z*21),(1.6,1.6,1.6))
    m.ell('cr','tl',(-20,24,0),(5.4,5.4,5.4)); tuft(m,'fu','body',(-6,42),(15,20),7,7,4,110,215,z=0,curl=.7,dr=.3)
    m.at((8,64,0),(0,-18,0)); m.ell('fu','head',(12,72,0),(15.4,14,15)); m.ell('cr','head',(24,66.6,0),(9.4,7.4,8.6),None,4); m.ell('no','head',(32.6,70,0),(2.6,2.2,3))
    for z in(1,-1): m.ell('fu','head',(4,85,z*11),(4.8,6,5),None,2); m.ell('ea',f'e{z}',(6.8,85,z*12),(2.8,3.8,3),None,0); tuft(m,'fu','head',(8,66),(9,8),3,7,3.4,195,265,z=z*12,curl=-.2,tz=z*3)
    ring(m,'re','hb',(11.4,77.6,0),14.8,14.6,2.4,14,ty=1); m.blade('re','hk',(-4,78,3),(-22,68,10),3.6,1.5,side=(0,1,.3)); m.blade('re','hk2',(-4,78,1),(-22,80,5),3.4,1.5,side=(0,1,.3)); m.ell('go','hb',(26,78.6,0),(1.6,2.6,3),None,0)
    tuft(m,'fu','head',(9,73),(12,14),4,6,3.2,75,125,z=0,curl=.4); eye(m,(25.6,73.6,8.6),(27.6,73.6,-7),('#a85a18','#f0a840'),s=1,mad=1)
    m.stamp((34,63.6,1),["BBBBB","WB.BW"],dict(B='#3a2028',W='#ffffff')); m.stamp((22,68,11.4),["p...",".p..","..p."],dict(p='#e8a898')); m.home(); return m
def ursamaul():
    m=Mon(); bearmats(m); m.mat('mn',['#14101c','#2a2030','#443446','#64505c','#8c7678','#baa89c'],fur=.05); m.mat('ho',['#6a1c0c','#b8400c','#f07818','#ffb038','#ffe07a','#fff8d0'],w=1.6,b=.12,glow=1)
    m.ell('fu','body',(-4,46,0),(22,28,22)); m.ell('mn','body',(0,68,0),(23,19,26)); m.ell('cr','body',(13,42,0),(12,22,13),None,0,mode=1)
    for z in(1,-1):
        m.cap('fu',f'l{z}',(-4,30,z*14),(3,17,z*17),13,9.6,5); m.cap('st',f'l{z}',(3,17,z*17),(1,7,z*17),9.4,8.6,3); m.ell('fu',f'l{z}',(7,5,z*17.4),(12,5.4,8.6),None,2)
        for q in(-3.6,0,3.6): m.cap('cw',f'c{z}{q}',(18,4.4,z*17.4+q),(22.4,1.8,z*17.4+q),1.8,.6)
        m.ell('st',f'p{z}',(0,84,z*27),(13,9.6,11)); [m.crystal('go',f'ps{z}{i}',(i*6-6,90,z*(28+i)),(i*8-10,101-abs(i-1)*2,z*(33+i*2)),2.6,6,.8) for i in range(3)]
        y,zz,fx=(42,33,34) if z>0 else (66,31,38); m.cap('fu',f'a{z}',(2,76,z*27),(12,58 if z>0 else 66,z*36),10.6,8.8,5); m.cap('fu',f'a{z}',(12,58 if z>0 else 66,z*36),(26,y+4,z*zz),8.6,7.6,4)
        m.cap('st',f'g{z}',(24,y+5,z*zz),(32,y+1,z*zz),10.4,12.4,3); m.ell('st',f'g{z}',(fx+6,y-1,z*zz),(13,12.6,12.6),None,2); ring(m,'go',f'gr{z}',(24.6,y+5,z*zz),2.4,10.6,1.6,12,ty=9.6)
        for a,b in((-5.6,4),(0,6),(5.6,4),(-3,-3),(3,-3)): m.crystal('go',f'k{z}{a}{b}',(fx+15,y+b,z*zz+a),(fx+24,y+b*1.2,z*zz+a*1.2),2.3,6,.85)
        m.poly('ho',f'g{z}',(fx+6,y+2,z*(zz+12.4)),(-1,0,0),(0,1,0),[(0,6),(4,0),(0,-6),(-4,0)],40,.4,mode=1)
    m.ell('cr','tl',(-27,34,0),(7,7,7)); tuft(m,'mn','body',(-8,64),(20,24),9,11,5.4,85,215,z=0,curl=.7,dr=.3); tuft(m,'mn','body',(6,70),(18,20),5,10,5,235,300,z=10,curl=.1)
    m.at((14,88,0),(0,-18,0)); m.ell('fu','head',(20,96,0),(17,15.4,16.4)); m.ell('cr','head',(33,90,0),(10.6,8.4,9.6),None,4); m.ell('mn','head',(12,104,0),(15,11,16),None,3); m.ell('no','head',(42.6,94.4,0),(3,2.4,3.4)); m.ell('mo','jm',(36,83,0),(8,3,6.4)) if 0 else None
    for z in(1,-1): m.ell('fu','head',(11,111,z*13),(5.2,6.4,5.4),None,2); m.ell('ea',f'e{z}',(14,111,z*14),(3,4.2,3.2),None,0); tuft(m,'mn','head',(12,94),(12,11),4,10,4.6,180,265,z=z*13,curl=-.2,tz=z*4); m.cap('cw',f'fa{z}',(40,87,z*4),(41,81.6,z*4.4),1.7,.5)
    m.poly('ho','head',(30,106,0),(0,0,1),(-.5,1,0),[(0,7),(3,2),(7,3),(3.4,-1),(0,-6),(-3.4,-1),(-7,3),(-3,2)],20,.4,mode=1)
    for i in range(6): m.blade('mn',f'mh{i}',(14-i*4,114-i*2.6,0),(8-i*7,128-i*5.4,(-1)**i*3),4.6,2.2,side=(1,.6,0))
    eye(m,(34.4,97.6,9),(36.6,97.6,-7.4),('#e05818','#ffc848'),s=1,mad=1); m.stamp((44.6,84.6,1),["BBBBBBB","B.rrr.B",".BBBBB."],dict(B='#2a1420',r='#a02c34')); m.stamp((30,93,12.4),["p....",".pp..","...pp"],dict(p='#f0b8a0')); m.home(); return m
# ---------------------------------------------------------------- můra
def mothmats(m):
    m.mat('bd',['#2a2044','#4c3c70','#74609c','#a08cc4','#ccbce4','#f0e6fa'],fur=.03); m.mat('fl',['#6c5c88','#a898c0','#d4c8e4','#efe8f8','#fdfbff','#ffffff'],fur=.05); m.mat('wg',['#1c1640','#362c70','#584aa4','#8070cc','#b0a0e8','#e0d8fc']); m.mat('w2',['#4c1c54','#8c3a80','#c464a8','#ec98c8','#fcc8e0','#fff0f8']); m.mat('ye',['#7a5a18','#c89a30','#f4cc58','#ffe890','#fff6c8','#ffffff'],w=1.8,b=.15,glow=1); m.mat('gr',['#1c3c34','#34685a','#58987c','#8cc8a0','#c0e8c4','#ecfce8']); m.mat('dk',['#120e24','#221a3c','#382c58','#54447c','#806ca8','#b4a4d0'],w=1.5)
def moon(R,k=.72): 
    P=[(R*math.cos(a),R*math.sin(a)) for a in np.linspace(math.radians(60),math.radians(300),12)]; c=R*.45; r2=math.hypot(P[0][0]-c,P[0][1]); a0=math.atan2(P[-1][1],P[-1][0]-c); a1=math.atan2(P[0][1],P[0][0]-c)
    a0=a0%math.tau; a1=a1%math.tau; return P+[(c+r2*math.cos(a),r2*math.sin(a)) for a in np.linspace(a0,a1,12)[1:-1]]
def larvini():
    m=Mon(); mothmats(m)
    for i,(x,y,r) in enumerate(((-26,7,6),(-17,8,7.4),(-7,9,8.4),(3,12,9.4))):
        m.ell('gr' if i%2 else 'bd','body',(x,y,0),(r*.9,r,r),None,2); m.ell('fl','body',(x,2,0),(r,3,r),None,0,mode=1)
        for z in(1,-1): m.cap('dk',f'f{i}{z}',(x,4,z*(r-2)),(x+1,1.4,z*(r)),1.9,1.5); m.ell('ye','body',(x,y+2,z*r),(1.8,1.8,3),None,0,mode=1)
    m.poly('ye','tm',(-32,15,1),(-.81,0,.59),(.25,1,0),[(a*.62,b*.62) for a,b in moon(9)],1.8,.8); m.cap('bd','body',(-29,8,0),(-32,11,0),3,1.6)
    m.at((8,20,0),(0,-20,0)); ring(m,'fl','col',(7,20,0),9,10,4.4,12,ty=1.6,j=1); m.ell('bd','head',(10,30,0),(13,12.4,13)); m.ell('fl','head',(18,26,0),(8,6.4,10),None,0,mode=1)
    for z in(1,-1): m.chain('dk',f'an{z}',bez([(8,40,z*5),(6,52,z*9),(14,56,z*14)],5),[1.2,1.1,1,1,1,1]); m.ell('ye',f'an{z}',(14.6,56.6,z*14.4),(2.7,2.7,2.7)); m.ell('w2','head',(18,26,z*10.4),(3.6,2.2,3),None,0,mode=1)
    m.poly('ye','head',(16,39,0),(0,0,1),(-.6,1,0),[(a*.4,b*.4) for a,b in moon(8)],16,.3,mode=1)
    eye(m,(19.6,31,8.6),(21.8,31,-7.2),('#6a48b8','#b89cf4'),s=2); m.stamp((23.4,25,1),["B..B",".BB."],dict(B='#3a2458')); m.home(); return m
def cocoluna():
    m=Mon(); mothmats(m); m.mat('sl',['#5c4c80','#9484b4','#c4b8dc','#e4dcf2','#f8f4fc','#ffffff'],fur=.02); m.mat('vo',['#0c0820','#160f30','#221846','#33265e','#4c3c80','#7060a8'],w=1.2)
    m.ell('sl','c',(0,40,0),(20,26,19)); m.ell('sl','c',(-3,60,0),(13,16,12.6),None,6); m.ell('sl','c',(2,20,0),(12,13,11.6),None,6)
    for i in range(9): y=16+i*6.4; ry=np.interp(y,[14,24,40,56,70],[9,16,20.4,16.6,9.4]); ring(m,'bd' if i%3==1 else 'fl','c',(0 if y<50 else -2,y,0),ry,ry*.95,1.5,18,ty=3.6*(1 if i%2 else -1))
    m.ell('vo','c',(12.4,42,13.4),(11,7,11),None,0,mode=1); m.ell('fl','lid',(13.4,50,14.4),(9,2.4,8)); m.ell('fl','lid',(13.4,34.4,14.4),(9,2.2,8))
    m.poly('ye','mn',(-14,60,2),(-.81,0,.59),(.12,1,0),moon(31),2.6,1.2); m.cap('fl','th',(-4,75,0),(-6,86,0),1.2,.8)
    for i,(x,y,z,s) in enumerate(((22,72,14,4.6),(-20,20,20,3.6),(26,14,-10,3.4))): star(m,'ye',f's{i}',(x,y,z),s,t=1.2)
    e=dict(B='#0c0820',y='#ffe890',w='#ffffff'); m.stamp((9.4,42.6,18),[".yy.","ywyy","yyyy",".yy."],e); m.stamp((18.4,42.6,9),["yy","wy","yy"],e); return m
def mothessa(back=False):
    m=Mon(); mothmats(m); s=-1 if back else 1; U=N(A(-.81*s,0,.59)); FV=N(A(.55*s,.2,.8))
    def wing(z,up):
        P=[(0,0),(10,16),(26,33),(47,42),(62,38),(58,26),(63,16),(54,8),(40,-3),(18,-9)] if up else [(0,0),(16,-3),(36,-8),(46,-18),(40,-28),(44,-38),(33,-42),(26,-35),(18,-40),(9,-24)]
        side=1 if z>0 else -1; u=U*side; o=A(-2,58 if up else 54,0)+U*side*7-FV*(4 if up else 7); g=f'w{side}{up}'; P=[(a*1.04,b*1.04) for a,b in P]; P=P if side*s>0 else P
        m.poly('wg' if up else 'w2',g,o,u,(0,1,0),P,1.6,1.4); C=[(38,18),(29,-20)][0 if up else 1]
        for R_,mt in((13,'w2' if up else 'wg'),(9.4,'dk'),(6.6,'ye')): m.poly(mt,g,o+u*C[0]+A(0,C[1],0),u,(0,1,0),[(R_*.8*math.cos(a),R_*.8*math.sin(a)) for a in np.linspace(0,math.tau,13)[:-1]],20,.3,mode=1)
        m.poly('dk',g,o+u*(C[0]+.6)+A(0,C[1],0),u,(0,1,0),[(3*math.cos(a),4.4*math.sin(a)) for a in np.linspace(0,math.tau,9)[:-1]],22,.2,mode=1)
        for q in range(4 if up else 3): 
            a,b=(P[3+q],(0,0)) if up else (P[2+q*2],(0,0)); f=.86; m.poly('ye',g,o+u*a[0]*f+A(0,a[1]*f,0),u,(0,1,0),[(2*math.cos(t),2*math.sin(t)) for t in np.linspace(0,math.tau,7)[:-1]],16,.2,mode=1)
        for q in((3,.8),(5,.7)) if up else ((2,.7),(5,.7)): m.poly('bd',g,o,u,(0,1,0),[(0,.6),(P[q[0]][0]*q[1],P[q[0]][1]*q[1]+.5),(P[q[0]][0]*q[1],P[q[0]][1]*q[1]-.5),(0,-.6)][::-1],14,.2,mode=1)
    for z in(1,-1): wing(z,True); wing(z,False)
    m.ell('bd','body',(1,42,0),(8.4,15,8)); m.ell('bd','body',(-2,26,0),(7,13,6.6),None,3)
    for i in range(4): ring(m,'fl','body',(-1-i*.5,38-i*6,0),8.2-i*.9,8-i*.9,1.5,12)
    m.cap('bd','body',(-3,17,0),(0,8,0),4.6,1.6); star(m,'ye','ts',(1,4.4,2),4.6,u=tuple(U),t=1.4)
    if back: m.ell('fl','co0',(3,54,0),(11,6.4,12.4)); [m.blade('fl','co0',(3+8*math.cos(a),55,9*math.sin(a)),(3+13*math.cos(a),46,14.4*math.sin(a)),4.4,2.2,side=(-math.sin(a),0,math.cos(a)),k=1.6) for a in np.arange(12)*math.tau/12]
    for i in range(0 if back else 15): a=i*math.tau/15; m.blade('fl',f'co{i%3}',(4+5*math.cos(a),57+(i%3)*1.6,6*math.sin(a)),(5+14*math.cos(a),50+(i%3)*4,15*math.sin(a)),4.6,2.4,side=(-math.sin(a),0,math.cos(a)),k=.6)
    for z in(() if back else (1,-1)):
        m.chain('fl',f'ar{z}',[(7,46,z*7),(14,40,z*11),(18,47,z*7)],[2.6,2.2,1.8],1); m.chain('fl',f'lg{z}',[(4,34,z*6),(9,26,z*9),(7,18,z*7)],[2.4,1.9,1.4],1)
    m.at((8,64,0),(0,-20,0)); m.ell('bd','head',(8,72,0),(11.6,11,11.6)); m.ell('fl','head',(6,80,0),(9,5,9),None,2)
    for z in(1,-1):
        B=bez([(7,80,z*4),(4,94,z*8),(16,100,z*17)],7); m.chain('ye',f'an{z}',B,[1.3,1.2,1.1,1,1,.9,.9,.7])
        for i in range(2,8): 
            for q in(1,-1): m.cap('fl',f'an{z}',tuple(B[i]),(B[i][0]-1.5,B[i][1]+q*3.6*(1-abs(i-4)*.14),B[i][2]+q*2*z),.8,.4,0)
    m.poly('ye','head',(16,79,0),(0,0,1),(-.5,1,0),[(a*.5,b*.5) for a,b in moon(8)],16,.3,mode=1)
    eye(m,(16.6,72.4,8),(18.8,72.4,-6.6),('#c84898','#ffb0dc'),s=2); m.stamp((20.6,66.4,1),["B..B",".BB."],dict(B='#3a2458')); m.home(); return m
# ---------------------------------------------------------------- drak
def drmats(m):
    m.mat('sk',['#0a1a28','#143648','#205a68','#38868a','#68b4a6','#b0e2c8'],fur=.02); m.mat('be',['#6a3a1c','#b07434','#e4ac54','#f8d480','#fff0b8','#fffce4']); m.mat('ho',['#241c2c','#443848','#6c5c68','#9c8c90','#ccc0bc','#f4ecdc'],w=1.4); m.mat('fi',['#a02808','#e05010','#fc8c1c','#ffc43c','#ffec88','#fffce0'],w=1.8,b=.14,glow=1); m.mat('wi',['#34102c','#641c3c','#96304a','#c04c54','#e07c64','#f8b48c']); m.mat('cw',['#4a4438','#8c8470','#c4bca0','#e8e2cc','#faf8ec','#ffffff'],w=1.6); m.mat('rk',['#160e18','#2c1e2a','#46323c','#644a50','#8c6e6c','#b89c90'],fur=.03)
def flame(m,g,p,s,z=0):
    # ocas končí palicí ze žhavých krystalů
    p=A(*p); m.ell('rk',g,tuple(p),(4*s,4*s,4*s),None,2)
    for i,d in enumerate(((-.2,1,0),(-1,.45,.2),(.75,.6,.5),(-.5,.5,.9),(.1,.6,-.9),(-.75,-.35,.6),(.55,-.3,.8))): d=N(A(*d)); m.crystal('fi',f'{g}{i}',tuple(p+d*1.5*s),tuple(p+d*(12-i*.8)*s),2.7*s,6,.75)
def cindrake():
    m=Mon(); drmats(m)
    m.ell('sk','body',(-2,18,0),(13,12.4,11.4)); m.ell('be','body',(7,14,0),(10,10,8.6),None,0,mode=1)
    for z in(1,-1):
        m.cap('sk',f'l{z}',(-6,12,z*8),(-4,5,z*10),6.4,4.4,3); m.ell('sk',f'l{z}',(0,3,z*10.4),(6.4,3,4.4),None,2); m.cap('sk',f'a{z}',(6,18,z*9),(12,11,z*11.6),3.8,3,2); m.ell('sk',f'a{z}',(13.4,9.6,z*11.6),(3.4,3,3.2),None,1)
        for q in(-2,0,2): m.cap('cw',f'c{z}{q}',(5.6,2.4,z*10.4+q),(8,1.2,z*10.4+q),1.1,.4)
        m.poly('wi',f'w{z}',(-6,27,z*6),(-.81 if z>0 else .5,.1,.59 if z>0 else -.6),(-.1,1,0),[(0,0),(4,11),(15,15),(13,8),(17,3),(10,1),(8,-4)],1.3,.8)
    m.chain('sk','tl',bez([(-12,14,0),(-28,8,0),(-32,20,4)],6),[6,5.2,4.4,3.7,3,2.4,2]); flame(m,'tf',(-32,21,4),.95)
    m.at((6,28,0),(0,-20,0)); m.ell('sk','head',(8,38,0),(14.6,13,13.6)); m.ell('sk','head',(18,34,0),(9.6,7.6,9),None,4); m.ell('be','head',(18,29,0),(11,4.6,9.4),None,0,mode=1)
    for z in(1,-1): m.cap('ho',f'h{z}',(0,48,z*7),(-9,55,z*10),3,1,2); m.blade('wi',f'er{z}',(0,40,z*12),(-9,42,z*22),4,1.6,side=(0,1,.2)); m.ell('rk','head',(27,37,z*3),(1.4,1.1,1.2),None,0,mode=1); m.ell('fi','head',(17,33,z*10.6),(3,2,3),None,0,mode=1)
    for i,(x,y) in enumerate(((6,50),(-1,48),(-6,43))): m.crystal('fi',f'sp{i}',(x,y,0),(x-3.4,y+6-i,0),2.2,5,.8)
    eye(m,(18,40.6,9.2),(20.4,40.6,-7.6),('#c86818','#ffd050'),s=2); m.stamp((26.6,31,1),["B...B",".BwB."],dict(B='#4a1420',w='#ffffff')); m.home(); return m
def drakindle(back=False):
    bk=-1 if back else 1; m=Mon(); drmats(m)
    m.ell('sk','body',(4,44,0),(16,15,13)); m.ell('sk','body',(-14,40,0),(16,14.4,12.6),None,5); m.ell('be','body',(10,34,0),(18,11,9),None,0,mode=1)
    for z,dx in((8,0),(-8,8)):
        leg(m,'sk',f'l{z}',[(10+dx,38,z),(8+dx,24,z*1.2),(13+dx,12,z*1.2),(12+dx,5,z*1.2)],[8,5.8,4.6,4.4],1,(15+dx,3.4,z*1.2),(7,3.4,5),None,'cw'); leg(m,'sk',f'h{z}',[(-19+dx*.5,36,z),(-14+dx*.5,22,z*1.25),(-24+dx*.5,13,z*1.25),(-20+dx*.5,5,z*1.25)],[10.4,6.8,4.8,4.4],1,(-17+dx*.5,3.4,z*1.25),(7,3.4,5),None,'cw')
    m.chain('sk','tl',bez([(-28,40,0),(-48,34,0),(-52,58,2)],7),[8,7,6.2,5.4,4.6,3.8,3.2,2.6]); flame(m,'tf',(-52,59,2),1.35)
    for z in(1,-1):
        sd=(1 if z>0 else -1); o=tuple(A(-4,57,z*7)); u=tuple(N(A(-.81*bk*sd,.05,.59*sd))); P=[(0,0),(3,16),(12,32),(30,24),(25,16),(33,8),(24,4),(24,-6),(12,-4)]; m.poly('wi',f'w{z}',o,u,(-.1,1,0),P,1.4,.8); f=lambda a,b,o=A(*o),u=A(*u):tuple(o+u*a+N(A(-.1,1,0))*b); m.chain('sk',f'wa{z}',[f(-3,-6),f(3,16),f(12,32)],[4,2.8,1.8],2); m.cap('cw',f'wa{z}',f(12,32),f(12,39),1.6,.4)
        for q in(3,5): m.cap('sk',f'w{z}',f(11,30),f(P[q][0]*.94,P[q][1]*.94),1.2,.6,0)
    m.cap('sk','neck',(12,50,0),(24,68,0),10,7.4,5); m.cap('be','neck',(18,46,0),(30,64,0),7,5.4,1)
    for i,(x,y) in enumerate(((22,80),(16,72),(10,62),(0,60),(-10,56),(-20,54),(-30,46))): m.crystal('fi' if i%2 else 'ho',f'sp{i}',(x-2,y-3,0),(x-6,y+8-i*.4,0),2.8,5,.85)
    m.at((26,70,0),(0,-20,2)); m.ell('sk','head',(29,77,0),(12,10,10.4)); m.cap('sk','head',(34,74.6,0),(46,71,0),7.6,5.6,5); m.cap('be','jaw',(33,68,0),(45,65.6,0),5,3.6,2)
    for z in(1,-1): m.chain('ho',f'h{z}',bez([(22,84,z*6),(12,92,z*9),(4,102,z*8)],4),[3.6,3,2.4,1.6,.7]); m.blade('wi',f'er{z}',(22,76,z*9),(10,76,z*19),4.6,1.6,side=(0,1,.2)); m.ell('rk','head',(51,73.6,z*2.8),(1.5,1.2,1.2),None,0,mode=1); m.cap('cw',f'f{z}',(47,69,z*3.4),(47.4,64.4,z*3.6),1.3,.4); m.ell('sk','head',(35,81.6,z*5.6),(6,2.4,3),None,2)
    eye(m,(37,78.4,8.4),(39.4,78.4,-7),('#d87018','#ffe060'),s=1,mad=1); m.home(); return m
def volcadrake(back=False):
    m=Mon(); drmats(m)
    m.ell('rk','body',(-2,50,0),(20,24,19)); m.ell('rk','body',(2,68,0),(18,16,20)); m.ell('be','body',(14,46,0),(12,24,11),None,0,mode=1)
    for i in range(5): m.poly('fi','body',(18,34+i*8,0),(0,0,1),(0,1,0),[(-8+i*.4,.8),(0,-1.4),(8-i*.4,.8),(0,.3)],20,.2,mode=1)
    for z in(1,-1):
        m.cap('rk',f'l{z}',(-4,34,z*14),(5,20,z*18),12.4,9,5); m.cap('rk',f'l{z}',(5,20,z*18),(-1,7,z*18),8.4,6.4,3); m.ell('rk',f'l{z}',(6,4.4,z*18.4),(11.4,4.6,7.6),None,2); m.poly('fi',f'l{z}',(2,24,z*26),(-1,0,0),(0,1,0),[(-5,-6),(-2,0),(-4,5),(1,2),(5,7),(3,0),(5,-5),(0,-2)],30,.2,mode=1)
        for q in(-3.4,0,3.4): m.cap('cw',f'c{z}{q}',(16,3.6,z*18.4+q),(20.4,1.6,z*18.4+q),1.7,.5)
        m.cap('rk',f'a{z}',(6,72,z*20),(16,58,z*26),7.6,6,4); m.cap('rk',f'a{z}',(16,58,z*26),(27,62,z*20),5.6,5,3); m.ell('rk',f'a{z}',(30,63,z*19),(5,4.6,4.6),None,2); [m.cap('cw',f'ac{z}{q}',(33,63+q,z*19),(38,61.6+q*1.4,z*18),1.5,.4) for q in(-2.6,0,2.6)]
        sd=(1 if z>0 else -1); bk=-1 if back else 1; o=A(-10,76,0)+A(-.81*bk,0,.59)*sd*9; u=N(A(-.81*bk*sd,.05,.59*sd)); v=N(A(-.1,1,0)); P=[(a*1.12,b*1.12) for a,b in[(0,0),(6,22),(20,44),(36,40),(52,30),(45,20),(55,8),(43,4),(44,-10),(30,-6),(26,-18),(12,-10)]]
        m.poly('wi',f'w{z}',o,u,v,P,1.6,.8); f=lambda a,b:tuple(o+u*a*1.12+v*b*1.12); m.chain('rk',f'wa{z}',[f(0,0),f(7,22),f(20,44)],[5,3.8,2.4],2); m.cap('cw',f'wa{z}',f(20,44),f(21,53),2.2,.5)
        for q in(4,6,8,10): m.cap('rk',f'w{z}',f(19,42) if q<9 else f(6,20),f(*[c/1.12*.95 for c in P[q]]),1.5,.7,0)
        for q in range(3): m.crystal('fi',f'sh{z}{q}',(-2+q*5,84-q*2,z*(18+q)),(-6+q*6,95-q*3,z*(25+q*1.6)),2.8,5,.85)
    m.chain('rk','tl',bez([(-18,34,0),(-46,14,0),(-58,22,8),(-62,44,10)],9),[12,10.6,9.4,8.2,7,6,5,4,3.2,2.6]); flame(m,'tf',(-62,45,10),1.6)
    for i in range(7): p=bez([(-16,46,0),(-42,28,0),(-54,30,7)],6)[i]; m.crystal('fi' if i%2==0 else 'ho',f'ts{i}',tuple(p),(p[0]-3,p[1]+9-i*.7,p[2]),2.7,5,.85)
    m.cap('rk','neck',(8,78,0),(24,96,0),12,8.6,6); m.cap('be','neck',(15,74,0),(31,92,0),8.4,6,1)
    m.at((24,98,0),(0,-20,2)); m.ell('rk','head',(28,104,0),(13.4,11,11.6)); m.cap('rk','head',(34,101.6,0),(49,97,0),8.4,6.4,5); m.cap('sk','jaw',(33,92,0),(47,87,0),5.6,4,2); m.ell('fi','jaw2',(41,92.6,0),(8,3,5.4)); 
    for z in(1,-1): m.chain('ho',f'h{z}',bez([(20,111,z*7),(6,116,z*13),(4,130,z*18),(14,136,z*19)],7),[4.6,4.2,3.8,3.3,2.8,2.2,1.6,.7]); m.cap('ho',f'h2{z}',(16,104,z*10),(2,104,z*18),3,.8); m.ell('rk','head',(36,109,z*6.4),(7,2.8,3.4),None,2); m.ell('fi','head',(55,99.6,z*3),(1.6,1.3,1.3),None,0,mode=1); [m.cap('cw',f'f{z}{q}',(44+q*3.4,95.4-q,z*4.2),(44.4+q*3.4,90.4-q,z*4.2),1.4,.4) for q in(0,1)]
    for i in range(3): m.crystal('fi',f'hs{i}',(24-i*7,113-i*2.4,0),(19-i*9,125-i*4,0),3,5,.85)
    eye(m,(38,106,8.8),(40.4,106,-7.2),('#ff9820','#fff0a0'),s=1,mad=1); m.home(); return m
# ---------------------------------------------------------------- kaktusy
def camats(m):
    m.mat('ca',['#0c2c24','#1a5038','#347c48','#5aa854','#90d06c','#cff0a0'],fur=.02); m.mat('ln',['#0c2c24','#164430','#24603c','#3c8448','#64ac58','#98d47c']); m.mat('sp',['#6a5c48','#b0a080','#e0d4ac','#f8f2d4','#ffffff','#ffffff'],w=1.4); m.mat('pk',['#6a1840','#b03464','#e85c84','#fc94a8','#ffc8cc','#fff0ec'],w=1.4); m.mat('ye',['#7a4408','#c07c10','#ecac1c','#fcd440','#ffec84','#fffcd0'],w=1.4); m.mat('po',['#54142c','#982c38','#d85038','#f48848','#fcc078','#ffe8bc']); m.mat('p2',['#14304c','#205078','#3480a8','#5cb0cc','#98dce4','#d8f8f4']); m.mat('hd',['#4a2c18','#8c5c2c','#c4904c','#e4bc78','#f8e0ac','#fffae0']); m.mat('no',['#0c1c18','#183028','#2c4a3c','#466a54','#6c947a','#a4c4ac'],w=1.6)
def ribs(m,g,c,r,n=9):
    for i in range(n):
        a=i*math.tau/n+.2; P=[(c[0]+r[0]*1.0*math.cos(a)*math.cos(t),c[1]+r[1]*math.sin(t),c[2]+r[2]*1.0*math.sin(a)*math.cos(t)) for t in np.linspace(-1.2,1.3,7)]; m.chain('ln',g,P,[1.25]*7,0,mode=0)
        for j in range(1,6): d=N(A(P[j][0]-c[0],P[j][1]-c[1],P[j][2]-c[2])); m.cap('sp',g+'s',tuple(A(*P[j])),tuple(A(*P[j])+d*3.4),.7,.3)
def flower(m,g,p,s,up=(0,1,0),n=8,mt='pk'):
    for i in range(n): a=i*math.tau/n; m.blade(mt,f'{g}{i%2}',p,(p[0]+math.cos(a)*9*s,p[1]+(5-3*(i%2))*s,p[2]+math.sin(a)*9*s),3.6*s,1.4,side=(-math.sin(a),0,math.cos(a)))
    m.ell('ye',g+'c',(p[0],p[1]+2.4*s,p[2]),(3*s,2.4*s,3*s))
def cactini():
    m=Mon(); camats(m); m.ell('ca','b',(0,23,0),(17.4,18.4,17)); ribs(m,'b',(0,23,0),(17.2,18.2,16.8))
    for z in(1,-1): m.ell('hd',f'f{z}',(5,3.4,z*7),(7.4,3.6,5)); m.cap('ca',f'a{z}',(3,24,z*16),(8,20 if z>0 else 28,z*22),4.6,4.4,2); m.ell('ca',f'a{z}',(10,22 if z>0 else 32,z*23),(4.8,5.4,4.8),None,2)
    flower(m,'fl',(1,40,0),1.25); eye(m,(10,27,14.4),(17,27,.4),('#a85a18','#f8c050'),s=2,mad=1); m.stamp((15.4,18.6,8),[".BBB.","B...B"],dict(B='#0c2c24')); m.stamp((5.6,20.4,17),["pp","pp"],dict(p='#f8a0a8')); m.stamp((17.6,20.4,-4),["pp","pp"],dict(p='#f8a0a8')); return m
def cactorro():
    m=Mon(); camats(m); m.ell('ca','b',(0,44,0),(19,28,18.4)); m.ell('ca','b',(1,68,0),(17,18,16.8),None,8); ribs(m,'b',(0,54,0),(18.8,33,18.2),10)
    for z in(1,-1):
        m.cap('ca',f'l{z}',(0,22,z*9),(3,9,z*11),8.4,7,3); m.ell('hd',f'f{z}',(7,4.6,z*11.4),(10.4,4.8,6.6)); m.ell('br','x',(0,0,0),(1,1,1)) if 0 else None
        y=(44,52) if z>0 else (56,76); m.chain('ca',f'a{z}',[(2,54,z*17),(8,y[0],z*28),(20,y[1],z*27)],[8,7.4,7.2],3); m.ell('ca',f'a{z}',(23,y[1]+2,z*26.4),(8.6,8.8,8.6),None,2); ring(m,'po',f'wb{z}',(15,(y[0]*.4+y[1]*.6),z*27.4),2,7.8,1.9,12,ty=7)
        for i in range(8): a=i*math.tau/8; d=N(A(.6,math.cos(a),math.sin(a))); p=A(23,y[1]+2,z*26.4)+d*8; m.cap('sp',f'as{z}',tuple(p),tuple(p+d*4),.8,.3)
    for i in range(16):
        a=i*math.tau/16; c=['po','p2','ye','po'][i%4]; m.blade(c,f'pn{i%4}',(1+14*math.cos(a),58,14*math.sin(a)),(1+24*math.cos(a),37+(i%2)*3,23*math.sin(a)),6.4,1.7,side=(-math.sin(a),0,math.cos(a)))
    ring(m,'ye','pr',(1,58,0),16.4,16.4,2.6,18); ring(m,'p2','pr2',(1,54.6,0),18.2,18.2,1.7,18)
    m.ell('hd','ht',(-1,84,0),(26,3.4,25)); m.ell('hd','ht',(-1,90,0),(12.6,12.6,12.4),None,3); ring(m,'po','hr',(-1,87.4,0),12.8,12.6,2.1,14); ring(m,'ye','hb',(-1,84.6,0),25,24,1.4,22); flower(m,'fl',(8,92,9),.9)
    eye(m,(10.4,73.8,13.6),(17.2,73.8,-.4),('#c86c18','#ffd050'),s=2,mad=1); m.stamp((15.4,64.6,7.6),[".WWWWWWW.","WWBBBBBWW","W.......W"],dict(B='#0c2c24',W='#5c3a20')); return m
# ---------------------------------------------------------------- sváteční
def snowmil():
    m=Mon(); m.mat('sn',['#5470a8','#88a8d4','#b8d0ec','#dcebf8','#f6fbff','#ffffff'],t=(.15,.29,.44,.60,.78),fur=.03); m.mat('re',['#4a0c1c','#8a1a2c','#c42c38','#e8504a','#f88870','#ffc8a8'],fur=.02); m.mat('fl',['#7484b0','#acbcdc','#dce6f4','#f6faff','#ffffff','#ffffff'],fur=.05); m.mat('or',['#7a3006','#c05a0c','#f0841a','#ffac3c','#ffd070','#fff0b0'],w=1.8); m.mat('gr',['#0c3024','#1a5838','#308450','#54b068','#8cd890','#d0f8c4']); m.mat('go',['#5a3408','#a06814','#d89c28','#f4c848','#ffe890','#fffbd8'],w=1.8); m.mat('br',['#241410','#46281c','#6c4430','#98684a','#c49870','#e8ccA4'.lower()],w=1.6); m.mat('ic',['#0e4478','#1c78b4','#3cb0dc','#74dcf0','#b4f4fa','#ffffff'],w=1.2)
    m.ell('sn','b',(0,18,0),(20,17.6,19)); m.ell('sn','b2',(1,39,0),(15.4,13,14.6))
    for z in(1,-1): m.ell('sn',f'f{z}',(12,4,z*9.6),(8,4.4,6)); m.cap('sn',f'a{z}',(4,40,z*14),(12,34 if z>0 else 48,z*22),4.6,4.4,2); m.ell('gr',f'm{z}',(14.6,33 if z>0 else 51,z*23.4),(5.4,5.6,5)); ring(m,'fl',f'mc{z}',(11.4,35 if z>0 else 47,z*21),3.4,3.6,1.9,10)
    for y in(12,21,30): m.ell('br',f'bt{y}',(19.6-abs(y-16)*.22,y,0),(1.8,1.8,1.8))
    ring(m,'re','sc',(1,48,0),12.6,12.4,3.8,14); m.blade('re','sc1',(10,48,9),(15,28,14),4.6,2.4,side=(1,.2,.4)); m.blade('gr','sc2',(8,48,11),(7,31,19),4,2.2,side=(1,.2,.4))
    m.at((2,52,0),(0,-20,0)); m.ell('sn','head',(3,61,0),(16.4,14.4,15.8)); m.chain('or','ns',[(17,59.4,0),(27,58,0)],[2.7,.7])
    ring(m,'fl','hr',(1,69.6,0),14.8,14.4,3.6,16,j=.6); m.chain('re','ht',bez([(0,72,0),(-4,92,0),(-20,92,4),(-26,78,8)],8),[13.4,11.6,9.8,8,6.4,5.2,4.2,3.4,2.6],3); m.ell('fl','pp',(-26.6,75,8.4),(4.6,4.6,4.6)); star(m,'go','st',(13,77,2),4.4,u=(-.6,0,.8),t=1.6,n=5,inn=.45)
    for i,(x,y,z) in enumerate(((26,80,16),(-24,40,24),(28,22,-20))): star(m,'ic',f'sf{i}',(x,y,z),4,t=1.1,n=6,inn=.3)
    eye(m,(14.8,63.4,9.8),(17,63.4,-8),('#2c70b8','#88d0f8'),s=2); m.stamp((18.6,54.6,2),["B...B",".BBB."],dict(B='#34508c')); m.stamp((11,57.8,14.4),["pp","pp"],dict(p='#f8a8b8')); m.home(); return m
def pumpkeer():
    m=Mon(); m.mat('or',['#4c1408','#8c300c','#cc5c10','#f08c24','#fcbc54','#ffe8a0'],fur=.02); m.mat('dk',['#3a1008','#6c2408','#a4440c','#d06c18','#ec9c3c','#fccc74']); m.mat('gl',['#c86008','#f49c14','#ffd038','#ffec78','#fffac8','#ffffff'],w=2,b=.25,glow=1); m.mat('gr',['#142c14','#285020','#447c30','#70a844','#a4d468','#e0f8a8']); m.mat('gh',['#241840','#44306c','#6c509c','#9c80c8','#ccb8e8','#f2e8fc'],fur=.03); m.mat('ha',['#120c20','#221838','#382858','#543e80','#7c64a8','#b4a0d4']); m.mat('go',['#5a3408','#a06814','#d89c28','#f4c848','#ffe890','#fffbd8'],w=1.6)
    # duch dole
    m.ell('gh','gh',(0,28,0),(13,12,12.4)); m.chain('gh','gh',bez([(-1,22,0),(-6,8,0),(-22,8,4),(-26,20,7)],7),[11,9,7.4,6,4.6,3.4,2.2,1],3)
    for z in(1,-1): m.chain('gh',f'a{z}',[(3,32,z*11),(10,26 if z>0 else 34,z*19),(18,30 if z>0 else 42,z*20)],[4,3.2,2.6],2); [m.cap('gh',f'a{z}',(18,30 if z>0 else 42,z*20),(22+abs(q),30+q*2.4+(0 if z>0 else 12),z*(20+q)),1.5,.7,1) for q in(-1.4,0,1.4)]
    c=A(1,56,0); m.ell('or','p',tuple(c),(16,17,16))
    for i in range(9): a=i*math.tau/9+.35; m.ell('or','p',(c[0]+9*math.cos(a),c[1],9*math.sin(a)),(11,16.4,11),None,.6)
    m.cap('gr','st',(0,72,0),(-3,79,0),3.4,2.6); m.blade('gr','lf',(0,73,0),(12,77,10),5,1.4,side=(0,.4,1)); m.chain('gr','vn',bez([(0,73,0),(-10,78,6),(-14,70,14),(-8,66,16)],7),[1.2]*8)
    m.ell('ha','hb',(-1,76,0),(19,2.8,18.4)); m.chain('ha','hb',bez([(-1,78,0),(-2,94,0),(-14,100,3),(-22,92,6)],6),[11.6,9.4,7,5,3.6,2.4,1.2],3); ring(m,'go','hr',(-1,80.4,0),11.4,11.2,1.6,14)
    e=dict(y='#ffdc48',w='#fffbd8',B='#3a0c04'); m.stamp((13.4,60.4,16.4),["BB.....","BwB....","BwyB...","BwwyBB.","BwwwyyB","BBBBBBB"],e); m.stamp((20.2,60.4,2),[".....BB","....BwB","...BywB",".BBywwB","ByywwwB","BBBBBBB"],e); m.stamp((18.8,50.2,9.4),["BB...........BB","BwBBBBBBBBBBBwB","BwwywByyyBywwwB",".BwwwwwwwwwwwB.","..BBwwBBBwwBB..","....BB...BB...."],e); return m
def bunnegg():
    m=Mon(); m.mat('fu',['#7c6484','#b49cb0','#dcc8d0','#f4e6e4','#fffaf4','#ffffff'],fur=.05); m.mat('pk',['#8a3c60','#c86c8c','#f09cb0','#fcc4cc','#ffe2e2','#fff6f4']); m.mat('eg',['#4c6a9c','#7ca4cc','#a8d0e8','#cce8f4','#ecf8fc','#ffffff'],gloss=.95); m.mat('e2',['#8a5a1c','#d0983c','#f8cc60','#ffe898','#fff8cc','#ffffff'],w=1.3); m.mat('e3',['#7c2c64','#b85094','#e480bc','#f8b0d8','#fcd8ec','#fff4fa'],w=1.3); m.mat('le',['#143c1c','#2a6c2c','#4c9a3c','#7cc450','#b0e070','#e4f8ac']); m.mat('no',['#7a3048','#b05068','#dc7888','#f4a4a8','#fcccc8','#ffeeea'],w=2)
    m.ell('fu','b',(0,30,0),(15,15,14.6)); m.ell('eg','eg',(0,17,0),(19.4,17,18.6)); m.ell('fu','b2',(0,33,0),(18,4,17.4))
    for i in range(14): a=i*math.tau/14; m.poly('eg','eg',(18.4*math.cos(a),27.6,17.6*math.sin(a)),(-math.sin(a),0,math.cos(a)),(math.cos(a)*.1,1,math.sin(a)*.1),[(-4.4,-4),(4.4,-4),(0,5.6)],1.8,.6)
    ring(m,'e2','eg',(0,17,0),19.4,18.6,1.6,20); 
    for i in range(14): a=i*math.tau/14; m.ell('e3' if i%2 else 'le','eg',(18.6*math.cos(a),10.4,18*math.sin(a)),(2.4,2.4,2.4),None,0,mode=1); m.ell('le' if i%2 else 'e3','eg',(18.4*math.cos(a+.2),23,17.6*math.sin(a+.2)),(1.8,1.8,1.8),None,0,mode=1)
    for z in(1,-1): m.ell('fu',f'pw{z}',(16,31,z*8.6),(5,4,4.4)); m.ell('fu',f'ft{z}',(13,3.6,z*9.6),(8.4,3.8,5)); m.ell('pk',f'ft{z}',(20,3.8,z*9.6),(3,2,3),None,0,mode=1)
    m.ell('fu','tl',(-19,24,0),(6,6,6))
    m.at((4,42,0),(0,-20,0)); m.ell('fu','head',(5,51,0),(15.4,13.6,14.8)); m.ell('fu','head',(15,46.6,0),(8,6.4,9.4),None,4); m.ell('no','head',(22.6,49,0),(2,1.7,2.2))
    for z,b in((1,0),(-1,1)):
        P=bez([(0,61,z*6),(-4,80,z*9),(-2,94,z*13)] if not b else [(0,61,z*6),(-6,80,z*10),(8,88,z*19)],5); m.chain('fu',f'er{z}',P,[4.6,5.2,5.4,5,4,2.2],3); m.chain('pk',f'er{z}',[tuple(A(*p)+A(3.4,0,z*2)) for p in P[1:5]],[2.4,2.8,2.6,1.6],1)
    for i,(z,c) in enumerate(((2,'e3'),(6,'e2'),(-2,'le'))): star(m,c,f'fw{i}',(12-i*2,63+i*.4,z*1.4),4,u=(-.6,0,.8),t=1.6,n=5,inn=.6)
    tuft(m,'fu','head',(3,51),(12,13),4,5,3,85,130,z=0,curl=.4); eye(m,(16.6,52.6,9.2),(18.8,52.6,-7.6),('#a03c78','#f49cc8'),s=2); m.stamp((23,44.4,1),["B.B.B",".BWB."],dict(B='#7a3048',W='#ffffff')); m.home(); return m
M3=[('cubrawl',cubrawl,1.0,1.35),('grizzlam',grizzlam,1.02,1.2),('ursamaul',ursamaul,1.0,1.02),('larvini',larvini,.98,1.35),('cocoluna',cocoluna,1.0,1.2),('mothessa',mothessa,1.2,1.2),('cindrake',cindrake,1.0,1.35),('drakindle',drakindle,1.0,1.12),('volcadrake',volcadrake,.95,.97),('cactini',cactini,1.12,1.5),('cactorro',cactorro,1.08,1.15),('snowmil',snowmil,.92,1.15),('pumpkeer',pumpkeer,.95,1.15),('bunnegg',bunnegg,.92,1.15)]
D3={k:(f,a,b) for k,f,a,b in M3}
def go3(k,v):
    f,a,b=D3[k]; mo=f(v=='b') if k in('mothessa','volcadrake','drakindle') else f(); return render(mo,v,scale=a if v=='f' else b,W=380,H=260,lines=1.8)
if __name__=='__main__':
    from multiprocessing import Pool; a=sys.argv[1:]; sv=a==['save']; ks=list(D3) if sv or not a else a
    with Pool(2) as p: r=p.starmap(go3,[(k,v) for k in ks for v in 'fb'])
    for (k,v),i in zip([(k,v) for k in ks for v in 'fb'],r): print(k,v,i.shape[:2])
    if sv:
        o=dict(np.load('/home/claude/m3/src/over.npz')); names=list(D3)
        for (k,v),i in zip([(k,v) for k in ks for v in 'fb'],r):
            if v=='b': i=i[:min(round(i.shape[0]*.86),134)]
            c=np.zeros((136,232,4),np.uint8); assert i.shape[0]<=136 and i.shape[1]<=232,(k,v,i.shape); x=(232-i.shape[1])//2; c[136-i.shape[0]:,x:x+i.shape[1]]=i; o[f"{94+names.index(k)}_{'fb'.index(v)}"]=c
        np.savez('/home/claude/m3/src/over.npz',**o)
    else: print(sheet(r,'/home/claude/m3/t/new3.png',3))
