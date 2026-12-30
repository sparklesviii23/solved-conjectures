# 204 · Briggs, McDonald and Shan, Conjecture 11 - Directed switches for labelled perfect matchings

**Status: Proved**

Every comparison in the degree-sequence preorder can be implemented by the proposed switches.
The comparison is also antisymmetric. This gives Conjecture 12 in the same paper.

## Criterion

For each prefix and each disjoint suffix, count the matching edges joining them.
A sequence of switches takes $M$ to $N$ exactly when none of these counts is smaller in $N$.

The proof constructs degree lists that detect the counts.
A parity argument covers the exceptional case with two middle vertices.
The construction then increases the partner label of the first unmatched position until it agrees with the target.

## Files

- [Questions and source](problem.md)
- [Written proof](paper.pdf) and [TeX source](paper.tex)
- [Finite verification](verify.py) and [recorded output](verification.txt)

Run `sh verify.sh` in this folder.
The program compares all directed paths with the count criterion through ten vertices.
It also tests degree-list inclusion directly through six vertices.
