# Geometric-cut replay

**G1 cleared 3/4 by 0.015594 on the sampled complement. The proposed near-line implication for the archived pinching gate is false.** The exact witness below explains why proving G1 on that complement alone would still leave a gap.

## Numerical sweep

The rerun used the original RNG seeds. It reproduces 353 evaluations, including the same starts and overlapping cut sets. The local and Quadrillion CPU runs each completed all eight sizes. Counts are evaluations, and the values are the lowest observed visibilities. Fixed-frame F1, G1 and Core-4 use Clarabel. CAY uses local maximization over physical costs, so a stronger adversary may lower its reported visibility.

| Status | Geometric cut | Eligible | F1 | G1 | CAY | Core-4 |
|---|---:|---:|---:|---:|---:|---:|
| float | 0 | 353 | 0.632151 | 0.744643 | 0.724745 | 0.767423 |
| float | 43253/1586506 | 285 | 0.632151 | 0.765594 | 0.751947 | 0.777339 |
| float | 0.05 | 187 | 0.632151 | 0.773963 | 0.764123 | 0.783967 |
| float | 0.08 | 95 | 0.632197 | 0.782771 | 0.766123 | 0.787694 |

The table uses the local replay. Quadrillion gave CAY 0.766130 at 0.08. All four target-cut minima agree to six decimals. Frame proposals perturb whitened complex matrices, bisect the feasible side of each cut, and revisit incumbents. Two spectral estimates give sufficient conditions for admission. Writing A for the weighted covariance of the traceless projectors, the lower bound on min J is max(0, 1−λmax(M2), 2(1−λmax(A))/3). The last term uses the squared Hilbert–Schmidt norm 2/3 of a traceless pure projector. Multistart axis search gives the upper estimate. Frames whose true defect meets the cut can be omitted by this screening.

| Status | Target-cut rule | n, zero-based record | min weight | Bracket on min J | Largest single weighted cost share |
|---|---|---|---:|---|---:|
| float | F1 | 10, 33 | 0.056264 | [0.078357, 0.078520] | 1.000000 |
| float | G1 | 9, 11 | 0.058860 | [0.027265, 0.027393] | 0.171443 |
| float | CAY | 9, 29 | 0.057575 | [0.027288, 0.027385] | 0.175414 |
| float | Core-4 | 6, 11 | 0.141307 | [0.027265, 0.027564] | 0.245136 |

For the G1 witness the six symmetric-tensor eigenvalues are 0.011538, 0.038847, 0.620753, 0.659557, 0.695744 and 0.973561. On the label with the largest weighted cost share, the two complementary cost eigenvalues are 0.042319 and 0.498037. F1 concentrated virtually all cost on one rank-one block. The index records all six eigenvalues, both defect estimates, and the principal cost block for every size, cut and rule. Use its record number in n4.json through n12.json for the full frame and all cost coefficients in the archived pg.py Pauli basis. [Full size grid](grid.csv) · [Witness index](witness_index.json)

## Exact checks on the split

| Status | Check | Outcome |
|---|---|---|
| exact | Archived reducible Core-4 replay | 40 checks passed, 5/5 mutations rejected |
| exact | New cut verifier | Two rational frame constructions, 4/4 mutations rejected |

The archived direct zipapp also passed, including its 45,045-node reducing-line calculation. It certifies the conditional gate for J_Y(F) = Σ cᵢ tr(PᵢF) tr(YᵢF). The replay output is in [baseline.log](baseline.log). The new results below refer to [verify_cut.py](verify_cut.py).

Take the four real tetrahedral sign rays (1,1,1), (1,−1,−1), (−1,1,−1), (−1,−1,1), normalized, each of weight 3/4. The projectors are rational. M2 fixes vec(I), and M2 ≤ I by Pᵢ⊗Pᵢ ≤ Pᵢ⊗I. Hence λmax(M2)=1. The weighted Gram of the traceless projectors is (2/3)(I−11ᵀ/4). It follows that the fourth moment of any complex pure state is at most 1/3+(2/3)(2/3)=7/9, attained by a tetrahedral ray. Thus min J=2/9. This also supplies a pivot-excluded measure of mass 9/4.

For the second frame, give a coordinate orthonormal basis weights 1−ε and scale the tetrahedral weights by ε=1/50. Assign zero cost to the basis and Yᵢ=(I−Pᵢ)/(2ε) to each tetrahedral ray. The normalized total trace cost is 3. At a coordinate axis the geometric defect is 1/75, below the proposed cutoff. At every axis J_Y equals half the tetrahedral defect, hence its minimum is 1/9, above the cutoff. This rules out the inference to the original un-reweighted all-axis gate. Other strategies remain available for this frame and the unrestricted conjecture remains open.

## Reproduce

From the checkout root on the Mac run the following. On Quadrillion work inside n22-dec02, use python3 for py, set PYTHONPATH to the absolute deps directory there, and use six workers. The rerun directories and the scripts in this report were used on both machines.

~~~sh
root="$PWD"
p=try/qutrit-irreducible-g1-rerun
py=try/qutrit-lock-atlas/.venv/bin/python
(cd /tmp && python3 -IS "$root/try/qutrit-reducible-core4-proof/verify_reducible_core4.py" && python3 -IS "$root/try/qutrit-075-direct/verify_075_direct.pyz") > "$p/baseline.log"
(cd /tmp && python3 -IS "$root/$p/verify_cut.py")
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 VECLIB_MAXIMUM_THREADS=1 PYTHONDONTWRITEBYTECODE=1
"$py" "$p/sweep.py" --workers 4 > "$p/sweep.log"
"$py" "$p/summary.py"
~~~

**Decision.** G1 is the simpler numerical target on the tested complement. Core-4 has the stronger case for a global proof because it survived cut zero here and already has an exact result on the reducible stratum. A two-regime proof needs uniform coverage of every excluded frame and every normalized cost, for example via a cost-adaptive combination of pinching and an alternative branch.
