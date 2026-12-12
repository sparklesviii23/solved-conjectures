"""Replay including fixed-pair terms in the type-zero squares."""
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent.parent/'qutrit-three-quarters'))
import replay as r
class Proof(r.Proof):
    def __init__(self,data):
        super().__init__(data)
        self.mult*=7
        self.total*=7
    def kernels(self):
        old=self.data['kernels']
        for mode,e,rows,lower in old:
            assert mode in ('B','S','R') and e in (0,1)
            gens=[]
            for tag,g in rows:
                if tag==[]:
                    gens.append(r.generator(g,r.THREE))
                else:
                    assert e==0 and tag in [[0,0],[1,0],[0,1]]
                    gens.append(r.generator(g,(0,1)))
            r.check_type([[(1,a,x) for a,x in gens]],mode)
            for i,j,z in r.gram(len(gens),lower):
                h=rows[i][0];l=rows[j][0]
                if not h and not l:continue
                a,x=gens[i];b,y=gens[j]
                q=z*self.mult
                if h and l:q=r.exact(q,7)
                power=r.plus((1,1,int(not h or not l)),r.plus((* (h or [0,0]),0),(* (l or [0,0]),0)))
                for s,u,v,t in r.outer(a,b):
                    m=(u,v,r.sorted_edges(x+r.reverse(y)+t))
                    self.test(power,mode,0,1,m,q*s)
            ix=[j for j,(tag,_) in enumerate(rows) if not tag]
            self.data['kernels']=[[mode,e,[rows[i][1] for i in ix],
                [lower[i*(i+1)//2+j] for i in ix for j in ix if j<=i]]]
            super().kernels()
        self.data['kernels']=old
if __name__=='__main__':
    data=r.read(sys.argv[1])
    assert r.Q(data['v'])==r.Q(sys.argv[2])
    Proof(data).run()
