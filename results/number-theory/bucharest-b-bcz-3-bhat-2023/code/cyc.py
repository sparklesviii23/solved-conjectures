# Replay: python3 -I cyc.py SEED TRIALS  -- random u, record cycle lengths C of T = Upsilon^6; report any C not a power of 2.
import random, sys
exec(open("hel.py").read().split("if __name__")[0])
random.seed(int(sys.argv[1])); Cs={}; odd=[]
for t in range(int(sys.argv[2])):
    N=random.randint(2,14); B=10**random.randint(1,7)
    u=[random.randint(0,B) for _ in range(N)]
    if random.random()<0.5: u.sort(reverse=True)
    r=layers(u,50000)
    if not r: continue
    Cs[r[1]]=Cs.get(r[1],0)+1
    if r[1]&(r[1]-1): odd.append((r,u))
print('cycle length counts',sorted(Cs.items())); print('non-power-of-2 C:',odd[:5])
