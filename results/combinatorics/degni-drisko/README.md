# Gray-ordered binary necklaces at arbitrary lengths

**Status:** All-length proof candidate (27 November 2026); independent review and end-to-end Lean formalization pending.

**Source:** C. Degni and A. A. Drisko, *Gray-ordered binary necklaces*, Electronic Journal of Combinatorics 14 (2007), R7, [Conjecture 3.12](https://doi.org/10.37236/926).

For every positive length n, consecutive canonical binary necklaces in reverse reflected Gray order have Hamming distance one unless the predecessor is a proper power of an odd primitive necklace.

The proposed argument eliminates periodic endpoints, uses an exact finite sieve of symmetric intervals, and extends the previously developed odd-prime local reflection argument to occupied-interval boundaries. The exceptional endpoint must be deleted by exactly one admissible window, not just one maximal window.

## Verification reported in the supplied package

- Three standalone Lean 4.36.0 files passed with `--trust=0`, covering the executable conjecture statement, initial lengths, Gray-rank step and conditional endpoint reflection.
- The 30-module companion project reportedly checks generalized `reflection_gap` and `gap_hamming_one` under explicit geometric hypotheses.
- Finite replays report 1,402,934 ordinary gaps, 1,178 exceptional gaps through length 25 and 427,614 prefix-order interval comparisons. These are diagnostic, not inputs to the universal proof.

The full necklace-to-window reduction is written mathematics and is not formalized end to end. The manuscript credits the earlier odd-prime result and is an AI-assisted research draft, not a statement of publication or priority.

**Upload status:** Research entry created; original PDF, LaTeX, Lean, audit and replay files are pending transfer from the supplied archive. No claim of a complete repository package is made yet.
