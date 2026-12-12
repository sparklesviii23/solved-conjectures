from stress import *
import sys
a,n,l=map(int,sys.argv[1:4])
P=enrich(sample(270));P=np.vstack((P,testset(2200,1192)))
def checks():
    tt=np.linspace(.0,1,25)
    for i in [0,.03,.12,.17,.25,.35,cut]:
        X=np.array([(i,j,k) for j in tt for k in tt if i<=j and j<=k and (i==cut or k>=cut)])
        if len(X)==0:continue
        X[X[:,2]==.5,2]=cut
        s=1-X.sum(axis=1);g=2*np.sqrt(X.prod(axis=1))
        lo=np.maximum(0,s-g);hi=s+g
        take=hi>=lo
        for f in [0,.5,1.]:
            yield np.column_stack((X[take],(lo+(hi-lo)*f)[take],np.zeros(take.sum())))
P=np.vstack([P]+list(checks()))
fit2(P,a,n,l,limit=28,cap=float(os.getenv('CAP',100)))
Z=dict(np.load(os.getenv('SAVE')+'.npz'))
for k in range(2):
    R=testset(4000,1023+k)
    r=calc(R,Z)
    print(k,np.sum(r>1.e-7),r.max(),np.round(R[r.argmax()],6),flush=True)
