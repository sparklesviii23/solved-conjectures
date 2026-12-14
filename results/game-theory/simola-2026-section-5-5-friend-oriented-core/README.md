# 95 · Simola, Section 5.5 - Core and strict core stability in friendship graphs of maximum degree three

[Problem](problem.md) · [Written proof](paper.pdf) · [LaTeX source](paper.tex) · [Construction check](verify.py)

Both verification problems are coNP-complete for undirected friendship graphs of maximum degree three. Each agent prefers more friends. For equal numbers of friends, the agent prefers fewer enemies.

The reduction uses Vertex Cover. A cycle limits the size of a blocking coalition. Chains of triangles give each selected graph vertex the same cost in coalition members. The construction leaves a gap of one member at the size limit, so the same proof covers both rules for ties.

Run **sh verify.sh** with Python 3 to build small instances and check the degree bound, short cycles and proposed coalitions. The proof covers all coalitions. External review is pending.
