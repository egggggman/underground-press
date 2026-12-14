import sys, json
import numpy as np
from PIL import Image, ImageDraw
cap=sys.argv[1]; outdir=sys.argv[2]
im=Image.open(cap); a=np.array(im).astype(np.int32); A=a[...,3]; H,W=A.shape
# silhouette: alpha>0 region, then fill holes by flood fill from the border on the exterior (alpha==0) only
ext=np.zeros_like(A,bool); vis=np.zeros_like(A,bool)
from collections import deque
q=deque()
for x in range(W):
    for y in (0,H-1):
        if A[y,x]==0 and not vis[y,x]: vis[y,x]=True; q.append((y,x))
for y in range(H):
    for x in (0,W-1):
        if A[y,x]==0 and not vis[y,x]: vis[y,x]=True; q.append((y,x))
while q:
    y,x=q.popleft(); ext[y,x]=True
    for dy,dx in ((1,0),(-1,0),(0,1),(0,-1)):
        ny,nx=y+dy,x+dx
        if 0<=ny<H and 0<=nx<W and not vis[ny,nx] and A[ny,nx]==0: vis[ny,nx]=True; q.append((ny,nx))
inside=~ext  # filled silhouette incl. any enclosed holes
# edge band: inside pixels within 4 px of exterior (anti-aliased rim)
def dilate(m,r):
    o=m.copy()
    for _ in range(r):
        p=np.pad(o,1); o=p[1:-1,1:-1]|p[:-2,1:-1]|p[2:,1:-1]|p[1:-1,:-2]|p[1:-1,2:]
    return o
edge=inside & dilate(ext,4)
core=inside & ~edge
res={}
res['canvas_px']=int(A.size); res['exterior_px']=int(ext.sum()); res['exterior_alpha_max']=int(A[ext].max())
res['silhouette_px']=int(inside.sum()); res['edge_band_px_4']=int(edge.sum()); res['core_px']=int(core.sum())
ca=A[core]
res['core_alpha_min']=int(ca.min()); res['core_alpha_max']=int(ca.max())
bands=[(0,0),(1,127),(128,199),(200,239),(240,249),(250,252),(253,253),(254,254),(255,255)]
res['core_alpha_hist']={f'{lo}-{hi}':int(((ca>=lo)&(ca<=hi)).sum()) for lo,hi in bands}
res['enclosed_fully_clear_holes_px']=int((core&(A==0)).sum())
low=core&(A<240)
res['core_alpha_below_240_px']=int(low.sum())
if low.any():
    ys,xs=np.nonzero(low); res['below240_bbox']=[int(xs.min()),int(ys.min()),int(xs.max()),int(ys.max())]
    # connected components (4-conn) of low pixels
    lab=np.zeros_like(A); n=0; comps=[]
    for y0,x0 in zip(ys,xs):
        if lab[y0,x0]: continue
        n+=1; st=[(y0,x0)]; lab[y0,x0]=n; pts=[]
        while st:
            y,x=st.pop(); pts.append((y,x))
            for dy,dx in ((1,0),(-1,0),(0,1),(0,-1)):
                ny,nx=y+dy,x+dx
                if 0<=ny<H and 0<=nx<W and low[ny,nx] and not lab[ny,nx]: lab[ny,nx]=n; st.append((ny,nx))
        py=[p[0] for p in pts]; px=[p[1] for p in pts]
        comps.append(dict(px=len(pts),bbox=[min(px),min(py),max(px),max(py)],alpha_min=int(min(A[p] for p in pts))))
    comps.sort(key=lambda c:-c['px']); res['below240_components']=len(comps); res['below240_largest']=comps[:8]
# visual effect: composite over backgrounds vs same pixels forced opaque
rgb=a[...,:3].astype(float); al=A.astype(float)/255
out={}
for name,bg in (('mat_f2e6c0',(0xf2,0xe6,0xc0)),('frame_svg_ede0b3',(0xed,0xe0,0xb3)),('ink_171812',(0x17,0x18,0x12)),('white',(255,255,255))):
    bgv=np.array(bg,float)
    comp=rgb*al[...,None]+bgv*(1-al[...,None])
    diff=np.abs(comp-rgb)[core]   # vs fully opaque cap
    out[name]=dict(core_max_channel_diff=round(float(diff.max()),2),core_mean=round(float(diff.mean()),3),core_p999=round(float(np.percentile(diff.max(axis=1),99.9)),2),
                   core_px_diff_ge_3=int((diff.max(axis=1)>=3).sum()),core_px_diff_ge_8=int((diff.max(axis=1)>=8).sum()))
    if name in ('mat_f2e6c0','ink_171812'):
        Image.fromarray(np.clip(comp,0,255).astype('uint8')).save(f'{outdir}/cap002_on_{name}.png')
res['visual_effect_vs_opaque']=out
# alpha map visualisation: core alpha deviation from 255, amplified
vm=np.zeros((H,W,3),'uint8'); vm[ext]=(255,255,255); vm[edge]=(160,160,160)
dev=np.clip((255-A)*40,0,255).astype('uint8'); vm[core]=np.stack([dev,np.zeros_like(dev),np.zeros_like(dev)],-1)[core]
if low.any(): vm[low]=(255,255,0)
Image.fromarray(vm).save(f'{outdir}/cap002_interior_alpha_map.png')
print(json.dumps(res,indent=1,default=int))
