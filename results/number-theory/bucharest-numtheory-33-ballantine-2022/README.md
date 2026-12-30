# NUMTHEORY-33: Conjectures 2-4

**Status: PROVED**

Source: Cristina Ballantine, Mircea Merca, Cristian-Silviu Radu, *Parity of 3-regular partition numbers and Diophantine equations* (2022), [arXiv:2212.09810](https://arxiv.org/abs/2212.09810). Field: Number Theory & Combinatorics.

## Statement

Text as it appears in the source (copied from the PDF text layer; formulas can be imperfect):

> Conjecture 2. For n ⩾ 0 and p ≡ 13, 17, 19, 23 (mod 24), b_{3,e}(2(p^2 n + pα − 24^{−1})) ≡ 0 (mod 2), b_{3,o}(2(p^2 n + pα − 24^{−1})) ≡ 0 (mod 2), where 1 ⩽ α ⩽ p − 1 and 24^{−1} is taken modulo p^2. [Conjectures 3, 4 analogous for p ∈ P, p ≡ 1, 7 (mod 24) and p ∈ {7, 31}.] (pdftotext rendering 'b3,e 2 (p2 n + pα − 24−1)' read as b_{3,e}(2(...)), by analogy with Theorem 1.3 on b3(2n).)

## Result

Conjectures 2, 3, 4 proved. Mod 2, b_{3,e}(2n) (resp. b_{3,o}(2n)) equals the number of representations 24n+1 = m^2+24k^2 with m>=1, m = +-1 (resp. +-5) mod 12, k>=0, k=0 or 3 not dividing k (2-dissection, Borwein Lambert series, one mod-4 congruence of weight-1 forms on Gamma_1(576) checked to the Sturm bound). A ray class group of Q(sqrt-6) modulo (12, 6sqrt-6) then gives: inert p (Conj 2); p in P, p = 1,7 mod 24, since p and its conjugate lie in one ray class (Conj 3); p = 7, 31, where the class ratio has order 3 (Conj 4). Conj 4 holds with 24^{-1} = -(p^2-1)/24 (the paper's sign convention); with 24^{-1} in [0,p^2) it is false: b_{3,e}(200) = 11362166019 is odd (p=7, alpha=3).

## Files

* [`paper.pdf`](paper.pdf): the note with the full argument.
* [`paper.md`](paper.md): the same note in Markdown.
* [`paper.tex`](paper.tex): LaTeX source.
* [`code/`](code/): scripts for the computations.

## Replay

Run from this folder:

```bash
cd code && python3 -I red.py && python3 -I count.py 20000 && python3 -I raycls.py && python3 -I conj4neg.py && python3 -I direct.py 1000 100
```

## Credit and reuse

If you build on this work, please credit Vlad-Andrei Pomirleanu and cite the result or the specific file you used. If you are unsure how to cite it or need different terms, [please get in touch][reuse-contact].

© 2026 **Vlad-Andrei Pomirleanu** · [MIT for code and formal proofs](../../../LICENSE) · [CC BY 4.0 for original text and figures][cc-by]

[reuse-contact]: https://github.com/sparklesviii23/solved-conjectures/issues/new
[cc-by]: https://creativecommons.org/licenses/by/4.0/

[↑ Solved Conjectures · The whole ledger](../../../README.md#ledger)
