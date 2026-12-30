# Erdős–Fajtlowicz: the four-vertex common-neighbor question

**Result: disproved.** For every fixed `r` and every `ε>0`, at every sufficiently large order `n` there is a triangle-free graph in which every independent set of at most `r` vertices has a common neighbor, but no vertex has degree `ε n` or more.

## Original question

Does the common-neighbor property for independent **four**-sets force the maximum degree to be a fixed positive fraction of the number of vertices? See [Erdős (1979), §1](https://www.renyi.hu/~p_erdos/1979-08.pdf#page=1) and the explicit `I_4` formulation in [Erdős–Pach (1985), p. 308](https://users.renyi.hu/~p_erdos/1985-29.pdf#page=2). The same argument answers Erdős's [1984 question, §11](https://old.renyi.hu/~p_erdos/1984-11.pdf#page=9) about whether *some* fixed `r>3` suffices. It does not concern the stronger condition that **all** independent sets, of unbounded sizes, have common neighbors.

## Files

- [Proof.md](Proof.md): the written disproof, including the elementary Ramsey seed argument and the induced embedding derived from Carter.
- [lean/BlowUp.lean](lean/BlowUp.lean): kernel-checked reduction, including preservation of common neighbors, the degree bound, and the theorem at every sufficiently large order. The Ramsey seed and extension-host principles are **explicit hypotheses** of the Lean theorem; this folder does not claim an end-to-end Lean disproof.
- [verify.py](verify.py): exact finite replay of the blow-up and balanced-fiber degree bound on a small fixture. It is not a proof of either input or an exhaustive search for the result.
- [LOG.md](LOG.md): original target, proof milestones, alternate route and provenance.
- [Research thread #58](https://github.com/sparklesviii23/solved-conjectures/issues/58): discussion and verification milestone.
- [verification.txt](verification.txt): replay output and hashes.

## Replay

Run `bash verify.sh` here with Python 3 and Lean 4.19.0 (the pinned Elan toolchain). To use a non-Elan Lean binary, set `LEAN=/path/to/lean`. No Mathlib is needed.

## Credit and scope

Proof package by Vlad-Andrei Pomirleanu, with AI-assisted discovery and auditing. The short reduction uses [Daniel Carter, Theorem 1.1, arXiv:2611.38718v2](https://arxiv.org/abs/2611.38718v2). Carter credits GPT-6.2 Sol with his original construction and provides a [separate Lean companion](https://github.com/dcartermath/ectf) for his existence theorem. That companion is not imported by the Lean file here. No priority claim or external referee review is asserted.

## Credit and reuse

If you build on this work, please credit Vlad-Andrei Pomirleanu and cite the result or the specific file you used. If you are unsure how to cite it or need different terms, [please get in touch][reuse-contact].

© 2026 **Vlad-Andrei Pomirleanu** · [MIT for code and formal proofs](../../../LICENSE) · [CC BY 4.0 for original text and figures][cc-by]

[reuse-contact]: https://github.com/sparklesviii23/solved-conjectures/issues/new
[cc-by]: https://creativecommons.org/licenses/by/4.0/

[↑ Solved Conjectures · The whole ledger](../../../README.md#ledger)
