# A weighted average condition on six qutrit costs

**Exact computer-assisted theorem.** Let at most six qutrit rays $P_i$ resolve $\sum_i a_iP_i=I$ with nonnegative $a_i$. Take arbitrary Hermitian $A_i\succeq 0$ satisfying $A_iP_i=0$. Set $s_i=\operatorname{tr} A_i$. If
\[
             \boxed{\quad \sum_i a_i\lambda_{\max}(A_i)
                    \ \le\ \frac{13}{20}\sum_i a_i s_i,\quad} \tag{1}
\]
a labelled orthonormal basis $R_b$ exists with
\[
 \sum_{b=1}^3 \operatorname{tr}(A_{i(b)}R_b)
       \le \frac{20687}{300000}\sum_{b=1}^3 s_{i(b)}.
\]
Repeated labels are allowed. The constant gives $79313/100000>v_H$ by the cubic comparison in the [individual spectral bound](../qutrit-six-spectral-cap/Result.md).

The new test uses **one average**. Individual high biases are possible. For example, with equal traces it includes a rank-one cost on a contact of weight $9/10$ and isotropic costs on all remaining contacts, whenever such a resolution is given. Conversely, six contacts all at eigenvalue ratio $0.7$ are covered by the [individual result](../qutrit-six-spectral-cap/Extensions.md) and fail (1). Both conditions are sufficient. The unrestricted six-contact and Hesse results remain open.

## Verification

Run the following commands from this directory with Python 3.10+ and the standard library only. The first command suffices for (1). A second file with bound $3/5$ is a separate control.

~~~sh
python3 -IS replay.py n6a65.gz 79313/100000 6 13/20
python3 -IS audit.py n6a65.gz 79313/100000 6
for f in angles checkavg masses contraction
do
  python3 -IS "$f.py" n6a65.gz
done
python3 -IS replay.py n6a60.gz 79313/100000 6 3/5
python3 -IS audit.py n6a60.gz 79313/100000 6
for f in angles checkavg masses contraction
do
  python3 -IS "$f.py" n6a60.gz
done
~~~

| Ratio | Exact files | Additional checks |
| --- | --- | --- |
| 13/20 | [Data](n6a65.gz) · [replay](n6a65-exact.log) · [controls](n6a65-audit.log) | [centering and trace substitution](n6a65-check.log) · [angles](n6a65-angles.log) · [weights](n6a65-masses.log) · [contractions](n6a65-contraction.log) |
| 3/5 | [Data](n6a60.gz) · [replay](n6a60-exact.log) · [controls](n6a60-audit.log) | [centering and trace substitution](n6a60-check.log) · [angles](n6a60-angles.log) · [weights](n6a60-masses.log) · [contractions](n6a60-contraction.log) |

## 1. Splitting the smaller eigenvalue

Assume strict loss on every basis assignment. Use six slots with $u_i=3a_i$ and fill unused slots by duplicating an existing contact at zero weight. A zero cost would win by a constant assignment. Put
\[
 Q_i=I-P_i,\quad
 h_i=s_i-\lambda_{\max}(A_i),\quad B_i=A_i-h_i Q_i,\quad
 M=\sum_i u_is_i/9 .
\]
Then $0\le h_i\le s_i/2$, and $B_i\succeq0$ since $h_i$ is the smaller plane eigenvalue. Write $c$ for the bound in (1). Its precise consequence is
\[
                      \sum_i u_i(h_i-(1-c)s_i)\ge0. \tag{2}
\]

