# (c) 2026 Vlad-Andrei Pomirleanu
"""Cluster bootstrap of all seeds, paired by observed input and by entry."""

import numpy as np
from scipy.stats import hypergeom
from evidence import require

METRICS = ("rmsd", "agreement", "mae", "bond", "reflected", "overlap")


def interval(x, alpha):
    y = np.asarray(x, float)
    y = y[np.isfinite(y)]
    if not len(y):
        return [None, None, 0]
    return [*np.quantile(y, [alpha, 1.0 - alpha], method="linear").tolist(), len(y)]


def upper_tail(groups):
    """Tail in the independent per-input hypergeometric control for one fixed seed."""
    total = np.ones(1)
    observed = 0
    for g in groups:
        n, p, q = (g[k] for k in ("eligible", "pairs", "calls"))
        support = np.arange(min(p, q) + 1)
        law = hypergeom.pmf(support, n, p, q) if n else np.ones(1)
        total = np.convolve(total, law)
        observed += g["hits"]
    require(abs(total.sum() - 1.0) < 1.0e-9, "Null law")
    return float(np.clip(total[observed:].sum(), 0.0, 1.0))


def replicates(views, cfg, keys):
    index = {k: i for i, k in enumerate(keys)}
    n = len(keys)
    reps = cfg["repeats"]
    # A multinomial weight is shared by all entries and seeds of one input.
    draw = np.random.default_rng(cfg["seed"]).integers(n, size=(reps, n))
    weights = np.zeros((reps, n))
    np.add.at(weights, (np.arange(reps)[:, None], draw), 1.0)
    geometry = np.zeros((n, len(METRICS) + 1))
    counts = np.zeros((n, 4))
    tails = []
    for view in views:
        require(sorted(r["source"] for r in view["groups"]) == keys, "Bootstrap inputs")
        tails.append(upper_tail(view["groups"]))
        for row in view["rows"]:
            geometry[index[row["source"]]] += np.array([row["scores"][k] for k in METRICS] + [1.0])
        for r in view["groups"]:
            counts[index[r["source"]]] += np.array(
                [r[k] for k in ("hits", "pairs", "calls", "uniform_hits")]
            )
    stats = weights @ geometry
    ans = {k: stats[:, j] / stats[:, -1] for j, k in enumerate(METRICS)}
    h, p, q, u = (weights @ counts).T

    def ratio(a, b):
        return np.divide(a, b, out=np.full_like(a, np.nan), where=b > 0)

    ans.update(
        hits=h, excess=h - u, precision=ratio(h, q), recall=ratio(h, p), f1=ratio(2 * h, p + q)
    )
    return ans, tails


def bootstrap(views, config, primary, reference):
    table = {}
    raw = {}
    keys = sorted(r["source"] for r in views[primary][0]["groups"])
    for model, entries in views.items():
        stats, tails = replicates(entries, config, keys)
        table[model] = dict(
            intervals={k: interval(v, config["tail"]) for k, v in stats.items()}, grouped_tail=tails
        )
        raw[model] = stats
    paired = {k: interval(v - raw[reference][k], config["tail"]) for k, v in raw[primary].items()}
    return dict(inputs=len(keys), methods=table, paired=paired)
