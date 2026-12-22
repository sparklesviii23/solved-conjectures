import numpy as np, matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt
from verify import k
from fractions import Fraction as F
plt.rcParams.update({'font.size':9,'axes.spines.top':False,'axes.spines.right':False})
fig,ax=plt.subplots(1,2,figsize=(8.2,3.1)); B,I,M='#2a78d6','#222222','#666666'
def draw(x,a,g,e2,s0,s1,n=500):
    s=[s0+(s1-s0)*F(i,n) for i in range(n+1)]; x.plot([float(t*t) for t in s],[float(k(t,a,g,e2)) for t in s],color=B,lw=2); x.set_xlabel(r'$\alpha$'); x.set_ylabel(r'optimal value $k(\alpha)$')
def dot(x,p,q,t,xy,ha='left'):
    x.plot(p,q,'o',ms=7,color=I,mec='white',mew=1.5,zorder=5); x.annotate(t,(p,q),xytext=xy,textcoords='offset points',color=I,ha=ha,fontsize=8.5)
draw(ax[0],(F(1,2),F(5)),(F(1),F(4)),F(1,4),F(4,3),F(47,20)); ax[0].set_ylim(1.85,2.95); ax[0].set_title('Two antennas',loc='left',fontsize=10)
dot(ax[0],16/9,20/9,'false minimum 20/9',(4,-14)); dot(ax[0],4,2,'optimum 2',(0,-14),'center')
draw(ax[1],(F(1),F(4,121),F(2,529)),(F(4),F(144,121),F(576,529)),F(1),F(2),F(17),900); ax[1].set_title('Three antennas',loc='left',fontsize=10); ax[1].set_ylim(0,6.4)
dot(ax[1],4,1,'optimum 1',(8,-3)); dot(ax[1],144,4,'false minimum 4',(0,-15),'center'); ax[1].axvline(146,color=M,lw=1,ls='--'); ax[1].annotate('default start 146',(146,.35),xytext=(5,0),textcoords='offset points',color=M,fontsize=8.5)
fig.tight_layout(); fig.savefig('figure.png',dpi=170); fig.savefig('figure.pdf')
