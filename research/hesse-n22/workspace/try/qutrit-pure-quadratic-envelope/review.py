from features import *
for tag in ['cuts','c6','b7']:
    L=np.load(tag+'.npz')
    X=L['X']
    p=np.array([1.,1.,1.,0.,0.,1.,1.,0.,0.])
    mine=np.linalg.eigvalsh(X)[:,0]
    h=np.abs(p@X@p-1)
    print(tag,'matrices',len(mine),'eigenvalue below -2e-6',sum(mine < -2.e-6),'min',min(mine),'bad norm',sum(h>2.e-6),'max',max(h))
    if tag=='b7':assert min(mine)>-2.e-6 and max(h)<2.e-6
