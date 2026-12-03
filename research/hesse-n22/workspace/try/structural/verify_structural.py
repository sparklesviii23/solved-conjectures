"""Exact checks for the three structural avenues. No third-party modules."""
from fractions import Fraction as Q
from itertools import combinations, product
import json
from verify_directional import Interval as I
from master_volume import determinant as det
from replay_h2 import payload,check,check_upper
if not __debug__:raise RuntimeError("Enable assertions")

def enclosed(x,lo,hi):return Q(lo)<x.lo<=x.hi<Q(hi)
def counterexample():
    from master_ladder import check_tetra
    check_tetra()
    x=1/I(3).sqrt();h=(1-x*x).sqrt();k=3+x
    L=2*k-2*h*h;q=(L-(L*L-4*k*k*x*x).sqrt())/(2*k*k)
    v=1-3*q;g=(1-x+h/(1-2*q).sqrt())/2
    T=2*(1-2*q)+2*q*g
    tri=1+2*I(2).sqrt()/3
    b=T-tri-g
    z=b+v+q*(1+g);f=-(b+v*g+q*(1+g));s=v+f
    assert min(z.lo,f.lo,s.lo)>0 and f.hi<v.lo
    assert (T+2*b).lo>max(0,(1+b).hi) and (T-1-g).lo>0 and (T-2*g).lo>0
    assert (1-k*q).lo>0 and (x/(1+x)-q).lo>0 and g.hi<1
    vi=1-3*s*(1-h)/(2*(2*s+2*z))
    assert vi.lo>(1-3*z/(s+4*z)).hi and vi.lo>Q(1,2)
    assert enclosed(vi,'.87961191096739','.87961191096743')
    assert enclosed(v/vi,'.90773236982795','.90773236982800')
    assert (v/vi).hi<1
    baseline=Q(74377460209,110940450000)
    assert 2*baseline/(1+baseline)>Q('.80269')
    # Qutrit cone upper bound from one contact and spectral spread.
    assert (3/(1+I(3).sqrt()/6)).hi<Q('2.328')
    # Four-dimensional independent example: two sharp flags plus qubit tetra.
    aa=Q(5,9);bb=(1-aa)/2
    assert bb-aa+Q(1,3)==0 and aa*(1-h.lo)<min(bb,Q(1,3))
    v4=1-aa*(1-h);i4=1-(1-h)/3
    assert (v4/i4).hi<1
    print('qutrit v(A) = .79845220447136..., v(iso) = .8796119109674..., ratio = .90773236982797...')
    print('ququart comparison',float(v4.lo),float(i4.lo))

def conditioning():
    from master_volume import check_outer
    check_outer()
    def p(x):return x**3-3*x*x+Q(9,4)*x-Q(3,8)
    roots=[]
    for lo,hi in [(0,Q(1,2)),(Q(1,2),1),(1,2)]:
        lo,hi=Q(lo),Q(hi)
        assert p(lo)*p(hi)<0
        for _ in range(85):
            mid=(lo+hi)/2
            if p(lo)*p(mid)<0:hi=mid
            else:lo=mid
        roots.append(I(lo,hi))
    a=(roots[0]/roots[2]).sqrt();err=(1-a)/(1+a)
    assert enclosed(1-3*err*err,'.29591180','.29591182')
    assert enclosed(1-4*err*err,'.06121574','.06121576')
    for d in (3,4):
        for n in range(d,d*d+1):
            K=d*d-Q(d*d*(d-1),n)
            assert K>=d and (I(d*K).sqrt()-(d-2)).lo>Q('1.99')
    print('Condition-number-only caps verified on Hesse and flagged Hesse.')

def mat(n,fn):return [[fn(i,j) for j in range(n)] for i in range(n)]
def mm(a,b):return [[sum(x*y for x,y in zip(r,c)) for c in zip(*b)] for r in a]
def plus(a,b,k=1):return [[x+k*y for x,y in zip(r,s)] for r,s in zip(a,b)]
def norm(a):return max(sum(map(abs,r)) for r in a)
def pd(a):return all(det([r[:j] for r in a[:j]])>0 for j in range(1,len(a)+1))

