"""Reproduce Figures 2, 3, 5 of arXiv:1511.04315 (exponent tomographies) as PNGs in brick layout."""
import numpy as np, zlib, struct
from local import window_row, triangle, soliton
def vp(n,p):
    c=0
    while n%p==0: n//=p; c+=1
    return c
def brick(A,valid):
    L,Wd=A.shape; img=np.full((L,2*Wd+L),np.nan)
    for j in range(L):
        for k in range(Wd):
            if valid[j,k]: img[j,2*k+j:2*k+j+2]=A[j,k]
    return img
PAL=[(255,255,255),(200,200,200),(255,215,0),(255,140,0),(220,20,60),(148,0,211),(0,0,205),(0,139,139),(34,139,34),(139,69,19),(0,0,0),(255,105,180),(70,130,180),(128,128,0),(105,105,105)]
def save(img,fn,title,vmax,scale=3):
    """PNG writer (no external libs). Colour = exponent (palette PAL), background (outside) light blue."""
    H,Wd=img.shape; rgb=np.zeros((H,Wd,3),np.uint8); rgb[:]=(225,240,255)
    m=~np.isnan(img); vals=np.nan_to_num(img).astype(int)
    for v in range(len(PAL)): rgb[m&(vals==v)]=PAL[v]
    rgb=rgb.repeat(scale,0).repeat(scale,1); H,Wd=rgb.shape[:2]
    raw=b''.join(b'\x00'+rgb[i].tobytes() for i in range(H))
    def chunk(t,d): return struct.pack('>I',len(d))+t+d+struct.pack('>I',zlib.crc32(t+d)&0xffffffff)
    open(fn,'wb').write(b'\x89PNG\r\n\x1a\n'+chunk(b'IHDR',struct.pack('>IIBBBBB',Wd,H,8,2,0,0,0))+chunk(b'IDAT',zlib.compress(raw,9))+chunk(b'IEND',b''))
    print('wrote',fn,title)
# Figure 3: v_2(T_{N*}(129))
row=np.array([vp(n,2) for n in range(1,130)],dtype=np.int16); A,v=triangle(row)
save(brick(A,v),'figs/fig3_v2_T129.png','v_2(T_{N*}(129))',7)
# Figure 2: solitons S(13,14), S(17,14) (window around p^14, exact)
for p in (13,17):
    s=soliton(p,14,160); A,C=s['A'],s['C']; L=A.shape[0]
    J,K=np.nonzero(C); v=np.zeros_like(C)
    for j in range(L): v[j,:L-j]=True
    sub=(slice(0,J.max()+8),)
    img=brick(A[:J.max()+8],v[:J.max()+8]); img=img[:, 2*(K.min()-10):2*(K.max()+10)+J.max()+8]
    save(img,f'figs/fig2_S{p}_14.png',f'S({p},14): {s["cells"]} cells, depth {s["depth"]}',14)
    print(p,14,s['cells'],s['depth'],s['left'],s['complete'])
# Figure 5: v_p(T_P(100)), p=13,19
for p in (13,19):
    row=np.array([1 if n%p==0 else 0 for n in range(1,101)],dtype=np.int16); A,v=triangle(row)
    save(brick(A,v),f'figs/fig5_TP100_p{p}.png',f'v_{p}(T_P(100))',1)
