# 287 · Argenti and Siciliano, Section 7 - Unbalanced distance-biregular graphs of girth deficiency two

**Status: Proved**

An unbalanced distance-biregular graph with girth $2d-2$ has diameter $d\le 6$. Here the two parts of the graph have different eccentricities.

The [written proof](paper.pdf) starts from Theorem 7.1 of Sebastiano Argenti and Alessandro Siciliano. It uses their spectral restrictions to exclude the remaining diameters.

- Reduction modulo small primes excludes all candidates of diameter at least 16.
- For diameters 8, 10, 12 and 14, a divisibility condition gives 30 candidate pairs for an irrational root and its conjugate. None gives a positive integral scale for the degrees.
- For rational roots, the proof uses reduction at 2 and three elliptic curves. In the diameter 10 case, a height bound reduces the last comparison to the first 50 multiples of one point.

The argument applies without an upper bound on the vertex degrees.

## Files and checks

The [problem file](problem.md) gives the source. The [LaTeX file](paper.tex) contains the proof. Run `sh verify.sh` here with Python 3.9 or later and shasum. The [check](verify.py) uses integer and rational arithmetic for the finite parts of the proof. The [record](verification.txt) gives the output and file hashes.
