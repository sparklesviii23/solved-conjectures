# Message-pipeline audit completeness

**Proved for the AutoPrize model.** Starting with at least as many audit records as mutations, any finite sequence of modeled requests preserves that inequality.

[Official challenge](https://autoprize.org/challenges/z1-closure-full-msg-eos-closure-audit) · [Accepted proof](https://autoprize.org/api/impossible/proof?id=3439) · [Lean source](Solution.lean) · [Verification record](verification.txt)

A mutation increments both counters; other requests change neither. Induction on the request history gives the invariant. Despite the pipeline title, the exact Lean specification models two counters and does not verify any deployed broker. Developed with AI assistance and submitted as `sparklesviii23`.

Run `bash ../verify-autoprize.sh .` from this directory with Lean 4.36.0, Python 3, and curl. See the [separate crash-and-retry model](../durable-journal-crash-retry/README.md) for a stronger result.
