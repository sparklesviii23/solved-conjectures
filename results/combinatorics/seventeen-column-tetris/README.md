# Seventeen-Column Tetris

**Proved, with sharp constant.** [Robert Hochberg's conjecture after Theorem 4](https://arxiv.org/pdf/1403.6730#page=5) says the least number (M(9,n)) of unfilled cells when packing T-tetrominoes in a $9\times n$ rectangle is at most $\lfloor n/17\rfloor+6$ for every $n\ge2$. The bound is attained at (n=14) and infinitely often. The code also verifies all three companion bounds after Theorem 5, for widths 5, 7 and 11. The unrestricted gap cap is a different question.

[Proof and exact recurrence](PROOF.md) · [Python verifier](verify.py) · [Recorded output](verification.txt) · [Research updates](RESEARCH-LOG.md)

Replay: `python3 verify.py` (Python standard library only). This is an all-length proof using a finite exact computation and induction, not empirical verification up to a cutoff. The title is a descriptive nickname. No earlier resolution of these fixed-width bounds surfaced in our search; no priority or peer-review claim.

## Exact gap counts, not just upper bounds

These tables answer the exact-error-function question posed in [Hochberg, §5.1](https://arxiv.org/pdf/1403.6730#page=15). Use `M(w,n) = floor(n/p) + e_w(n)`. For `n < s` use the prefix entry at index `n` (starting at 0); for `n ≥ s` use the cycle entry at index `(n−s) mod p`. Length zero just records the empty board. The table covers every positive length.

| Width | Least eventual period p | Earliest onset s | Prefix | Cycle |
|---:|---:|---:|:---|:---|
| 5 | 5 | 16 | `0,5,2,3,4,4,1,2,3,4,0,1,2,3,4,4` | `1,2,3,4,0` |
| 7 | 7 | 11 | `0,7,2,5,4,3,2,4,3,2,5` | `4,3,2,0,3,2,1` |
| 9 | 17 | 28 | `0,9,2,3,4,5,2,3,4,5,2,3,4,5,6,3,4,4,1,6,3,4,5,6,3,4,5,6` | `3,4,5,6,3,4,4,5,2,3,4,5,2,3,4,5,2` |
| 11 | 35 | 23 | `0,11,2,5,4,3,2,5,4,3,6,5,4,3,6,5,4,3,6,5,4,3,2` | `5,4,3,6,5,4,7,6,5,4,7,6,4,3,6,5,4,3,6,5,4,3,6,5,4,3,6,5,4,3,6,5,4,3,6` |

**Why this is exact.** The original full-vector equality at columns `a` and `a+p` establishes the periodicity of the scalar excess from `a` onward. The verifier compares the formula to the scalar result at every column through `a+p`, which extends that periodicity back to `s`. It checks failure at `s−1`, proving the earliest onset for period `p`. It also checks that no cyclic shift shorter than `p` preserves the repeating word, proving the least eventual period. In fact no larger period can start earlier either: shifting a putative earlier tail forward by enough copies of its period would transport a failed equality at distance `p` into the eventual `p`-periodic tail.

**Replay.** Run `python3 verify.py` to check the full frontier certificate and the tables, or `python3 exact_gaps.py WIDTH LENGTH` for direct lookup. For example, a 9-by-1,000,000,000 rectangle needs exactly **58,823,532** gaps. `lean Period.lean` checks the abstract propagation of a commuting shift, not the concrete masks, graph of states, or table values.

**Separate global problem.** These strips do not settle the gap cap when both dimensions grow. [Torres and Vallejo (2024), Theorem 8 and conclusion](https://scienggj.org/2024/SciEnggJ%202024-vol17-no01-p128-133-Torres%20and%20Vallejo.pdf) bound that cap between 5 and 6; their remaining cases for the cap of 5 involve side residues (1,2) and (2,3) modulo 4, up to swapping dimensions.

## Follow-up audit of Theorem 7

[The 15 × 34 exception](width-15-audit/README.md): the exact minimum is six holes, not two. A second explicit packing gives two holes at 13 × 26, agreeing with arXiv v2 and correcting the journal exception list. This does not resolve the global gap cap.

## Credit and reuse

If you build on this work, please credit Vlad-Andrei Pomirleanu and cite the result or the specific file you used. If you are unsure how to cite it or need different terms, [please get in touch][reuse-contact].

© 2026 **Vlad-Andrei Pomirleanu** · [MIT for code and formal proofs](../../../LICENSE) · [CC BY 4.0 for original text and figures][cc-by]

[reuse-contact]: https://github.com/sparklesviii23/solved-conjectures/issues/new
[cc-by]: https://creativecommons.org/licenses/by/4.0/

[↑ Solved Conjectures · The whole ledger](../../../README.md#ledger)
