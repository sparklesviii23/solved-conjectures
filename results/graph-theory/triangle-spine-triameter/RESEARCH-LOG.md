# Research log
- 2026-12-07: Screened the AutoGraphForge catalogue and found a thirteen-vertex chordal, claw-free graph with a three-vertex distance witness and a five-vertex outer-connected dominating set.
- 2026-12-07: Exact verification measured triameter 19 and outer-connected domination number 5. Lean 4.19.0 checked finite certificates for the class hypotheses and the inequalities needed for the disproof. See [verification](verification.txt) and the [proof](README.md).

- 2026-12-07: Shrunk the witness to ten vertices and proved the exact maximum triameter at each outer-connected domination number in the connected chordal claw-free class. See the [sharp bound and equality construction](sharp-bound.md) and [finite replay](verify-diamonds.js). The new extension is not formalized in Lean.
