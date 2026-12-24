# Research record

- **Goal:** answer the five questions in problem.md with exact spacetimes and sharp limits.
- **Assumptions:** classical general relativity; the wall is given by a stress-energy tensor that satisfies DEC and SEC; test passenger; Newtonian gravity, or light ships at leading order with SEC, for the upper bound on acceleration.
- **Result:** Theorems 1-4 in PROOF.md. Main step: use the passenger's retarded time u as coordinate, keep the cabin exactly flat, take a Robinson-Trautman null-dust metric outside, and interpolate inside a thick wall. The strict energy conditions of the static wall survive slow maneuvers.
- **Failed attempts:** (1) the first question (accelerate with positive energy at all) was already answered in 2026. (2) A theorem on gravitational-wave engines (2/3 for quadrupole, zeros of Jacobi polynomials) was derived and tested, then found in arXiv:2612.13617 and removed. (3) Test burns that ignored the falling mass broke the energy conditions; the thrust must scale with the mass. (4) A thin shell cannot be used for turns: without symmetry the junction to a flat cavity is overdetermined. (5) For a thin wall with an exact monopole outside, the best value found was about 0.270 $`GM/R^2`$ (tear-drop wall); a thick wall removes this limit.
  (6) The first version claimed the acceleration limit for all light relativistic ships; with DEC alone this is false at first order (0.415 instead of 1/3).
- **Units and provenance:** G = c = 1 in all programs; SI values use G = 6.6743e-11, c = 2.99792458e8, g = 9.80665. No observational data.
- **Numerical controls:** a burn that is far too fast must violate DEC (it does); cavity and outside are compared with exact expressions; the acceleration limit is checked by linear programming.
- **Evidence:** PROOF.md, verification.txt.
- **Replay:** `PY=<python> ./verify.sh`
- **Next test:** a constitutive law for the wall and stability; a sharp acceleration bound for compact ships; an exact ship driven only by gravitational waves.
