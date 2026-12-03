"""Rationalize exploratory fit data and retain a profile only after exact verification."""
from fractions import Fraction as F
import json
import os
from pathlib import Path
import sys
from tempfile import NamedTemporaryFile

from optimal import verify

HERE = Path(__file__).resolve().parent


def round_profile(file):
    data = json.loads(file.read_text())
    fitted_v, fitted_ml, fitted_mh = [F(str(data[key])) for key in ('v', 'ml', 'mh')]
    v = F(os.environ.get('PAIR_TARGET',str(fitted_v)))
    ml = F(os.environ.get('PAIR_ML',str(fitted_ml)))
    mh = F(os.environ.get('PAIR_MH',str(fitted_mh)))
    scale = 10**10
    probs = [F(i, 3*(len(data['P'])-1)) for i in range(len(data['P']))]
    traces = [F(round(s*scale), scale) for s in data['S']]
    traces[0] = min(fitted_ml,ml)
    traces[-1] = max((3/(1-v)-2)*mh,(3/(1-fitted_v)-2)*fitted_mh)
    n = len(data['nodes'])
    coefficients = [round(value*scale) for value in data['coefs']]
    assert len(coefficients) == 5*n+3
    mu, nu = coefficients[-3:-1]
    polar, normal = [round(data[key]*scale) for key in ('polar', 'normal')]
    largest = min(F(1, 3500), F(str(data['coefs'][-1]))/4)
    for pad in dict.fromkeys([largest, largest/2, largest*6/5, F(0), F(1,50000), F(1,15000)]):
        values = [coefficients[5*i:5*i+5] for i in range(n)]
        for row in values:
            row[0] -= round(pad*scale)
        profile = dict(
            v=str(v), ml=str(ml), mh=str(mh),
            P=list(map(str, probs)), S=list(map(str, traces)),
            nodes=data['nodes'], values=values, scale=scale,
            multipliers=[str(F(i, scale)) for i in (mu, nu, polar, normal)],
            optimize=data['mode'] != 'polar',
            sharp=int(os.environ.get('PAIR_SHARP',data.get('sharp',0))),
            ratio=bool(int(os.environ.get('PAIR_RATIO',data.get('ratio',0)))),
            adapt=bool(int(os.environ.get('PAIR_ADAPT',data.get('adapt',0)))),
            row=data.get('row',1),
        )
        try:
            verify(profile)
        except (ArithmeticError, AssertionError, KeyError) as failure:
            print('Reject pad',pad,str(failure)[:180],flush=True)
        else:
            out = '_'.join(map(str, (v, ml, mh))).replace('/', '-')
            path = HERE / 'profiles' / (out+'.json')
            with NamedTemporaryFile(mode='w',dir=path.parent,delete=False) as handle:
                handle.write(json.dumps(profile,separators=(',',':'))+'\n')
                temporary=Path(handle.name)
            temporary.replace(path)
            return path
    raise ArithmeticError(f'All pads failed for {file}')


if __name__ == '__main__':
    for file in sys.argv[1:]:
        round_profile(Path(file))
