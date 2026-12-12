# Unrestricted qutrit projective simulation at 151/200

**Theorem, exact and computer-assisted.** Every finite measurement \((E_i)\) on \(\mathbb C^3\) has a projective simulation with effects
\[
 \boxed{\displaystyle \frac{151}{200} E_i+\frac{49}{600}\operatorname{tr}(E_i) I}.
\]
Thus \(v_3\ge 151/200=0.755>3/4\). This imposes no assumptions on phases, ranks, weights or the finite number of outcomes. It does not determine the optimum.

## Stand-alone replay

Use just [replay.py](replay.py) and [v755.gz](v755.gz). Run with Python 3.10 or later and the standard library only.

~~~sh
D="$PWD"
cd "$(mktemp -d)"
python3 -IS "$D/replay.py" "$D/v755.gz" 151/200
~~~

## Proof

Use [Sections 1–8 of the three-quarters proof](Result.md), which take a generic visibility V. Set
\[
 V=151/200,\qquad \alpha=(1-V)/3=49/600,\qquad R=1/\alpha-2=502/49 .
\]
In particular the binary inequality in Section 1 gives \(s_i\le (502/49)s_j\). The weight range, frame normalization, target lists, matrix identities, conditional squares and transfers are unchanged. The coefficient file is new. The checker uses the specified V in the loss contributions, in the R tests and in the triple error charge. The [exact replay](standalone755.log) returns
\[
\begin{aligned}
 84\delta &= 96554093808711/8796093022208,\\
 D_3 &= 4434898891879815831/605825629248762675200,\\
 D_4 &= 2011932388537841259/56520175323499724800,\\
 84\delta-D_3-D_4
 &=\boxed{211971359341989283090371/19386420135960405606400>0}.
\end{aligned}
\]
As in (7) and (8) this contradicts the existence of a strict separator. This proves the claimed simulation. To obtain exactly \(3/4\), use this simulation with probability \(150/151\). With the remaining probability \(1/151\), report label i with probability \(\operatorname{tr}(E_i)/3\) independently of a basis measurement. A [separate certificate at 3/4](three-quarters.gz) is also available.

## Other checks

The [optional controls](audit755.log) reject incorrect pivots, a singular matrix, an indefinite matrix, a bad tag and a transfer eliminating the cost slot. Suppressing all 51 conditional blocks gives a negative net for this particular choice of the remaining coefficients. Restoring them in a different summation order gives the positive fraction above. The [original representation](../qutrit-four-kernels/k755.gz) gives the [same fraction](../qutrit-four-kernels/replay755.log) with a different implementation and has a [separate audit](../qutrit-four-kernels/audit755.log). The two encodings derive from the same candidate. See the [translation counts](export755.log) and [hashes](SHA256SUMS).

Use the sibling experiments for this optional replay of both implementations.

~~~sh
D="$PWD"
K="$D/../qutrit-four-kernels"
cd "$(mktemp -d)"
python3 -IS "$D/replay.py" "$D/v755.gz" 151/200
python3 -IS "$D/audit.py" "$D/v755.gz" 151/200
python3 -IS "$K/verifyk.py" "$K/k755.gz"
python3 -IS "$K/auditk.py" "$K/k755.gz"
python3 -IS "$D/export.py" "$K/k755.gz" local.gz
python3 -IS "$D/replay.py" local.gz 151/200
~~~

## Numerical history

The [floating fit](../qutrit-four-kernels/k755.log) and [matrix trace diagnostics](../qutrit-four-kernels/sizes755.log) are separate from acceptance. A [local degree-12 trial](../qutrit-adaptive-gram/b745.log) with filtered row lists at .745 lost its objective without the new conditional squares. That failure only concerns the search. Use a scratch copy with NumPy, SciPy, highspy and Clarabel. Omit the compiler command and DYLIB assignment away from macOS.

~~~sh
cd ../qutrit-four-kernels
export PYTHONPATH=../qutrit-four-minors:../qutrit-independent-labels:../qutrit-four-gram:../qutrit-mean-fields:../qutrit-color-blocks:../qutrit-gram-stream:../qutrit-weight-five:../qutrit-weight-four:../qutrit-three-weights:../qutrit-anchor-lift:../qutrit-anchor-weights:../qutrit-nested-anchor:../qutrit-schur:../qutrit-gram-higher:../qutrit-cost-quadratic:../qutrit-trace-sos:../qutrit-cost-colors:../qutrit-distinct-triples:../qutrit-weighted-triples:../qutrit-projected-sos:../qutrit-tilted-bands
cc -O3 -dynamiclib ../qutrit-anchor-weights/scatter.c -o ../qutrit-anchor-weights/scatter.dylib
export DYLIB=../qutrit-anchor-weights/scatter.dylib
UNIT=2 MINORS=1 SAVE=k755 IT=55 TOL=2e-7 python kernels.py 4 0 .755 .4 12 10 6
python packk.py k755.npz gen755.gz 4 0 .755 .4 12 10 6
python sizes.py k755.gz
(cd ../qutrit-adaptive-gram && SAVE=b745 LEAN=1 PLUS=0 IT=68 python menu_fit.py 4 0 .745 .4 12 12 6)
~~~
