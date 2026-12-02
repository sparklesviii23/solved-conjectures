# Random cycle structures: three expectation proofs and a counting correction

**Original question.** What are the asymptotic mean component count in nested cycle partitions, and the mean distinct and total cycle counts when cycle sizes form an initial interval?

**Source:** [Riedel 2026](https://combinatorialsums.risc.jku.at/papers/ncp-comp2.pdf) · [Riedel 2026](https://combinatorialsums.risc.jku.at/papers/dcs-statA.pdf) · [Riedel 2026](https://combinatorialsums.risc.jku.at/papers/dcs-statB.pdf)

**Research thread:** [Research thread #35](https://github.com/sparklesviii23/solved-conjectures/issues/35).

**Individual problem pages**

- [Nested Cycle Partitions](nested-components/README.md)
- [Initial-Interval Cycle Lengths](distinct-cycle-lengths/README.md)
- [Initial-Interval Total Cycles](total-cycle-count/README.md)

[Paper (PDF)](paper.pdf) · [Editable Markdown](paper.md) · [LaTeX](paper.tex)

- **A392471, nested components:** the expected number is asymptotic to
  (e^{-gamma/2}sqrt n), where (gamma) is Euler's constant.
- **A393036, distinct cycle lengths:** among permutations whose cycle-size
  set is an initial interval, the expected cutoff is asymptotic to (sqrt{2n}).
  The same proof disproves the separate proposed (n^{2/3}) scale for the
  log fraction of qualifying permutations; the correct leading term is
  (-sqrt{n/2}log n).
- **A392215, total cycles:** on the same conditioned distribution the
  expected total is also asymptotic to (sqrt{2n}).

The paper gives all-size analytic proofs. The [original proof notes](PROOFS.md)
include sources and the prior-work check. The three audits and the separate
[counting note](COUNT-ASYMPTOTIC.md) are also included.

Run the exact finite replay with `python3 replay.py`. The
[Lean companion](lean/RiedelCycles.lean) contains supporting arithmetic and
finite examples, not the asymptotic proofs. It was not kernel-checked in
the publishing environment. See [scope and build instructions](lean/README.md).
No priority claim or external refereeing is implied.
