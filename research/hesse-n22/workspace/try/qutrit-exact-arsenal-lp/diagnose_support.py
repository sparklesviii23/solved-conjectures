"""Float diagnosis of a master's dual support: which tuples carry the obstruction.

Usage: python diagnose_support.py run1/A-Core-6.npz
For every tuple in the positive dual support: size n, origin tag, gate margins, and the
tuple's own Gurvits expectation E[loss]/S (if this exceeded 1/12 a single tuple would
already force tau > 1/12; otherwise the obstruction comes from combining tuples).
"""
import json, sys
from collections import defaultdict
import numpy as np
import torch as T
from features_arsenal import features, gates


def load(item):
    c = T.as_tensor(np.array(item['c']))[None]
    R = T.as_tensor(np.array(item['R'][0]) + 1j * np.array(item['R'][1]))[None]
    Y = T.as_tensor(np.array(item['Y'][0]) + 1j * np.array(item['Y'][1]))[None]
    return c, R, Y


def main():
    path = sys.argv[1]
    f = np.load(path)
    book = json.loads(open(path[:-4] + '.json').read())
    w = f['weights']; labels = [json.loads(s) for s in f['labels']]
    lossname = 'loss G1' if 'G1' in path else 'loss Core-6'
    per = defaultdict(float); kinds = defaultdict(float)
    out = []
    for wt, lab in zip(w, labels):
        per[lab[0]] += wt
        kinds['pair' if len(lab) == 3 else 'triple'] += wt
    tot = w.sum()
    for name, wt in sorted(per.items(), key=lambda z: -z[1]):
        c, R, Y = load(book[name])
        g = gates(c, R, Y)
        fe = features(c, R, Y, extended=False)
        E = float((fe['prob'][0] * fe['mat'][0, :, fe['names'].index(lossname)]).sum())
        origin = 'oracle' if 'or' in name.split('b')[0] and name.startswith('r') and 'or' in name else \
            'repair' if 'rep' in name or name.startswith('init') else 'seed' if name.startswith('hesse') else 'sample/SPSA'
        out.append(dict(name=name, share=float(wt / tot), n=int(c.shape[1]), origin=origin, E_loss=E,
                        DPmin=float(g['DPmin'][0]), B2min=float(g['B2min'][0]), J=float(g['J'][0]),
                        aniso=float(g['aniso'][0]), smin=float(g['smin'][0]), cmax=float(g['cmax'][0]),
                        survB=bool(g['survB'][0])))
    print(json.dumps(dict(master=path, rows=len(w), tuples=len(per), group_kind_share={k: v / tot for k, v in kinds.items()},
                          tuples_detail=out), indent=1))


if __name__ == '__main__':
    main()
