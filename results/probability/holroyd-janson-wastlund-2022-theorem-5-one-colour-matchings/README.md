# 175 · Holroyd, Janson and Wästlund, question after Theorem 5 - Uniqueness threshold for one-color minimal Poisson matchings on the line

**Status: Disproved**

For each fixed finite $\gamma<1$, the number of minimal one-color matchings of a rate-one Poisson process on the line is almost surely

- one if $\gamma\le 1/2$,
- two if $1/2<\gamma<1$.

Both matchings in the second range are locally finite. The statement covers all minimal matchings, without an invariance assumption.

The proof first shows that the edges inside a matched pair persist when the finite interval grows. It then tests whether some gaps can separate the problem into finite intervals of even size. The threshold follows from cost concentration and a perturbation of independent gaps.

The argument uses the source’s results on perfectness, existence and finite uniqueness. The finite checks concern the interval lemma only.

- [Question and source](problem.md)
- [Written proof](paper.pdf) and [LaTeX source](paper.tex)
- [Exact interval checks](verify.py) and [record](verification.txt)

Run `sh verify.sh` in this folder.
