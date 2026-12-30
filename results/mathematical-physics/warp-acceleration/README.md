# How a warp drive can speed up, turn and stop

**Short answer.** A warp shell is a hollow body with a flat, calm cabin inside. It is slower than light and uses only matter with positive energy. This folder gives explicit solutions of the Einstein equations in which such a ship accelerates, turns and stops. The cabin keeps its size, the passenger is weightless for the whole trip, and the fuel use comes as near to the ideal rocket limit as desired.

**Status.** Proved in classical general relativity for a wall that is given by its energy, momentum and stress. The upper limit of the acceleration is proved in Newtonian gravity, and at leading order for light relativistic ships. Not peer reviewed.

## The questions

Two papers from 2026 gave the first exact accelerating ships (Le, arXiv:2606.22531; Bolívar, Abellán and Vasilev, arXiv:2612.29547). They left questions open. Here are answers to five of them.

| Question | Answer |
|---|---|
| Must the cabin shrink when the ship gains speed? | No. One wall of constant size is sufficient, for each speed below light. |
| Can the ship turn while the engine runs, with a weightless passenger? | Yes, along each smooth curve of velocities. |
| What is the least fuel when gravity is fully included? | The limit of the ideal rocket, $`e^{-L}`$, where $`L`$ is the total change of rapidity. Exact ships come as near to it as desired. The earlier exact ships had $`e^{-3L}`$. |
| How strongly can the ship accelerate with a weightless passenger? | At most $`GM/(3R^2)`$, for wall mass $`M`$ and cabin radius $`R`$. This is proved in Newtonian gravity, and at leading order for light relativistic ships that satisfy the strong energy condition. Exact relativistic ships approach this value. |
| Can the passenger steer in real time from the cabin? | Yes, the geometry permits it. A decision changes nothing outside its own future light cone. No schedule must be fixed before the flight. |

For 1 g, the wall must weigh at least 35 million tonnes per square metre of cabin wall.

## What was known

The upper limit for the remaining mass and the exact shells with a photon-rocket outside are results of Le. The first freely falling passenger is from Bolívar, Abellán and Vasilev. The best efficiency of engines that use only gravitational waves is from Fell (arXiv:2612.13617). `PROOF.md` gives the credits at each step.

## Limits

- No known material is shown to have the stresses of the wall. The stability of the wall is not proved.
- The ships are slower than light and the maneuvers are slow.
- No sharp acceleration limit is proved for heavy, compact ships.

## Files

- [paper.pdf](paper.pdf): the paper. [PROOF.md](PROOF.md): exact statements and proofs. [problem.md](problem.md): the questions and their sources.
- `verify.sh`: runs all checks in about 25 seconds (Python with numpy, scipy, sympy). `verification.txt` is the saved output.
- `drive.py`: the explicit metric of the ship. `jets.py`: exact differentiation and the Einstein tensor.
- `test_*.py`: the seven test programs. `build_paper.sh`: builds the paper (pandoc, tectonic).
- [notes/research-record.md](notes/research-record.md): the research record, with failed attempts.

## Credit and reuse

If you build on this work, please credit Vlad-Andrei Pomirleanu and cite the result or the specific file you used. If you are unsure how to cite it or need different terms, [please get in touch][reuse-contact].

© 2026 **Vlad-Andrei Pomirleanu** · [MIT for code and formal proofs](../../../LICENSE) · [CC BY 4.0 for original text and figures][cc-by]

[reuse-contact]: https://github.com/sparklesviii23/solved-conjectures/issues/new
[cc-by]: https://creativecommons.org/licenses/by/4.0/

[↑ Solved Conjectures · The whole ledger](../../../README.md#ledger)
