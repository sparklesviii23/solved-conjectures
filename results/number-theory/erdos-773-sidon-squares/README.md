# 550 · Erdős Problem #773 - Sidon subsets of the squares

**Status: Disproved** for the proposed growth $N^{1-o(1)}$.

Let $F(N)$ be the largest size of a Sidon subset of the first $N$ positive squares. Unordered pair sums must be distinct, including sums of an element with itself. For all sufficiently large $N$,

$$
F(N)<N^{1-10^{-89}}.
$$

Every subset of $\{1,\ldots,N\}$ at or above this threshold contains four distinct roots $x,y,u,v$ with $x^2+y^2=u^2+v^2$. The [formal conjecture](https://github.com/google-deepmind/formal-conjectures/blob/384a0d0e79b08027ae992a3feda8fa75c794806a/FormalConjectures/ErdosProblems/773.lean#L35-L44) requires $F(N)\ge N^{1-\varepsilon}$ for every fixed $\varepsilon>0$ and all sufficiently large $N$. The choice $\varepsilon=10^{-89}$ gives a contradiction.

[Holland's proof](https://github.com/GitDrippin/Erdos773/tree/37b898e0a3dbe7a980238dcd5eaa862a5f6989eb) already disproves the conjecture with a saving of $10^{-120}$. For $0<\beta\le 10^{-49}$, reducing the auxiliary power in the coupling estimate gives a quadratic correlation of at least $N^{1-8\cdot10^{36}\beta}$ at threshold $N^{-\beta}$. Two successive pairs of replacements then give the stated bound. The optimal exponent remains open.

[Paper (PDF)](paper.pdf) · [LaTeX source](paper.tex) · [Lean proof](Proof.lean) · [Parameter changes](parameters.patch) · [Verification log](verification.txt)

## The first 77 squares

The [finite computation](finite/README.md) independently confirms $F(77)=35$, previously [reported in issue 799](https://github.com/teorth/erdosproblems/issues/799). The witness has 630 distinct pair sums. Across the six parity splits for size 36, none of the 472,908 choices on the first side admits a completion. A second search certifies the upper bounds by induction on the prefix length. Neither search assumes any earlier value of $F$.

## Verification

Run the following command from this directory with Elan, Git, Python 3 and a C++17 compiler supporting 128-bit integers and POSIX threads.

```bash
bash verify.sh
```

[Proof.lean](Proof.lean) proves the four-root theorem, the bound and the quantified negation. [Checks.lean](Checks.lean) compares sorted pairs and checks the exponent. The proof uses Lean 4.37.0-rc1 and the pinned Mathlib revision. The first run downloads the dependencies. The export is checked by `con-ron --verified`. The finite computation runs separately with `bash finite/verify.sh`.

## Sources

- N. Alon and P. Erdős, [An application of graph theory to additive number theory](https://doi.org/10.1016/S0195-6698%2885%2980027-5), European Journal of Combinatorics 6 (1985), 201–203, p. 203. The four-root conclusion also covers the original convention of distinct summands.
- T. Holland, [A fixed power saving for Sidon subsets of the squares](https://github.com/GitDrippin/Erdos773/blob/37b898e0a3dbe7a980238dcd5eaa862a5f6989eb/Manuscript.md). The [Palomar record](https://delphi.science/r/palomar/PALOMAR-2026-12-15-000029) covers Holland's original bound. The numerical changes here have been checked locally.
- The [patch](parameters.patch) isolates the parameter changes relative to Holland's revision `37b898e` before consolidation. Apply it there with `git apply --unidiff-zero`. The consolidated proof and checks adapt Holland's sources and the [Formal Conjectures definitions](https://github.com/google-deepmind/formal-conjectures/blob/384a0d0e79b08027ae992a3feda8fa75c794806a/FormalConjecturesForMathlib/Combinatorics/Basic.lean) under [Apache 2.0](LICENSE-Apache-2.0).
