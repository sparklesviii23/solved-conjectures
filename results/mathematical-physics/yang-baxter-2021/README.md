# Iantovics & Nichita (2021), Axioms 10(3) 146, §2 Eqs. (5)–(9): colored Yang–Baxter system

- **Status:** Solved. Solved on rational and jointly meromorphic branches; the unrestricted discontinuous mixed-chart case is characterized exactly in the companion folder.
- **Original Paper:** "On the Colored and the Set-Theoretical Yang–Baxter Equations". László Barna Iantovics (Laszlo Barna Iantovics) and Florin Felix Nichita. *Axioms* 2021, 10(3), 146, Section 2, Eqs. (5)–(9). DOI: [10.3390/axioms10030146](https://doi.org/10.3390/axioms10030146).
- **Original Open Question:** Construct and classify the solutions of the colored Yang–Baxter system in Eqs. (5)–(9) of Section 2.
- **Result Summary:** The manuscript gives complete normal forms for the rational branch and the jointly meromorphic branch. It gives exact global constructions on two pointwise charts, with invertibility conditions. The unrestricted discontinuous mixed-chart case is treated in the companion folder.
- **Keywords:** László Barna Iantovics, Laszlo Barna Iantovics, Florin Felix Nichita, Iantovics Nichita, On the Colored and the Set-Theoretical Yang–Baxter Equations, 10.3390/axioms10030146, Axioms 2021, colored Yang–Baxter equation, set-theoretical Yang–Baxter equation, Eqs. (5)–(9), six-vertex model, UMFST, George Emil Palade University of Medicine Pharmacy Science and Technology of Târgu Mureș, Targu Mures.
- **Remaining open subcase:** none. The unrestricted discontinuous mixed-chart solutions of Eqs. (5)–(9) are characterized exactly in [iantovics-nichita-2021-colored-yang-baxter-mixed-chart](../iantovics-nichita-2021-colored-yang-baxter-mixed-chart/README.md).

## Construction summary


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

## Credit and reuse

If you build on this work, please credit Vlad-Andrei Pomirleanu and cite the result or the specific file you used. If you are unsure how to cite it or need different terms, [please get in touch][reuse-contact].

© 2026 **Vlad-Andrei Pomirleanu** · [MIT for code and formal proofs](../../../LICENSE) · [CC BY 4.0 for original text and figures][cc-by]

[reuse-contact]: https://github.com/sparklesviii23/solved-conjectures/issues/new
[cc-by]: https://creativecommons.org/licenses/by/4.0/

[↑ Solved Conjectures · The whole ledger](../../../README.md#ledger)
