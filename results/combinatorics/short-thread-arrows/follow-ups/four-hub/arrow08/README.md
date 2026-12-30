# Four branching vertices, Question 11.4

Source: [Nim heaps in the Game of Cycles: the parity conjecture fails on trees](https://arxiv.org/html/2610.15145v1), Question 11.4.
Everything here concerns initially unmarked **pieces**, with initial free leaves, neutral internal vertices, internal threads at most two edges and leaf threads at most three. Vertices counted in the census are piece vertices; edges are markable edges of the original tree.

## Combinatorial reduction

Repeated equal leaf threads at the same vertex can be removed in pairs while making that vertex free. The markable-edge count changes by an even number. More generally, repeated isomorphic branches at a vertex admit the same copycat reduction, by the piece version of Theorem 5.6 (explicitly noted in section 10.4). Splitting the freed vertex gives an XOR of strictly smaller pieces. All new threads have the Q11.4 lengths: an internal path leading to the split vertex becomes a leaf path of length at most two; the other threads are unchanged (and any branch with no remaining hub is a path with free endpoints). So for purposes of induction one can suppose there is at most one leaf arm of each length 1,2,3 at any hub.

On exactly four hubs the skeleton is a path or a star. For a terminal hub the allowed sets of distinct arms are A={12,13,23,123}; a degree-2 skeleton hub has seven possible nonempty arm sets; the center of the star has eight possible arm sets. Each internal thread has length 1 or 2.

* Path skeleton: 4²·7²·2³=6272 labelled configurations. Reversal fixes 4·7·2²=112. Burnside thus leaves (6272+112)/2=3192 signatures. We retain all reflected ones (even those reducible by a repeated branch at the middle degree-two vertex).
* Star skeleton: each satellite is specified by its terminal arm subset and the length of its connection, giving 8 types. If two satellites match, remove the twins. Otherwise the unordered triple of types and center arm set give 8·binom(8,3)=448 signatures.
* Of these, 1111 path and 191 star signatures lie above the source's 22-vertex census. Maximum size is 31 for paths and 29 for the reduced stars. The path maximum has value zero by direct play computation (not needed to assume symmetry).
* With k hubs in general, the two types of threads contribute at most 2(k-1)+6k markable edges once repeated pendant arms have been removed.
* This finite reduction is not an argument for an unbounded number of hubs.

## Exact algorithm

For a fixed fresh tree, use (X,I,O) for a connected component, incoming/outgoing-status bit masks I,O, and vertex mask X. On orienting u→v, the edge disappears, a new outgoing mark goes to u and incoming to v. The two sides are independent; take XOR of their Grundy values. Both endpoints must allow their new mark: degree at least 2 OR a previous opposite mark. A split free internal vertex is duplicated into a free leaf on each adjacent branch (section 3). The canonical reversal I↔O doubles efficiency. The shortcuts are Theorem 4.3 (paths), Theorem 10.3 (clean/almost clean, with blocked endpoints handled before it), Lemma 10.6 (opposite blocked neighbour). Remaining cases use literal mex. The lazy test g(X)=k searches for all targets j<k and excludes j=k; it stops at the first missing value. It is not a parity-only solver and correctly returns Grundy values above one. The maximum possible mex is at most twice the edge count (at most 60 in these inputs). The hot loop deliberately allocates separate tables per initial tree: no collision-prone hashed equality and no empirical rewriting rules.

## Replay

From the repository parent directory (so that arrow08/ exists), with Python 3 and a GNU-compatible C++17 compiler:

    g++ -O3 -std=c++17 arrow08/four.cpp -o arrow08/four
    python3 arrow08/makecases.py 1 31 | arrow08/four > arrow08/all-output.txt
    python3 arrow08/audit.py arrow08/all-output.txt

This can take appreciable time. Output columns: family; masks of pendant arm lengths (bit j-1 for arm length j); internal lengths; number of vertices; success indicator; computed Grundy value; size of memo table. Generator accepts optional final parameter P or S. Inputs have 3640 distinct signatures. Independent raw-rule cross-check of random partially marked components, no path shortcut/free splits/reduction:

    g++ -O3 -std=c++17 arrow08/driver.cpp -o arrow08/driver
    python3 arrow08/reference.py

A failed partial run/coincidental file count must not certify the family: the audit independently regenerates the canonical input set and checks exact equality, no duplicates, and each claimed parity. The 288 independent reference cases include Grundy values 0–5.

## A concrete failure of the stronger first-move claim

The source proved that in the **all-threads-at-most-two** case, every opening wins on an odd-edge tree (Corollary 10.4). This stronger statement cannot replace Question 11.4: take four hubs A,B,C,D whose path is A–B–C–x–D. Their free arm lengths in that order are (1,2), (1), (1), (1,3). The 13-edge piece has g=1. Opening A→B creates components of values 1,1 and a zero total; opening C→x creates components of values 1,3 and a nonzero total of 2. Thus two equally legal openings have different winners. For full data, each of the 13 unoriented edges is represented by one direction (global reversal makes the other direction equivalent); options14.in contains the two status-labelled components after each. Run `arrow08/driver < arrow08/options14.in | paste - -` to verify the two column XOR inputs (first and third rows for these moves). This checks the exact obstruction, not priority or the conjecture.

Additional checks: cross_mex.cpp (independent full-mex engine by the arrow02 worker; edge-list adapter here) and crosscheck.py recompute 20 seeded fresh cases with 23+ vertices. positive.in is the source's well-known internal-three-edge counterexample and three independent non-parity/control inputs; `driver < positive.in` outputs 3, 2, 4, 0.

The 14-vertex opening obstruction also has an independent, standard-library-only edge-by-edge certificate: `python3 arrow08/first_move_certificate.py`.

## Credit and reuse

If you use this material, please credit Vlad-Andrei Pomirleanu and cite the [result](../../../) and the specific file or revision you used. If you are unsure how to cite it or need different terms, [please get in touch][reuse-contact].

© 2026 **Vlad-Andrei Pomirleanu** · [MIT for code and formal proofs](../../../../../../LICENSE) · [CC BY 4.0 for original text and figures][cc-by]

[reuse-contact]: https://github.com/sparklesviii23/solved-conjectures/issues/new
[cc-by]: https://creativecommons.org/licenses/by/4.0/

[↑ Solved Conjectures · The whole ledger](../../../../../../README.md#ledger)
