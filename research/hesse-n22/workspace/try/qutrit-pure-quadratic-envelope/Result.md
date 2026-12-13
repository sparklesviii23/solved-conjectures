# Quadratic pair tests for one pure cost

**Exact negative result.** A repeated draw disproves pointwise positivity of [one particular quadratic function](diagonal.json) at visibility 0.79313. The coefficient list is the adaptive numerical candidate rounded to multiples of $10^{-10}$. A search on 3,099 fresh local geometries missed this failure. The statement concerns the function. It gives no separating qutrit POVM.

## Exact diagonal check

Use the [pair reduction](../qutrit-pure-anchor-envelope/Result.md). In the ordered orthonormal coordinates $(q,h,\eta)$ take $e_0=(q+h)/\sqrt2$. Give the anchor and both ordinary slots the costs
$$
 A_0=\frac{123}{500}e_0e_0^*,\qquad
 A_1=A_2=\frac1{1000}
 \begin{pmatrix}0&0&0\\0&265&150\\0&150&112\end{pmatrix}.
$$
Both ordinary rays are $q$. Thus $x=y=1/2$ and the horizontal inner product is 1. The sum of the three prices is one. The ordinary two-by-two block is positive definite. There are only two distinct cost matrices. Any basis assignment either uses one cost or uses one twice and the other once. Constant assignments give positive shifted cost. The two ordered binary matrices from the pair reduction have positive rational elimination pivots. This proves strict positivity of all local losses, including the assignment that uses each slot once.

The 435 coefficients and the formula for the diagonal restriction are completely specified by [diagonal.json](diagonal.json) and [diagonal.py](diagonal.py). In order, the features are 135 free terms, 192 signed vector or matrix kernels and 108 signed scalar harmonic kernels. On the diagonal the kernels are negatives of squared norms and all the normalized zonal harmonics equal one. The diagonal score is strictly below $-97/10000$. See [exact output](diagonal.log).

~~~sh
python3 -IS diagonal.py
~~~

## Construction and numerical evidence

[features.py](features.py) uses a nine-component vector $X$ consisting of the anchor price and $(a,b,\Re c,\Im c)$ for the two ordinary slots. The test is homogeneous quadratic, so its sign is independent of the local choice of scale. Before averaging, restore the common anchor price of one. Free terms multiply a first-moment identity on one draw by functions of the other draw and its cost. The signed terms subtract inner products of features on the two independent draws. For example the horizontal vector $\bar c\,\eta$ does not depend on the phase of the horizontal complement. The expectation of each subtracted inner product is a squared norm. [audit.py](audit.py) checks identities and signs numerically on four actual frames, using a shorter free radial basis.

* A [small model](short.log) reached zero margin. A [435-feature model](more.log) met its in-sample stopping rule, then missed [2 of 777 fresh local tests](stress.log). The local minimizer uses linear optimization over the pair SDP and line search along feasible segments. It can miss nonconvex minima.
* [Adaptive refitting](updated.log) gave zero observed violations on its final iteration and [0 of 3,099](independent.log) on a fresh Sobol run. Re-examination of repeated labels gave the exact failure above. [export.py](export.py) compares the diagonal restriction with the generic implementation before rounding.
* [lift.py](lift.py) forms a matrix of cost moments and mixed moments with the ternary witness. Level 0 omits a determinant constraint and is unbounded on some rows. [minors.py](minors.py) adds exterior squares of positive matrices and tensor products. The [level 3 fit](cuts.log) reached zero margin. The [level 6 fit](c6.log) is discarded. The loose status filter accepted invalid matrices during numerical errors. The [review](review.log) found 21 with a minimum eigenvalue below $-2\cdot 10^{-6}$. The preliminary level diagnostics [0](l0.log), [1](l1.log), [2](l2.log), [3](l3.log), [4](l4.log), [5](l5.log), [6](l6.log) use that loose filter.
* [bound.py](bound.py) uses the known sum of the traces of the ternary slacks, trace products, mixed exterior squares, geometry-dependent bounds and explicit solver status, normalization and eigenvalue filters. The [7](l7.log), [8](l8.log) and [9](l9.log) diagnostics include tensor products with the ordinary costs. The [new fit](b7.log) met its local stopping rule. A further [fresh run](s7.log) returned one candidate failure among 3,124 retained geometries, about $-0.000206$. No exact status is asserted for that row.

All counts are conditional on rows retained by the floating-point oracles. A rejected or skipped row does not certify infeasibility. No conclusion about a global frame follows from these searches.

## Numerical replay

Use NumPy, SciPy and Clarabel with the adjacent modules. Run the full [search sequence](search.sh) in a separate copy. It overwrites candidate files. To audit the saved data use

~~~sh
export PYTHONPATH=../qutrit-anchor-game:../qutrit-coherent-anchor:../qutrit-six-adaptive-library:../qutrit-pure-anchor-envelope
python audit.py
python minors.py
python review.py
python export.py
python3 -IS diagonal.py
~~~
