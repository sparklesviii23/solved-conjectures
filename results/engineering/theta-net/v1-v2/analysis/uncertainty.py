# (c) 2026 Vlad-Andrei Pomirleanu
"""Paired bootstrap over distinct observed inputs, with all entries and seeds retained."""

import numpy as np
from scipy.stats import hypergeom
from evidence import require

METRICS = ("rmsd","agreement","mae","bond","reflected","overlap","dist","sq")
COUNTS = ("hits","pairs","calls","uniform_hits")


def interval(x, alpha):
    y = np.asarray(x, float)
    y = y[np.isfinite(y)]
    if not len(y):
        return [None, None, 0]
    return [*np.quantile(y,[alpha,1.0-alpha],method="linear").tolist(),len(y)]


def upper_tail(groups):
    """Tail in the independent per-input hypergeometric control for one fixed seed."""
    total = np.ones(1)
    observed = 0
    for g in groups:
        n,p,q = (g[k] for k in ("eligible","pairs","calls"))
        support = np.arange(min(p,q)+1)
        law = hypergeom.pmf(support,n,p,q) if n else np.ones(1)
        total = np.convolve(total,law)
        observed += g["hits"]
    require(abs(total.sum()-1.)<1.e-9,"Null law")
    return float(np.clip(total[observed:].sum(),0.,1.))


def rates(mat,prefix):
    h,p,q,u = mat.T
    def ratio(a,b):
        return np.divide(a,b,out=np.full_like(a,np.nan),where=b>0)
    return {prefix+k:v for k,v in dict(hits=h,excess=h-u,precision=ratio(h,q),
            recall=ratio(h,p),f1=ratio(2*h,p+q),excess_f1=ratio(2*(h-u),p+q)).items()}


def replicates(views,index,weights,metrics,clusters):
    tails = []
    n = len(index)
    geometry = np.zeros((n,len(metrics)+1))
    counts = np.zeros((n,4))
    entry = np.zeros_like(counts)
    for view in views:
        if clusters:
            require(sorted(r["source"] for r in view["groups"])==list(index),"Bootstrap inputs")
            tails.append(upper_tail(view["groups"]))
            for r in view["groups"]:
                counts[index[r["source"]]] += np.array([r[k] for k in COUNTS])
        for row in view["rows"]:
            i = index[row["source"]]
            s = row["scores"]
            geometry[i] += np.array([s[k] for k in metrics]+[1.])
            if clusters:
                entry[i] += np.array([s[k] for k in COUNTS])
    stats = weights @ geometry
    ans = {k:stats[:,j]/stats[:,-1] for j,k in enumerate(metrics)}
    if clusters:
        ans.update(rates(weights@counts,""))
        ans.update(rates(weights@entry,"entry_"))
    return ans,tails


def bootstrap(views,config,primary,reference):
    table,raw = {},{}
    original = views[primary][0]
    order = [r["source"] for r in original["rows"]]
    keys = sorted(set(order))
    index = {k:i for i,k in enumerate(keys)}
    n = len(keys)
    reps = config["repeats"]
    require(n>0 and reps==5000 and primary!=reference and reference in views)
    draw = np.random.default_rng(config["seed"]).integers(n,size=(reps,n))
    weights = np.zeros((reps,n))
    np.add.at(weights,(np.arange(reps)[:,None],draw),1.)
    metrics = [k for k in METRICS if k in original["rows"][0]["scores"]]
    require(bool(metrics))
    alpha = config["tail"]
    for model,entries in views.items():
        require(len(entries)==len(views[primary]) and
                all([r["source"] for r in v["rows"]]==order for v in entries),"Seed or entry pairing")
        stats,tails = replicates(entries,index,weights,metrics,"groups" in original)
        table[model] = dict(intervals={k:interval(v,alpha) for k,v in stats.items()},
                            grouped_tail=tails)
        raw[model] = stats
    contrasts = {name:{k:interval(v-raw[name][k],alpha) for k,v in raw[primary].items()}
                 for name in raw if name!=primary}
    return dict(inputs=n,entries=len(order),methods=table,reference=reference,
                paired=contrasts[reference],contrasts=contrasts)
