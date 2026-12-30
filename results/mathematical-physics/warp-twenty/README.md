# Twenty open questions about warp drives

A warp drive is a bubble of moving space. Nothing in the geometry stops it at the speed of light. The price is the problem: the wall needs matter with negative energy. Papers on the subject leave many questions open. Is negative energy a defect of one design, or of all? Does the crew survive the starlight? What is left if the bubble breaks?

This folder answers twenty such questions with proofs. Each question comes from a statement in a paper or preprint. Most answers are limits, and none gives a drive that can be built. But some fears are not justified: a fast bubble does not destroy predictability at any finite time, and starlight does not burn the crew in steady flight.

- **[paper.pdf](paper.pdf)**: the story and the answers for a general reader in physics, with all proofs in the appendix
- [PROOF.md](PROOF.md): sources, exact statements, proofs and limits
- [problem.md](problem.md): the list of questions
- [verification.txt](verification.txt): output of the test programs

**Status.** 20 answers with proofs. Numerical tests support them, except for Result 8, Result 13 and part (b) of Result 16. Some answers are short corollaries of known theorems, and Result 3 is mostly known. The text of each result states this. Not peer reviewed.

NEC and DEC are the null and the dominant energy condition. $`v`$ is the speed of the bubble, $`R`$ the radius of the cabin, and the speed of light is 1.

| No. | Question | Answer |
|---|---|---|
| 1 | Can any drive of the standard class obey the energy conditions? | No. Each localized drive violates the NEC at each instant; exact integrals are given. |
| 2 | Does an expanding or closed universe open a loophole? | De Sitter space: no. With matter in the background: yes in principle, for sufficiently slow bubbles. |
| 3 | Do other geometries help: lapse, curved space, any shape? | No, if the outside is exactly flat and the trip stays in a bounded region (mostly known: Chruściel). |
| 4 | Does travel ahead of light always need negative energy? | Yes, and the generic condition is not necessary. |
| 5 | Can modified gravity replace exotic matter? | No, for all $`f(R)`$ with $`f'>0`$ and scalar-tensor gravity with $`\omega>-3/2`$. |
| 6 | Is the averaged null energy condition violated on complete light rays? | Yes, on the fastest ray, except for one special case in which the integral is zero. |
| 7 | Can a faster-than-light drive have a well-defined future? | Yes at each finite time. Theorem IV.7 of arXiv:2602.16495 does not hold. |
| 8 | Can a drive with positive mass cruise faster than light? | No, for steady isolated drives that obey the DEC (corollary of known theorems). |
| 9 | How much mass does speed cost? | Nothing for constant speed. The mass-to-velocity ratio has no positive lower limit. |
| 10 | Can the test signal of such a shell be had for much less mass? | Spherical shells of the same size: at most about 10 times less mass. |
| 11 | Is a warp field stable without support? | No. A caustic forms before $`2R/\max\vert V\vert`$. The necessary support is given exactly. |
| 12 | Can a better wall remove the instability at the front? | No. Growth faster than linear is unavoidable, but $`e^{\kappa t}`$ can become a power law. |
| 13 | What remains after a drive collapses? | If waves leave, the bill is paid by a negative remnant or by negative outgoing energy. |
| 14 | Does a drive glow in thin gas? | Not in exactly cold thin gas. Warm gas gets keV energies in the cabin. |
| 15 | Does a drive burn its destination and its crew? | The crew: no, at most $`(1+v)E`$ at each speed. Behind the exit: no limit for $`v>1`$. |
| 16 | What is the energy of a drive, and can it move without exhaust? | ADM energy zero. Without exhaust the drive must store the recoil with less energy than before. |
| 17 | Is there a simple test for exotic matter that needs no search? | Yes: one scalar from the shift. It is sufficient, but does not find all points. |
| 18 | What is the cheapest zero-expansion bubble if the field may extend outside? | $`\frac{3}{16}v^2R\,c^2/G`$ for a ball (limit of a known formula); Stokes drag for other cabins. |
| 19 | Which part of the motion is unavoidable if expansion is not? | Shear: $`\int\sigma^2\ge\frac{24}{11}\pi v^2R`$, the best possible value. |
| 20 | Can the negative energy of a curl-free drive be made as small as desired? | Yes, but only as $`1/\ln`$ of the outer radius. For a fixed size there is a positive limit. |

## Check

`PY=python3 ./verify.sh` runs five programs in about 30 seconds (numpy, scipy, sympy). The stored output is `verification.txt`. The tests support the formulas; they do not replace the proofs. Results 8 and 13 and part (b) of Result 16 have no numerical test.

`./build_paper.sh` builds the paper (pandoc, tectonic).

## Limits

- The results are statements about models in general relativity. They do not show that a warp drive can exist.
- Results 3 to 6 need a space that is exactly flat outside a bounded region. A drive with mass has a gravitational field outside; it is covered only by Result 8.
- Result 10 is a leading-order result for spherical shells. Result 12 is classical and does not contain the complete quantum stress. Results 14 and 15 do not treat the braking phase.
- The proofs use published theorems that are not proved again. The search for earlier answers was not exhaustive.
- The questions that remain open are at the end of [PROOF.md](PROOF.md).

## Credit and reuse

If you build on this work, please credit Vlad-Andrei Pomirleanu and cite the result or the specific file you used. If you are unsure how to cite it or need different terms, [please get in touch][reuse-contact].

© 2026 **Vlad-Andrei Pomirleanu** · [MIT for code and formal proofs](../../../LICENSE) · [CC BY 4.0 for original text and figures][cc-by]

[reuse-contact]: https://github.com/sparklesviii23/solved-conjectures/issues/new
[cc-by]: https://creativecommons.org/licenses/by/4.0/

[↑ Solved Conjectures · The whole ledger](../../../README.md#ledger)
