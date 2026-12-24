import math, random, sys
from sim import rand_convex, interior_angles, visibility
rng = random.Random(int(sys.argv[2]))
fails=0; worst=(1e9,None)
for t in range(int(sys.argv[1])):
    m = rng.randint(3, 30)
    Q = rand_convex(m, rng)
    # random affine squash to make thin polygons
    s = 10**rng.uniform(-2,0)
    Q = [complex(z.real, z.imag*s) for z in Q]
    qs = interior_angles(Q)
    mode = rng.random()
    th=[]
    for q in qs:
        r = rng.random()
        if mode < 0.5: x = q if r<0.5 else 2*math.pi-q   # extremes
        else: x = rng.uniform(q, 2*math.pi-q)
        th.append(x)
    ok,tau,a,mg = visibility(Q, th, tol=-1e-9)
    if abs(abs(tau)-2*math.pi)<1e-9: continue
    # normalise margin by scale
    sc = max(abs(z) for z in Q)
    if mg/sc < worst[0]: worst=(mg/sc, len(Q), tau)
    if not ok:
        fails+=1
        if fails<=3: print('FAIL',tau,mg,[ (round(z.real,4),round(z.imag,4)) for z in Q],[round(x/math.pi,4) for x in th])
print('fails',fails,'worst',worst)
