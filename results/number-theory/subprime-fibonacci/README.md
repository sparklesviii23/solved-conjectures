# Subprime Fibonacci: no two-run cycles

**Result.** No nonconstant positive cycle has exactly two even terms in its least period. This resolves [Conjecture 13 of Guy, Khovanova and Salazar](https://arxiv.org/html/1207.5099v2#S7), not Conway's broader question of whether every positive starting pair eventually cycles.

- [Paper](PAPER.md) · [LaTeX source](paper.tex)
- [Exact replay](verify.py) · [Verification output](verification.txt)
- [Research log](RESEARCH-LOG.md)

Run `python3 verify.py` from this folder. The script uses only the Python standard library. The analytic part reduces arbitrary periods to a finite determinant check and two infinite formal families, both excluded by the least-divisor rule. The exact replay finds 36 ordered determinant candidates and zero valid cycles. No Lean certificate or external peer review is claimed.

[Back to the catalog](../../../README.md)
