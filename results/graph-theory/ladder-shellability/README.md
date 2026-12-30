# Shelling cut complexes of circular and Möbius ladders

Credit: **sparklesviii**

## Question and result

[Agarwal, Basak, Dubey, and Ghosh, Question 9.3](https://arxiv.org/html/2612.16996v1#S9.SS3) asks whether the ordinary cut complexes of both ladder types are shellable for every number of rungs n ≥ 5 and every cut parameter 3 ≤ k ≤ 2n − 5.

The answer is yes in this range. The proof constructs a shelling order. It splits the order into cuts that contain a fixed rung vertex and cuts that omit it. It uses exact finite-state checks to validate rules for strips of arbitrary length. A separate finite graph replay checks the full order on small ladders.

## Read the proof

1. [Rooted strip](comb_ladder_01_root.md): Order cuts that contain the fixed vertex but omit its rung mate.
2. [Relative shelling](comb_ladder_01_relative.md): Append cuts that contain both vertices of that rung.
3. [Open strips](comb_ladder_01_open.md): An auxiliary order for two cases in the last step.
4. [Final extension](comb_ladder_05_link.md): Append cuts that omit the fixed vertex.

## Replay

Run with Python 3.10 or later and keep assertions enabled.

```sh
python3 comb_ladder_01_root.py
python3 comb_ladder_01_open.py
python3 comb_ladder_05_link.py
python3 comb_ladder_01_relative.py 9
python3 comb_ladder_05_replay.py 9
```

The first three programs exhaust the finite states in the proof. Only the graph regressions have a bound on the number of rungs. The [walk certificate](WalkCertificate.lean) proves a general weight bound for walks in a state graph. The [rooted tables](RootedTable.lean) check this bound on the two generated rooted-strip graphs with `native_decide`. Run `python3 export_rooted_certificate.py` to regenerate the tables. Lean does not check how the tables represent the shelling conditions, the other strip graphs, or the full theorem. Run `lake update` and `lake exe cache get`. Then run `lake env lean WalkCertificate.lean` and `lake env lean RootedTable.lean`. See the [verification log](verification.txt). No priority claim is made.

## Credit and reuse

If you build on this work, please credit Vlad-Andrei Pomirleanu and cite the result or the specific file you used. If you are unsure how to cite it or need different terms, [please get in touch][reuse-contact].

© 2026 **Vlad-Andrei Pomirleanu** · [MIT for code and formal proofs](../../../LICENSE) · [CC BY 4.0 for original text and figures][cc-by]

[reuse-contact]: https://github.com/sparklesviii23/solved-conjectures/issues/new
[cc-by]: https://creativecommons.org/licenses/by/4.0/

[↑ Solved Conjectures · The whole ledger](../../../README.md#ledger)
