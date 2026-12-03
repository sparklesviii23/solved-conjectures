import math, cmath, random, json

def mat_mul(A, B):
    return [[sum(A[i][k]*B[k][j] for k in range(3)) for j in range(3)] for i in range(3)]
def mat_tr(A):
    return sum(A[i][i] for i in range(3)).real
def outer(v):
    return [[v[i]*v[j].conjugate() for j in range(3)] for i in range(3)]
def unit(v):
    n = math.sqrt(sum(abs(x)**2 for x in v))
    return [x/n for x in v]
def rand_unitary():
    cols = []
    for _ in range(3):
        v = [complex(random.gauss(0,1), random.gauss(0,1)) for _ in range(3)]
        for u in cols:
            ip = sum(u[k].conjugate()*v[k] for k in range(3))
            v = [v[k] - ip*u[k] for k in range(3)]
        cols.append(unit(v))
    return cols

I3 = [[1.0 if i==j else 0.0 for j in range(3)] for i in range(3)]

def compute_moments(name, vecs, cs, ss, lams, v_test=0.70, seed=0):
    rng = random.Random(seed)
    n = len(vecs)
    pis = [c/3.0 for c in cs]
    # normalize s so sum pi_i s_i = 1
    ms = sum(pis[i]*ss[i] for i in range(n))
    ss = [s/ms for s in ss]
    Ps = [outer(v) for v in vecs]
    # verify Parseval
    S = [[sum(cs[k]*Ps[k][r][c] for k in range(n)) for c in range(3)] for r in range(3)]
    perr = max(abs(S[r][c] - (1.0 if r==c else 0.0)) for r in range(3) for c in range(3))
    assert perr < 1e-12, f"Parseval error {perr} for {name}"

    As = []
    for i in range(n):
        v = [complex(rng.gauss(0,1), rng.gauss(0,1)) for _ in range(3)]
        ip = sum(vecs[i][k].conjugate()*v[k] for k in range(3))
        v = unit([v[k] - ip*vecs[i][k] for k in range(3)])
        Pu = outer(v)
        Pp = [[I3[r][c] - Ps[i][r][c] for c in range(3)] for r in range(3)]
        lam = lams[i]
        A = [[ss[i]*(lam*Pu[r][c] + (1.0-lam)*(Pp[r][c]-Pu[r][c])) for c in range(3)] for r in range(3)]
        As.append(A)

    ts = [mat_tr(mat_mul(As[i], As[i])) for i in range(n)]
    qs = [math.sqrt(max(0.0, 2.0*ts[i] - ss[i]**2)) for i in range(n)]
    x = [[mat_tr(mat_mul(Ps[i], Ps[j])) for j in range(n)] for i in range(n)]
    a = [[mat_tr(mat_mul(Ps[i], As[j])) for j in range(n)] for i in range(n)]
    w = [[mat_tr(mat_mul(As[i], As[j])) for j in range(n)] for i in range(n)]
    us = [sum(pis[k]*a[i][k] for k in range(n)) for i in range(n)]
    zs = [sum(pis[k]*x[i][k]*ss[k] for k in range(n)) for i in range(n)]
    ys = [sum(pis[k]*w[i][k] for k in range(n)) for i in range(n)]

    def E1(fn): return sum(pis[i]*fn(i) for i in range(n))
    def Ed(fn): return sum((pis[i]**2)*fn(i) for i in range(n))
    def Eo(fn): return sum(pis[i]*pis[j]*fn(i,j) for i in range(n) for j in range(n) if i != j)

    m = {}
    m["m_1"] = E1(lambda i: 1.0)
    m["m_s"] = E1(lambda i: ss[i])
    m["m_q"] = E1(lambda i: qs[i])
    m["m_s2"] = E1(lambda i: ss[i]**2)
    m["m_sq"] = E1(lambda i: ss[i]*qs[i])
    m["m_q2"] = E1(lambda i: qs[i]**2)
    m["m_s3"] = E1(lambda i: ss[i]**3)
    m["m_s2q"] = E1(lambda i: (ss[i]**2)*qs[i])
    m["m_sq2"] = E1(lambda i: ss[i]*(qs[i]**2))
    m["m_q3"] = E1(lambda i: qs[i]**3)

    m["d_1"] = Ed(lambda i: 1.0)
    m["d_s"] = Ed(lambda i: ss[i])
    m["d_q"] = Ed(lambda i: qs[i])
    m["d_s2"] = Ed(lambda i: ss[i]**2)
    m["d_sq"] = Ed(lambda i: ss[i]*qs[i])
    m["d_q2"] = Ed(lambda i: qs[i]**2)
    m["d_t2"] = Ed(lambda i: ts[i]**2)

    m["m_u2"] = E1(lambda i: us[i]**2)
    m["m_uz"] = E1(lambda i: us[i]*zs[i])
    m["m_z2"] = E1(lambda i: zs[i]**2)
    m["m_uy"] = E1(lambda i: us[i]*ys[i])
    m["m_zy"] = E1(lambda i: zs[i]*ys[i])
    m["m_y2"] = E1(lambda i: ys[i]**2)
    m["m_sy"] = E1(lambda i: ss[i]*ys[i])
    m["m_yq"] = E1(lambda i: ys[i]*qs[i])

    for xp, pref in [(0, ""), (1, "x"), (2, "x2")]:
        m[f"o_{pref or '1'}"] = Eo(lambda i,j,xp=xp: x[i][j]**xp)
        m[f"o_{pref}s"] = Eo(lambda i,j,xp=xp: (x[i][j]**xp)*ss[i])
        m[f"o_{pref}q"] = Eo(lambda i,j,xp=xp: (x[i][j]**xp)*qs[i])
        m[f"o_{pref}a"] = Eo(lambda i,j,xp=xp: (x[i][j]**xp)*a[i][j])
        m[f"o_{pref}s2"] = Eo(lambda i,j,xp=xp: (x[i][j]**xp)*ss[i]**2)
        m[f"o_{pref}sisj"] = Eo(lambda i,j,xp=xp: (x[i][j]**xp)*ss[i]*ss[j])
        m[f"o_{pref}sq"] = Eo(lambda i,j,xp=xp: (x[i][j]**xp)*ss[i]*qs[i])
        m[f"o_{pref}siqj"] = Eo(lambda i,j,xp=xp: (x[i][j]**xp)*ss[i]*qs[j])
        m[f"o_{pref}q2"] = Eo(lambda i,j,xp=xp: (x[i][j]**xp)*qs[i]**2)
        m[f"o_{pref}qiqj"] = Eo(lambda i,j,xp=xp: (x[i][j]**xp)*qs[i]*qs[j])
        m[f"o_{pref}siaj"] = Eo(lambda i,j,xp=xp: (x[i][j]**xp)*ss[i]*a[i][j])
        m[f"o_{pref}sjaj"] = Eo(lambda i,j,xp=xp: (x[i][j]**xp)*ss[j]*a[i][j])
        m[f"o_{pref}qiaj"] = Eo(lambda i,j,xp=xp: (x[i][j]**xp)*qs[i]*a[i][j])
        m[f"o_{pref}qjaj"] = Eo(lambda i,j,xp=xp: (x[i][j]**xp)*qs[j]*a[i][j])
        m[f"o_{pref}a2"] = Eo(lambda i,j,xp=xp: (x[i][j]**xp)*a[i][j]**2)
        m[f"o_{pref}aiaj"] = Eo(lambda i,j,xp=xp: (x[i][j]**xp)*a[i][j]*a[j][i])
    m["o_x3"] = Eo(lambda i,j: x[i][j]**3)
    m["o_x4"] = Eo(lambda i,j: x[i][j]**4)
    m["o_x3s"] = Eo(lambda i,j: (x[i][j]**3)*ss[i])
    m["o_x3q"] = Eo(lambda i,j: (x[i][j]**3)*qs[i])
    m["o_x3a"] = Eo(lambda i,j: (x[i][j]**3)*a[i][j])
    m["o_x3s2"] = Eo(lambda i,j: (x[i][j]**3)*ss[i]**2)
    m["o_x3sisj"] = Eo(lambda i,j: (x[i][j]**3)*ss[i]*ss[j])
    m["o_x3q2"] = Eo(lambda i,j: (x[i][j]**3)*qs[i]**2)
    m["o_x3a2"] = Eo(lambda i,j: (x[i][j]**3)*a[i][j]**2)
    m["o_x3aiaj"] = Eo(lambda i,j: (x[i][j]**3)*a[i][j]*a[j][i])
    m["o_x3sq"] = Eo(lambda i,j: (x[i][j]**3)*ss[i]*qs[i])
    m["o_x3siqj"] = Eo(lambda i,j: (x[i][j]**3)*ss[i]*qs[j])
    m["o_x3qiqj"] = Eo(lambda i,j: (x[i][j]**3)*qs[i]*qs[j])
    m["o_x3siaj"] = Eo(lambda i,j: (x[i][j]**3)*ss[i]*a[i][j])
    m["o_x3sjaj"] = Eo(lambda i,j: (x[i][j]**3)*ss[j]*a[i][j])
    m["o_x3qiaj"] = Eo(lambda i,j: (x[i][j]**3)*qs[i]*a[i][j])
    m["o_x3qjaj"] = Eo(lambda i,j: (x[i][j]**3)*qs[j]*a[i][j])
    m["o_x3w"] = Eo(lambda i,j: (x[i][j]**3)*w[i][j])
    m["o_x4s"] = Eo(lambda i,j: (x[i][j]**4)*ss[i])
    m["o_x4s2"] = Eo(lambda i,j: (x[i][j]**4)*ss[i]**2)
    m["o_x4sisj"] = Eo(lambda i,j: (x[i][j]**4)*ss[i]*ss[j])
    m["o_x4q2"] = Eo(lambda i,j: (x[i][j]**4)*qs[i]**2)
    m["o_w"] = Eo(lambda i,j: w[i][j])
    m["o_xw"] = Eo(lambda i,j: x[i][j]*w[i][j])
    m["o_x2w"] = Eo(lambda i,j: (x[i][j]**2)*w[i][j])
    m["o_sw"] = Eo(lambda i,j: ss[i]*w[i][j])
    m["o_qw"] = Eo(lambda i,j: qs[i]*w[i][j])
    m["o_aw"] = Eo(lambda i,j: a[i][j]*w[i][j])
    m["o_w2"] = Eo(lambda i,j: w[i][j]**2)

    return {"name": name, "v": v_test, "moments": m}

