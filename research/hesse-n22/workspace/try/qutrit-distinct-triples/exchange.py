from attack import *
from grid import grid


def run(n, deg, loops, binary):
    rng = np.random.default_rng(42)
    pool = []
    cuts = []
    data = []

    def add(r):
        s, b = make(r, binary=binary)
        sol = s.solve()
        if "Solved" not in str(sol.status):
            return
        f = features(r, b, n, deg)
        pool.append((r, s, f))
        cuts.append(f @ sol.x[:12])
        data.append((r, sol.x[:12]))

    for r in grid(rng, 150):
        add(r)
    for it in range(loops):
        m = len(cuts[0])
        res = linprog(
            np.r_[np.zeros(m), -1],
            A_ub=np.c_[-np.array(cuts), np.ones(len(cuts))],
            b_ub=np.zeros(len(cuts)),
            bounds=(-1, 1),
        )
        z = res.x[:-1]
        mu = -res.fun
        print(it, len(cuts), mu, end=" ", flush=True)
        w = -res.ineqlin.marginals
        ix = w > 1e-8
        np.savez(
            "support%d.npz" % n,
            r=np.array([x[0] for x in data])[ix],
            y=np.array([x[1] for x in data])[ix],
            w=w[ix],
        )
        if mu < 1e-8:
            print("infeasible", ix.sum())
            break
        worst = 1000
        shortlist = []
        for r, s, f in pool:
            s.update(q=np.r_[z @ f, np.zeros(10)])
            a = s.solve()
            if "Solved" not in str(a.status):
                continue
            worst = min(worst, a.obj_val)
            shortlist.append((a.obj_val, r))
            if a.obj_val < mu * 0.995:
                cuts.append(f @ a.x[:12])
                data.append((r, a.x[:12]))
        print("min", worst, flush=True)
        if worst > mu * 0.4:
            np.save("fit%d" % n, z)
            shortlist.sort(key=lambda t: t[0])
            seeds = [params(r) for v, r in shortlist[:5]] + [
                params(r) for r in sample(rng, 4)
            ]
            vals = []
            for x in seeds:
                res = minimize(
                    oracle,
                    x,
                    args=(z, n),
                    method="Nelder-Mead",
                    options={"maxiter": 80, "xatol": 1e-5},
                )
                if res.fun < mu * 0.99:
                    add(rays(res.x))
                    r, s, f = pool[-1]
                    s.update(q=np.r_[z @ f, np.zeros(10)])
                    a = s.solve()
                    cuts.append(f @ a.x[:12])
                    data.append((r, a.x[:12]))
                vals.append(res.fun)
            print("attack", min(vals), flush=True)


if __name__ == "__main__":
    run(*map(int, sys.argv[1:]))
