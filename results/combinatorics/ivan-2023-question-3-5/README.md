# 198 · Ivan, Question 3.5 - Monochromatic initial sums with coefficients one and two

**Status: Proved**

Every finite coloring of the positive integers admits one infinite sequence with the required property.
Each sum starts at the first term. Its first and last coefficients are one.
Each interior coefficient can be one or two. All these sums have the same color.

## Proof

The proof gives three simultaneous limits for shifts of words.
At each step, the limits give exact agreement on a finite set of positions.
This permits the choice of the next term without changing any previous term.

The recurrence argument uses the Host–Kra factor of order two and Szemerédi’s theorem for five-term arithmetic progressions.
It applies to an arbitrary initial coloring.

## Files

- [Question and source](problem.md) from Maria-Romina Ivan, *Poset saturation and other combinatorial results* (2023), pp. 57–58
- [Written proof](paper.pdf) and [TeX source](paper.tex)
- [Finite checks](verify.py) and [recorded output](verification.txt)

Run `sh verify.sh` in this folder.
The checks cover the shift identities, the finite coefficient choices in sample sequences, and the progression indices.
The proof of infinite recurrence is in the paper.
