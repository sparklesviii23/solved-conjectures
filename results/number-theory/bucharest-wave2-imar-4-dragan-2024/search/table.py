"""table.py LOG : markdown table from bow.c output lines 'name: n=.. m=.. diam=.. 2delta=.. tau=.. B: ... | mu(lam): ...'"""
import sys, re
print("| graph | n | diam | δ | τ | µ(0) | µ(1) | µ(2) | µ(3) | µ(4) | least λ with µ(λ)=0 |")
print("|---|---|---|---|---|---|---|---|---|---|---|")
for line in open(sys.argv[1]):
    m = re.match(r"(.*?): n=(\d+) m=\d+ diam=(\d+) 2delta=(-?\d+) tau=(-?\d+) B:.*\| mu\(lam\): (.*)", line.strip())
    if not m: continue
    name,n,dm,d2,tau,mus = m.groups(); mu=[int(x) for x in mus.split()]
    g=lambda k: str(mu[k]) if k<len(mu) else "0"
    z=next(k for k,x in enumerate(mu+[0]) if x==0)
    print(f"| {name} | {n} | {dm} | {int(d2)/2:g} | {tau} | "+" | ".join(g(k) for k in range(5))+f" | {z} |")
