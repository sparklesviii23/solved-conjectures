"""Rigorous bounds for the finite volume-polar protocol, using integer pencils."""
from itertools import combinations, permutations
from math import isqrt, ceil
from operator import mul as multiply
import gzip,json,sys,zipfile
from replay_h2 import matrix,add,sub,mul,conj,times,total,norm,pd,payload,F

def adj(A):return [list(map(conj,r)) for r in zip(*A)]
def mm(A,B):return [[total(mul(x,y) for x,y in zip(r,c)) for c in zip(*B)] for r in A]
def eye_diff(A,k):return matrix(len(A),lambda i,j:sub(A[i][j],(k*(i==j),0)))
def det(A):
    z=(0,0)
    for p in permutations(range(len(A))):
        h=(1,0)
        for i,j in enumerate(p):h=mul(h,A[i][j])
        parity=sum(a>b for a,b in combinations(p,2))%2
        z=sub(z,h) if parity else add(z,h)
    return z
def dot(x,y):return sum(map(multiply,x,y))
def pack(A,weight=1):
    return [A[i][i][0] for i in range(len(A))]+[weight*x for i,j in combinations(range(len(A)),2) for x in A[i][j]]
def unpack(v,d):
    A=matrix(d,lambda i,j:(v[i] if i==j else 0,0))
    for k,(i,j) in enumerate(combinations(range(d),2)):
        A[i][j]=tuple(v[d+2*k:d+2*k+2]);A[j][i]=conj(A[i][j])
    return A
