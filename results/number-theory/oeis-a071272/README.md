# OEIS A071272: the adjacent-digit criterion

**Original question.** Which odd-length palindromes remain palindromes after multiplication by 11, and is checking just the middle pair enough?

**Source:** [OEIS A071272](https://oeis.org/A071272)

**Research thread:** [Research thread #31](https://github.com/sparklesviii23/solved-conjectures/issues/31).

An odd-length decimal palindrome belongs to [A071272](https://oeis.org/A071272) exactly when **every** adjacent pair of digits sums to at most 9. The middle-pair test fails at 19091: its central pair sums to 9, but 19091 × 11 = 210001 is not a palindrome.

The [paper](paper.pdf) proves the complete integer result and its base-b, shift-s generalization. The no-overflow carry lemma overlaps the [Carry-Free Palindrome theorem](https://github.com/nkc-daiki/196-carry-asymmetry/blob/main/paper.tex) for reverse-and-add; no priority is claimed.

- [Paper PDF](paper.pdf) · [editable Markdown](paper.md) · [PDF builder](build_pdf.py)
- [Python classifier, generator, and replay](verify.py) · [test output](python-verification.txt)
- [Lean 4 source](lean/A071272.lean): reflected carry criterion, carry normalization, shifted symmetry, decimal adjacent-pair criterion at the column level, overflow arithmetic, and the numerical counterexample. The integer digit-representation and output-length bridge are in the written proof.
- **Lean status:** source-level audit only. A Lean executable was not available in the environment, so the source has not been kernel-checked and no Lean axiom audit is claimed.

## Reproduce

From this directory:

    python3 verify.py
    python3 verify.py --test 19091
    python3 verify.py --list --max-digits 3

With Lean 4 installed (the source targets v4.19.0 and uses only Std):

    cd lean
    lean A071272.lean

With ReportLab and DejaVu Serif fonts installed, run `python3 build_pdf.py` to regenerate the PDF. The exhaustive Python checks are corroboration, not a premise of the theorem.

## Credit and reuse

If you build on this work, please credit Vlad-Andrei Pomirleanu and cite the result or the specific file you used. If you are unsure how to cite it or need different terms, [please get in touch][reuse-contact].

© 2026 **Vlad-Andrei Pomirleanu** · [MIT for code and formal proofs](../../../LICENSE) · [CC BY 4.0 for original text and figures][cc-by]

[reuse-contact]: https://github.com/sparklesviii23/solved-conjectures/issues/new
[cc-by]: https://creativecommons.org/licenses/by/4.0/

[↑ Solved Conjectures · The whole ledger](../../../README.md#ledger)
