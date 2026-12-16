# WAVE2_UPB_ASE_UTCB_IFIN-6: Conjecture 1.7

**Status: PARTIAL**

Source: A. de Goursac, A. Sportiello, A. Tanasa, *The Jacobian Conjecture, a Reduction of the Degree to the Quadratic Case* (2014), [arXiv:1411.6558](https://arxiv.org/abs/1411.6558). Field: Algebraic Geometry.

## Statement

Text as it appears in the source (copied from the PDF text layer; formulas can be imperfect):

> It is also natural, at this point, to formulate a stronger version of the Jacobian Conjecture. Conjecture 1.7. For all n ≥ n′ ≥ 0, and all d ≥ 1, J^lin_{n,d;n′} = J_{n,d;n′}. (9)

## Result

Conjecture 1.7 is equivalent to the Jacobian conjecture: for fixed (n,d,n') it follows from JC in dimension n', by a Schur complement identity det JF = D0·det JG on the relevant variety. So it holds for n' ≤ 1. The trivial inclusion is J ⊆ J^lin (the source states the reverse). The general case is as hard as JC.

## Files

* [`paper.pdf`](paper.pdf): the note with the full argument.
* [`paper.md`](paper.md): the same note in Markdown.
* [`paper.tex`](paper.tex): LaTeX source.
* [`code/`](code/): scripts for the computations.

## Replay

Run from this folder:

```bash
python3 -I code/check_identity.py
```
