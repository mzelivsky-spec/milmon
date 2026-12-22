import numpy as np, json
from PIL import Image
T=28
class Cv:
    def __init__(s,w,h,c): s.a=np.zeros((h*T,w*T,3),np.uint8); s.a[:]=c
    def r(s,x,y,w,h,c):
        x,y,w,h=map(int,(x,y,w,h)); c=np.clip(np.array(c,float),0,255).astype(np.uint8); s.a[max(0,y):max(0,y+h),max(0,x):max(0,x+w)]=c
    def box(s,x,y,w,h,c,o=(52,44,60),hi=1.16,lo=.78):
        c=np.array(c); s.r(x,y,w,h,o); s.r(x+1,y+1,w-2,h-2,c); s.r(x+1,y+1,w-2,1,(c*hi).clip(0,255)); s.r(x+1,y+1,1,h-2,(c*hi).clip(0,255)); s.r(x+1,y+h-2,w-2,1,c*lo); s.r(x+w-2,y+1,1,h-2,c*lo)
    def el(s,cx,cy,rx,ry,c):
        yy,xx=np.ogrid[:s.a.shape[0],:s.a.shape[1]]; s.a[((xx-cx)/rx)**2+((yy-cy)/ry)**2<=1]=np.clip(np.array(c,float),0,255).astype(np.uint8)
def floor(cv,w,h,c1,c2,kind='tile'):
    for y in range(h):
        for x in range(w):
            X,Y=x*T,y*T
            if kind=='tile':
                cv.r(X,Y,T,T,c1 if (x+y)%2 else c2); cv.r(X,Y+T-1,T,1,np.array(c1)*.88); cv.r(X+T-1,Y,1,T,np.array(c1)*.88); cv.r(X+2,Y+2,5,1,np.array(c1)*1.06)
            if kind=='wood':
                for k in range(4):
                    cv.r(X,Y+k*7,T,7,np.array(c1)*(1-.03*((k+x)%2))); cv.r(X,Y+k*7+6,T,1,c2); cv.r(X+((k*11+x*5+y*3)%28),Y+k*7,1,7,c2)
def wall(cv,w,c,trim,hh=2):
    c=np.array(c); cv.r(0,0,w*T,hh*T,c)
    for x in range(0,w*T,14): cv.r(x,8,1,hh*T-20,c*.95)
    cv.r(0,0,w*T,6,c*.62); cv.r(0,6,w*T,2,c*.8); cv.r(0,hh*T-12,w*T,12,trim); cv.r(0,hh*T-12,w*T,2,np.array(trim)*1.2); cv.r(0,hh*T-2,w*T,2,np.array(trim)*.6)
    cv.r(0,hh*T,w*T,4,(cv.a[hh*T+1,3]*.8))
def shelf(cv,x,y,w=2,seed=1):
    r=np.random.RandomState(seed); X,Y=x*T,y*T; W_=w*T; cv.box(X,Y-22,W_,T+20,(150,104,62)); 
    for k in range(3):
        yy=Y-18+k*14; cv.r(X+3,yy,W_-6,12,(70,46,34)); px=X+4
        while px<X+W_-7:
            bw=r.randint(3,6); bh=r.randint(8,11); c=[(206,74,70),(70,120,196),(236,190,80),(80,164,110),(220,214,200),(150,96,180)][r.randint(6)]; cv.r(px,yy+12-bh,bw,bh,c); cv.r(px,yy+12-bh,1,bh,np.array(c)*1.2); cv.r(px+1,yy+14-bh,max(1,bw-2),1,(250,240,210)); px+=bw+(1 if r.rand()<.8 else 4)
        cv.r(X+2,yy+12,W_-4,2,(186,136,84))
    cv.r(X+2,Y+T-1,W_-2,2,(0,0,0) if False else cv.a[min(Y+T+4,cv.a.shape[0]-1),X]*.78)
def plant(cv,x,y):
    X,Y=x*T,y*T; cv.el(X+14,Y+25,10,3,cv.a[Y+27,X+1]*.8); cv.box(X+7,Y+13,14,13,(196,104,70)); cv.r(X+6,Y+12,16,4,(218,126,84))
    for dx,dy,rx,ry,c in [(14,-2,11,13,(44,110,66)),(9,2,6,9,(66,146,80)),(19,1,6,9,(58,134,74)),(14,-6,6,9,(98,180,96)),(11,-4,2,6,(150,214,120))]: cv.el(X+dx,Y+dy+2,rx,ry,c)