cases = []
# 1. Hesse SIC-POVM feasible at v=0.6815 (uniform s=1, lam=0.66)
w3 = cmath.exp(2j*math.pi/3)
sic_vecs = [unit(v) for v in [
    [0,1,-1],[0,1,-w3],[0,1,-w3*w3],
    [1,0,-1],[1,0,-w3],[1,0,-w3*w3],
    [1,-1,0],[1,-w3,0],[1,-w3*w3,0]
]]
cases.append(compute_moments("Hesse_SIC_feasible_v0.6815", sic_vecs, [1/3]*9, [1.0]*9, [0.66]*9, v_test=0.6815, seed=1))
cases.append(compute_moments("Hesse_SIC_nonunif_mixed", sic_vecs, [1/3]*9, [0.5+0.15*i for i in range(9)], [0.55+0.05*i for i in range(9)], v_test=0.70, seed=2))
cases.append(compute_moments("Hesse_SIC_rank1", sic_vecs, [1/3]*9, [1.0]*9, [1.0]*9, v_test=0.70, seed=3))

# 2. 3-ray ONB
onb = [[1,0,0],[0,1,0],[0,0,1]]
cases.append(compute_moments("ONB_3ray_nonunif", onb, [1.0, 1.0, 1.0], [0.7, 1.1, 1.2], [0.5, 0.8, 1.0], v_test=0.70, seed=4))

