# 239 · Bagan et al., Section 6 - A structural characterization of Maker wins in the (3,2) token positional game

**Status: Proved**

Maker wins exactly when the board contains a hypergraph built by the marked union rule in the [proof](paper.pdf), or the board contains the empty edge. The rule starts with one edge and joins smaller marked hypergraphs along specified vertex sets.

There is also a test on the input hypergraph. Label each nonempty set of at most three vertices. A label can be a vertex outside the set or the symbol $\star$. The test adds a label when the nearby sets carrying it together cover all the required labels. Maker wins when $\star$ reaches a singleton. An empty edge gives an immediate win.

The test uses $O(n^4)$ possible labels on an $n$-vertex board. It also gives a bound on the number of additions in a certificate.

Run `sh verify.sh` here to compare the rule with direct play on small boards. The check includes linear 3-uniform cycles of lengths four, five and six.

[Question and source](problem.md) · [LaTeX](paper.tex) · [Check](verify.py) · [Output](verification.txt)
