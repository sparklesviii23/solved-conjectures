"""FLOAT solve by successive constraints. Use exact verify4 for any success."""
from fit4 import *
from choose import chosen
def experiment(v,ml,mh,sim,ns=6,npg=8,out=None):
    if sim == 'old':
        V.ADAPTIVE=V.parameters(V.QUQUART)
    else:
        V.ADAPTIVE=chosen(sim)
    b = Band(v, '.763', ml, mh, pgrid(npg), sgrid(ml,mh,v,ns))
    t=b.solve(verbose=True)
    print('probe',v,ml,mh,sim,ns,npg,'t',t,'eta',b.z[b.iE],b.z[b.iB],flush=True)
    if t and t>0 and out:b.export(path=out)
if __name__=='__main__':
    experiment(*sys.argv[1:5],int(sys.argv[5]),int(sys.argv[6]),*sys.argv[7:])
