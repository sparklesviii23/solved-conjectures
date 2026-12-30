# r-descents for all pairs of length-three patterns

**Status:** Exact distributions for all 15 unordered pairs of distinct length-three forbidden patterns in [Elizalde–Rivera–Zhuang, Problem 4.3](https://arxiv.org/html/2408.15111v2#S4.SS1). The formulas apply at every permutation length and every integer threshold \(r\ge0\).

An \(r\)-descent is a drop greater than \(r\) between adjacent entries. For example, at threshold two and length four, the two classes in the first release have polynomials \(6+2t\) and \(5+3t\).

- [Classification and proofs for all pairs](all-pairs.md)
- [First two cases and generating functions](proof.md)
- [Exact replay for all pairs](verify_all.py)
- [Follow-on: four singleton classes](singletons.md) · [replay](verify_singletons.py)
- [Follow-on: the singleton class 321](singleton-321.md) · [replay](verify_321.js)
- [Follow-on: the singleton class 123](singleton-123.md) · [replay](verify_123.js)
- [Sharp equivalence classification for cutoffs r ≥ 2](equivalences.md) · [replay](verify-equivalences.js)
- [Update log](UPDATES.md)
- [Research thread #72](https://github.com/sparklesviii23/solved-conjectures/issues/72)

Run `python3 verify_all.py` with Python 3. No external packages are necessary. The replay compares 825 distributions through length nine. The written proof applies at every length.

The follow-on also gives exact distributions for the singleton classes 132, 213, 231 and 312. Two further follow-ons give exact recurrences for 321 and 123, completing all six singleton classes. Other pattern sets are outside this entry, as is the separate log-concavity conjecture. No Lean formalization, external review, or priority claim is included.

Repository contribution: sparklesviii.

## Credit and reuse

If you build on this work, please credit Vlad-Andrei Pomirleanu and cite the result or the specific file you used. If you are unsure how to cite it or need different terms, [please get in touch][reuse-contact].

© 2026 **Vlad-Andrei Pomirleanu** · [MIT for code and formal proofs](../../../LICENSE) · [CC BY 4.0 for original text and figures][cc-by]

[reuse-contact]: https://github.com/sparklesviii23/solved-conjectures/issues/new
[cc-by]: https://creativecommons.org/licenses/by/4.0/

[↑ Solved Conjectures · The whole ledger](../../../README.md#ledger)
