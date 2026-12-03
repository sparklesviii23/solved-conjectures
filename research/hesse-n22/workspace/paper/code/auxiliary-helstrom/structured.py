"""One-parameter contact families; minima on this grid are diagnostic."""
import json,sys
from search import np,outer,out,evaluate,fixture
def hesse(lam):
    f=[];R=[]
    for k in range(3):
        for h in range(3):
            f.append(np.roll(np.array([0,1,-np.exp(2j*np.pi*h/3)])/np.sqrt(2),k))
            R.append(np.diag(np.roll([1.,0.,0.],k)))
    f=np.array(f);R=np.array(R)
    A=lam*R+(1-lam)*(np.eye(3)-outer(f)-R)
    return f/np.sqrt(3),A
def main(d):
    rows=[]
    vals=[0,.1,.25,.4,.5,.7,.75,.85,1.] if d==3 else [0,.1,.2,.25,1/3,.4,.5,.6,1/(3-2*np.sqrt(2/3)),.75,.9,1.]
    for k in vals:
        f,A=hesse(k) if d==3 else fixture(4,'double',k)
        row=evaluate(f,A,np.sqrt(2/3) if d==3 else .67058554076)
        row['param']=k;rows.append(row)
        (out/f'grid{d}.json').write_text(json.dumps(rows,indent=2))
        print(d,k,row['A'],row['B'],row['C_lower'],flush=True)
if __name__=='__main__':main(int(sys.argv[1]))
