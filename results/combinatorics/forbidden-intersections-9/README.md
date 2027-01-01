# 571 · OEIS A390645 - Two forbidden intersections on nine points

**Status** · Proved by level bounds and shadow estimates

[Paper (PDF)](paper.pdf) · [LaTeX source](paper.tex) · [Arithmetic checker](verify.py) · [Tables](check.txt) · [Lean](Proof.lean) · [Verification log](verification.txt)

Write $T(n,r)$ for the maximum size of a family of subsets of an $n$-element set with no two distinct members meeting in exactly $r$ points. The following two entries of [Elijah Beregovsky’s A390645](https://oeis.org/A390645) have unique maximizing families.

| Forbidden size | Maximum | Selected levels |
|---:|---:|---|
| 2 | 140 | 0, 1, 6, 7, 8, 9 |
| 3 | 130 | 0, 1, 2, 3 |

The [previous lower bounds](https://github.com/elder-plinius/V3R1T4S/blob/main/known-unknowns/erdos-and-proofs/erdos-703-forbidden-intersection-row9.md) are 140 and 130. The upper bounds and uniqueness are proved below.

## Proof

On the four-subsets of nine points, two intersection matrices bound the sizes of families avoiding intersection two and one by 14 and 21. For forbidden size two, any selected sets on levels two through five exclude strictly more sets on levels six through nine. For forbidden size three, count the triples in the shadow of the selected sets on higher levels. Level bounds and the Kruskal–Katona theorem give strict loss whenever that shadow is nonempty. The article supplies the eigenspace argument, all shadow thresholds and the equality analysis.

The statements concern the two finite entries. The general question is [Erdős problem 703](https://www.erdosproblems.com/703).

## Verification

Run the following command using Python 3.10 or later with the standard library.

~~~sh
python3 verify.py
~~~

The calculation checks both families, the eigenvalues, all one-set exclusion counts and pair overlaps, and every shadow size in the three cases of the proof.

Run [bash verify.sh](verify.sh) to compare the arithmetic with the saved tables and compile [Proof.lean](Proof.lean). Lean checks the strict-loss inequalities under the level and exclusion bounds, verifies the three shadow estimates at every positive size, and evaluates the exceptional caps. The matrix argument, Kruskal–Katona reduction and combinatorial elimination of the equality case are written proofs.
