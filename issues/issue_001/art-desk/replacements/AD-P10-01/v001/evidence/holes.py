import sys, numpy as np
from PIL import Image
from collections import deque
A=np.array(Image.open(sys.argv[1]))[...,3].astype(int); H,W=A.shape
N8=[(dy,dx) for dy in (-1,0,1) for dx in (-1,0,1) if dy or dx]
def flood(mask, seeds, nb):
    out=np.zeros_like(mask); q=deque()
    for s in seeds:
        if mask[s] and not out[s]: out[s]=True; q.append(s)
    while q:
        y,x=q.popleft()
        for dy,dx in nb:
            ny,nx=y+dy,x+dx
            if 0<=ny<H and 0<=nx<W and mask[ny,nx] and not out[ny,nx]: out[ny,nx]=True; q.append((ny,nx))
    return out
for thr in (0,):
    clear=A<=thr
    ext=flood(clear,[(0,0)],N8)
    enc=clear&~ext
    print('alpha<=%d enclosed (8-conn exterior):'%thr, enc.sum())
    # components
    seen=np.zeros_like(enc); comps=[]
    for y,x in np.argwhere(enc):
        if seen[y,x]: continue
        c=flood(enc&~seen,[(y,x)],N8); seen|=c; ys,xs=np.nonzero(c)
        comps.append((int(c.sum()),int(xs.min()),int(ys.min()),int(xs.max()),int(ys.max())))
    comps.sort(reverse=True); print(len(comps),'components; largest (px,x0,y0,x1,y1):',comps[:12])
    np.save('enc.npy',enc)
