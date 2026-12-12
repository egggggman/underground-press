import sys, json, numpy as np
from PIL import Image, ImageFilter
from scipy import ndimage as ndi
def load(p, w=1009):
    im=Image.open(p).convert('RGB'); h=round(im.height*w/im.width)
    return np.asarray(im.resize((w,h),Image.LANCZOS)).astype(float)
def lum(a): return 0.299*a[...,0]+0.587*a[...,1]+0.114*a[...,2]
def stats(path,name):
    a=load(path); L=lum(a); H,W=L.shape
    # paper mask: bright, low local gradient, tan hue
    Ls=ndi.gaussian_filter(L,2.5); gx=ndi.sobel(Ls,0); gy=ndi.sobel(Ls,1)
    g=np.hypot(gx,gy)
    mask=(L>np.percentile(L,45))&(g<np.percentile(g,40))
    mask=ndi.binary_erosion(mask,iterations=2)
    paper=a[mask]
    out={'name':name,'size':[W,H]}
    out['paper_rgb_mean']=paper.mean(0).round(1).tolist()
    out['paper_rgb_p5_p95']=[np.percentile(paper,5,axis=0).round(0).tolist(),np.percentile(paper,95,axis=0).round(0).tolist()]
    out['paper_lum_std_total']=round(float(lum(paper[None])[0].std()),2)
    # grain: high-pass (L - gauss s=3) within mask
    hp=L-ndi.gaussian_filter(L,3)
    out['grain_hp_std']=round(float(hp[mask].std()),2)
    # low-frequency tonal variation: gaussian s=30 of masked L (normalized conv)
    m=mask.astype(float); lf=ndi.gaussian_filter(L*m,30)/np.maximum(ndi.gaussian_filter(m,30),1e-3)
    sel=ndi.gaussian_filter(m,30)>0.05
    out['tonal_mottle_std']=round(float(lf[sel].std()),2)
    out['tonal_mottle_range']=[round(float(np.percentile(lf[sel],2)),1),round(float(np.percentile(lf[sel],98)),1)]
    # vignette: edge band vs centre mean luminance of paper
    b=int(0.04*W); edge=np.zeros_like(mask); edge[:b]=edge[-b:]=edge[:,:b]=edge[:,-b:]=True
    cen=np.zeros_like(mask); cen[H//4:3*H//4,W//4:3*W//4]=True
    out['edge_vs_center_lum']=[round(float(L[mask&edge].mean()),1),round(float(L[mask&cen].mean()),1)]
    # ink: darkest pixels, not pure black; shadow tint
    out['lum_percentiles_1_5_50_95']=[round(float(np.percentile(L,p)),1) for p in (1,5,50,95)]
    dark=a[L<np.percentile(L,2)]
    out['darkest2pct_rgb']=dark.mean(0).round(1).tolist()
    out['pct_pixels_lum_lt_40']=round(float((L<40).mean()*100),2)
    # ink edge roughness: gradient magnitude at strong edges  (edge sharpness)
    g2=np.hypot(ndi.sobel(L,0),ndi.sobel(L,1))
    out['strong_edge_grad_p99']=round(float(np.percentile(g2,99)),1)
    # speckle: isolated light pixels inside dark regions (ink dropout)
    darkreg=ndi.binary_erosion(L<70,iterations=2)
    out['ink_dropout_frac_in_dark']=round(float(((L>np.percentile(L,50)*0.9)&ndi.binary_dilation(darkreg,iterations=2)&~darkreg).mean()*100),3)
    # saturation of paper
    mx=paper.max(1);mn=paper.min(1);out['paper_saturation']=round(float(((mx-mn)/mx).mean()),3)
    # grain spectrum: radial power of masked hp patch -> ratio fine/coarse
    ys,xs=np.where(mask); 
    return out,a,mask
if __name__=='__main__':
    res=[]
    for p,n in zip(sys.argv[1::2],sys.argv[2::2]):
        o,_,_=stats(p,n); res.append(o); print(json.dumps(o,indent=1))
