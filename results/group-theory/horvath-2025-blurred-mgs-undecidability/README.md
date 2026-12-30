# Horváth (2025), Section 5.1: blurred minimum generating sequence (blurred-MGS) — undecidability made rigorous

- **Status:** Solved.
- **Original Paper:** "Constructing Group-Theoretical Problems beyond AI Reachability". Alexandru Horváth (Alexandru Horvath). *WSEAS Transactions on Computers* 24 (2025), 191–200, Section 5.1 ("A Draft Plan to Map a Computationally Intractable Problem into this Game"). DOI: [https://doi.org/10.37394/23205.2025.24.20](https://doi.org/10.37394/23205.2025.24.20).
- **Original Open Question:** The draft states that the blurred click game ("Is there a sequence of clicks that makes the visible part exactly (∅,∗,∗,…,∗)?") is undecidable by reduction from the halting problem. It also states that the shortest clicking sequence embeds Busy Beaver growth. The details are left "for future work".
- **Result Summary:** With finitely many hidden states (clicks in S_N), every instance is decidable. The blurred reachability problem is then NP-complete, and shortest lengths are at most |G| ≤ N!. With an infinite configuration set and involutive clicks from a reversible Turing machine, reachability of the visible halting pattern is undecidable. The shortest click length equals the halting time, so it is not bounded by any computable function.
- **Keywords:** Alexandru Horváth, Alexandru Horvath, Horvath 2025, WSEAS Transactions on Computers, 10.37394/23205.2025.24.20, blurred MGS, minimum generating sequence, minimum generator sequence, permutation group game, partial observability, halting problem, undecidability, Busy Beaver, reversible Turing machine, Schreier–Sims, NP-complete, 3-SAT, AI reachability, UMFST, George Emil Palade University of Medicine Pharmacy Science and Technology of Târgu Mureș, Targu Mures.
- **Remaining open subcase:** none for the question as formalized. Natural variants remain, for example finitely presented groups acting on cosets.

## Results

1. **Theorem 1 (finite instances are decidable).** For G ≤ S_N, breadth-first search on the orbit decides blurred reachability and the shortest length. The shortest length is at most |G·x| − 1 ≤ N! − 1. A finite hidden set M = Γ^N ∪ Q only simulates space-bounded computation. This is the obstruction in the draft.
2. **Theorem 2 (NP-complete).** Blurred reachability for permutation groups given by generators is NP-complete. Membership uses Schreier–Sims. Hardness is a reduction from 3-SAT with two colours and commuting involutive generators.
3. **Lemma 3 and Theorem 4 (rigorous undecidable version).** Take a reversible Turing machine with parity-doubled states. Each rule gives an involution of the countable configuration set. The orbit of the start configuration is exactly its computation chain. A visible halting state is reachable if and only if the machine halts. For a universal reversible machine the problem is undecidable and recursively enumerable, and its complement is not recursively enumerable.
4. **Theorem 5 (Busy-Beaver-type growth).** The shortest click length equals the halting time. Its maximum over inputs of size ≤ n exceeds every computable function infinitely often. The shortest length is still a partial computable function, and each bounded question "length ≤ k?" is decidable.

## Files

- `paper.pdf`, `paper.tex`: statements and proofs.
- `replay.py`: dependency-free checks. It covers the 3-SAT reduction on 300 random formulas and the reversible-machine click group (involutions; shortest click length equal to halting time). It also checks a reversible non-halting control machine.
- `verification.txt`: output of `python replay.py`.

```sh
python replay.py
```

## Credit and reuse

The click game, its group-theoretical framework and the draft plan are due to Alexandru Horváth (UMFST Târgu Mureș). This note completes the draft along the lines it proposes, and it identifies where finiteness must be dropped.

If you build on this work, please credit Vlad-Andrei Pomirleanu and cite the result or the specific file you used. If you are unsure how to cite it or need different terms, [please get in touch][reuse-contact].

© 2026 **Vlad-Andrei Pomirleanu** · [MIT for code and formal proofs](../../../LICENSE) · [CC BY 4.0 for original text and figures][cc-by]

[reuse-contact]: https://github.com/sparklesviii23/solved-conjectures/issues/new
[cc-by]: https://creativecommons.org/licenses/by/4.0/

[↑ Solved Conjectures · The whole ledger](../../../README.md#ledger)
