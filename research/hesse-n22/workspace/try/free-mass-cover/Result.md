# Unrestricted projective simulation in dimensions three and four

Let \(v_d\) be the supremum of visibilities for which every finite POVM on complex \(d\)-space admits a labeled projective simulation after \(D_v(X)=vX+(1-v)\operatorname{tr}(X)I/d\). This run proves
\[
  141/200\le v_3\le (1+4\cos(\pi/9))/6,
  \qquad 3/5\le v_4\le t_4 .
\]
The fixed flagged-Hesse threshold \(t_4\) lies strictly between 0.78233002283305 and 0.78233002283306. The previous unrestricted lower bounds in this project were 0.67575 and 0.5669, respectively. Neither upper endpoint has been proved universal, and no physical tuple with a strict separating witness below its endpoint has been certified. [Qutrit upper endpoint](../global-door/Sharp-qutrit-isotropic.md) · [Ququart upper endpoint](../Exact-threshold.md)

## Why the lower bounds apply to arbitrary measurements

Suppose a Hermitian witness strictly separates a noisy input from all labeled bases. Take a Helstrom optimum for that witness after depolarization and subtract its optimal common matrix. After positive rescaling, a projective column assigned to label \(i\) has surplus \((1-v)s_i/d-\operatorname{tr}(A_iU)\), where \(U\) is its column projector, \(A_i\succeq0\), and \(s_i=\operatorname{tr} A_i\). Refine the optimum into rays \(P_i\) in the kernels of its costs. A vertex of the feasible weight polytope has at most \(d^2\) positive weights and satisfies \(\sum_i p_iP_i=I/d\). Retaining this subframe preserves strict failure on all available labels. A zero cost already passes. Normalize the remaining costs by \(\sum_i p_i s_i=1\). A nonnegative surplus from any labeled basis contradicts strict separation. Compactness and convex separation then give a simulation for every input, including arbitrary ranks, independent outcome splits, and any finite number of labels. [Contact reduction](../directional-selection/Strict-counterexamples.md)

In dimension three the final bound is **0.705**. Let \(m=\min_i s_i\). A two-column basis on the plane of a sampled pair, with its perpendicular column assigned to a least-trace label, covers \(m\le0.35\). In the middle interval, first condition this strategy on its first proposed label. Its expected perpendicular projector is exactly half the projector onto that label's complement. The seven rational profiles use this identity, together with the alternative of drawing three distinct reports, to certify every \(m\) from 0.35 through 0.55. Three further profiles cover 0.55 through 1. Bernstein inequalities hold on each entire continuous interval. Thus at least one of the projective assignments passes for every physical tuple at 0.705. For nine labels the 165 strict-failure certificates cannot all hold there. [Final qutrit proof](recovery/conditional-pair/Conditional-pair.md) · [Standalone qutrit verifier](recovery/conditional-pair/verify_conditional_pair.pyz) · [Initial 0.70 proof](fixedframe/paircover/Pair-cover.md)

In dimension four the simulator implements a qutrit basis in a three-dimensional subspace, extends it by the perpendicular column, and can choose that column's reported label using the costs. Accounting for that choice together with branches having repeated labels produces an inequality valid on all physical contact tuples at 59/100. A second proof combines optimized ququart strategies with the unrestricted qutrit simulator on the complement of a selected ray. It raises the unrestricted ququart guarantee to 3/5. The two-column construction covers normalized minimum trace through 0.43. Sixteen rational profiles cover the remaining interval, using the overlap with a proposed ray to assign the spare column and allowing a label of least trace to receive the unused probability. [Recursive transfer](ququart/transfer/Transfer.md) · [Transfer verifier](ququart/transfer/verify_transfer.pyz)

For jointly real ququart inputs of arbitrary ranks and report counts, the spare-column verifier gives the stronger guarantee 61/100. [Four-dimensional proof](ququart/Universal-spare.md) · [Standalone ququart verifier](ququart/verify_spare.pyz)

## What the smaller supports settle

Every qutrit input with at most four reported outcomes, including an effect of rank two or higher, passes at 0.7583. For arbitrary numbers of reports the 0.75 target remains open. On the Hesse kernel frame itself a support that handles every complementary cost needs at least six rays at the exact threshold. Exactly 72 of the 84 six-ray subsets work. The costs excluding different five-ray subsets can differ. These exclusions therefore do not assemble into a single failing Hesse witness. For individual triples of an arbitrary frame the polar basis passes every cost whenever \((1+hl)^2\ge\frac{2+v}{3}(h+l)^2\), with \(h,l\) the largest and smallest singular values of the unit-column ray matrix. [Four reported outcomes](ladder/Four-reports.md) · [Support classification and the Gram test](ladder/Ladder.md)

