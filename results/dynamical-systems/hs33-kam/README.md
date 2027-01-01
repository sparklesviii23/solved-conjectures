# 567 · Hristov–Hristova–Tanikawa - KAM stability of the figure-eight satellite HS.33

**Status** · Proved by validated integration and the elliptic KAM criterion

[Paper (PDF)](paper.pdf) · [LaTeX source](paper.tex) · [Initial data](rows.json) · [Return jet](jet33.json) · [Independent check](verify.py) · [Lean](Proof.lean) · [Verification log](verification.txt)

Consider the planar Newtonian problem with three unit masses, gravitational constant one, zero total momentum and zero angular momentum. Fix the energy $H_0=3(v_x^2+v_y^2)-5/2$ using the [catalogue decimals](rows.json). After reduction by translations and rotations, the periodic orbit identified by row 33 has a KAM-stable fixed point on its four-dimensional energy section. In every neighbourhood of that point, invariant two-tori have positive aggregate four-dimensional measure. The labelled orbit closes in the unreduced centre-of-mass frame. The statement concerns this energy and makes no claim of Lyapunov stability.

## Prior data

Hristov, Hristova and Tanikawa, [§4, p. 5](https://arxiv.org/pdf/2510.22802v1#page=5), write “Checking of the twist condition remains for future work.” The data in [row 33](https://db2.fmi.uni-sofia.bg/3bodystab971/ics_971_100_num.txt) have $v_x\simeq0.489030381118$, $v_y\simeq0.516341079380$, $T\simeq161.1912973763$ and $T^*\simeq157.0321662553$. [Lee’s calculation](https://github.com/cosmooslee/three-body-hht6-kam/blob/b967d7f939f7688c15105b6f77873e26a5f787dc/batch_results/HHT_row033.json#L112-L157) verified existence, simple ellipticity and order-four nonresonance. The twist determinant enclosure included zero.

## Return map

Write the two relative positions in a rotating frame as $(a,0)$ and $(b,c)$. At $c=0$ with $a>b>0$ and positive transverse momentum, the fixed-energy section has canonical coordinates $z=(a,b,l,m)$. Let $P$ denote the return to the 102nd subsequent zero of $c$. The trajectory has [syzygy word](https://db2.fmi.uni-sofia.bg/3bodystab971/syzygies971.txt) $(213)^{34}$. A time reversal exchanging the two outer labels induces $(a,b,l,m)\mapsto(a,a-b,-l-m,m)$ on the section. Uniqueness forces the fixed point to be symmetric. Reversibility at the two half-period endpoints gives exact closure before reduction.

The [planner](plan.py) proposes dyadic time steps. The [builder](build.py) validates a third-order spatial jet on each step by bounding the analytic time remainder and applying Cauchy estimates. [Composition](compose.py) propagates the jet and a neighbourhood of the section point. [Crossing checks](check_events.py) exclude every shorter labelled period. With $F=P-\mathrm{id}$, a box $X$ centred at $z_0$ and a fixed preconditioner $C$, the computation checks

$$
E=I-CDF(X),\qquad \|E\|_\infty<10^{-28},\qquad
z_0-CF(z_0)+E(X-z_0)\subset\operatorname{int}X.
$$

| Quantity | Certified bound |
|---|---:|
| Fixed time steps | 5,917 |
| Minimum pair distance over the fixed steps | $>0.52$ |
| Displacement divided by box radius | $<10^{-4}$ |
| Maximum absolute error in $v_x,v_y,T,T^*$ | $<10^{-45}$ |
| Larger trace root | $[1.999843111122,1.999843111126]$ |
| Smaller trace root | $[-1.674017867458,-1.674017867454]$ |
| Minimum angle gap through order four, in cycles | $>0.00199$ |
| Twist determinant, all three calculations | $[-30053185.09560,-30053185.09554]$ |

## Exactness and verification

For a multiplier $\lambda$, the trace root is $\lambda+\lambda^{-1}$. The distinct roots in $(-2,2)$ certify simple ellipticity. [Monomial substitution](kam/normalform_arb.py) and [polarized tensors](polar.py) bound the determinant of the cubic Birkhoff twist matrix using Arb. The [independent verifier](verify.py) uses only standard-library integer arithmetic on intervals with endpoints in $2^{-320}\mathbb Z$. It computes cofactor eigenvectors and works in their basis. Its determinant lies between $-30053185.09558$ and $-30053185.09555$. The three calculations share the same validated return jet. The paper derives the canonical reduction, analytic error estimates and application of [Shang’s KAM theorem](https://doi.org/10.1023/A:1009068425415).

The [Lean proof](Proof.lean) verifies that $|1993513k+407848903l-10^9m|>1990004$ for all integers $k,l,m$ with $1\le |k|+|l|\le4$. It also establishes the resulting gap for arbitrary rational rotation numbers in the two certified intervals. The written triangle inequality gives the same implication for real angles.

Run [bash verify.sh](verify.sh) with Elan and a Python environment containing [python-flint 0.9.0](requirements.txt). The full replay regenerates the jet from the catalogue row, checks the regenerated and supplied data, exercises two [control examples](test_polar.py), then compiles Lean. The default worker count is four. The tested interpreter was CPython 3.14.7.

~~~sh
envdir=$(mktemp -d)
python3.14 -m venv "$envdir"
"$envdir/bin/python" -m pip install -r requirements.txt
PYTHON="$envdir/bin/python" THREADS=4 bash verify.sh
~~~

For a short conditional check of the stored jet, run `python3 -I verify.py jet33.json`. This skips integration.

## Attribution

The [kam](kam) modules, [planner](plan.py), [builder](build.py), [composition](compose.py) and [event checks](check_events.py) adapt Dongkeun Lee’s [MIT-licensed implementation](https://doi.org/10.5281/zenodo.25646172). Changes concern local tolerance, step selection, precision, the section box, crossing counts and consistency tests. The reduction and validation arguments adapt [Lee’s audit](https://github.com/cosmooslee/three-body-hht6-kam/blob/b967d7f939f7688c15105b6f77873e26a5f787dc/AUDIT.md) under [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). See [LICENSE.lee](LICENSE.lee).
