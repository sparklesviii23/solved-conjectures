# Spectral bounds for six and seven qutrit contacts

**Exact computer-assisted theorems.** In the [spectral bound proof](Result.md), the following two pairs of contact count and largest cost eigenvalue divided by trace are also valid at $79313/100000>v_H$. In particular the six-contact ratio bound improves from $0.72$ to $0.75$. Each statement allows arbitrary nonnegative resolving weights and arbitrary positive traces. A zero cost wins by constant assignment.

| Maximum number of contacts | Maximum eigenvalue divided by trace | Maximum plane eigenvalue difference divided by trace | Positive Gram matrices | Exact files |
| --- | --- | --- | --- | --- |
| 6 | $3/4$ | $1/2$ | 5,195 | [data](n6p75b.gz) · [replay](n6p75b-exact.log) · [controls](n6p75b-audit.log) |
| 7 | $31/50$ | $6/25$ | 4,757 | [data](n7p62.gz) · [replay](n7p62-exact.log) · [controls](n7p62-audit.log) |

These are restrictions on costs in the contact reduction. Neither statement proves all cases at the indicated contact count.

## Proof

Use [the same argument](Result.md#proof) with $c=3/4,n=6$ and $c=31/50,n=7$, respectively. Both use the same positive operator $c\,\operatorname{tr}(A_i)(I-P_i)-A_i$ in the triple S blocks. The weight count uses $n$ slots and denominator $n-2$ at the conditional sum over the third label. The target in units of $\sum_i u_i\operatorname{tr}(A_i)/9$ is $3(n-1)(n-2)\delta/2$, with $\delta$ the final signed coefficient after division by the file scale. After the triple and quartet error deductions, the two exact positive differences are
\[
  \frac{7304777589818397233795958747}{14706506952625912545280000000},
  \qquad
  \frac{12714813398903899444035650153}{4706082224840292014489600000}.
\]

## Replay

Run here with standard-library Python 3.10+ without optimization. Only the two calls of replay.py are needed for the theorems.

~~~sh
python3 -IS replay.py n6p75b.gz 79313/100000 6 3/4
python3 -IS audit.py n6p75b.gz 79313/100000 6
for f in angles verifycap masses contraction
do
  python3 -IS "$f.py" n6p75b.gz
done
python3 -IS replay.py n7p62.gz 79313/100000 6 31/50
python3 -IS audit.py n7p62.gz 79313/100000 6
for f in angles verifycap masses contraction
do
  python3 -IS "$f.py" n7p62.gz
done
~~~

Additional checks for six contacts cover [angles](n6p75b-angles.log), [the spectral expression](n6p75b-verifycap.log), [weights](n6p75b-masses.log) and [contractions](n6p75b-contraction.log). The seven-contact checks cover [angles](n7p62-angles.log), [the spectral expression](n7p62-verifycap.log), [weights](n7p62-masses.log) and [contractions](n7p62-contraction.log).

## Discovery

**Floating only.** The [six-contact fit](n6p75b.log) used higher degrees than the [seven-contact fit](n7p62.log). An [eight-contact trial](n8p55.log) at $0.55$ gave no usable positive estimate. No upper bound follows. Use the numerical environment from [the previous note](Result.md#discovery) and run

~~~sh
CONTACTS=6 CAP=.75 IT=60 TOL=1e-7 SAVE=trial6 python fitcap.py 12 10 6
CONTACTS=7 CAP=.62 IT=60 TOL=1e-7 SAVE=trial7 python fitcap.py 10 8 6
CONTACTS=8 CAP=.55 IT=60 TOL=1e-7 python fitcap.py 10 8 6
CONTACTS=6 python ../qutrit-support-descent/pack.py trial6.npz trial6.raw.gz 4 0 .79313 .4 12 10 6
CONTACTS=7 python ../qutrit-support-descent/pack.py trial7.npz trial7.raw.gz 4 0 .79313 .4 10 8 6
for n in 6 7
do
  python3 -IS ../qutrit-support-descent/export.py trial$n.raw.gz trial$n.expanded.gz
done
python3 -IS setcap.py trial6.expanded.gz trial6.gz .75
python3 -IS setcap.py trial7.expanded.gz trial7.gz .62
python3 -IS replay.py trial6.gz 79313/100000 6 3/4
python3 -IS replay.py trial7.gz 79313/100000 7 31/50
~~~
