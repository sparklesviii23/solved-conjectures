# 570 · OEIS A212270 - Hard squares on the 33 × 33 cylinder

**Status** · Proved by exact modular enumeration

[Paper (PDF)](paper.pdf) · [LaTeX source](paper.tex) · [Exact integer](count.txt) · [Half-height residues](transfer.txt) · [Full-height residues](scan.txt) · [Lean](Proof.lean) · [Verification log](verification.txt)

The number of subsets of a 33 × 33 cylinder with no two occupied sites one orthogonal step apart is

    48358889522372924631508400853704060798082968693932241307550123381899817040883674138722400485884904946881027389070201181545587550847379629633079510004973445253764704947691104225402705874963007937

Columns are periodic and the rows have free ends. Sites are labelled and the empty subset is included.

## Prior data

The [OEIS table](https://oeis.org/A212270/b212270.txt) ends at 32. The graph is the Cartesian product of a cycle and a path, both of order 33. The two programs check the [preceding terms](previous.txt) from side two through 32 modulo the first modulus of their respective lists.

## Row transfer

The compatibility matrix $T$ of successive rows is symmetric. The answer is the squared norm of $T^{16}\mathbf 1$. The [first calculation](transfer.cpp) uses this identity. The [second calculation](scan.cpp) performs all 32 steps and sums the resulting vector. A signed subset transform on the independent sets of a path implements disjointness. A separate column scan replaces one old bit at a time, checking horizontal and vertical exclusion locally.

## Exactness and verification

Each product of pairwise coprime moduli exceeds the upper bound in the paper. The [Python checker](verify.py) reconstructs the same integer twice and checks sides two through five by direct vertex deletion. The [Lean proof](Proof.lean) establishes uniqueness from each set of congruences and the bound. The transfers are checked by execution.

Run [bash verify.sh](verify.sh) with Python 3.10 or later, a C++17 compiler supporting unsigned 128-bit integers and Elan. The replay regenerates every residue, compares the results with the stored files, and checks both Lean theorems. Run `python3 -I verify.py` for the stored-data checks alone.
