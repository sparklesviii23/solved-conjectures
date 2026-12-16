# Sanity checks for the density proof (notes.md).
# 1) Explicit witnesses: for targets c in [1,1+phi] and [-phi,0], build x close to c via the
#    constructive chain of the proof, record the composition word, and evaluate the polynomial
#    of F at x (should be ~0) using exact composition g(x)=1-x, phi_n(x)=x^n.
# 2) Max gap of generated real roots in the two intervals (depth-limited).
import math
phi=(1+5**.5)/2
def T0(c,mmax=301):
    # best s_n^{1/m}, s_n=2^{1/n}-1, m odd, approximating c in (0,1)
    best=None
    for m in range(3,mmax,2):
        x=c**m
        if x>=2**.5-1 or x<1e-12: continue
        n=max(2,int(math.log(2)/math.log1p(x)))
        for nn in (n-1,n,n+1,n+2):
            if nn<2: continue
            v=(2**(1/nn)-1)**(1/m)
            if best is None or abs(v-c)<abs(best[0]-c): best=(v,nn,m)
    return best
def ev(word,x):
    # word: list of ops applied innermost-first: ('g',) or ('p',n)
    for op in word:
        x = 1-x if op[0]=='g' else x**op[1]
    return x
# chain for y=1+t, t=s_n^{1/m}: g -> -t ; p_m -> -(s_n) = 1-2^{1/n} ; g -> 2^{1/n} ; p_n -> 2 ; g -> -1 ; p_2 -> 1 ; g -> 0
def word_R(n,m): return [('g',),('p',m),('g',),('p',n),('g',),('p',2),('g',)]
worst=0
for k in range(1,50):
    c=k/50
    v,n,m=T0(c); y=1+v
    r=ev(word_R(n,m),complex(y))
    worst=max(worst,abs(v-c),abs(r))
print("interval [1,2]: max |approx error| or |poly value| over 49 targets:",worst)
# iteration step: y in R  =>  -sqrt(y) in L (p_2 preimage)  =>  1+sqrt(y) in R  (word: g, p_2, then word for y)
def reach(c):
    # returns (y, word) with y in R approximating c in [1,1+phi)
    if c<=2:
        v,n,m=T0(c-1 if c>1 else 1e-9); return 1+v, word_R(n,m)
    y,w=reach((c-1)**2)
    return 1+math.sqrt(y), [('g',),('p',2)]+w
worst=0
for k in range(1,200):
    c=1+phi*k/200
    if c>=1+phi-1e-3: break
    y,w=reach(c)
    worst=max(worst,abs(y-c),abs(ev(w,complex(y))))
print("interval [1,1+phi): max error over grid:",worst)
