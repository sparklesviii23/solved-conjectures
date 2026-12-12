# Nine qutrit contacts at the Hesse target with a lower bound on the design defect

**Exact computer-assisted result.** Let at most nine rank-one qutrit projectors resolve $\sum_i p_iP_i=I/3$ with nonnegative $p_i$. Put
\[
 \nu=\sum_{i,j}p_i p_j\operatorname{tr}(P_iP_j)^2-1/6,\qquad
 A_i\succeq 0,\quad A_iP_i=0,\quad s_i=\operatorname{tr}A_i .
\]
There is a labelled orthonormal basis with
\[
       \sum_b\operatorname{tr}(A_{i_b}R_b)
             \le\frac{20687}{300000}\sum_b s_{i_b}
\]
under either condition below.

* $\nu\ge53/500=0.106$, with arbitrary costs.
* $\nu\ge1351/50000=0.02702$, with $\lambda_{\max}(A_i)\le(13/25)s_i$ at every positive weight.

Repeated labels are allowed. The visibility $V=79313/100000$ strictly exceeds $v_H=(1+4\cos(\pi/9))/6$. The inequality concerns possible separating contacts. It does not resolve the intervening range down to the [local theorem](../qutrit-sic-alignment/Result.md). A [separate analytic argument](../qutrit-determinant-columns/Result.md) covers any finite number of slots at a slightly higher unrestricted-cost cutoff.

## Proof

Use the [contact reduction and labelled tests](../qutrit-three-quarters/Result.md), [pooled assignments](../qutrit-aggregate-bases/Result.md), [conditional harmonics](../qutrit-conditional-harmonics/Result.md) and [residual estimates](../qutrit-residual-compression/Result.md). Delete zero-weight slots and extend to nine by copying a positive contact at zero additional weight. Under strict loss all traces are positive and $s_i/s_j\le R=3/(1-V)-2$. Set $u_i=9p_i$ and $M=\sum u_i s_i/9$. The proof uses two extra ingredients.

1. With $c$ the cap on $\lambda_{\max}(A_i)/s_i$, the [substitution in the ordinary three-slot positivity blocks](../qutrit-six-spectral-cap/Result.md) tests $c s_i(I-P_i)-A_i\succeq0$. The choice $c=1$ is automatic, since $A_i$ is supported on the complementary plane. All other tests keep the original costs.
2. Use the [design moment identity](../qutrit-design-bands/Result.md) with sign $+1$ and threshold $a$ from the file. At fixed $i$, summing
\[
 u_j u_k(x_{jk}^2-1)+\tfrac27u_i u_j(x_{ij}^2-1)+\tfrac{81}{56}(5/6-a),
 \qquad x_{ij}=\operatorname{tr}(P_iP_j)
\]
over ordered $j,k$ different from each other and from $i$ gives $81(\nu-a)$. Thus the three extra positive blocks give the term
\[
 729 M(\nu-a)\bar\phi,\qquad
 \bar\phi=\frac{\sum s_i\phi(u_i)}{9M},\quad
 L\phi(u)=g+2xu+yu^2+j u+k u(3-u).
\]
Here $L$ is the certificate scale, the two-by-two matrix with diagonal $g,y$ and off-diagonal $x$ is positive definite, and $j,k>0$. This term is nonnegative when $\nu\ge a$.

[replay.py](replay.py) checks 4,757 ordinary positive Gram blocks and all three defect blocks by integer elimination, and subtracts both residual charges from the target. Write $N$ for the remaining margin in units of $M$. The zero identities contradict strict loss when $N>0$ and $\nu\ge a$.

