# Fischer's conjecture for characters of parsimony score three

**Theorem.** Let \(T\) and \(U\) be distinct labelled unrooted binary phylogenetic trees on the same \(n\ge 12\) leaves. For the alignment \(A_3(T)=\{f\mid \ell_T(f)=3\}\) of all binary characters of parsimony score three on \(T\),
$$
\Delta_3(T,U)=\sum_{f\in A_3(T)}\bigl(\ell_U(f)-3\bigr)>0.
$$
Thus \(T\) is the unique maximum-parsimony tree for \(A_3(T)\). This is the complete \(k=3\) case of [Fischer's Conjecture 2](https://doi.org/10.1007/s00026-024-00725-y). The proof uses finite exact computation for \(12\le n\le21\).

## 1. Reduction to trees with no shared cherry

Suppose \(x,y\) form a cherry in both trees. For an equal-state character on \(x,y\), deleting \(y\) preserves both scores. Conversely each character on \(T-y\) has a unique equal-state extension. For an opposite-state character on \(x,y\), the cherry contributes one change irrespective of the ancestor's state and imposes no further restriction. The two extensions of every character on \(T-{x,y}\) with opposite states on \(x,y\) therefore each have score one greater on both trees. Partitioning the reference alignment into these cases gives the exact identity
$$
\Delta_3(T,U)=\Delta_3(T-y,U-y)+2\Delta_2(T-\{x,y\},U-\{x,y\}).
$$
Deletion followed by suppression is understood. The first reduced pair is distinct because the original shared cherry can be restored uniquely by attaching \(y\) next to \(x\). The second term is nonnegative for \(n\ge13\), by [Fischer's \(k=2\) theorem](https://arxiv.org/abs/1808.07098), or by equality if the reduced pair coincides. Starting from \(n=12\), strict positivity for all pairs without a shared cherry therefore suffices at each larger leaf count.

## 2. Finite certificate

Simultaneous relabelling preserves the margin and the common-cherry condition. It is therefore enough to take one representative of every unlabelled reference shape and compare to all admissible labelled rivals. For \(n=12\) the archived check covers all reference shapes and all distinct rivals. At \(n=13,14\) the archived checks are restricted to rivals with no shared cherry. The remaining sizes use the combined ledger below.

| Leaves | Unlabelled reference shapes | Archived exact | Counting certificate | Fresh exact completion |
|---|---:|---:|---:|---:|
| 12 | 37 | 37 | 0 | 0 |
| 13 | 66 | 66 | 0 | 0 |
| 14 | 135 | 135 | 0 | 0 |
| 15 | 265 | 0 | 195 | 70 |
| 16 | 552 | 0 | 550 | 2 |
| 17 | 1,132 | 0 | 1,132 | 0 |
| 18 | 2,410 | 0 | 2,410 | 0 |
| 19 | 5,098 | 0 | 5,098 | 0 |
| 20 | 11,020 | 0 | 11,020 | 0 |
| 21 | 23,846 | 0 | 23,846 | 0 |

The exact branch check uses a leaf-balanced centroid vertex, or the unique balanced edge when it exists. Its uncompressed coverage counts are checked independently. Rooted Fitch scores are unavoidable costs. At a trivalent center the only additional cost for a character is one if its rooted branches include both forced singleton states. Removing the third branch cannot increase that lower bound. At an edge center the exact extra cost is the conflict of its two rooted halves. Sorting rooted branches by score makes the early exits valid. The pruning loops were also compared to the corresponding unpruned loops for all reference shapes at 8, 9, and 10 leaves. Independent Sankoff replays check aggregate scores at the original sizes.

The counting certificate is derived in [K3_Certificate.md](K3_Certificate.md). It bounds losses using pairs of changed rival edges, with an explicit debit for records having two missing splits. It bounds gains by flipping two tips of missing reference split characters. The reference alignment stays fixed throughout. A pattern with a unique optimum has unique ownership. The extension with tied optimizers divides the weight by the pattern's number of candidate split owners. No positive margin is counted more than once. Exact rival profiles sharpen the bound on the number of qualifying pairs, using only two- and three-cut characters, with a separate Sankoff recurrence checking perturbation batches.

At \(n=15,16\) the strongest counting tier fixes each unlabelled rival shape as well. For a missing rival split with side size \(a\) and \(x,y\) adjacent pendants in the two colors, enumerate all reference characters of that size. In each orientation count pendants whose flip gives reference score three. If \(u,v\) are the counts that cannot give score three, then at most \(n-max(u,x)-max(v,y)\) pendant cuts can contribute. Among the internal companions leave only nonadjacent ones whose exclusive-or has at least three leaves of each color. The charge for each such companion is one half per missing edge, plus a further half only if the companion is common. A possible common companion must be a non-cherry reference split compatible with the given rival split and its split flip must give reference score three. The number of actual common companions is also at most \(n-3-d\), where \(d\) is the number of missing internal splits per tree. A score-one charge of two is included when the starting rival split character has reference score three. For starting reference scores at least five, a reference split flip changes the score by at most one, so no pendant or common companion contributes. This supplies the per-edge upper charge.

For every split size, the common splits of that size have the same multiplicity in the two trees. The certificate minimizes over all such shared multiplicities, with no common cherries and their total fixed to \(n-3-d\). Within each size class it uses the weakest positive reference splits and strongest negative rival splits. This relaxes the admissible labelled pairs, so a positive lower bound suffices. The unresolved reference shapes alone go to the exact checker. `research/verify_k3_coverage.py` verifies that the union contains every reference shape and that all required exact records have the expected counts and zero ties or losses.

## 3. All larger leaf counts

For \(n\ge22\), the argument in [No_Common_Cherries.md](No_Common_Cherries.md), using the deficit and uniqueness lemmas in [Counting_Proof.md](Counting_Proof.md), proves strict positivity for every distinct pair with no shared cherry. In that argument each oriented missing split contributes a positive count after the applicable adjacent-cherry credits, strictly exceeding the negative charge. The integer inequalities are reproduced by `frontier/check_counting.py`. Section 1 then completes induction for all \(n\ge12\).

## Replay

From the project root, the retained coverage and large-\(n\) arithmetic can be checked with

```sh
python3 research/verify_k3_coverage.py
python3 frontier/check_counting.py
python3 research/audit_pruning.py
```

To regenerate the analytic tiers, first reproduce the score-two/three profiles used at each size, then run the two counting programs and the shape-pair checker. The commands are collected in [Replay_k3.md](Replay_k3.md). The 15-leaf residual ledger was regenerated locally, so the 15-leaf conclusion does not depend on the old lost ledger.

The Lean 4 companions to this proof verify the cumulative crossing identity, the one-tip score bound, and the sorted-weight inequality used to lower-bound a positive profile. The full finite coverage and the large-\(n\) graph argument currently use executable certificates and written mathematics.

The [complete replay archive](../replay/fischer-parsimony-replay.zip) contains the sources and data needed to run the commands above.
