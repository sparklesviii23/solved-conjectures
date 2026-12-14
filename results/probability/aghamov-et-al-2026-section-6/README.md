# 149 · Aghamov et al., Section 6 - Generic faithfulness of binary dynamic Bayesian networks with shared transition tables

**Status: Proved**

For a fixed finite binary template, the parameters with any unfaithful current-slice conditional independence at any finite time form a Lebesgue-null set. The result permits edges within a slice and the reuse of every transition table.

The proof gives one family of probability tables for all vertices. Two copies of a moment expansion cancel except where their demands connect the two test vertices. A merge then gives a positive term of lower degree than any negative term.

- [Question and source](problem.md)
- [Written proof](paper.pdf) and [LaTeX source](paper.tex)
- [Exact finite checks](verify.py) and [recorded output](verification.txt)

Run **sh verify.sh**. It sums all binary assignments on every directed acyclic graph with a fixed topological order through five vertices. It compares each two-variable test with separation in the ancestral moral graph.
