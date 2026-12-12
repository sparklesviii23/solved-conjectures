"""Parse replay logs, recheck the arithmetic of the final inequality, emit the LaTeX charges table."""
import re, sys
from fractions import Fraction as Q
L = sys.argv[1]; out = sys.argv[2]
def parse(name):
    t = open(f'{L}/{name}.log').read()
    ch = {tuple(map(int, m.group(1).split(','))): Q(m.group(2)) for m in re.finditer(r'triple \(([\d, ]+)\) (\S+)', t)}
    m = re.search(r'target (\S+) triple charge (\S+) quartet charge (\S+)', t)
    tgt, d3, d4 = map(Q, m.groups())
    net = Q(re.search(r'net (\S+)\nPASS', t).group(1))
    assert sum(ch.values()) == d3, name
    assert tgt - d3 - d4 == net and net > 0, name
    return ch, tgt, d3, d4, net
cols = [('replay-v760', '19/25'), ('replay-three-quarters', '3/4'), ('replay-v755', '151/200'), ('affine-check-760', '19/25 (affine)')]
data = {n: parse(n) for n, _ in cols}
for n, lab in cols:
    ch, tgt, d3, d4, net = data[n]
    print(lab, 'D3 = sum of ten charges: OK; 84delta - D3 - D4 = net: OK', 'net', net, float(net), 'target', float(tgt), 'D3', float(d3), 'D4', float(d4), 'relative margin net/target', float(net/tgt))
keys = sorted(data['replay-v760'][0])
def frac(q): return r'$%d/%d$' % (q.numerator, q.denominator) if q.denominator != 1 else r'$%d$' % q.numerator
lines = [r'% Generated from the replay logs in replay/agent-logs/qutrit1925 by an arithmetic recheck script.',
         r'% Every entry is an exact rational printed by replay.py; the sum of the ten triple charges equals D_3 and target - D_3 - D_4 equals the net exactly.',
         r'\begin{table}[ht]', r'\centering', r'\footnotesize', r'\setlength{\tabcolsep}{4pt}',
         r'\begin{tabular}{lll}', r'\hline',
         r'Quantity & $V=19/25$ (\texttt{v760.gz}) & $V=3/4$ (\texttt{three-quarters.gz}) \\', r'\hline']
for e in keys:
    lines.append(r'$D_{3,(%s)}$ & %s & %s \\' % (','.join(map(str, e)), frac(data['replay-v760'][0][e]), frac(data['replay-three-quarters'][0][e])))
lines.append(r'\hline')
for i, nm in ((1, r'target $84\delta$'), (2, r'$D_3=\sum_e D_{3,e}$'), (3, r'$D_4$'), (4, r'net $84\delta-D_3-D_4$')):
    lines.append(r'%s & %s & %s \\' % (nm, frac(data['replay-v760'][i]), frac(data['replay-three-quarters'][i])))
lines.append(r'net (decimal) & $\approx %.10f$ & $\approx %.10f$ \\' % (float(data['replay-v760'][4]), float(data['replay-three-quarters'][4])))
lines += [r'\hline', r'\end{tabular}',
          r'\caption{Exact charges of the certificates for Theorems~\ref{thm:qutrit-1925} and~\ref{thm:qutrit-34}, as coefficients of the mean trace $M$. '
          r'The ten triple charges $D_{3,e}$ are indexed by the sorted weight exponent $e=(e_0,e_1,e_2)$; their sum is $D_3$ in~\eqref{eq:q1925-D3}. '
          r'$D_4$ is the quartet charge of~\eqref{eq:q1925-D4}. Every entry is printed by \texttt{replay.py}; the identities $D_3=\sum_e D_{3,e}$ and '
          r'net $=84\delta-D_3-D_4$ were rechecked in exact arithmetic.}',
          r'\label{tab:qutrit1925-charges}', r'\end{table}']
open(out, 'w').write('\n'.join(lines) + '\n')
v = data['replay-v755']
print('151/200 charges:'); [print(' ', e, v[0][e]) for e in keys]; print('  target', v[1], 'D3', v[2], 'D4', v[3], 'net', v[4])
a = data['affine-check-760']
print('affine charges:'); [print(' ', e, a[0][e]) for e in keys]; print('  target', a[1], 'D3', a[2], 'D4', a[3], 'net', a[4])