Every qutrit measurement with at most five reported outcomes passes at \(29/40=0.725\), including arbitrary-rank effects. The same bound holds for any number of effects that are simultaneously real in some orthonormal basis. With at most seven reported outcomes the bound is 0.71. For unrestricted complex tuples at 0.71, the remaining cost ranges are \(0.352<m<0.55\) for eight contacts and \(0.352<m<0.625\) for nine. Here \(m\) is the smallest complementary cost trace after normalizing its frame-weighted mean to one. [Cost-ratio proof](ladder/normalized-polar/Cost-ratios.md) · [Standalone supplementary verifier](ladder/normalized-polar/verify_cost_ratios.pyz)

## Limits of the basis-selection rules at higher visibility

At the equal-trace isotropic Hesse contact, retaining the archived conditional measurements with their fixed weights on all distinct triples reaches exactly \(286391707545531/389032572993674\), about 0.736164. Every assignment with only one or two reported labels has fidelity at most two there, so above visibility 1/2 it can only decrease this average. A second obstruction applies to every basis with a column perpendicular to two Hesse rays, regardless of its other columns and reports. For the normal to labels \(i,j\), the fidelity with label \(k\) equals \(\det G_{ijk}/(1-|\langle i,j\rangle|^2)\). The pair overlap squared is 1/4 and every such determinant is 0 or 3/8. Hence the normal column scores at most 1/2. The two other columns score at most \(1+\lambda_{\max}(P_a-P_b)\le1+\sqrt3/2\), also allowing equal labels. Comparing with the required fidelity \(1+2v\) gives \(v\le(1+\sqrt3)/4<0.684\). Neither option reaches 0.75 here. The true Hesse optimum does reach the larger threshold through its independent attaining triples. [Exact fixed-average calculation](recovery/verify.py) · [Hesse triple geometry](ladder/Ladder.md)

At 0.72 an exact rational physical tuple defeats the fixed distinct-triple average and every optimized binary assignment. A rational basis on three distinct labels passes on that cost tuple at 0.9313. A second physical tuple defeats all convex mixtures of the arithmetic and determinant-weighted averages at 0.75, alongside every constant and binary assignment. A rational basis passes on it at 0.9374. Direct primal certificates simulate the two exact physical input POVMs at 0.8448 and 0.8390 respectively. [Fixed triple weights](fixedframe/gram/Gram-ceiling.md) · [Direct input certificates](fixedframe/Fixed-frame.md)

On Hesse itself the ten-coefficient family has a certified ceiling below 0.77 even with freely chosen triple masses and output-slot relabeling. A separate nine-label, full-spark, irreducible frame with complementary costs defeats the genuine polar basis of each of its 84 triples at 0.793, including all ways of assigning their columns and all binary fallbacks. A tilted basis passes for its saved costs at 0.8016. A separate primal certificate simulates this entire nine-effect measurement at 0.7984. This excludes a proof at the benchmark that only varies the triple and its labels while fixing its basis to that polar. [True polar obstruction and exact example](fixedframe/polar/True-polar.md)

In the direct search against all assignments, an apparent negative slack near Hesse also disappears when an exact basis is checked. A genuine disproof requires a single physical tuple on which every assignment fails strictly. The remaining proof problem in dimension three is to choose distinct-triple strategies and their weights adaptively enough to cover every physical tuple through the exact Hesse benchmark, or find such a separator. The dimension-four contact problem additionally requires a certified bound on actual four-column bases for a disproof. [Restricted-family counterexample](fixedframe/gram/Gram-ceiling.md) · [Full-frame checks](fixedframe/Fixed-frame.md)

## The unrestricted qutrit test that remains

For a physical list of at most nine kernels, take all three-slot multisets \(S\), including repeated labels. Allow an independent mass \(w_S\ge0\) and three positive matrices \(X_{S,r}\) for each multiset. Require
\[
 \sum_Sw_S=1,\qquad \sum_{r=1}^3 X_{S,r}=w_S I,\qquad \operatorname{tr} X_{S,r}=w_S .
\]
If \(F_i=\sum_{S,r:S_r=i}X_{S,r}\), the frame passes every complementary cost when
\[
 (I-P_i)F_i(I-P_i)\preceq\frac{1-v}{3}\operatorname{tr}(F_i)(I-P_i)\quad\text{for all }i .
\]
For positive \(w_S\) each branch is an actual projective mixture by the qutrit unit-trace theorem. Convex separation gives the converse for the family of complementary costs on this frame. A proof that this feasible set is nonempty for every physical frame at the Hesse threshold would close the qutrit conjecture. The new nine-ray example pinpoints the freedom a proof must retain. Fixing a polar basis per triple can eliminate feasible projective strategies even when it includes every distinct triple. The alternative disproof would certify strict failure of every labeled assignment on the same physical costs.

## Replay

Run the following command in this directory, or give Python the absolute archive path from any empty working directory.

```sh
python3 -IS verify_free_mass_cover.pyz
```

The archive includes the rational data and checkers for the bounds, support obstructions and explicit passing bases. It requires the Python standard library. The finite computations prove the inequalities in the linked arguments. The analytic contact reduction and reconstruction of the simulated basis mixtures are given in the notes. [Combined verifier](verify_free_mass_cover.pyz) · [Replay transcript](replay.txt)
