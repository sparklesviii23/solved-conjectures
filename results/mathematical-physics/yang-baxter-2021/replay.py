"""Exact symbolic audit of all five equations and the tensor operator.
Requires Python 3 and SymPy. No network or numeric search."""
from collections import defaultdict
import sympy as S

a,b,c,d,e,f,g,h,i = S.symbols('alpha1 beta1 gamma1 alpha2 beta2 gamma2 alpha3 beta3 gamma3')
J = [
    (e-f)*(a*h-g*b)+(a-c)*(d*h-g*e),
    e*(b-c)*(g-i)+(d-f)*(h*c-b*i),
    a*e*(g-i)+d*i*(c-a)+f*(a*i-g*c),
    a*e*(h-i)+e*i*(c-b)+f*(b*i-h*c),
    a*(d-f)*(h-i)+(b-c)*(g*f-d*i),
]
left = ((1,2,(d,e,f)), (0,2,(g,h,i)), (0,1,(a,b,c)))
right = tuple(reversed(left))
def apply_to_words(ops):
    state = {('A','B','C'): S.Integer(1)}
    for j,k,(alpha,beta,gamma) in ops:
        next_state = defaultdict(lambda: 0)
        for words,value in state.items():
            x,y = words[j],words[k]
            for u,v,z in (('',x+y,alpha),(x+y,'',beta),(y,x,-gamma)):
                new = list(words)
                new[j],new[k] = u,v
                next_state[tuple(new)] += value*z
        state = next_state
    return state

L,R = apply_to_words(left), apply_to_words(right)
delta = {words:S.expand(L.get(words,0)-R.get(words,0)) for words in L.keys() | R.keys()}
nz = {w:p for w,p in delta.items() if p != 0}
remaining = set(S.expand(p) for p in J)
for words, poly in nz.items():
    matches = [j for j in J if poly in (S.expand(j),-S.expand(j))]
    assert len(matches)==1,(words,poly)
    remaining.discard(S.expand(matches[0]))
assert not remaining
print(f'{len(nz)} free-word coefficients equal precisely the five printed equations up to sign')

k1,k2,k3,r1,r2,r3=S.symbols('k1 k2 k3 r1 r2 r3')
sub={a:k1,b:k1+r1-1,c:k1-1,d:k2,e:k2+r2-1,f:k2-1,g:k3,h:k3+r3-1,i:k3-1}
P=[S.expand(q.subs(sub)) for q in J]
assert P[2]== k1*r2+k2-k3
after=[S.factor(q.subs(k3,k1*r2+k2)) for q in P]
assert S.expand(after[4]-after[1]) == r3-r1*r2
assert all(S.expand(q.subs(r3,r1*r2))==0 for q in after)
B1,B2,B3=S.symbols('B1 B2 B3')
Q=[S.factor(q.subs({a:1,c:1,d:1,f:1,g:1,i:1,b:B1,e:B2,h:B3})) for q in J]
assert all(S.expand(j-k)==0 for j,k in zip(Q,[-(B1-B3)*(B2-1),0,0,-(B1-B3)*(B2-1),0]))
assert all(S.expand(q.subs({a:0,c:0,d:0,f:0,g:0,i:0}))==0 for q in J)

x,y,u,v,w = S.symbols('x y u v w')
def witness(t,U,V):
    K=U*V*(t+V-U)
    return K,K+V-U,K-U
subs=dict(zip((a,b,c,d,e,f,g,h,i),witness(x,u,v)+witness(y,v,w)+witness(x+y,u,w)))
assert all(S.expand(q.subs(subs,simultaneous=True))==0 for q in J)
A,B,C=witness(x,u,v)
assert S.diff(B/A,x)!=0 and S.expand(C*(A+B-C))!=0
print('All affine and boundary reductions and the degree-unbounded rational witness verified exactly.')
