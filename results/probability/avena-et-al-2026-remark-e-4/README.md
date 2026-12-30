# 220 · Avena et al., Remark E.4 - Mixing of the infinite-speed random walk on a rewired degree-two configuration model

**Status: Proved**

Start at a vertex fixed before the matching is drawn. For each fixed accuracy, the mixing times are bounded in probability uniformly in the number of vertices. In particular, the mixing time divided by $n$ tends to zero in probability.

The expected total variation distance after $t\ge1$ rewirings is at most a constant times $\sqrt{\log(t+1)/t}$. A merger of two cycles reduces the relative entropy of the walk distribution. The proof sums these reductions and uses the distribution of cycle sizes in a uniform matching.

This estimate uses the fixed starting vertex in Remark E.4. A worst starting vertex selected from the observed matching can behave differently.

- [Question, model and source](problem.md)
- [Written proof](paper.pdf) and [LaTeX source](paper.tex)
- [Exact checks](verify.py) and [output](verification.txt)

Run `sh verify.sh` here. The finite checks concern matching counts, rewiring and averaging.
