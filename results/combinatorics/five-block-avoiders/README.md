# Five-Block Avoiders: exactly one star plus one permutation per triple

**Result.** For every integer $n\ge1$, exactly $1+\binom{n}{3}$ direct-sum indecomposable permutations of length $n$ avoid 321 and 1342. In particular the count is asymptotic to $n^3/6$. The name "Five-Block Avoiders" is a descriptive label, not a historically named conjecture.

**What was asked.** In the introduction of [Atli Fannar Franklín, *Pattern avoiding permutations enumerated by inversions*, arXiv:2410.07467v4](https://arxiv.org/html/2410.07467v4), the author reports experimental cubic growth for this **length** count, with leading coefficient $1/6$. It is an empirical prediction, not a numbered conjecture. The nearby explicit conjecture counts by the **number of inversions** and was already refuted. That is not our result.

**Ingredient and attribution.** The [TrureTuring dossier](https://www.trureturing.org/research/franklin-indecomposable-321-1342-count/) records the earlier inversion solution and explicitly lists the length count as open. We use its [classification](https://github.com/the-omega-institute/trureturing/blob/687878cf845802aba2692eeb304cb960d1306431/Blueprint/D5/S3/Combinatorics/IndecomposableInversion/FranklinInversionClassification.md) and [converse and length formula](https://github.com/the-omega-institute/trureturing/blob/687878cf845802aba2692eeb304cb960d1306431/Blueprint/D5/S3/Combinatorics/IndecomposableInversion/FranklinInversionBasic.md), not a new structural theorem. The contribution here is reindexing those forms by length and deriving the exact count. Earlier counts of the entire avoidance class also exist; those count decomposables as well. A targeted search of the pattern pair, length, indecomposability, and the proposed formula did not identify a paper explicitly stating this particular count. No priority claim is made.

## Complete deduction from the classification

A permutation is indecomposable if no proper nonempty initial segment of length j has value set {1,…,j}. Pattern avoidance means no subsequence of positions has the same relative order as the forbidden pattern. Use descending integer intervals as **empty** in the block notation below; each nonempty interval is listed in increasing order.

At fixed n there is one star, (n,1,2,…,n−1). All other members have the five consecutive blocks
```
[t+1,…,t+r] [1,…,t−d] [n] [t−d+1,…,t] [t+r+1,…,t+r+h]
```
where r≥1, t≥1, 1≤d≤t, h≥0 and n=r+t+h+1. Conversely all these forms are allowed by the cited theorem. The nonstars have first entry t+1<n. The parameters are unique: the first entry gives t+1, r is the number of entries **before n greater than t**, d is t minus the number of entries **before n at most t**, and h=n−1−r−t.

For each nonstar define i=r−1, j=r+d−1, k=r+t. Then 0≤i<j<k<n. Conversely, from any three positions 0≤i<j<k<n recover
```
r=i+1,  t=k−i−1,  d=j−i,  h=n−k−1.
```
These satisfy all the conditions and the two maps are inverse. Thus the nonstars correspond bijectively to three-element subsets of n positions (zero of them if n<3). Adding the star proves the formula. Finally, for n≥3 the exact polynomial is 1+n(n−1)(n−2)/6, giving the leading term claimed in the source.

## Cross-check using older whole-class generating functions

There is a second, independent way to deduce the formula, even without the five-block classification. Let A(x) count all 321,1342-avoiders including the empty word, I(x) count the nonempty indecomposables, and B(x) count all 321,231-avoiders including the empty word. Every nonempty word has a unique first indecomposable direct-sum component. Its remaining suffix must avoid 231: any 231 there supplies the last three entries of 1342, using any entry of the first component as its initial minimum. Conversely, 321 cannot occur across a direct-sum cut (321 is indecomposable); a crossing 1342 can split only after its first entry, since its last three entries form an indecomposable 231. Thus a permissible first component and a B-suffix always work. In generating functions, A = 1 + I B.

PermPAL gives the [whole-class function A](https://permpal.com/perms/basis/321_1342/) and the [suffix function B](https://permpal.com/perms/basis/231_321/), each with a specification dated January 2022. Substitution gives
```
A = (1−4x+6x²−3x³+x⁴) / ((1−2x)(1−x)³)
B = (1−x)/(1−2x)
I = (A−1)/B = x/(1−x) + x³/(1−x)⁴.
```
The coefficient at n≥1 is again 1+C(n,3). Thus the length prediction is not a new structural breakthrough: it is already implied by older enumeration results with a short decomposition argument.

## Replay and scope

- `python3 verify.py`: enumerate **all** permutations at 1≤n≤9, check both forbidden patterns and all direct-sum cuts, then compare the entire set of survivors (not just its size) with the classified words reconstructed from triples.
- `lean Proof.lean` using [Lean 4.19.0](https://github.com/leanprover/lean4/releases/tag/v4.19.0), standard library only: checks both inverse identities for all n and the Pascal count for lists of selections split by their greatest available element. It does **not** import or reprove TrureTuring's permutation classification; the step transferring the count to actual permutations uses the cited classification and the deduction above. Standard Lean foundational axioms may appear in the report; no custom axiom or `sorry` is used.

## Credit and reuse

If you build on this work, please credit Vlad-Andrei Pomirleanu and cite the result or the specific file you used. If you are unsure how to cite it or need different terms, [please get in touch][reuse-contact].

© 2026 **Vlad-Andrei Pomirleanu** · [MIT for code and formal proofs](../../../LICENSE) · [CC BY 4.0 for original text and figures][cc-by]

[reuse-contact]: https://github.com/sparklesviii23/solved-conjectures/issues/new
[cc-by]: https://creativecommons.org/licenses/by/4.0/

[↑ Solved Conjectures · The whole ledger](../../../README.md#ledger)
