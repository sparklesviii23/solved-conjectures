# Exact check of independence of six monic cubics in duotriple.md
import sympy as s
q,t=s.symbols("q t")
D=s.Poly(1,q,modulus=5)
for b,c in [(1,2),(1,3),(2,3)]:
    x=[1,q**b,q**c]
    for h in [0,1]:
        i,j,k=[a*(sum(x)-a)**h for a in x]
        P=t**3-(i*j+j*k+k*i)*t-2*i*j*k
        assert s.Poly(P.subs(q,2),t).is_irreducible
        d=s.Poly(s.discriminant(P,t),q)
        row=[]
        for a in [0,1,-1]:
            l=0
            while d(a)==0:
                d=d.exquo(s.Poly(q-a,q))
                l+=1
            row.append(l)
        assert d.degree()>0
        R=s.Poly(d.as_expr(),q,modulus=5)
        assert d.degree()==R.degree()
        D*=R
        print((b,c,h),row,d.degree())
assert D.gcd(D.diff()).degree()==0
print("private discriminants degree",D.degree())
