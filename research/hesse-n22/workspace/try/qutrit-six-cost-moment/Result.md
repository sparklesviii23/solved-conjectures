# Six-contact basis inequality from a weighted cost moment

**Exact restricted theorem.** Suppose $P_i$ are six rank-one projections on $\mathbb C^3$, $\sum a_i P_i=I$ with $a_i\ge0$, and $A_i\succeq 0$ with $A_iP_i=0$. Write $s_i=\operatorname{tr} A_i$. If
$$
 \sum_i a_i^2s_i\ \ge\ \frac{11}{20}\sum_i a_i s_i ,
$$
then some orthonormal basis of projectors $R_b$ with labels $i(b)$ satisfies
$$
 \sum_{b=1}^3 \operatorname{tr}(A_{i(b)}R_b)
 \le\frac{20687}{300000}\sum_{b=1}^3 s_{i(b)}.
$$

This reaches $V=79313/100000>v_H$ and allows arbitrary cost biases on the planes. There is no separate trace range assumption. In particular with equal traces it suffices to have $\sum a_i^2\ge33/20$. The [earlier bound](../qutrit-six-weight-moment/Result.md) at $\sum a_i^2\ge9/4$ still applies regardless of the trace distribution. Together with the [central weight window](../qutrit-six-weight-window/Result.md), every hypothetical strict six-contact obstruction at $v_H$ must violate the displayed hypothesis, require some $a_i$ outside $[2/5,3/5]$, and have $189/125<\sum a_i^2<9/4$.

## Exact replay

Use standard Python 3.10+ without optimization. [replay.py](replay.py) and [q165.gz](q165.gz) suffice. The second file [hi18.gz](hi18.gz) proves a more restrictive condition with a smaller certificate. Remaining commands are audits.

~~~sh
python3 -IS replay.py q165.gz 79313/100000 6 1.65 3
python3 -IS replay.py hi18.gz 79313/100000 6 1.8 3
for n in q165 hi18; do
  python3 -IS direct.py "$n.gz"
  python3 -IS audit.py "$n.gz" 79313/100000 6
  python3 -IS contraction.py "$n.gz"
  python3 -IS masses.py "$n.gz"
done
~~~

See [main replay](q165-exact.log), [small replay](hi18-exact.log), [direct calculation](q165-direct.log), [negative controls](q165-audit.log), [quartet contractions](q165-contract.log) and [mass grid](q165-masses.log).

## Proof

