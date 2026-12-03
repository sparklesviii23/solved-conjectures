"""Rational verification on exact binary64 rays via realification of complex matrices."""
import itertools,json,sys,ast,struct,zipfile
from pathlib import Path
from fractions import Fraction as F
base=Path(__file__).resolve().parent
data=json.loads((base/(sys.argv[1]+'.json')).read_text())
def trans(A):return list(map(list,zip(*A)))
def mul(A,B):return [[sum(x*y for x,y in zip(row,col)) for col in trans(B)] for row in A]
def scale(A,s):return [[x*s for x in row] for row in A]
def add(A,B):return [[x+y for x,y in zip(a,b)] for a,b in zip(A,B)]
def sub(A,B):return add(A,scale(B,-1))
def eye(n):return [[F(i==j) for j in range(n)] for i in range(n)]
def norm(A):return sum(abs(x) for row in A for x in row)
def real(A):
    a=[[F(z[0]) for z in row] for row in A];b=[[F(z[1]) for z in row] for row in A]
    return [x+[-z for z in y] for x,y in zip(a,b)]+[y+x for x,y in zip(a,b)]
def vec(v):return real([[z] for z in v])
def proj(V):
    G=mul(trans(V),V)
    assert G[0][0]>0 and G==scale(eye(2),G[0][0])
    return scale(mul(V,trans(V)),1/G[0][0])
def positive(A):
    assert A==trans(A)
    while A:
        assert A[0][0]>0
        A=[[A[i][j]-A[i][0]*A[0][j]/A[0][0] for j in range(1,len(A))] for i in range(1,len(A))]
def det(A):
    if not A:return 1
    return sum((-1)**j*x*det([row[:j]+row[j+1:] for row in A[1:]]) for j,x in enumerate(A[0]) if x)
def round_up(A):
    den=10**14
    return add([[F(int(x*den),den) for x in row] for row in A],scale(I,F(6,den)))
def read(key):
    b=archive.read(key+'.npy');n=int.from_bytes(b[8:10],'little');return ast.literal_eval(b[10:10+n].decode().strip()),b[10+n:]
with zipfile.ZipFile(base.parent/'qutrit-whole-frame-budget/cases.npz') as archive:
    h,b=read('names');width=int(h['descr'][2:]);names=b.decode('utf-32-le')
    idx,=[k for k in range(h['shape'][0]) if names[k*width:(k+1)*width].rstrip('\x00')=='support/'+sys.argv[1]]
    assert read(f'{idx}c')[1]==struct.pack(f'<{len(data["c"])}d',*data['c'])
    assert read(f'{idx}R')[1]==b''.join(struct.pack('<dd',*z) for row in data['r'] for z in row)
I=eye(6);r=data['r'];c=list(map(F,data['c']));Q=[sub(I,proj(vec(v))) for v in r];M=[scale(I,0) for _ in c]
trip=list(itertools.combinations(range(len(c)),3));assert len(data['rows'])==len(trip)
for t,choices in zip(trip,data['rows']):
    X=real(trans([r[i] for i in t]));mass=det(X)*c[t[0]]*c[t[1]]*c[t[2]]
    assert mass>=0 and choices
    total=sum(F(w) for _,w,_ in choices)
    for k,w,v in choices:
        assert w>0
        weight=mass*F(w)/total
        if k==162:
            U=real(v);delta=norm(sub(mul(trans(U),U),I))
            H0=mul(trans(U),X);H=scale(add(H0,trans(H0)),F(1,2))
            h=F(1,10**6);positive(sub(H,scale(I,h)));assert delta<1
            # V=polar(U) has Frobenius distance <= delta from U.
            # Polar optimality gives ||polar(X)-V||_F <= 2||X-VH||_F/h.
            err=delta+2*(norm(sub(X,mul(U,H)))+delta*norm(H))/h
            for j,label in enumerate(t):
                V=[[row[j],row[j+3]] for row in U]
                bound=add(mul(V,trans(V)),scale(I,err*(2+err)))
                M[label]=round_up(add(M[label],scale(bound,weight)))
        else:
            assert 0<=k<162
            a,b,d=[t[(k//54+j)%3] for j in range(3)]
            B=proj(mul(Q[a],vec(v)))
            for label,op in [(b,B),(d,sub(Q[a],B))]:
                M[label]=round_up(add(M[label],scale(op,weight)))
bound=F(sys.argv[2]) if len(sys.argv)>2 else F(data['bound'])
for i in range(len(c)):positive(sub(scale(I,bound*c[i]),mul(Q[i],mul(M[i],Q[i]))))
assert bound<F(1,12)
print('exact PASS',bound)
