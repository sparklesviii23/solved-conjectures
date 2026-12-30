# Lee–Yang covering research handoff

**Status: the full conjecture is open.** The archive records restricted theorems, proof arguments, exact replays, and barriers to proposed proof strategies. It is not a manuscript or a claim of priority. Some research notes are exploratory; a passing replay checks its numerical or combinatorial certificates, not every analytic inference.
[Research Issue #48](https://github.com/sparklesviii23/solved-conjectures/issues/48)

## Original question

For a finite cover H → G of a connected loopless finite graph, with positive ferromagnetic Ising couplings inherited from G, does the first positive uniform imaginary-field Lee–Yang zero satisfy t_H ≤ t_G, with equality only for trivial covers? See [Watanabe, Conjecture 1](https://arxiv.org/abs/2612.02542v1). The source already proves, among other cases, double-cover towers, a weak-temperature criterion, and cycle rank at most four. The coupling-monotonicity reference includes the [Camia–Jiang–Newman erratum](https://arxiv.org/abs/2611.09151).

## Start here

- [Research log](RESEARCH-LOG.md) distinguishes closed families from remaining cases.
- [Matched pentagons](research/lyj10-matched-pentagon-covers.md): all connected nontrivial finite covers when every e^(2J_e) lies in [3.95, 4.05].
- [Petersen coupling ranges](research/lyj09-petersen-temperatures.md): all sheets above the strong threshold and a concrete weak-coupling obstruction to the single-pendant-path method. [All triples, all uniform couplings](research/lyj07-petersen-alltemperatures.md).
- [High-girth Petersen covers](research/petersen-branching-witness.md): all uniform positive couplings at girth ≥13; includes the 25-interval certificate.
- [Local edge](research/deleted-edge-double-towers.md), [vertex](research/deleted-vertex-double-towers.md), and [open-chain](research/lee-yang-open-two-cell.md) certificates extend beyond Petersen and apply without a global girth bound.
- [A two-port reduction](research/lyg10-bounded-bandwidth-and-two-port-strip.md) and [the clipped crossing test](research/lyh02-two-port-monotone-and-band-edge.md) provide a precise global target, not a solution.
- [Replay instructions and results](REPLAY.md). Standalone JavaScript uses Node.js; no third-party packages are necessary for the included JavaScript checks.

Files were collected from the recoverable research artifacts. The archive excludes private conversation logs, supervisor state, credentials, and unrelated work. If a research note lists a check not separately included, use its stated construction for reconstruction; see REPLAY.md for the scripts actually bundled.

## Credit and reuse

If you build on this work, please credit Vlad-Andrei Pomirleanu and cite the result or the specific file you used. If you are unsure how to cite it or need different terms, [please get in touch][reuse-contact].

© 2026 **Vlad-Andrei Pomirleanu** · [MIT for code and formal proofs](../../LICENSE) · [CC BY 4.0 for original text and figures][cc-by]

[reuse-contact]: https://github.com/sparklesviii23/solved-conjectures/issues/new
[cc-by]: https://creativecommons.org/licenses/by/4.0/

[↑ Solved Conjectures · The whole ledger](../../README.md#ledger)
