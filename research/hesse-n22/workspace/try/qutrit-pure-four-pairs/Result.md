# A uniform column bound fails with a pure cost

**Exact obstruction to a stronger claim.** In a six-slot resolution, four regular contacts can coexist with two contacts sharing the same pure cost $F$ so that every labelled basis has a column with error greater than $71/1000$. Here the error for a regular label $i$ and column $R$ is $\operatorname{tr}((I-P_i)R)$ and for the pure label it is $\operatorname{tr}(FR)$. This rules out a proposed uniform sufficient condition, including at the Hesse visibility. The actual loss uses the directions and traces of the costs. For this same configuration the loss inequality holds even at $217/250$.

## Exact construction

[proof.json](proof.json) starts with four Gaussian integer vectors $w_i$. Set $n_i=w_i^*w_i$, $D=\sum_i |w_{i,3}|^2$, $P_i=w_iw_i^*/n_i$, and $F=e_3e_3^*$. The checker verifies that
$$
 B=I-\sum_i (n_i/D)P_i
$$
annihilates $F$ and is positive definite on its complementary plane. Splitting $B$ spectrally gives two extra slots, both with cost $F$. For every one of the 35 assignment multisets of three columns to these five labels the file provides $t_j\ge0$, a Hermitian $Y$ and real $z_j$ such that
$$
 t_j C_{i_j}-Y-z_j I\succ0,\quad
 \operatorname{tr} Y+\sum_j z_j>(71/1000)\sum_j t_j,\qquad
 C_i=I-P_i,\quad C_5=F .
$$
Here labels in the file start at zero. Pair each inequality with its column and sum, using that the three columns sum to $I$ and have trace one. At least one error is strictly greater than $71/1000$. The smallest normalized bound in the [integer checks](verify.log) is $3554741/50000000$.

## Exact positive result at the same contacts

[mixture.json](mixture.json) gives seven triples of positive matrices. Within a triple each trace is the same positive integer $t$, and the matrices sum to $tI$. The [ternary decomposition argument](../qutrit-pure-cost-exclusion/Result.md#positive-matrix-polynomials-and-basis-losses) realizes the triple as a scaled mixture of labelled bases. Let $M_i$ be the sum of matrices for label $i$ over the seven triples and $d_i=\operatorname{tr}M_i$. [mixture.py](mixture.py) verifies
$$
 (I-P_i)M_i(I-P_i)\prec (11/250)d_i I,\qquad
 \operatorname{tr}(F M_5)<(11/250)d_5.
$$
Pair these inequalities with any positive complementary costs for the regular rays and any nonnegative multiple of $F$ for the last label. The average loss at $V=217/250$ is nonpositive, because $(1-V)/3=11/250$. A constituent assignment has nonpositive loss.

The [same mixture](mixture.log) works at $79313/100000$ throughout a closed operator-norm neighborhood of radius $13/250$ in each of the four contact projectors and the pure cost projector. For each tested projection $Q=I-P_i$ or $Q=F$, the bound reads $\|M_i^{1/2} Q\|/\sqrt{d_i}<21/100$. Replacing $Q$ by $Q'$ increases the left side by at most $\|Q'-Q\|$, and $(21/100+13/250)^2<20687/300000$.

## Replay

Both claims use standard Python with assertions active.

~~~sh
python3 -IS verify.py
python3 -IS mixture.py
~~~

## Floating-point discovery

A [search](edge.log) for large minimum column error produced the initial vectors. [Dual fitting](make.log) and [mixture fitting](fullmix.log) used numerical conic solvers. Numerical accuracy warnings in discovery do not enter either integer proof.

The [controls](ctrl.log) use 259 filtered examples and the Hesse threshold. Each includes binary tests with the pure label. Completing a column fixed at a regular contact (A) left positive estimates in 20 cases. Completing the projected normal in the pure cost kernel (F) left 70. Combining A and F left one. Adding the polar triple (P), or using P with the binary controls alone, left none. The [pair search](pairhunt.log) also found no positive estimate. These searches give no universal conclusion.

For numerical discovery use NumPy, SciPy, CVXPY and Clarabel. Stored sample arrays suffice for the controls. Run the optional regeneration commands in a scratch copy to preserve the original integer files.

~~~sh
export PYTHONPATH=../qutrit-coherent-anchor:../qutrit-six-adaptive-library
python controls.py
python pairhunt.py
python hunt.py edge
python make.py
python mix.py
python fullmix.py
python3 -IS mixture.py
~~~
