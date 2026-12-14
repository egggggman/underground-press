import sys, numpy as np
from PIL import Image, ImageDraw
cap=Image.open(sys.argv[1]).convert('RGBA'); out=sys.argv[2]
a=np.array(cap).astype(float); A=a[...,3]; rgb=a[...,:3]; W,H=cap.size
mat=(0xf2,0xe6,0xc0); ink=(0x17,0x18,0x12)
# panel 1: cap on the frame mat with ink border (slot as placed; no browser)
p1=Image.new('RGB',(W+24,H+24),ink); m=Image.new('RGBA',(W,H),mat+(255,)); m.alpha_composite(cap); p1.paste(m.convert('RGB'),(12,12))
# panel 2: interior alpha map: white = clear exterior, grey = 6 px edge band, red intensity = how far below 255 (x40), yellow = enclosed clear pocket
ext=A==0
def dil(mk,r):
    o=mk.copy()
    for _ in range(r):
        p=np.pad(o,1); o=p[1:-1,1:-1]|p[:-2,1:-1]|p[2:,1:-1]|p[1:-1,:-2]|p[1:-1,2:]
    return o
edge=dil(ext,6)&~ext; core=~dil(ext,6)
vm=np.full((H,W,3),255,'uint8'); vm[edge]=(150,150,150)
dev=np.clip((255-A)*40,0,255).astype('uint8'); vm[core,0]=255; vm[core,1]=255-dev[core]; vm[core,2]=255-dev[core]
enc=np.load('enc.npy'); vm[dil(enc,2)]=(230,200,0)
p2=Image.new('RGB',(W+24,H+24),(255,255,255)); p2.paste(Image.fromarray(vm),(12,12))
# panel 3: difference on mat vs a fully opaque cap, amplified x20
bgv=np.array(mat,float); comp=rgb*(A/255)[...,None]+bgv*(1-(A/255)[...,None])
d=np.clip(np.abs(comp-rgb).max(axis=2)*20,0,255).astype('uint8'); d[ext]=0
p3=Image.new('RGB',(W+24,H+24),(0,0,0)); p3.paste(Image.fromarray(d).convert('RGB'),(12,12))
board=Image.new('RGB',(3*(W+24)+40,H+24+70),(255,255,255))
for i,p in enumerate((p1,p2,p3)): board.paste(p,(i*(W+44),70))
dr=ImageDraw.Draw(board)
labels=['1. cap-002 on the collector mat #f2e6c0 (approximation, no browser)','2. alpha map: red = below 255 (x40); grey = 6 px edge; yellow = clear pockets','3. colour change vs fully opaque cap on the mat (x20)']
for i,t in enumerate(labels): dr.text((i*(W+44)+12,25),t,fill=(0,0,0))
board.save(out)
