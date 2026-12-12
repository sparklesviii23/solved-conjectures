# Qutrit N22 • distinct triples and a sixfold trace gap

The unrestricted lower bound remains **143/200**. The following two exact results address different parts of the dual problem. Neither proves the unrestricted 3/4 target.

* **Exact dual exclusion at 601/800 = 0.75125.** If the sorted complementary cost traces have a sixfold gap anywhere, a labelled basis passes. This holds for arbitrary geometries and weights with at most nine contacts. [Proof](Sixfold.md) · [replay](gap6.log)
* **Exact inequality for a family of triples at 3001/4000 = 0.75025.** A new functional sums to zero over the 84 distinct triples of every nine-contact equal-weight frame. On any triple with one ray orthogonal to the other two, failure of all basis tests implies that the functional is strictly positive. [Replay](flag.log) · [rational multipliers](flag.json)
* **Exact negative result.** At 601/800 the same functional takes a strictly negative value on an explicit losing triple. The triple alone does not resolve the identity. It rules out extrapolation of these coefficients, leaving the sixfold result intact.
* **Floating point.** On a separate 1,500-triple sample plus local optimization, the corresponding fitted functional stayed positive at 0.75025. Arbitrary triples are still unproved. Unequal-weight frames also need a different moment identity or additional bounds.

## Replay

From this directory, the following commands need only Python's standard library. The checkers assert the rational inequalities. The analytical arguments connecting them to measurements are here and in [Sixfold.md](Sixfold.md).

```sh
D="$PWD"
cd "$(mktemp -d)"
python3 -IS "$D/verify_gap6.py"
python3 -IS "$D/verify_flag.py"
```

## The zero-sum test

Let \(P_i\) be nine rank-one qutrit projectors with \(\sum_i P_i=3I\). The complementary costs satisfy \(Y_i\succeq0,\ Y_iP_i=0,\ s_i=\operatorname{tr}Y_i\). At visibility \(v\), a basis wins if its total assigned cost minus \(\alpha=(1-v)/3\) times its assigned trace sum is nonpositive. Labels may repeat. If any cost is zero a constant assignment wins.

For each ordering \((i,j,k)\) of a distinct triple put
\[
 A=P_i,\quad B=P_j,\quad C=P_k,\quad x=\operatorname{tr}(AB),\qquad
 L=C-(3I-A-B)/7.
\]
Write \(\langle M,N\rangle=\operatorname{Re}\operatorname{tr}(MN)\). Form a nine-entry vector in the following order.

1. For \(U=I,B\) in turn, take \(\langle Y_i,U\rangle\langle V,L\rangle\) for \(V=A,B,AB\).
2. Append \(\langle Y_i,V\rangle\) for \(V=L,BL,BAL\).

Concatenate this vector multiplied by \((2x-1)^p\) for \(p=0,1,2\), then append
\(s_i(x-1/4)\) and \(\langle Y_i,B\rangle-3s_i/8\). Dot these 29 numbers with the integer list Z in [flag.py](flag.py) divided by \(10^8\). Sum over the six orders to get \(F_T\) on one triple.

**Identity.** For fixed \(i,j\), summing \(L\) over the seven remaining choices gives zero. For fixed \(i\), the last two entries sum to zero over \(j\ne i\) by completeness and contact. Thus \(\sum_{|T|=3}F_T=0\). If every losing triple had positive \(F_T\), no equal-weight frame could lose on all 84 triples. The exact proof below covers one slice of that implication.

## Flag slice, with exact arithmetic

After a unitary and phases, the rays are the normal \(e_3\) and \((1,\pm u,0)/\sqrt{1+u^2}\) for \(0\le u\le1\). This covers all two-ray angles, including coincident and orthogonal endpoints. The losing inequalities for any fixed assignment are linear in the costs. Average over reflection of the normal and reflection of the second coordinate with a swap of the two plane labels. This preserves the functional, total trace and failure. The resulting normal-label cost is \(\operatorname{diag}(d_0,d_1,0)\). Each plane-label cost has coefficient \(d_2\) on the orthogonal line in the plane and \(d_3\) on the normal. All four coefficients are nonnegative. The trace sum is \(d_0+d_1+2d_2+2d_3\).

Each row of the multiplier file uses nonnegative combinations of necessary inequalities \(G\ge0\), where \(G\) is assigned cost minus the trace offset. The available tests are the following.

