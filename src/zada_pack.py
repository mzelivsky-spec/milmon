from PIL import Image
def pack(L,out,W=1900):
    x=y=h=0; P=[]
    for i in L:
        if x+i.width>W: x=0; y+=h+6; h=0
        P.append((x,y)); x+=i.width+6; h=max(h,i.height)
    S=Image.new('RGB',(W,y+h),(20,20,30))
    for i,p in zip(L,P): S.paste(i,p)
    S.save(out); print(S.size)
