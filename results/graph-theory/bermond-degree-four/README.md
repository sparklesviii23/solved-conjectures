# Bermond's Lobster Conjecture: maximum degree four

Credit: **sparklesviii**

## Result

Bermond posed the conjecture in 1979. Every finite lobster tree of maximum degree at most four has a graceful labeling. The result has no bound on the number of vertices. The proof uses a finite certificate and a mathematical induction. The full conjecture has no degree limit. This folder does not prove that conjecture.

A lobster is a tree with a path such that each vertex is at distance at most two from the path. For a tree with $n$ vertices, a graceful labeling assigns the labels $0,\ldots,n-1$ once each. The absolute differences on the edges are $1,\ldots,n-1$, once each.

## Check the result

Run the commands from this folder:

```sh
node verify.cjs
lean CertificateArithmetic.lean
```

The first command requires Node.js 18 or later. It checks the label data and the finite induction conditions. It does not search for labelings. An invalid certificate gives a nonzero exit status.

The Lean file uses Lean 4.19.0 and requires no Mathlib. It proves the label arithmetic for the block joins and the arithmetic condition for long gaps. It does not check the certificate tables or formalize the full theorem. The full proof uses the JavaScript check together with [the proof notes](PROOF.md).

The verifier reports these counts:

| Item | Count |
| --- | ---: |
| Distinct block keys | 45,498 |
| Distinct labeled-tree keys | 9,092 |
| Frontier words | 1,317 |
| Finite join checks | 499,289 |
| Direct checks in exceptional contexts | 2,350 |

## Files

- `verify.cjs`: Exact certificate checker.
- `data/blocks.txt`: Block labels and their input and output values.
- `data/trees.txt`: Graceful labels for specific trees.
- `data/frontier.txt`: Suffix words used in the induction.
- `PROOF.md`: Encoding, join rules, and the proof that the finite check suffices.
- `CertificateArithmetic.lean`: Formal checks of local arithmetic.

## Related work

Akram Younso reported a finite-certificate proof for lobsters of maximum degree three. See [A finite certificate for graceful labelings of subcubic lobsters](https://hexagonmath.org/2611.01156v1). No priority claim is made here.

## Credit and reuse

If you build on this work, please credit Vlad-Andrei Pomirleanu and cite the result or the specific file you used. If you are unsure how to cite it or need different terms, [please get in touch][reuse-contact].

© 2026 **Vlad-Andrei Pomirleanu** · [MIT for code and formal proofs](../../../LICENSE) · [CC BY 4.0 for original text and figures][cc-by]

[reuse-contact]: https://github.com/sparklesviii23/solved-conjectures/issues/new
[cc-by]: https://creativecommons.org/licenses/by/4.0/

[↑ Solved Conjectures · The whole ledger](../../../README.md#ledger)
