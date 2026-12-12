"""Negative controls for the stand-alone replay and an order-of-summation test."""
from contextlib import redirect_stdout
from io import StringIO
from pathlib import Path
import sys
sys.path.insert(0, str(Path(__file__).resolve().parent))
import replay as r


def rejects(message, test):
    try:
        test()
    except AssertionError:
        print("rejected", message, flush=True)
    else:
        raise ValueError(message)


def test(path):
    data = r.read(path)
    assert r.Q(data['v']) == (r.Q(sys.argv[2]) if len(sys.argv) > 2 else r.Q(3, 4))
    assert data["contacts"] == int(sys.argv[3])
    print("contact slots",data["contacts"])
    rejects("too few slots", lambda: r.Proof({**data,"contacts":3}))
    p = r.Proof(data)
    blocks = 0
    for name in ('triples', 'quartets', 'kernels', 'harmonic'):
        group = data[name]
        if not group:continue
        sizes = [len(t[-2]) for t in group]
        print(name, len(group), 'rows', sum(sizes), 'max', max(sizes),
              'entries', sum(len(t[-1]) for t in group), flush=True)
        blocks += len(group)
        old = group[0][-1][0]
        group[0][-1][0] = -1
        rejects(name + " first pivot", getattr(p, name))
        group[0][-1][0] = old
    print('positive blocks excluding moment rows', blocks)
    print('positive scalar moment terms',len(data['pair']))
    if data['pair']:
        for j,k in [(0,2),(1,[1,1,1]),(4,3),(5,-1)]:
            row=data['pair'][0].copy()
            row[j]=k
            rejects('malformed scalar moment row '+str(j),r.Proof({**data,'pair':[row]}).bands)
    rejects('impossible moment bounds', lambda: r.Proof({**data,'box':[[2,1],[1,1]]}))
    assert not any(p.four) and len(p.T) == len(p.C) == 0
    rejects("singular matrix", lambda: list(r.gram(2, [1, 2, 4])))
    rejects("indefinite matrix", lambda: list(r.gram(2, [4, 3, 2])))
    rejects("bad weight tag", lambda: r.weights([4]))
    old = data['transfer'][0][4]
    data['transfer'][0][4] = 0
    rejects("eliminating the cost slot", p.transfers)
    data['transfer'][0][4] = old
    for k in (1, 2):
        j=next(a for a in data['transfer'] if a[0]==k)
        trial=r.Proof({**data,'transfer':[list(j)]})
        trial.data['transfer'][0][4]=1
        rejects("eliminating an assigned slot at channel "+str(k),trial.transfers)
        if k==2:
            trial.data['transfer'][0]=[2,1,1,[],3,1]
            rejects("matrix in scalar channel",trial.transfers)
        trial.data['transfer'][0]=[k,-1,-1,[3,3,12,12],3,1]
        rejects("quadratic eliminated label in channel "+str(k),trial.transfers)
    p.targets()
    p.bands()
    p.zeros()
    p.transfers()
    p.quartets()
    p.triples()
    from copy import deepcopy
    test = deepcopy(p)
    test.kernels()
    log = StringIO()
    try:
        with redirect_stdout(log):
            test.finish()
    except AssertionError:
        last = log.getvalue().splitlines()[-1]
        assert last.startswith('visibility ') and r.Q(last.split()[-1]) < 0
        print('without harmonics', last, flush=True)
    else:
        print('without harmonics',log.getvalue().splitlines()[-2],flush=True)
    p.harmonic()
    # Suppress the conditional squares only for this check.
    log = StringIO()
    try:
        with redirect_stdout(log):
            p.finish()
    except AssertionError:
        last = log.getvalue().splitlines()[-1]
        assert last.startswith('visibility ') and r.Q(last.split()[-1]) < 0
        print('without kernels', last, flush=True)
    else:
        print('without kernels',log.getvalue().splitlines()[-2],flush=True)
    p.kernels()
    print('with kernels restored')
    p.finish()


if __name__ == '__main__':
    test(sys.argv[1])
