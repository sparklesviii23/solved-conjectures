# Large second weight moment on six qutrit contacts

**Exact restricted theorem.** Suppose $P_i$ are six rank-one projections, $\sum_i a_iP_i=I$ with $a_i\ge0$, and $B=\sum_i a_i^2\ge9/4$. For arbitrary positive semidefinite $A_i$ with $A_iP_i=0$, a labelled orthonormal basis of projectors $R_b$ exists with

$$
 \sum_{b=1}^3 \operatorname{tr}(A_{i(b)} R_b)
 \le\frac{20687}{300000}\sum_{b=1}^3\operatorname{tr}A_{i(b)} .
$$

This gives the contact inequality at $V=79313/100000>v_H$. The strict algebraic comparison is in the [central weight proof](../qutrit-six-weight-window/Result.md). Repeated labels are allowed.

In particular, at the exact Hesse threshold a strict six-contact obstruction would need
$$
 189/125 < B < 9/4
 \quad\text{and}\quad
 \max_i |a_i-1/2|>1/10.
$$
Indeed $B-3/2=\sum_i(a_i-1/2)^2\ge(6/5)(a_j-1/2)^2$ for every $j$ by Cauchy–Schwarz on the other five deviations. The central weight proof excludes all $a_i$ within $1/10$ of $1/2$. Six-contact cases in the remaining region are open.

## Exact replay

The proof needs [replay.py](replay.py), [tail.gz](tail.gz) and Python 3.10+ without optimization. Only the standard library is used. The four additional commands test the implementation.

~~~sh
python3 -IS replay.py tail.gz 79313/100000 6 2.25 3
python3 -IS direct.py tail.gz
python3 -IS audit.py tail.gz 79313/100000 6
python3 -IS contraction.py tail.gz
python3 -IS masses.py tail.gz
~~~

See [exact log](tail-exact.log), [ordered sum](tail-direct.log), [negative controls](tail-audit.log), [contractions](tail-contract.log) and [mass tests](tail-masses.log).

## Proof

Use $n=6$, $u_i=3a_i$, $B=\sum_i u_i^2/9$, $M=\sum_i u_i s_i/9$, $s_i=\operatorname{tr}A_i$, $\alpha=(1-V)/3$. Then $0\le u_i\le3$ and $\sum u_i=9$. Assume every basis assignment gives strictly positive loss. Apply the [signed moment and Gram tests](../qutrit-three-quarters/Result.md), [pooled T corrections](../qutrit-aggregate-bases/Result.md) and [contact counting argument](../qutrit-support-descent/Result.md#counting-proof) with these parameters. The 290 ordinary signed coefficients give a target of $30\delta M$. There are 1,176 ordinary triple, 267 quartet and 51 pair kernel blocks, with no harmonic blocks. The only new terms used in this file are 52 positive scalars.

For distinct $i,j,k$, put $u=u_i,v=u_j,w=u_k,x=\operatorname{tr}(P_iP_j),y=\operatorname{tr}(A_iP_j)$. Use any product
$$
 F_{ij}=u^a v^b x^c(1-x)^d K_{ij},
 \qquad K_{ij}\in\{s_i,\ y,\ (1-x)s_i-y\}
$$
with nonnegative integer powers. Each $F_{ij}\ge0$. For the last option, compress $P_j$ to the orthogonal complement of $P_i$. Its norm is $1-x$ and $A_i$ is supported on that plane.

For a lower endpoint $L$ form the ordered triple term
$$
 F_{ij}\big[u^2+v^2+(n-2)w^2-9L\big].
$$
After summing over the $n-2$ completions it is $9(n-2)(B-L)F_{ij}$. Thus the complete sum is nonnegative when $B\ge L$. The sign can be reversed for an upper endpoint. The code **bands** expands these products in ordinary overlap and weight powers and multiplies them by positive stored integers divided by the common scale. This data file uses $L=9/4$ only. The optional omitted-square terms in the checker are absent. They use Jensen's inequality or $u_i^2\le3u_i$ on omitted slots.

The [independent calculation](direct.py) checks the total after sorting and relabelling against the direct pair sum on rational frames with $B=75/32$ and $339/128$. Each pair occurs four times. An initial diagnostic omitted that count on the direct pair side. Restoring it gives exact agreement. The certificate and its checker were unchanged by this diagnostic fix.

All other contributions and charges are as in the contact counting proof. Under strict loss the nonnegative additions imply $30\delta\le D_3+D_4$. Subtracting these charges gives instead
$$
 \frac{295339807745891128801800130341}{58826027810503650181120000000}>0 .
$$
This proves the claim. Omitting the pair kernels makes this particular replay fail.

## Numerical discovery

The following macOS commands use NumPy and SciPy and sibling source files. A nonpositive estimate does not imply a counterexample. A positive estimate needs exact replay.

~~~sh
export PYTHONPATH="../qutrit-support-descent:../qutrit-conditional-harmonics:../qutrit-aggregate-bases:../qutrit-beyond755:../qutrit-four-kernels:../qutrit-four-minors:../qutrit-independent-labels:../qutrit-four-gram:../qutrit-mean-fields:../qutrit-color-blocks:../qutrit-gram-stream:../qutrit-weight-five:../qutrit-weight-four:../qutrit-three-weights:../qutrit-anchor-lift:../qutrit-anchor-weights:../qutrit-nested-anchor:../qutrit-schur:../qutrit-gram-higher:../qutrit-cost-quadratic:../qutrit-trace-sos:../qutrit-cost-colors:../qutrit-distinct-triples:../qutrit-weighted-triples:../qutrit-projected-sos:../qutrit-tilted-bands"
export DYLIB=../qutrit-anchor-weights/scatter.dylib
cc -O3 -dynamiclib ../qutrit-anchor-weights/scatter.c -o "$DYLIB"
export CONTACTS=6
LO=2.25 HI=3 SAVE=tail IT=46 TOL=2e-8 python bands.py .79313 3 8 6 4
LO=2.25 HI=3 python pack.py tail.npz tail.gz 79313/100000 3 8 6 4
~~~

The [tail search](tail.log) lost numerical positive definiteness late in the solve. The [export](tail-pack.log) used an earlier candidate, projected the matrices to the positive cone and added a diagonal rounding allowance. Positive definiteness and the final bound were checked again over the integers. The following searches did not yield candidates.

~~~sh
LO=2.1 HI=3 SAVE=push IT=46 TOL=2e-8 python bands.py .79313 3 8 6 4
LO=1.5 HI=1.53 SAVE=center IT=46 TOL=2e-8 python bands.py .79313 3 8 6 4
LO=1.85 HI=2.25 SAVE=inter IT=46 TOL=2e-8 python bands.py .79313 3 8 6 4
LO=2 HI=3 SAVE=tail2 IT=48 TOL=2e-8 python bands.py .79313 3 10 8 6
LO=1.8 HI=3 SAVE=tail18 IT=48 TOL=2e-8 python bands.py .79313 3 10 8 6
LO=1.5 HI=1.53 SAVE=center2 IT=48 TOL=2e-8 python bands.py .79313 3 10 8 6
LO=2 HI=3 SAVE=quad2 IT=47 TOL=2e-8 python bands.py .79313 4 8 6 4
~~~

Logs for [push](push.log), [center](center.log), [inter](inter.log), [tail2](tail2.log), [tail18](tail18.log), [center2](center2.log) and [quad2](quad2.log) record the residuals.