def window(cv,x,w=40):
    X=x*T-6; cv.box(X,12,w,26,(236,232,220)); cv.r(X+3,15,w-6,20,(120,190,232)); cv.r(X+3,15,w-6,6,(170,220,246))
    for k in range(6): cv.r(X+8+k,32-k*2,3,2,(210,240,252))
    cv.r(X+w//2-1,15,2,20,(236,232,220)); cv.r(X+3,24,w-6,2,(236,232,220))
def mat(cv,x,y,c=(190,72,70)):
    X,Y=x*T,y*T; cv.r(X+1,Y+6,T*2-2,T-8,np.array(c)*.6); cv.r(X+3,Y+8,T*2-6,T-12,c); 
    for k in range(5): cv.r(X+6+k*10,Y+13,5,3,np.array(c)*1.3 if False else (236,190,120))
def machine(cv,x,y,w=2):
    X,Y=x*T,y*T; W_=w*T; cv.box(X,Y-20,W_,T+18,(196,206,220)); cv.r(X+5,Y-15,W_-10,16,(34,54,80)); cv.r(X+7,Y-13,W_-14,12,(60,180,170))
    for k in range(0,W_-16,3): cv.r(X+8+k,Y-7+int(3*np.sin(k*.6)),2,2,(210,255,230))
    for k in range(4): cv.r(X+6+k*9,Y+6,6,4,[(230,80,80),(240,190,70),(90,200,120),(90,140,230)][k%4])
    cv.r(X+5,Y+14,W_-10,2,(140,150,170)); cv.r(X+5,Y+18,W_-10,2,(140,150,170))
rooms={}
def save(n,cv,grid,**k): Image.fromarray(cv.a).quantize(96,dither=0).save(f'game/assets/{n}.png'); rooms[n]=dict(grid=grid,w=len(grid[0]),h=len(grid),**k)
# LAB 13x10
w,h=13,10; cv=Cv(w,h,(0,0,0)); floor(cv,w,h,(214,222,228),(200,210,220)); wall(cv,w,(232,236,232),(92,132,150))
window(cv,5); window(cv,7.4)
for i,x in enumerate((0,2)): shelf(cv,x,2,2,i+1)
for i,x in enumerate((9,11)): shelf(cv,x,2,2,i+5)
machine(cv,0,5,2); machine(cv,0,7,2) ; shelf(cv,9,7,2,9); shelf(cv,11,7,2,10)
X,Y=8*T,4*T+4; cv.r(X+3,Y+T-2,T*3,6,(170,180,190)); cv.box(X,Y-12,T*3,T+10,(176,124,76)); cv.r(X+1,Y-11,T*3-2,20,(214,166,108)); cv.r(X+1,Y-11,T*3-2,2,(236,196,140)); cv.r(X+4,Y-9,T*3-8,15,(96,150,170)); cv.r(X+4,Y-9,T*3-8,1,(140,190,206))
mat(cv,5.5,9); plant(cv,12,9) ; plant(cv,0,9)
save('lab',cv,["#############","#############","####.....####",".............","........===..","##...........",".............","##.......####",".............","#.....DD....#"],exit=[6,9])
# CENTER 14x9
w,h=14,9; cv=Cv(w,h,(0,0,0)); floor(cv,w,h,(248,228,208),(242,216,196)); wall(cv,w,(250,238,226),(214,96,92))
X=1*T; cv.box(X+T*4.4,10,30,26,(255,255,255)); cv.r(X+T*4.4+12,14,6,18,(224,70,80)); cv.r(X+T*4.4+6,20,18,6,(224,70,80))
# healing machine
cv.box(2*T,T+6,T*2,T+12,(206,214,226)); cv.r(2*T+5,T+10,T*2-10,14,(60,70,96)); 
for k in range(6): cv.el(2*T+12+k*6.4 if False else 2*T+10+(k%3)*18,T+13+(k//3)*8,4,3,(250,214,110))
cv.r(2*T+4,2*T-2,T*2-8,3,(120,220,200))
def counter(x0,x1,y,c,top):
    X=x0*T; W_=(x1-x0+1)*T; cv.r(X+2,y*T+T-2,W_,6,(214,186,166)); cv.box(X,y*T-6,W_,T+4,c); cv.r(X+1,y*T-5,W_-2,13,top); cv.r(X+1,y*T-5,W_-2,2,np.array(top)*1.08 if max(top)<236 else (255,255,255)); cv.r(X+1,y*T+8,W_-2,2,np.array(c)*.6)
    for k in range(X+10,X+W_-8,18): cv.r(k,y*T+13,10,2,np.array(c)*1.25 if max(c)<200 else (255,170,150))
counter(1,6,3,(212,88,84),(252,240,228)); counter(9,13,3,(76,124,196),(236,244,252))
shelf(cv,9,2,2,21); shelf(cv,12,2,2,22)
# PC
cv.box(7*T+4,2*T-16,22,T+14,(150,160,184)); cv.r(7*T+7,2*T-12,16,12,(30,60,70)); cv.r(7*T+9,2*T-10,12,8,(110,230,190)); cv.r(7*T+7,2*T+3,16,3,(90,100,124))
plant(cv,0,8); plant(cv,13,8); plant(cv,0,2)
# sofa
for x in (1,2): pass
cv.box(1*T,6*T+2,T*2,T-2,(96,150,190)); cv.r(1*T+3,6*T+5,T*2-6,9,(128,184,220)); cv.r(2*T-1,6*T+4,2,T-6,(70,116,156))
cv.box(10*T,6*T+4,T*2,T-6,(190,140,90)); cv.r(10*T+2,6*T+6,T*2-4,8,(222,176,122)); cv.el(11*T,6*T+9,5,3,(250,250,250))
mat(cv,6,8)
save('center',cv,["##############","##############","#......#......","#######..#####","..............","..............",".##.......##..","..............","#.....DD.....#"],exit=[6,8])
# GYM 13x14
w,h=13,14; cv=Cv(w,h,(0,0,0)); floor(cv,w,h,(108,124,176),(98,112,164)); wall(cv,w,(70,80,130),(206,170,86))
for x in range(1,13,3): cv.box(x*T-4,12,10,38,(176,186,220)); cv.r(x*T-7,8,16,6,(214,180,96)); cv.r(x*T-7,46,16,5,(214,180,96))
for r_,c in [(56,(206,170,86)),(53,(84,98,150)),(36,(206,170,86)),(33,(120,136,190))]: cv.el(6.5*T,5*T+10,r_*1.25,r_,c)
for k,c in enumerate([(246,150,190),(250,200,90),(230,120,60),(170,220,246)]):
    a=k*np.pi/2+np.pi/4; cv.el(6.5*T+np.cos(a)*24,5*T+10+np.sin(a)*19,10,8,c)
for y in range(8,14):
    cv.r(5.5*T+2,y*T,2*T-4,T,(150,52,66)); cv.r(5.5*T+5,y*T,2*T-10,T,(188,70,80)); cv.r(5.5*T+2,y*T,2,T,(236,196,110)); cv.r(7.5*T-4,y*T,2,T,(236,196,110))
def statue(x,y):
    X,Y=x*T,y*T; cv.box(X+3,Y+8,22,18,(150,158,180)); cv.r(X+8,Y+14,12,5,(214,180,96)); cv.box(X+8,Y-14,12,24,(186,194,214)); cv.el(X+14,Y-16,8,8,(52,44,60)); cv.el(X+14,Y-16,7,7,(198,206,226)); cv.el(X+12,Y-19,2,2,(240,246,255))
for p in [(3,11),(9,11),(1,4),(11,4)]: statue(*p)
save('gym',cv,["#############","#############",".............",".............",".#.........#.",".............",".............",".............",".............",".............",".............","...#.....#...",".............","######DD#####"],exit=[6,13])
json.dump(rooms,open('game/rooms.json','w'))
W=Image.new('RGB',(1140,410)); x=0
for n in('lab','center','gym'): i=Image.open(f'game/assets/{n}.png').convert('RGB'); W.paste(i,(x,0)); x+=i.width+10
W.save('v11.png')
