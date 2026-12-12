**N22 package, four dimensions: self-contained proof of v₄ ≥ 3/5 and an independent check of the flagged-Hesse threshold.** No new bound. The proved range is 3/5 ≤ v₄ ≤ t₄ ≈ 0.78233002283306, and flagged-Hesse extremality remains open.

[Commit 6942ba61](https://github.com/sparklesviii23/solved-conjectures/commit/6942ba616cf90121cd9fdc1a03f45f3bac40e99a) · [paper (PDF)](https://github.com/sparklesviii23/solved-conjectures/blob/6942ba616cf90121cd9fdc1a03f45f3bac40e99a/research/hesse-n22/n22-package/paper/n22-paper.pdf) · [4D ledger](https://github.com/sparklesviii23/solved-conjectures/blob/6942ba616cf90121cd9fdc1a03f45f3bac40e99a/research/hesse-n22/n22-package/notes/ledger-4d.md) · [CI run](https://github.com/sparklesviii23/solved-conjectures/actions/runs/48985958456)

**Exact, computer-assisted:**
- Part I gives the complete #89 ququart proof. It covers the transfer lemma, with qutrit simulation at 7/10 on the complement of a planted ray. Both identity coefficients are (1−3/5)/4 = (1−7/10)/3 = 1/10, so the mismatch term vanishes.
- It also covers the two-column tail m ≤ 43/100, with surplus 173013/664665800.
- The 16 profiles hold 661 cells and 241715 pair polynomials, recounted from the JSON. `verify_transfer.pyz` passes in 60 s, and seven corruptions are rejected.
- Jointly real ququart inputs reach 61/100 (`verify_spare.pyz` passes).
- Flagged Hesse t₄: the written proof is reconstructed, with 15 symmetry classes and 14 rational dual certificates. A new independent checker confirms the duals exactly, with no rounding allowance. It also confirms irreducibility of the sextic (mod 7) and six real roots, of which t₄ is the largest. The same sextic was derived first by 0xVora (upstream #67); this is a confirmation, not a priority claim.

**Corrections and negative findings:**
- `hesse_landmark.py` is byte-identical to `verify_threshold.py`, so it is not an independent replay.
- `workspace/README.md` and `NEXT-PROOF-TARGET.md` still present the bracket 0.7823298 ≤ v*(H) ≤ 984293/1258155 as current; the exact threshold in the same commit supersedes it. `RESEARCH-LOG.md` item 5 gives ≈0.785523 for the tetrahedron direct sum; the exact value is 0.78558330492978….
- Nine 4D results have verifiers or data only in release `hesse-research-2026-12-02`. One of them, rank-one five outcomes at 4/5, now replays from the release with digest checks. The other eight are listed as source-only in the ledger.
- `Ququart.md` treats the 0.79145 whitened flagged frame, not the 59/100 material.

**Lean:** the contact reduction (`N22.contact_reduction`) is proved for every d, d = 4 included. v₄ ≥ 3/5 itself is not formalized.

Replay:
```sh
cd "$(mktemp -d)"
python3 -ISB "$R/free-mass-cover/ququart/transfer/verify_transfer.pyz"
python3 -ISB "$R/verify_threshold.py"
```
