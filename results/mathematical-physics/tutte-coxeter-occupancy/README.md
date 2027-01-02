# Tutte–Coxeter occupancy at activities from one to four

[Paper](paper.pdf) · [LaTeX source](paper.tex) · [Run the checks](verify.sh) · [Verification record](verification.txt)

**Proposed computer-assisted proof.** In a nonempty finite simple cubic graph of girth at least seven, sample an independent set with probability proportional to $\lambda^{|I|}$. For every $1\leq\lambda\leq4$, the expected fraction of occupied vertices is at most that of the Tutte–Coxeter graph. Equality holds precisely for disjoint unions of that graph.

## Argument and certificates

The [full proof](FULL.md) extends the range studied by [Peter Graham](https://hexagonmath.org/pdf/2612.03373v1). Opposite orientations cancel a transfer on each edge. Local inequalities then reduce the graph comparison to a finite calculation on radius-three neighborhoods. For neighborhoods with many triple contacts, the proof sums over those contacts before testing positivity.

- [interval.py](interval.py) checks the [certificate for the full interval](interval.json) using integer arithmetic, with 5,195 local views and 48 triple patterns.
- [arithmetic.py](arithmetic.py) checks polynomial signs separately. [geometry_audit.py](geometry_audit.py) checks the enumeration using adjacency lists and distances.
- The [earlier construction](early-interval.md) and its [certificate](dual.json) cover only $1\leq\lambda\leq539/500$. They document where the first approach stops working.

## Reproduction

Run `bash verify.sh` in this directory with Python 3.10 or later and assertions enabled. Only standard library modules are required. The computations verify the finite steps. The reduction from all graphs to these steps is a written argument awaiting independent review. There is no Lean formalization.
