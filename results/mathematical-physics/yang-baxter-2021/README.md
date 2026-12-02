# Affine composition for the Iantovics–Nichita colored Yang–Baxter system

**Original question.** How can the colored Yang–Baxter solutions in Iantovics–Nichita §2 be constructed and classified within the stated rational and meromorphic branches?

**Research thread:** [Research thread #6](https://github.com/sparklesviii23/solved-conjectures/issues/6).

**Author: Pomirleanu Vlad-Andrei**  
**Status: finished expository construction for §2 of Iantovics–Nichita (2021).** This is a direct derivation in the paper's notation with code, not a priority claim or a classification of unrestricted discontinuous mixed-chart solutions.

- `paper.pdf`: manuscript, including the local completion theorem, complete rational and jointly meromorphic normal forms, exact global constructions on two pointwise charts, invertibility, an explicit polynomial example, and prior-art comparison.
- `paper.tex`: editable LaTeX source. Run `pdflatex paper.tex` twice on a normal TeX installation.
- `construction.py`: dependency-free exact rational CLI and importable construction functions. Slots are `(x,u,v), (y,v,w), (x+y,u,w)`, and triples are in `(alpha,beta,gamma)` order.
- `replay.py`, `replay_beyond_rational.py`, `replay_prior_art.py`: exact SymPy checks for the free tensor words, five residuals, exceptional cases, and earlier six-vertex representation.
- `verification.txt`: output from the packaged code and audit.

```sh
python construction.py complete 1,2,3 3,2,1
python construction.py check 1,2,3 3,2,1 -- -5,-2,-1
python construction.py test
python -m pip install sympy
python replay_prior_art.py
python replay_beyond_rational.py
```

The `complete` command returns a basis: every linear combination is a legal local output, including zero. Use `invertibility_factor` if the output is intended to define an invertible operator. Locally permissible choices across different factorizations of the same arrow may conflict; the global formulas in the manuscript avoid this issue.

Primary references: [Iantovics–Nichita (2021), §2](https://doi.org/10.3390/axioms10030146) and [Brubaker–Bump–Friedberg](https://arxiv.org/abs/0912.0911).
