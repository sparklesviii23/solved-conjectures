# 312 · Baran, Hermon, Šarković, Sly and Sousi, §1, p. 2 - Cutoff for random walk on the small-world torus in three or more dimensions

**Status: Proved**

Add random edges to a torus of side $n$ and dimension $d$. Choose each pair independently. The probability of an edge is proportional to the distance raised to the power $-r$. The mean added degree is one.

For fixed $d\ge 3$ and $0\le r<d$, the simple random walk has total variation cutoff. For each fixed error $0<\delta<1$, the mixing time from the worst starting vertex satisfies

$$
\frac{t_n(\delta)}{d\log n}\ \longrightarrow\ \frac{1}{h_d}
\quad\text{in probability}.
$$

Here $h_d$ is the positive entropy rate of a walk on a tree of copies of the integer lattice. Each site has a Poisson number of new copies with mean one. The leading constant is the same for all fixed $r$ in this range.

The proof first estimates the probability that two walks reach the same vertex. A separate estimate controls starting points in regions with few added edges. The last step gives a bound for all starting vertices on the same graph.

## Files

- [Question and source](problem.md)
- [Written proof](paper.pdf) and [LaTeX source](paper.tex)
- [Exact finite checks](verify.py) and [recorded output](verification.txt)

Run `sh verify.sh` here with Python 3 and `shasum`. The checks cover finite hitting probabilities, row probabilities, the double cover and single-edge changes. The limiting argument is in the written proof.

## Credit and reuse

If you build on this work, please credit Vlad-Andrei Pomirleanu and cite the result or the specific file you used. If you are unsure how to cite it or need different terms, [please get in touch][reuse-contact].

© 2026 **Vlad-Andrei Pomirleanu** · [MIT for code and formal proofs](../../../LICENSE) · [CC BY 4.0 for original text and figures][cc-by]

[reuse-contact]: https://github.com/sparklesviii23/solved-conjectures/issues/new
[cc-by]: https://creativecommons.org/licenses/by/4.0/

[↑ Solved Conjectures · The whole ledger](../../../README.md#ledger)
