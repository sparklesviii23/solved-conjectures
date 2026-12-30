# NUMTHEORY-36: Conjecture 5

**Status: PROVED**

Source: Cristina Ballantine, Mircea Merca, *$6$-regular partitions: new combinatorial properties, congruences, and linear inequalities* (2023), [arXiv:2302.01253](https://arxiv.org/abs/2302.01253). Field: Number Theory & Combinatorics.

## Statement

Text as it appears in the source (copied from the PDF text layer; formulas can be imperfect):

> Conjecture 5. For n ⩾ 0, k > 0, (−1)^k ( γ_n − Σ_{j=−(k−1)}^{k} (−1)^j Q2(n − j(3j − 1)/2) ) ⩾ 0.  [γ_n = ρ_m if n = m(m + 1), m ∈ N0, else 0.]

## Result

Proved for all k >= 1 (Conjectures 5 and 6 of arXiv:2302.01253). The series equals gamma^k(q) F(q), gamma^k = Liu's tail over (1-q^3)(1-q^5)(1-q^7), F = Q2(1-q^3)(1-q^5)(1-q^7) = (1+q)(1-q^10)(1-q^14)G/(q^18;q^12)_inf with G = sum q^{k^2+8k}/(q^2;q^2)_k. F >= 0 via G's expansion (terms k >= 7 manifestly positive, k <= 6 by an exact rational-function certificate). gamma^k >= 0 for k >= 5 by Liu's Theorem 2.2 (K = 10, N^k computed; code reproduces Liu's table) plus a finite check; k = 3, 4 by matching the single negative coefficient at a lag t with (1-q^t)F >= 0; k = 1, 2 by exact certificates for p*X/(1-q^18) and p(1+q)/((1-q^2)(1-q^4)(1-q^6)(1-q^8)(1-q^12)(1-q^18)) with p the truncation of gamma^k past its last negative coefficient. Conjecture 6 for k follows from Conjecture 5 for k+1.

## Files

* [`paper.pdf`](paper.pdf): the note with the full argument.
* [`paper.md`](paper.md): the same note in Markdown.
* [`paper.tex`](paper.tex): LaTeX source.
* [`code/`](code/): scripts for the computations.

## Replay

Run from this folder:

```bash
python3 -I code/identity.py; python3 -I code/certX.py 6; python3 -I code/liu.py 3 5 7 check; python3 -I code/match.py; python3 -I code/small_k.py
```

## Credit and reuse

If you build on this work, please credit Vlad-Andrei Pomirleanu and cite the result or the specific file you used. If you are unsure how to cite it or need different terms, [please get in touch][reuse-contact].

© 2026 **Vlad-Andrei Pomirleanu** · [MIT for code and formal proofs](../../../LICENSE) · [CC BY 4.0 for original text and figures][cc-by]

[reuse-contact]: https://github.com/sparklesviii23/solved-conjectures/issues/new
[cc-by]: https://creativecommons.org/licenses/by/4.0/

[↑ Solved Conjectures · The whole ledger](../../../README.md#ledger)
