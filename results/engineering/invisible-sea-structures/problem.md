# Problem

**Question.** In linear water-wave theory, can a fixed structure (bodies, shaped seabed) be invisible, that is, send no scattered wave to infinity?

**Source of the question.** M. McIver, Q. J. Mech. Appl. Math. 67, 631 (2014), section 4: it "remains open" if any structure can be cloaked perfectly at one or more frequencies. J. N. Newman (2014) names a rigorous proof for or against as a goal for future research. R. Porter and J. N. Newman, J. Fluid Mech. 750, 124 (2014), give numerical evidence and discuss that the scattering of axisymmetric beds may have a non-zero limit.

**Known before.** McIver (2014): no transparency, also not to one plane wave, for structures with the John condition and connected free surface. Finite-dimension results of the same type for acoustic objects (Harrach, Pohjola, Salo; Griesmaier, Harrach; Arens, Griesmaier, Zhang). Two-dimensional examples with $`T=1`$ for small mixed beds (Bonnet-Ben Dhia, Nazarov, Taskinen) and numerically for steps and plates (Evans, McIver, Porter).

**Assumptions.** Linear, inviscid, one frequency, rigid fixed structures with volume, bounded horizontal extent, flat bed outside, fluid region with a Lipschitz boundary. Units: lengths in units of the water depth (rings) or of the depth of the centre (circle); $`K=\omega^2/g`$ in 1/length.

**Two cases.** Invisible to waves from all directions (perfect cloak), and invisible to a wave from one direction. Both are treated.

**Checks.** Two independent simulators for each geometry, energy identity, count of negative directions, published phases of Linton (2011), random structures. `./verify.sh`.