def polar_repair(d):
    data=json.loads(payload(f'primal{d}.json'));G=[list(map(Q,r)) for r in data['G']]
    n=len(G);L=data['scale'];v=Q(data['v']);lam=Q(data['lam']);default=data['default']
    eye=mat(d,lambda i,j:Q(i==j));zero=mat(d,lambda i,j:Q(0))
    assert mm(list(zip(*G)),G)==eye and 0<lam<1
    c=[sum(x*x for x in r) for r in G];assert min(c)>0 and max(c)>min(c)
    seen={0}
    while True:
        nxt=seen|{j for i in seen for j in range(n) if sum(x*y for x,y in zip(G[i],G[j]))}
        if nxt==seen:break
        seen=nxt
    assert len(seen)==n
    effects=[zero for _ in G];error=Q(0)
    subsets=[tuple(z) for z in data['sets']]
    assert len(subsets)==len(set(subsets))
    masses={S:det([G[i] for i in S])**2 for S in combinations(range(n),d)}
    assert sum(masses.values())==1 and set(subsets)<=set(masses)
    for m,S in enumerate(subsets):
        q=masses[S];assert q>0
        T=list(zip(*(G[i] for i in S)))
        U=mat(d,lambda i,j:Q(data['U'][m][i][j],L))
        eta=norm(plus(mm(list(zip(*U)),U),eye,-1));assert eta<Q(1,100)
        H=mm(list(zip(*U)),T);H=mat(d,lambda i,j:(H[i][j]+H[j][i])/2)
        assert norm(H)<3
        mu=Q(1)
        while not pd(plus(H,eye,-mu)):
            mu/=2
            assert mu>Q(1,10**14)
        residual=sum(sum(map(abs,r)) for r in plus(T,mm(U,H),-1))+3*d*eta
        err=d*eta+2*residual/mu
        for k,col in enumerate(zip(*U)):
            probs=data['response'][m*d+k];den=sum(probs);assert den>0 and min(probs)>=0
            P=mat(d,lambda i,j:col[i]*col[j])
            for i,p in enumerate(probs):
                effects[i]=plus(effects[i],P,lam*q*p/den)
        error+=lam*q*d*(2+err)*err
    caps=[Q(x,L)+Q(1,10000) for x in data['caps']]
    assert sum(caps[i] for i in range(n) if i!=default)<1-lam
    for k in range(n):
        if k==default:continue
        R=mat(d,lambda i,j:v*G[k][i]*G[k][j]+(1-v)*c[k]*eye[i][j]/d-effects[k][i][j])
        assert pd(plus(R,eye,-error))
        assert pd(plus(mat(d,lambda i,j:(caps[k]-error)*eye[i][j]),R,-1))
    print('Exact volume-polar and binary repair:',d,'dimensions,',n,'outcomes, v =',v)

def run():
    import gram,verify_wall4
    gram.boxcheck=verify_wall4.checked_box
    gram.verify()
    assert verify_wall4.check_ququart()[3]==Q(74377460209,110940450000)
    counterexample();conditioning()
    for d in (3,4):polar_repair(d)
    names=[f'proof_real_{n}.gz' for n in range(8,17)]+[f'proof_{k}_10.gz' for k in ['flag','flag02','flag06']]+['proof_root_12.gz']
    # Nine outcome counts and four additional structured frames.
    for name in names:check(name)
    import gzip
    for name in names:
        data=json.loads(gzip.decompress(payload(name)))
        assert Q(data['v'])==(Q('.8371') if 'flag02' in name else Q('.84'))
    check_upper()
    print('Level-two feasibility at 3911649/5000000 certified for',len(names),'frames.')
if __name__=='__main__':run()