def project(r):return matrix(len(r),lambda i,j:mul(r[i],conj(r[j])))
def check(name):
    data=json.loads(gzip.decompress(payload(name)));L=data['scale'];real,imag=data['frame']
    f=[list(zip(a,b)) for a,b in zip(real,imag)];n=len(f);d=len(f[0]);E=[project(r) for r in f]
    delta=F(norm(eye_diff(matrix(d,lambda i,j:total(A[i][j] for A in E)),L*L)),L*L)
    assert delta<F(1,10000)
    ef=2*d*delta
    # Named algebraic frames use direct component enclosures.
    key=data['name']
    if key in ('double','wh','sicsic','tet','flaghesse') or key.startswith(('fourier','axial')):
        from verify_directional import Interval as I
        zero=I(0);one=I(1);z=[(one,zero),(-one/2,I(3).sqrt()/2),(-one/2,-I(3).sqrt()/2)]
        if key.startswith('axial'):
            _,dd,cc=key.split('-');assert d==int(dd);c=F(int(cc),10000 if len(cc)==4 else 1000)
            rr=[[(I(c).sqrt(),zero),(zero,zero)]]+[[(I((1-c)/3).sqrt(),zero),tuple(a/I(3).sqrt() for a in zz)] for zz in z]
            rr=[r+[(zero,zero)]*(d-2) for r in rr]+[[(I(int(i==j)),zero) for j in range(d)] for i in range(2,d)]
        elif key.startswith('fourier'):
            _,dd,cc=key.split('-');assert int(dd)==d
            c=F(int(cc),1000);ep=F(1,10**30);m={3:7,4:13}[d]
            def kernel(x):
                terms=[1,x]
                for _ in range(2,(m+1)//2):terms.append(2*x*terms[-1]-terms[-2])
                return 1+2*sum(terms[1:])
            l,h=(F('.62'),F('.63')) if m==7 else (F('.88'),F('.89'))
            assert kernel(l)<0<kernel(h)
            for _ in range(100):
                mid=(l+h)/2
                if kernel(mid)<0:l=mid
                else:h=mid
            xx=I(l,h);yy=(1-xx*xx).sqrt();powers=[(one,zero)]
            for j in range(1,m):
                a,b=powers[-1];powers.append((a*xx-b*yy,a*yy+b*xx))
            rr=[[(I(c).sqrt() if i==0 else zero,zero) for i in range(d)]]
            rr += [[((1-I(ep)).sqrt() if a==i else zero,zero) for a in range(d)] for i in range(2,d)]
            amps=[(I(t)/m).sqrt() for t in [1-c,1]+[ep]*(d-2)]
            rr += [[tuple(a*amps[i] for a in powers[(j*k)%m]) for i,k in enumerate([0,1,3,9][:d])] for j in range(m)]
        elif key in ('wh','flaghesse'):
            rr=[]
            for j in range(3):
                base=[tuple(a*h/I(123 if key=='wh' else 6).sqrt() for a in z[(j*i)%3]) for i,h in enumerate((0,4,5) if key=='wh' else (0,1,-1))]
                for k in range(3):rr.append([base[(i-k)%3] for i in range(3)])
            if key=='flaghesse':rr=[row+[(zero,zero)] for row in rr]+[[(zero,zero)]*3+[(one,zero)]]
        else:
            tt=[[(one/I(2).sqrt(),zero),(zero,zero)]]+[[(one/I(6).sqrt(),zero),tuple(a/I(3).sqrt() for a in zz)] for zz in z]
            rr=[r+[(zero,zero)]*(d-2) for r in tt]
            rr += ([[(zero,zero)]*2+r for r in tt] if key=='sicsic' else [[(I(int(j==i)),zero) for j in range(d)] for i in range(2,d)])
        for r,s in zip(rr,f):
            for a,b in zip(r,s):
                for x,y in zip(a,b):assert y-2<=(x*L).lo<=(x*L).hi<=y+2
        ef=F(4*n*d,L)
    elif key.startswith(('random','adv','op','minframe')):
        # Connected overlap graph and unequal traces survive exact whitening.
        tr=[sum(A[i][i][0] for i in range(d)) for A in E]
        assert F(max(tr)-min(tr),L*L)>8*ef
        seen={0}
        for _ in f:
            seen|={j for i in seen for j in range(n) if max(map(abs,total(mul(conj(x),y) for x,y in zip(f[i],f[j]))))>4*ef*L*L}
        assert len(seen)==n
    assert ef<F(1,10000)
    sets=list(map(tuple,data['S']));masses=data['q'];lookup=dict(zip(sets,masses));assert len(lookup)==len(sets)
    tv=0
    for s in combinations(range(n),d):
        re,im=det([f[i] for i in s]);tv+=abs(re*re+im*im-lookup.get(s,0)*L**(2*d-1))
    tv=F(tv,L**(2*d))+4*d*ef
    ur,ui=data['U'];cols=[];weighted=F(0)
    for s,qr,r,h in zip(sets,masses,ur,ui):
        U=[list(zip(a,b)) for a,b in zip(r,h)];T=list(map(list,zip(*(f[i] for i in s))))
        eta=F(norm(eye_diff(mm(adj(U),U),L*L)),L*L);assert eta<F(1,100)
        H=mm(adj(U),T);HH=adj(H);H=matrix(d,lambda i,j:tuple((x+y)//(2*L) for x,y in zip(H[i][j],HH[i][j])))
        # Preserve Hermiticity after rounding.
        for i,j in combinations(range(d),2):H[j][i]=conj(H[i][j])
        assert norm(H)<3*L
        mu=max(1,isqrt(qr*L)//4);err=F(3)
        if qr:
            try:pd(H,mu)
            except AssertionError:pass
            else:
                diff=mm(U,H);e=ef+3*d*eta+F(sum(abs(x)+abs(y) for i in range(d) for j in range(d) for x,y in [sub(times(T[i][j],L),diff[i][j])]),L*L)
                e=d*eta+2*e*L/mu;err=min(err,(2+e)*e)
        weighted+=F(qr*ceil(err*L),L*L)
        for i,r in zip(s,zip(*U)):cols.append((i,qr,pack(project(r))))
    # True projectors have norm one; use approximate mass for orientation error.
    per=d*(tv+weighted)
    tr=[sum(A[j][j][0] for j in range(d)) for A in E];ans={}
    try:pair=json.loads(gzip.decompress(payload('pair_'+key+'.gz')))
    except (KeyError,FileNotFoundError):pair=None
    if pair:data['cases']['all-pair lower']=dict(lower=pair)
    try:canpair=json.loads(gzip.decompress(payload('canonpair_'+key+'.gz')))
    except (KeyError,FileNotFoundError):canpair=None
    if canpair:data['cases']['canonical pair lower']=dict(lower=canpair)
    for variant,case in data['cases'].items():
        lower=case['lower'];b=lower['b'];v=lower['v'];lam=lower['lambda_int'];caps=lower['cap'];assert 0<=v<=L and 0<=lam<=L
        accum=[[0]*(d*d) for _ in f]
        for k,(i,mass,col) in enumerate(cols):
            resp=[(i,L)] if variant in ('canonical','canonical pair lower') else lower['resp'][k]
            assert sum(a for _,a in resp)==L and all(a>=0 and 0<=j<n for j,a in resp)
            for j,a in resp:
                w=a*mass;accum[j]=[x+w*y for x,y in zip(accum[j],col)]
        denom=d*L**5
        edges=lower.get('edges',[]);used=0
        edgeout=[matrix(d,lambda i,j:(0,0)) for _ in f]
        for a,j,w,(r,h) in edges:
            assert 0<=a<j<n and w>0
            X=[list(zip(rr,ii)) for rr,ii in zip(r,h)]
            Y=matrix(d,lambda i,k:sub((w*(i==k),0),X[i][k]))
            assert X==adj(X)
            pd(X,0);pd(Y,0);used+=w
            for label,B in ((a,X),(j,Y)):
                edgeout[label]=matrix(d,lambda i,k:add(edgeout[label][i][k],B[i][k]))
        
        def lower_ok(shrink):
            # Blend the entire candidate with the trace-weighted trivial POVM.
            assert F(tr[b],2*d*L**2)>3*ef
            slack=(1-shrink)*F(tr[b],4*n*d*L**2)
            if sum(caps[j] for j in range(n) if j!=b)>L-lam-used:return False
            for j in range(n):
                if j==b:continue
                A=unpack(accum[j],d)
                M=matrix(d,lambda i,k:sub(times(add(times(E[j][i][k],d*v),((L-v)*tr[j]*(i==k),0)),L**2),times(A[i][k],d*lam)))
                M=matrix(d,lambda i,k:sub(M[i][k],times(edgeout[j][i][k],denom//L)))
                err=ceil((3*ef+F(lam,L)*per)*denom)
                # At t<1 exact trace can be used for cap slack allocation.
                white=F(tr[j],d*L**2)-3*ef
                try:
                    pd(M,ceil(err-(1-shrink)*white*denom/shrink))
                    capmat=matrix(d,lambda i,k:sub((caps[j]*denom//L*(i==k),0),M[i][k]))
                    pd(capmat,ceil(err-slack*denom/shrink))
                except AssertionError:return False
            return True
        lo=F(0)
        for t in map(F,('1','.999','.99','.95','.8','.5','.1')):
            if lower_ok(t):lo=t*F(v,L);break
        if variant.endswith('pair lower'):
            assert lo>0
            ans[variant]=int(lo*10**6)/10**6;continue
        hi=F(0);seen=set()
        for upper in case['upper']:
            b=upper['b'];seen.add(b)
            def decode(key):
                r,h=upper[key];return [[list(zip(a,b)) for a,b in zip(x,y)] for x,y in zip(r,h)]
            W=decode('W');Z=decode('Z');assert norm(W[b])==0
            for A,B in zip(W,Z):
                assert A==adj(A) and B==adj(B);pd(B,0);pd(matrix(d,lambda i,j:sub(B[i][j],A[i][j])),0)
            wp=[pack(A,2) for A in W]
            pol=sum(mass*(dot(wp[i],g) if variant=='canonical' else max(dot(a,g) for a in wp)) for i,mass,g in cols)
            norms=[F(norm(A),L) for A in W]
            support=max(F(pol,L**4)+max(norms)*d*d*(tv+weighted),max(F(sum(B[i][i][0] for i in range(d)),L) for B in Z))
            offset=F(sum(t*sum(A[i][i][0] for i in range(d)) for t,A in zip(tr,W)),d*L**3)
            slope=F(sum(dot(w,pack(A)) for w,A in zip(wp,E)),L**3)-offset
            assert slope>0
            hi=max(hi,(support-offset+3*ef*d*sum(norms))/slope)
        assert seen==({0} if key in ('wh','sicsic') else {0,4} if key=='double' else {0,1,*range(4,n)} if key.startswith('axial') else set(range(d)) if key.startswith('fourier') else set(range(n)))
        assert lo<=hi;ans[variant]=[int(lo*10**6)/10**6,ceil(hi*10**6)/10**6]
    try:block=json.loads(gzip.decompress(payload('block_'+key+'.gz')))
    except (KeyError,FileNotFoundError):block=None
    if block:
        A=[[0]*(d*d) for _ in f];used=0;er=F(0);v=F(block['v'],L)
        for pivot,w,(r,h),resp in block['bases']:
            assert 0<=pivot<n and w>0
            U=[list(zip(a,b)) for a,b in zip(r,h)];V=list(zip(*U))
            eta=F(norm(eye_diff(mm(adj(U),U),L*L)),L*L);assert eta<F(1,100)
            pe=3*d*eta
            t=F(tr[pivot],L*L);assert t>6*ef
            C=project(V[0])
            line=F(norm(matrix(d,lambda i,j:sub(times(C[i][j],tr[pivot]),times(E[pivot][i][j],L*L)))),tr[pivot]*L*L)+pe+3*(d+1)*ef/(t-3*d*ef)
            assert line<F(1,100) and t>6*d*ef
            er+=F(w,L)*d*(pe+4*line);used+=w
            for col,row in zip(V,resp):
                assert len(row)==n and min(row)>=0 and sum(row)==L;g=pack(project(col))
                for j,y in enumerate(row):A[j]=[a+w*y*x for a,x in zip(A[j],g)]
        rem=1-F(used,L);assert rem>0
        tiny=rem*F(min(tr),4*n*d*L*L)
        for j in range(n):
            C=unpack(A[j],d)
            # Residual is within tiny of rem times the exact white component.
            B=matrix(d,lambda i,k:sub(add(times(E[j][i][k],v/L**2),((1-v-rem)*tr[j]*(i==k)/(F(d)*L**2),0)),times(C[i][k],F(1,L**4))))
            assert norm(B)+er+6*ef<tiny
        assert F(min(tr),d*L**2)>6*ef
        ans['planted block lower']=int(v*10**6)/10**6
    try:cut=json.loads(gzip.decompress(payload('cut_'+key+'.gz')))
    except (KeyError,FileNotFoundError):cut=None
    if cut:
        vu=F(cut['v'],10**6)
        pools=[[0]*(d*d) for _ in f]
        for i,mass,g in cols:pools[i]=[x+mass*y for x,y in zip(pools[i],g)]
        assert len(cut['cuts'])==n
        for b,rows in enumerate(cut['cuts']):
            low,high=F(0),F(1)
            for ys in rows:
                is_psd=len(ys)==1
                if not is_psd:assert sorted(j for j,_ in ys)==[j for j in range(n) if j!=b]
                a=F(0) if is_psd else F(1);h=F(0) if is_psd else F(-1)
                for j,(r,im) in ys:
                    assert 0<=j<n
                    raw=project(list(zip(r,im)));w=pack(raw,2);den=sum(w[:d]);assert den>0
                    exp=vu*F(dot(w,pack(E[j])),den*L**2)+(1-vu)*F(tr[j],d*L**2)
                    obs=F(dot(w,pools[j]),den*L**3)
                    a+=(exp if is_psd else -exp)+3*ef
                    h+=(-obs if is_psd else obs)+per
                if h>0:low=max(low,-a/h)
                elif h<0:high=min(high,-a/h)
                elif a<0:low,high=1,0
            assert low>high,(key,b)
        ans['canonical'][1]=min(ans['canonical'][1],cut['v']/10**6)
    for title,prefix in [('all-pair upper','pairdual_'),('canonical pair upper','canondual_')]:
        try:pairs=json.loads(gzip.decompress(payload(prefix+key+'.gz')))
        except (KeyError,FileNotFoundError):pairs=None
        if pairs:
            r,h=pairs['W'];W=[[list(zip(a,b)) for a,b in zip(x,y)] for x,y in zip(r,h)]
            r,h=pairs['Z'];Z=[[list(zip(a,b)) for a,b in zip(x,y)] for x,y in zip(r,h)]
            assert len(Z)==n*(n-1)//2 and all(A==adj(A) for A in W+Z)
            norms=[F(norm(A),L) for A in W];wp=[pack(A,2) for A in W]
            support=F(sum(mass*(max(dot(w,g) for w in wp) if prefix=='pairdual_' else dot(wp[i],g)) for i,mass,g in cols),L**4)+max(norms)*d*d*(tv+weighted)
            for (i,j),B in zip(combinations(range(n),2),Z):
                pd(B,0);pd(matrix(d,lambda k,l:add(sub(B[k][l],W[i][k][l]),W[j][k][l])),0)
                support=max(support,F(sum(B[k][k][0]+W[j][k][k][0] for k in range(d)),L))
            offset=F(sum(t*sum(A[i][i][0] for i in range(d)) for t,A in zip(tr,W)),d*L**3)
            slope=F(sum(dot(w,pack(A)) for w,A in zip(wp,E)),L**3)-offset
            assert slope>0
            ans[title]=ceil((support-offset+3*ef*d*sum(norms))/slope*10**6)/10**6
    print(key,ans,flush=True);return ans

if __name__=='__main__':
    for f in sys.argv[1:]:check(f)
