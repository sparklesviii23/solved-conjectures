# Generate test hypersurfaces with isolated singularities in P^2 and P^3 (Singular syntax).
import random, sys
random.seed(int(sys.argv[1]))
out=[]
def lin(vs): return '('+'+'.join(f'{random.randint(-5,5)}*{v}' for v in vs)+')'
for t in range(int(sys.argv[2])):
    n=random.choice([2,2,2,3]); vs=['x','y','z'] if n==2 else ['x','y','z','w']
    kind=random.random()
    if n==2:
        d=random.randint(3,8)
        if kind<0.3: f='*'.join(lin(vs) for _ in range(d))                           # line arrangement
        elif kind<0.5: f=f'x^{d}+y^{d}+z^{d}+'+'*'.join(lin(vs) for _ in range(d))   # perturbed
        elif kind<0.7: a=random.randint(2,d-1); f=f'x^{a}*z^{d-a}+y^{d}'+f'+{random.randint(0,3)}*x^{d}'  # cusp-like
        else: f='('+'*'.join(lin(vs) for _ in range(2))+')*('+'+'.join(f'{random.randint(-3,3)}*{random.choice(vs)}^{d-2}' for _ in range(3))+')'
    else:
        d=random.randint(3,5)
        if kind<0.4: f='*'.join(lin(vs) for _ in range(d))
        elif kind<0.7: f=f'x^{d}+y^{d}+z^{d}+w^{d}+'+str(random.randint(1,4))+'*x*y*z*w'*(d==4) + ('' if d==4 else f'+{random.randint(1,3)}*x^{d-1}*y')
        else: f=f'x^{d-1}*w+y^{d}+z^{d}'+f'+{random.randint(0,2)}*x^{d}'
    out.append((n,d,f))
for n,d,f in out: print(n,d,f)
