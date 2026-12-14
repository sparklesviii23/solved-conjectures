# 110 · Kravchenko, Section 1 - An exposed coherent distribution must have an atom

**Status: Proved**

For every Bernoulli mean strictly between zero and one, the answer to the atomless exposed point question is negative. If a continuous score has a unique maximizing joint law of two coherent forecasts, that law has a point mass.

The proof follows paths of forecasts that share one coordinate at each step. Finite changes on a path preserve both calibration equations. Applying a recurrence argument twice preserves the score and then the prescribed Bernoulli mean.

The result concerns exposed points. It does not imply that every extreme point has an atom. It also does not settle whether all exposed laws are purely atomic.

- [Problem and source](problem.md)
- [Written proof](paper.pdf) and [LaTeX source](paper.tex)
- [Exact checks](verify.py) and [recorded output](verification.txt)

Run **sh verify.sh**. The checks test the finite changes and summation identities. The recurrence and fixed-mean arguments are in the written proof.