# 3. 4-ray real tetrahedron tight frame (c_i = 3/4)
tet = [unit([1,1,1]), unit([1,-1,-1]), unit([-1,1,-1]), unit([-1,-1,1])]
cases.append(compute_moments("Tetrahedron_4ray", tet, [0.75]*4, [0.8, 1.2, 0.9, 1.1], [0.6, 0.9, 0.7, 1.0], v_test=0.70, seed=5))

# 4. 6-ray weighted random 2-ONB frame
random.seed(99)
u1, u2 = rand_unitary(), rand_unitary()
cases.append(compute_moments("Weighted_2ONB_6ray", u1+u2, [0.35]*3 + [0.65]*3, [0.6,1.3,0.9,1.4,0.7,1.1], [0.55,0.95,0.7,0.8,0.6,1.0], v_test=0.70, seed=6))

# 5. 9-ray weighted 3-ONB frame
u3 = rand_unitary()
cases.append(compute_moments("Weighted_3ONB_9ray", u1+u2+u3, [0.2]*3 + [0.3]*3 + [0.5]*3, [0.5+0.1*i for i in range(9)], [0.5+0.06*i for i in range(9)], v_test=0.70, seed=7))

with open("real_moments.json", "w") as f:
    json.dump(cases, f, indent=2)
print(f"Wrote {len(cases)} real contact tuple cases to real_moments.json")