Use the [signed tests](../qutrit-three-quarters/Result.md), [pooled T corrections](../qutrit-aggregate-bases/Result.md) and [six-slot count](../qutrit-support-descent/Result.md#counting-proof) with $u_i=3a_i$. Assume strict loss on every assignment, allowing repetition. Thus $s_i>0$ and $s_i\le R s_j$ for $R=3/(1-V)-2$. Set
$$
 W=\sum_i u_i s_i,\qquad M=W/9,\qquad J=\frac{\sum_i u_i^2s_i}{W}.
$$
Then $W>0$, $J\le3$ and the hypothesis is precisely $J\ge33/20$.

For ordered triples of distinct labels $i,j,k$, abbreviate $u=u_i,v=u_j,w=u_k,x=\operatorname{tr}(P_iP_j)$. Use the following new tests with $L=33/20$.
$$
 u^a v^b x^c(1-x)^d
 \left[ u(u-L)s_i+v(v-L)s_j+4w(w-L)s_k\right] .
$$
For each of the 20 choices $a,b\in\{0,1\}$, $c,d\ge0$ integers with $c+d=4$, sum over the four completions $k$. The bracket sums to $4W(J-L)$. The multiplier does not depend on $k$ and is nonnegative. Thus every new test is nonnegative **after summation**. The checker expands each power of $1-x$ by the binomial theorem and uses the signed coefficient of the appropriate marked trace before sorting exponents. The rational [independent calculation](direct.py) compares evaluation after sorting with a direct sum over pairs on two distinct frames and anisotropic costs.

The usual signed terms sum to $30\delta M$. There are 1,519 positive definite Gram matrices in the larger certificate plus the 20 positive scalar coefficients. The other tests and error charges are exactly those of the cited counting proof at $n=6$. The inequality $30\delta\le D_3+D_4$ implied by strict loss contradicts
$$
 30\delta-D_3-D_4
 =\frac{155608453282280491267703278239}{23530411124201460072448000000}>0 .
$$
The second file uses $L=9/5$ and 1,494 Gram matrices. It proves the same statement with $3/5$ in place of $11/20$ in the hypothesis.

## Floating-point discovery

Use NumPy and SciPy on macOS with the same sibling sources. The positive estimates are accompanied by numerical residuals. All positive definiteness checks for the theorem are repeated over integers.

~~~sh
export PYTHONPATH="../qutrit-support-descent:../qutrit-conditional-harmonics:../qutrit-aggregate-bases:../qutrit-beyond755:../qutrit-four-kernels:../qutrit-four-minors:../qutrit-independent-labels:../qutrit-four-gram:../qutrit-mean-fields:../qutrit-color-blocks:../qutrit-gram-stream:../qutrit-weight-five:../qutrit-weight-four:../qutrit-three-weights:../qutrit-anchor-lift:../qutrit-anchor-weights:../qutrit-nested-anchor:../qutrit-schur:../qutrit-gram-higher:../qutrit-cost-quadratic:../qutrit-trace-sos:../qutrit-cost-colors:../qutrit-distinct-triples:../qutrit-weighted-triples:../qutrit-projected-sos:../qutrit-tilted-bands"
export DYLIB=../qutrit-anchor-weights/scatter.dylib
cc -O3 -dynamiclib ../qutrit-anchor-weights/scatter.c -o "$DYLIB"
export CONTACTS=6
LO=1.65 HI=3 SAVE=q165 IT=48 TOL=2e-8 python cost.py .79313 4 8 6 4
LO=1.65 HI=3 python pack.py q165.npz q165.gz 79313/100000 4 8 6 4
LO=1.8 HI=3 SAVE=hi18 IT=48 TOL=2e-8 python cost.py .79313 3 8 6 4
LO=1.8 HI=3 python pack.py hi18.npz hi18.gz 79313/100000 3 8 6 4
~~~

See [larger search](q165.log), [export](q165-pack.log), [smaller search](hi18.log) and [export](hi18-pack.log). To replay the other scans use

~~~sh
export IT=48 TOL=2e-8
LO=1.65 SAVE=hi165 python cost.py .79313 3 8 6 4
HI=1.5 SAVE=lo15 python cost.py .79313 3 8 6 4
HI=1.35 SAVE=lo135 python cost.py .79313 3 8 6 4
HI=1.25 SAVE=lo125 python cost.py .79313 3 8 6 4
LO=1.49 HI=1.51 SAVE=event python cost.py .79313 3 8 6 4
for i in 11 14 15 16 18; do
  LO="$i/10" FIX=1 RAD=3 SAVE="j$i" python cost.py .79313 3 8 6 4
done
LO=1.5 SAVE=big15 python cost.py .79313 3 10 8 6
LO=1.6 SAVE=big16 python cost.py .79313 3 10 8 6
LO=1.5 SAVE=q15 python cost.py .79313 4 8 6 4
HI=1.15 SAVE=qlow python cost.py .79313 4 8 6 4
LO=1.5 ANG=1 SAVE=full15 python cost.py .79313 4 12 10 6
~~~

The smaller search at [1.65](hi165.log), lower tails at [1.5](lo15.log), [1.35](lo135.log), [1.25](lo125.log), [1.15](qlow.log), and a [narrow middle band](event.log) were unsuccessful. Fixed-value runs replace the Bernstein factors by signed powers of $2x-1$ and assume exact equality $J=L$. [1.1](j11.log), [1.4](j14.log), [1.5](j15.log) and [1.6](j16.log) failed while [1.8](j18.log) gave a numerical candidate. The remaining searches at [1.5](big15.log), [1.6](big16.log), [1.5 with quartets](q15.log) and [1.5 with a larger cone](full15.log) gave no certificate. These numerical negatives are specific to the tested families.
