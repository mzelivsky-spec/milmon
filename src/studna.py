"""měsíční studánka do Kvítkova: kamenná mísa s vodou, ve které svítí měsíc, a oblouk ve tvaru srpku"""
from new6 import *
import det
def studna():
    m=Mon(); mats(m,rk=(['#2c3450','#48567c','#6c80a8','#98acd0','#c8d6ec','#f0f6ff'],{}),r2=(['#28304c','#3c4a70','#5c6e98','#8498c0','#b0c2e0','#dce8fa'],{}),wa=(['#0c2458','#1c4890','#3478c8','#60b0f0','#a8e0ff','#ffffff'],dict(b=.1)),mo=(['#c8e4ff','#e8f6ff','#ffffff','#ffffff','#ffffff','#ffffff'],dict(b=.25,w=.8)),gh=GH,gr=(GR,{}),go=(GO,G_),pe=(['#5c50b0','#8c80e0','#b8b0ff','#e0dcff','#ffffff','#ffffff'],{})); pat(m,rk=('rock',7,.20),r2=('rock',7,.20))
    m.ell('r2','ba',(0,2,0),(30,5,30),None,0); m.ell('wa','w',(0,9.6,0),(21.6,1.8,21.6),None,0)
    for i,a in enumerate(np.arange(13)*TAU/13): m.rock('rk' if i%2 else 'r2',f's{i}',(24.4*math.cos(a),8+(i%3)*.8,24.4*math.sin(a)),(6.4,6.6+(i%3),6.4),i+2)
    m.poly('mo','mn',(1,11.6,1),(1,0,0),(0,0,1),[(6.6*math.cos(t),6.6*math.sin(t)) for t in np.arange(20)*TAU/20],.8,.3); [m.chain('gh',f'rp{i}',[(1+R*math.cos(t),11.3,1+R*math.sin(t)) for t in np.linspace(a,a+1.7,8)],[.55]*8,0) for i,(R,a) in enumerate(((12.4,.4),(12.4,3.5)))]
    # srpkový oblouk za studánkou
    c=(0,40,0); P=[scr(c,30*math.cos(t),32*math.sin(t),-24) for t in np.linspace(-.95,3.75,24)]; m.chain('rk','ar',P,[2.2+4.6*math.sin(math.pi*i/23) for i in range(24)],1); [m.ell('gh',f'ru{i}',scr(c,30*math.cos(t),32*math.sin(t),-17.6),(1.6,1.6,1.6),None,0) for i,t in enumerate(np.linspace(.2,2.9,7))]; star(m,'go','tp',scr(c,0,38,-20),6,u=sdir(1,0),t=2,n=4,inn=.4)
    [m.blade('gr',f'g{i}',(30*math.cos(a),1,30*math.sin(a)),(35*math.cos(a),9+i%3*3,35*math.sin(a)),2.4,1,side=(-math.sin(a),0,math.cos(a))) for i,a in enumerate(np.linspace(-.6,2.7,11))]; [m.ell('pe',f'f{i}',(33*math.cos(a),6+i%2*2,33*math.sin(a)),(2.4,2,2.4),None,0) for i,a in enumerate((.2,.75,1.5,2.2))]; return m
if __name__=='__main__':
    det.VW[:]=['f',46]; r=render(studna(),'f',yaw=46,pitch=34,scale=.92,W=440,H=300,lines=1.8); im=Image.fromarray(r); print(im.size); im.save('/home/claude/m3/game/assets/studna.png'); B=Image.new('RGB',(im.width*5+40,im.height*5+40),(120,180,96)); b=im.resize((im.width*5,im.height*5),0); B.paste(b,(20,20),b); B.save('/home/claude/m3/t/studna.png')
