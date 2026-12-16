# 320 · Di Braccio–Illingworth, Conjecture 6.2 - The tripartite Zarankiewicz problem for unequal parts

**Status: Partially proved**

Francesco Di Braccio and Freddie Illingworth ask how much the minimum degree must exceed $n$ to force $K_{t,s,r}$ in a tripartite graph with parts of size $n$. The integers satisfy $1\le t\le s\le r$.

The proof gives the proposed excess $O(n^{1-1/t})$ for $t\ge2$ and $s\le2t-2$. There is no upper limit on the fixed value of $r$. The result also holds for $t=s=1$.

For larger $s$, the paper gives a weaker sufficient bound. The full conjecture remains open in this work.

## Files

- [Question, source and precise bounds](problem.md)
- [Written proof](paper.pdf) and [LaTeX source](paper.tex)
- [Finite checks](verify.py) and [recorded output](verification.txt)

Run `sh verify.sh` here with Python 3 and `shasum`. The script checks the exponent calculations and a counting identity. The paper gives the argument for arbitrary part size.
