"""Key B (floating point): how few active labels does the lock need? Labels may be dropped (t_i = 0)."""
import json
import numpy as np
from lock import Lock
from keyA import frames, T3
_L = {}
def val(R, keep):
    n = len(keep)
    if n not in _L: _L[n] = Lock(n)
    return _L[n].best(R[list(keep)], lo=0.0, hi=1.0, steps=16)[0]
if __name__ == "__main__":
    out = {}
    for name, R in frames().items():
        if name.startswith("random cone 1"): continue
        full = val(R, range(9)); drops = [val(R, [j for j in range(9) if j != i]) for i in range(9)]
        keep = list(range(9)); cur = full; path = []
        while len(keep) > 3:                                   # greedy: drop the label that hurts least
            cand = [(val(R, [j for j in keep if j != i]), i) for i in keep]; best = max(cand)
            if best[0] < 0.75: break
            keep.remove(best[1]); cur = best[0]; path.append((len(keep), round(best[0], 5)))
        print("%-20s all nine %.5f | best after dropping one label %.5f, worst %.5f | greedy: %d labels suffice for 3/4 (value %.5f)" % (name, full, max(drops), min(drops), len(keep), cur))
        print("    single-drop values:", np.round(drops, 4).tolist()); print("    greedy path (labels left, value):", path, flush=True)
        out[name] = dict(full=full, drops=drops, greedy=path, kept=keep)
    json.dump(out, open("keyB.json", "w"))