For the additional range let $m_r=\sum s_i u_i^r/(9M)$. Then $m_1=1$, $m_0\le(3+6R)/9$ by summing $(3-u_i)s_i\le(3-u_i)RM$, and $m_2\le3$ because $u_i\le3$. We also have $m_2\ge b=33/50$. Indeed $z_i=s_i/\min s_i$ satisfies $z_i+R/z_i\le R+1$. Summing and applying AM-GM gives $(\sum s_i)(\sum 1/s_i)\le81(R+1)^2/(4R)$. Cauchy and $(1-b/2)^2>(b/2)^2(R+1)^2/(4R)$ give
\[
 \sum s_i(u_i-b/2)^2\ \ge\ 81(1-b/2)^2/\sum (1/s_i)
                 > (b/2)^2\sum s_i ,
\]
which expands to the claimed bound. Hence
\[
 \bar\phi\le U=
 \big[g(3+6R)/9+2x+j+3k+\max\{b(y-k),3(y-k)\}\big]/L.
\]
For each lower cutoff $a_0<a$, [extend.py](extend.py) verifies $N>729(a-a_0)U>0$ from scratch. This allows for the negative contribution of the defect term throughout $\nu\ge a_0$.

| Certificate | $c$ | $a$ | $a_0$ | Rational logs |
|---|---|---|---|---|
| [free11](free11.gz) | 1 | 0.11 | 0.106 | [Original](free11-exact.log) · [Extension](free11-extend.log) |
| [far52](far52.gz) | 13/25 | 0.03 | 0.02702 | [Original](far52-exact.log) · [Extension](far52-extend.log) |
| [free13 control](free13.gz) | 1 | 0.13 | 0.1152 | [Original](free13-exact.log) · [Extension](free13-extend.log) |

## Verification

Run the following in Bash with Python 3.10+ and its standard library. The extension verifier calls the original proof verifier. The final loop includes additional rejection, contraction, coefficient and mass tests.

~~~sh
set -e
for row in 'far52 13/25 .03 .02702' 'free11 1 .11 .106' 'free13 1 .13 .1152'
do
  set -- $row
  python3 -IS replay.py "$1.gz" 79313/100000 9 "$2" "$3"
  python3 -IS extend.py "$1.gz" "$2" "$3" "$4"
done
for f in far52 free11 free13
do
  python3 -IS audit.py "$f.gz" 79313/100000 9
  for g in angles verifycap masses contraction
  do
    python3 -IS "$g.py" "$f.gz"
  done
done
~~~

## Numerical discovery

**Floating only.** [The combined search](outer.py) obtained positive estimates at [0.03 with cap 0.52](far52.log) and [0.13](free13.log) and [0.11](free11.log) with cap one. Trials with cap one at [0.09](free09.log) and [0.102](free102.log) gave no positive certificate. The misses give no counterexamples or infeasibility result. Use the numerical sibling folders and NumPy and SciPy in a copy of the workspace. The compilation command is for macOS.

~~~sh
export PYTHONPATH="../qutrit-support-descent:../qutrit-conditional-harmonics:../qutrit-aggregate-bases:../qutrit-beyond755:../qutrit-four-kernels:../qutrit-four-minors:../qutrit-independent-labels:../qutrit-four-gram:../qutrit-mean-fields:../qutrit-color-blocks:../qutrit-gram-stream:../qutrit-weight-five:../qutrit-weight-four:../qutrit-three-weights:../qutrit-anchor-lift:../qutrit-anchor-weights:../qutrit-nested-anchor:../qutrit-schur:../qutrit-gram-higher:../qutrit-cost-quadratic:../qutrit-trace-sos:../qutrit-cost-colors:../qutrit-distinct-triples:../qutrit-weighted-triples:../qutrit-projected-sos:../qutrit-tilted-bands"
export DYLIB=../qutrit-anchor-weights/scatter.dylib
cc -O3 -dynamiclib ../qutrit-anchor-weights/scatter.c -o "$DYLIB"
export CONTACTS=6
export PYTHONPATH=../qutrit-six-orbit:$PYTHONPATH
export PYTHONPATH=../qutrit-six-spectral-cap:../qutrit-design-bands:$PYTHONPATH
export CONTACTS=9
for row in 'far52 .52 .03' 'free13 1 .13' 'free11 1 .11' 'free09 1 .09' 'free102 1 .102'
do
  set -- $row
  export CAP=$2 NU=$3
  IT=56 TOL=1e-7 SAVE=$1 python outer.py 10 8 6
  case "$1" in free09|free102) continue ;; esac
  DIR=1 python pack.py "$1.npz" "$1.raw.gz" 4 0 .79313 .4 10 8 6
  python3 -IS export.py "$1.raw.gz" "$1.gz"
done
~~~
