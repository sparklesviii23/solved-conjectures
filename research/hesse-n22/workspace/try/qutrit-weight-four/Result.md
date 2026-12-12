# Unrestricted projective simulation of qutrit POVMs at 147/200

**Theorem, exact and computer-assisted.** For every finite qutrit POVM the effects
\[
 V E_i+(1-V)\operatorname{tr}(E_i)I/3,\qquad V=147/200=0.735
\]
are a convex mixture of labelled orthonormal-basis measurements, allowing several columns to have the same label. The theorem covers arbitrary ranks, phases, probabilities and numbers of outcomes. It improves [2929/4000](../qutrit-three-weights/Result.md). The target 3/4 is still open.

## Replay

Keep the sibling experiments in place. From this directory use Python 3.13 or a compatible interpreter with the standard library only.

~~~sh
D="$PWD"
cd "$(mktemp -d)"
python3 -IS "$D/verify4.py" "$D/p735.gz"
python3 -IS "$D/audit4.py" "$D/p735.gz"
~~~

The [integer data](p735.gz) give [net](replay735.log)
\[
 \frac{325220068256775776907}{128967612204171919360}>2.52
\]
in certificate units. [Additional tests](audit735.log) give zero cancellation residual on complex contacts with nine different rational weights and on a six-contact system padded with zeros. Four mutations are rejected. Only exact arithmetic is used for acceptance. The argument below proves the reduction to the finite checks.

## Proof

Use [Sections 1–4 of the three-weight proof](../qutrit-three-weights/Result.md), taking \(V=147/200\), \(\alpha=53/600\), \(R=1/\alpha-2\). The file uses no trace-interval terms. In particular only \(s_i\le R s_j\) is used, which is forced by strict loss on binary assignments. No balance assumption on the weights or traces is needed.

Here are all changes to that argument. Keep the notation \(u=9p_i,\ v=9p_j,\ w=9p_k\) for any ordered triple. The seven-choice centered vector consists of the 27 entries involving L and the 8 involving d. There are four further copies, multiplied respectively by \(u^2,v^2,u^2v,uv^2\). Add the three row entries with multiplier \(u^2\). In [verify4.py](verify4.py) these extra 143 entries precede the previous 147 entries, including the last coefficient \(\delta\). They sum to zero over all triples because none of the additional multipliers depends on the summed-out slot. In particular the row multiplier is independent of j and k. Thus for the new F the total remains \(84\delta M\).

Keep the Gram blocks from Section 3 with parameter ten in the first family and the other degrees as listed. The following additional families have geometry degree six. Each uses the indicated nonnegative multiplier on the whole box \([0,3]^3\).

| Multiplier | Row factors |
|---|---|
| \(uv\) | \(1,w\) |
| \(uvw(3-u)\) | \(1\) |
| \(u(3-u)(3-v)\) | \(1\) |
| \(u(3-u)\) | \(1,v,w\) |
| \(uv\) | \(1,u,v,w\) |
| \(u\) | \(1,u,v,w\) |
| \(u^2v(3-u)\) | \(1\) |
| \(u^2(3-u)\) | \(1\) |
| \(uv(3-u)(3-v)\) | \(1\) |
| \(u^2\) | \(1,v,w\) |

Add capacity slacks of the same form as before with multipliers \(u^2,u^2v,uvw\). This only uses \(3I-uX-vY-wZ\succeq0\). As before all terms are permuted over all six orders. The full list of canonical weight powers is now
\[
 000,\ 100,\ 200,\ 110,\ 210,\ 111,\ 211,\ 300,\ 310,\ 220 .
\]
The old correction and charge formula apply with this larger list. In particular \(\sum_i u_i^3 s_i\le81 M\). The operator algebra is unchanged because weight powers are handled separately from geometry powers.

After correction the total test loss and all slacks are nonnegative for a strict separator. Hence the sum of F is at most \(DM\), where D is the sum of the ten charges from [the replay](replay735.log). The displayed positive net is \(84\delta-D\). This contradicts the cancellation identity since \(M>0\). The separation argument then gives the theorem.

## Search notes

**Floating point.** [The limited quartic run](q.735-0-1-6.log) added only the 211 weight type and lost its margin. [The full run](q.735-0-2-6.log) gave the rounded data above. With the same degree choices a [3/4 search](q.75-1-2-6.log) using minimum fraction .4, and [an unrestricted .74 search](r.74-10.log), both lost their margins. Failure of these numerical searches is inconclusive about feasibility. A related [maximum weight search](../qutrit-global-moments/cap.log) replaces the upper bound 3 in the earlier cubic multipliers by a bound on the largest normalized weight. It did not close the gap at 3/4.

From a scratch copy of this directory use NumPy, SciPy, highspy and Clarabel. The optional macOS compiler command builds the accelerated scatter operation. Without it omit the DYLIB assignment.

~~~sh
export PYTHONPATH=../qutrit-three-weights:../qutrit-anchor-lift:../qutrit-anchor-weights:../qutrit-nested-anchor:../qutrit-schur:../qutrit-gram-higher:../qutrit-cost-quadratic:../qutrit-trace-sos:../qutrit-cost-colors:../qutrit-distinct-triples:../qutrit-weighted-triples:../qutrit-projected-sos:../qutrit-tilted-bands
cc -O3 -dynamiclib ../qutrit-anchor-weights/scatter.c -o ../qutrit-anchor-weights/scatter.dylib
export DYLIB=../qutrit-anchor-weights/scatter.dylib
IT=100 Q=1 TOP=.4 SAVE=limited python quartic.py 2 0 .735 .4 10 8 6 2
IT=100 Q=2 TOP=.4 SAVE=trial python quartic.py 2 0 .735 .4 10 8 6 2
python pack4.py trial.npz gen.gz
IT=100 Q=2 TOP=.4 SAVE=middle python quartic.py 2 1 .75 .4 10 8 6 2
IT=120 TOL=1e-10 Q=2 SAVE=higher python quartic.py 2 0 .74 .4 10 8 6 2
(cd ../qutrit-global-moments && sh cap.sh)
~~~
