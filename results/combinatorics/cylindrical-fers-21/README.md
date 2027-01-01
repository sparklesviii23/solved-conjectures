# 569 · OEIS A212271 - Nonattacking fers on the 21 × 21 cylinder

**Status** · Proved by exact modular enumeration

[Paper (PDF)](paper.pdf) · [LaTeX source](paper.tex) · [Exact integer](count.txt) · [Half-height residues](transfer.txt) · [Full-height residues](scan.txt) · [Lean](Proof.lean) · [Verification log](verification.txt)

The number of subsets of a 21 × 21 cylinder with no two occupied sites one diagonal step apart is

    85822903755968656625316551669096537942984302359943673991405853052840024151216800

Columns are periodic and the rows have free ends. Sites are labelled and the empty subset is included.

## Prior data

The [OEIS table](https://oeis.org/A212271/b212271.txt) ends at 18. The [shapesSI extension](https://github.com/shapesSI/research-notes/blob/07a922e5e51850cf6dd4d1c43eb2e45ca8b99421/tests/legacy/cylinder/squares/extension.txt) gives 19 and 20. The two programs check the [preceding terms](previous.txt) from side two through 20 modulo the first modulus of their respective lists.

## Row transfer

The compatibility matrix $T$ of successive rows is symmetric. The answer is the squared norm of $T^{10}\mathbf 1$. The [first calculation](transfer.cpp) uses this identity. The [second calculation](scan.cpp) performs all 20 steps and sums the resulting vector. A subset transform sums the counts on all submasks of each allowable predecessor mask. The full-height calculation enumerates those submasks directly.

## Exactness and verification

Each product of pairwise coprime moduli exceeds the upper bound in the paper. The [Python checker](verify.py) reconstructs the same integer twice and checks sides two through five by direct vertex deletion. The [Lean proof](Proof.lean) establishes uniqueness from each set of congruences and the bound. The transfers are checked by execution.

Run [bash verify.sh](verify.sh) with Python 3.10 or later, a C++17 compiler supporting unsigned 128-bit integers and Elan. The replay regenerates every residue, compares the results with the stored files, and checks both Lean theorems. Run `python3 -I verify.py` for the stored-data checks alone.
