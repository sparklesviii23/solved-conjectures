"""Propose rational coefficients on the six half-step fold nodes and planar edges."""
from propose_cs import ROOT,d,setup,np,pass_table,json

def output(solve,c,n,b):
    z=solve(c,n,b)
    data=np.rint(z[:-1]*10**9).astype(np.int64).tolist()
    assert pass_table(data),(z[-1],c)
    return data

def refine():
    from gzip import open as gopen
    coarse=[]
    with gopen(ROOT/'cs_repair.gz','rt') as f:
        for line in f:
            key,flag,_=json.loads(line)
            if flag: coarse.append(key)
    S=setup()
    half=[]
    for *k,m in coarse:
        for mm in (2*m-1,2*m+1):
            c,n=d.geometry([*k,mm/2])
            half.append([[*k,mm],output(S,c,n,.7841)])
    (ROOT/'cs_half.json').write_text(json.dumps(half,separators=(',',':')))
    S=setup(3)
    planar=[]
    for a in range(1,26):
        for b in range(a,26):
            r=52-a-b
            if not b<=r<26:continue
            angles=np.array([0,a,a+b])*np.pi/26
            n=np.column_stack((np.cos(angles),np.sin(angles),np.zeros(3)))
            c=np.linalg.solve(np.vstack((np.ones(3),n[:,:2].T)),[2,0,0])
            planar.append([[a,b,r],output(S,c,n,.7848)])
    (ROOT/'cs_planar.json').write_text(json.dumps(planar,separators=(',',':')))
    print(len(half),len(planar))
if __name__=='__main__':refine()