Start with the [local tests](../qutrit-three-quarters/Result.md) and [contact count](../qutrit-support-descent/Result.md#counting-proof) with $n=6$. The ordinary signed terms, binary and ternary tests, quartets, conditional kernels, capacity tests and their residual bounds are unchanged. In the triples list, replace each S test $\operatorname{tr}(A_i W)$ by
\[
           \operatorname{tr}(B_i W)+h_i\operatorname{tr}(Q_i W').
\]
Here $W,W'$ are independent positive semidefinite multipliers on the same polynomial generators and with the same nonnegative scalar factors. Each term is nonnegative. The first Gram list is in the usual triples section. The second is the additional list hgram. Both use the same integer elimination check.

The extra scalar coefficient on $h_i$ from this substitution is $\operatorname{tr}(Q_i(W'-W))$. On a word with terminal $I$ it has trace factor 2. On $v_a v_b^*$ the factor is $G_{ba}-G_{bi}G_{ia}$, for $G_{ab}=v_a^*v_b$. Both rules leave scalar overlap monomials as multipliers.

## 2. Conditions with a fixed global sign

Use the first 289 [centred coefficients](../qutrit-three-quarters/Result.md#2-signed-target-on-triples) with the six-label conditional denominators as usual, and a second independent copy tested against $h_iQ_i$ in place of $A_i$. These terms still sum to zero since $h_iQ_i$ also annihilates $P_i$. The second list hz has no target term.

To use (2), put $t_i=h_i-(1-c)s_i$ and $x_{ij}=\operatorname{tr}(P_iP_j)$. Use all nine factors
\[
     g_{ij}=u_i^a u_j^b x_{ij}^k(1-x_{ij})^{2-k},
     \qquad (a,b)\in\{(0,0),(1,0),(1,1)\},\quad k=0,1,2 .
\]
For each factor include a positive multiple of
\[
        g_{ij}\left(u_it_i+u_jt_j+(n-2)u_\ell t_\ell\right)
\]
on ordered distinct triples $i,j,\ell$. Summing first over $\ell$ gives $(n-2)g_{ij}\sum_m u_m t_m\ge0$. This term can have either sign on a single triple. The code checks the multipliers and expands each factor by the binomial theorem.

## 3. Exact residual

The coefficients of $h_i$ are collected in a separate scalar array H. The cost and ternary arrays C,T use the [pooled effect correction](../qutrit-aggregate-bases/Result.md) and [ordinary residual estimate](../qutrit-residual-compression/Result.md). For H, group terms by sorted exponent $e$ and position $i$. Combine each scalar monomial with its conjugate, taking the real part of the expression. Every monomial has modulus at most one. Bound the absolute contribution by the sum of absolute grouped coefficients times the same mass bound as for $s_i$, divided by two since $h_i\le s_i/2$. As in the original calculation divide by the number of sorting permutations and the common integer scale.

For $c=13/20$ the extra charge in units of $M$ is $40447493066679/727859105401667584$. After all charges, the strictly positive difference is
\[
                 \frac{343469587976990850742999320453}{29413013905251825090560000000}.
\]
Thus the corrected nonnegative contributions and positive target cannot sum to zero. This contradicts strict loss. Both files use 5,270 positive blocks including the 504 additional Gram matrices and nine scalar multipliers.

[checkavg.py](checkavg.py) compares the signed terms and all extra multipliers directly to (2) times the sum of their factors using finite-field arithmetic on a rational weighted union of bases. It also checks all 30 choices of marked position and matrix terminal. The theorem uses the full integer proof in [replay.py](replay.py).

## Discovery

**Floating only.** The [joint model](avg.py) missed at [0.55](small.log) at low degree and was positive in a higher-degree [0.60 test](a60.log). The [separate triple and quartet fit](fitavg.py) gave positive estimates at [0.60](n6a60.log) and [0.65](n6a65.log). The signs alone prove no universal bounds. The commands below use the earlier solver folders, NumPy, SciPy and the macOS compilation command. Numerical paths can vary.

~~~sh
export PYTHONPATH="../qutrit-support-descent:../qutrit-conditional-harmonics:../qutrit-aggregate-bases:../qutrit-beyond755:../qutrit-four-kernels:../qutrit-four-minors:../qutrit-independent-labels:../qutrit-four-gram:../qutrit-mean-fields:../qutrit-color-blocks:../qutrit-gram-stream:../qutrit-weight-five:../qutrit-weight-four:../qutrit-three-weights:../qutrit-anchor-lift:../qutrit-anchor-weights:../qutrit-nested-anchor:../qutrit-schur:../qutrit-gram-higher:../qutrit-cost-quadratic:../qutrit-trace-sos:../qutrit-cost-colors:../qutrit-distinct-triples:../qutrit-weighted-triples:../qutrit-projected-sos:../qutrit-tilted-bands"
export DYLIB=../qutrit-anchor-weights/scatter.dylib
cc -O3 -dynamiclib ../qutrit-anchor-weights/scatter.c -o "$DYLIB"
export CONTACTS=6
export PYTHONPATH=../qutrit-six-orbit:$PYTHONPATH
CAP=.55 python avg.py 3 8 6 4
CAP=.60 RAD=2 IT=53 python avg.py 4 10 8 6
for k in 60 65
do
  CAP=.$k IT=60 TOL=1e-7 RAD=2 SAVE=trial$k python fitavg.py 10 8 6
  CAP=.$k RAD=2 python apack.py trial$k.npz trial$k.raw.gz 4 0 .79313 .4 10 8 6
  python3 -IS aexport.py trial$k.raw.gz trial$k.gz
  python3 -IS replay.py trial$k.gz 79313/100000 6 .$k
done
~~~

[Extensions to seven and eight slots](Extensions.md) give the weighted bounds $14/25$ and $51/100$ respectively.
