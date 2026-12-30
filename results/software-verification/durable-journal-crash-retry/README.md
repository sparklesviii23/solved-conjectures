# Durable journal under crash and retry

**Proved in the stated sequential model.** Starting from boot, any finite history of staging, committing, crashing, and recovering leaves exactly one record for each request ID emitted by the reference commit semantics. Previously durable IDs are never lost, and no other ID can appear.

[Lean source](DurableJournal.lean) · [Replay](verify.sh) · [Verification record](verification.txt)

## Model

There is one volatile pending request ID and an append-only durable journal. The implementation deduplicates IDs. An independent reference semantics tracks only online status and the pending ID, and emits every online commit candidate without deduplicating. The proof combines exact membership against this reference with journal uniqueness. It also proves that a crash clears an uncommitted staged request and that crash, recovery, and retry do not duplicate a recorded ID.

## Limits

The model assumes sequential execution, an atomic durable append, and meaningful unique request IDs. It does not formalize hardware persistence, concurrent writers, a message broker, or exactly-once external side effects. This result goes beyond the separate [AutoPrize two-counter challenge](../autoprize-message-audit-completeness/README.md); it is not an AutoPrize entry.

Run `bash verify.sh` with Lean 4.36.0. No Mathlib is needed. Developed with AI assistance.

## Credit and reuse

If you build on this work, please credit Vlad-Andrei Pomirleanu and cite the result or the specific file you used. If you are unsure how to cite it or need different terms, [please get in touch][reuse-contact].

© 2026 **Vlad-Andrei Pomirleanu** · [MIT for code and formal proofs](../../../LICENSE) · [CC BY 4.0 for original text and figures][cc-by]

[reuse-contact]: https://github.com/sparklesviii23/solved-conjectures/issues/new
[cc-by]: https://creativecommons.org/licenses/by/4.0/

[↑ Solved Conjectures · The whole ledger](../../../README.md#ledger)
