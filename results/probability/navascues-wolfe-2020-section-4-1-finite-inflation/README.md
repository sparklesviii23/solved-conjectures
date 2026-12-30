# 112 · Navascués–Wolfe, Section 4.1 - No uniform finite order for distribution inflation

**Status: Proved**

One fixed five-observation path suffices. Each adjacent pair shares an independent latent parent. The middle observation has four outcomes. The other four observations are binary.

For every finite inflation order, some incompatible law on these alphabets passes that order. The law can depend on the order. The result is consistent with the completeness of the full hierarchy.

The proof gives a two-parameter family with an exact compatibility boundary. One part of the boundary continues into the interior. This excludes every finite conjunction of polynomial inequalities, including those from any fixed distribution-inflation test.

- [Problem and source](problem.md)
- [Written proof](paper.pdf) and [LaTeX source](paper.tex)
- [Exact checks](verify.py) and [recorded output](verification.txt)

Run **sh verify.sh**. The checks reconstruct the observed probabilities from independent latent strings on the compatible boundary.