* A normal column and a plane basis given by a nonzero integer direction and its perpendicular, with individually chosen labels.
* A ternary measurement. The normal label receives \(\operatorname{diag}(x,y,1-x-y)\). The other two receive plane blocks \(\tfrac12\left(\begin{smallmatrix}1-x&\pm w\\\pm w&1-y\end{smallmatrix}\right)\) and normal entry \((x+y)/2\). The checker requires \(x,y\ge0, x+y\le1, w^2\le(1-x)(1-y)\). The effects are positive, sum to the identity and each has trace one.

For the latter test, every such ternary POVM is a mixture of labelled bases. If all three ranks are at least two, their traceless support perturbations have total real dimension at least nine. The traceless sum constraint has dimension eight, so there is a nonzero two-sided perturbation and the tuple is not extreme. A trace-one rank-one effect is a projector, leaving complementary trace-one effects on a plane, which diagonalize together and mix the two assignments. Compact convexity proves the assertion.

For each of 80 closed intervals the checker forms \((1+u^2)^9(F_T-\sum_j c_jG_j)\) with exact nonnegative rational multipliers. Each of the four coefficients in \(d\) is a polynomial of degree at most 18. Indeed each projector or cost contributes at most one denominator and two numerator degrees, with at most four factors from \((2x-1)^2\), one from the cost, one from \(B\) and three from \(ABL\). The tests use at most one denominator. Exact interpolation at integers reconstructs the polynomials. Every Bernstein coefficient on the indicated interval exceeds \(10^{-5}\). Since \((1+u^2)^9\le512\), the claimed bound is \(F_T>(\sum s_i)/10240000\). The verifier requires complete coverage with strictly increasing endpoints.

**Negative check at 601/800.** For \(u=59/125\) and the four rational costs in [verify_flag.py](verify_flag.py), the checker proves \(F_T/(\sum s_i)<-29/100000\). For three distinct labels it supplies traceless \(Z\) and zero-sum shifts \(h_i\) making each \(Y_i-\alpha s_i I+Z+h_i I\) positive definite. The corrections cancel on a basis. For each assignment with repeated label \(i\) and singleton \(j\) it checks \(Y_j-Y_i+[(1-2\alpha)s_i-\alpha s_j]I\succ0\). A constant label costs \(v s_i>0\) after offsets. These cover every label pattern.

## Numerical search and limitations

Python 3.13.5, NumPy 2.5.5, SciPy 1.18.1, Clarabel 0.11.1. From this directory use an environment with these packages. The first three commands overwrite floating-point checkpoints, so run in a scratch copy to preserve the original files.

```sh
python grid.py 9 250 3 1
python attack.py 9
python exchange.py 9 2 32 1
python regularized.py
```

The [initial degree-three fit](grid9.log) on 630 retained triples [failed a local attack](attack.log). The [degree-two exchange run](exchange9.log) alternated linear programming with semidefinite cost minimization and local angle searches. The semidefinite tests use the same matrix inequalities as the negative check above, with weak inequalities, total trace one, and four real coordinates per cost on its two-dimensional support. The distinct-label condition follows by duality for the ternary measurement problem with unit traces, which has strict primal feasibility at three copies of \(I/3\). The unrestricted local search is over four real parameters for triples up to phases and unitaries.

The [unregularized validation](validation.log) skipped 242 unresolved solver calls among the first 1,500 triples at 0.75. The [replacement run](regularized.log) allows a common nonnegative slack on the matrix inequalities, adding 30 times the slack to the minimized functional, with smaller penalties on solver retries. This is a lower bound in exact arithmetic on the minimum for losing costs because zero slack remains available. It also permits a finite answer when no losing cost exists. All sampled calls returned Solved or AlmostSolved after retries. At 0.75025 the smallest reported value including refinement was about 0.000459. At 0.75125 it fell below -0.001. These are **floating-point diagnostics**. No interval coverage of general triples follows. The numerical fit uses fit9.npy. The exact flag check uses its coefficients rounded to eight decimal places, independently of any solver.

To regenerate trial multipliers use `python fitflag.py` in a scratch copy and then replay the exact checker. The optional negative-witness search `python findbad.py` also requires CVXPY. Neither search is part of the proof.
