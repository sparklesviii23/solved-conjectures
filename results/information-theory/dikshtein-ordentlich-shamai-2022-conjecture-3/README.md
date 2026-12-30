# 106 · Dikshtein–Ordentlich–Shamai, Conjecture 3 - Binary symmetric compression for nearly independent sources

**Status: Proved**

In the double-sided information bottleneck, independent binary symmetric compression channels attain the maximum when the source crossover probability is sufficiently close to one half.

The proof gives a sufficient threshold for each pair of positive budgets below one bit. It also treats endpoint budgets. Below one half and above the threshold, all optimal channels reduce to binary symmetric channels when outputs with identical posteriors are merged.

The leading term in the mutual information controls the variation of the squared posterior biases. The same variation bounds the possible gain from every higher term.

- [Problem and source](problem.md)
- [Written proof](paper.pdf) and [LaTeX source](paper.tex)
- [Exact checks](verify.py) and [recorded output](verification.txt)

Run **sh verify.sh**. The checks test coefficient bounds and the posterior formula. They do not determine the smallest possible threshold.
