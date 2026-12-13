"""Independent check with Schur complements and mutated proof files."""
from pathlib import Path
import tempfile,sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
import verify as p
from fractions import Fraction as Q
import json
assert __debug__
def mul(z,w):return z[0]*w[0]-3*z[1]*w[1],z[0]*w[1]+z[1]*w[0]
def sub(z,w):return z[0]-w[0],z[1]-w[1]
def con(z):return z[0],-z[1]
def div(z,x):return z[0]/x,z[1]/x
def audit(R):
    a,d,f,r,s,u,v=R
    B=[[(x,0) for x in z] for z in [[a,r,s],[r,d,u],[s,u,f]]]
    B[1][2]=(u,v);B[2][1]=(u,-v)
    val=1
    for j in range(3):
        assert B[j][j][1]==0
        nu=B[j][j][0]
        if nu<=0:raise ValueError(nu)
        for k in range(j+1,3):
            for l in range(j+1,3):
                B[k][l]=sub(B[k][l],div(mul(B[k][j],B[j][l]),nu))
        val*=nu
    assert val==p.minors(R)[-1]
p.check=audit
p.triples(Path(__file__).with_name('proof.json'))
for i,j in [(0,1),(0,3),(1,2),(1,3),(4,5)]:
    for k,l in [(i,j),(j,i)]:
        audit(p.shift(p.sub(p.C[k],p.C[l]),p.price[l]-p.eps))
print('All 19 Hermitian tests agree by Schur complements.')
with tempfile.TemporaryDirectory() as root:
    for j in range(3):
        for delta in [-10000000,-30000000,10000000]:
            data=json.loads(Path(__file__).with_name('proof.json').read_text())
            data[j][1][0]+=delta
            path=Path(root)/'wrong.json'
            path.write_text(json.dumps(data))
            # Decreasing the first objective by 0.1 preserves positive slack.
            if delta==-10000000:
                if j==0:
                    p.triples(path)
                    print('Accepted the weaker valid certificate for the first triple.')
                continue
            try:p.triples(path)
            except (AssertionError,ValueError):pass
            else:raise ArithmeticError('accepted corrupted triple')
print('Rejected six perturbed triples.')
