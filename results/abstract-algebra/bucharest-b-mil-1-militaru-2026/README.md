# B-MIL-1: Problem 1

**Status: PARTIAL**

Source: Gigel Militaru, *Bipartite solutions of the set-theoretic Yang--Baxer equation* (2026), [arXiv:2610.30845](https://arxiv.org/abs/2610.30845). Field: Algebra & Yang-Baxter.

## Statement

Text as it appears in the source (copied from the PDF text layer; formulas can be imperfect):

> Can the family (Ri)i∈I of YB-solutions on the components Xi be extended, in a natural way, to a YB-solution on the whole set X?

## Result

A canonical extension always exists: R(x,y) = R_i(x,y) if x,y lie in the same block X_i, and R(x,y) = (y,x) otherwise, is a solution of the braid equation on X (case check on the colour pattern of (x,y,z): all equal uses R_i; two equal reduces to R_i combined with flips, e.g. (x,y,z) with x,y in X_i gives (z,R_i(x,y)) on both sides; all distinct is the braid relation of the flip); confirmed exhaustively on 3,785 gluings of solutions on 1- and 2-element blocks. It is functorial for maps preserving the partition. The source's research programme asks for gluings that mix the blocks (e.g. bi-connected ones); that version is not addressed.

## Replay

Run from this folder:

```bash
python3 -I code/glue.py
```
