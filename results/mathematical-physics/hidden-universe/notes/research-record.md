# Research record

- **Goal:** decide what an observer can find out about the whole universe when only complete solutions of the Einstein equations with ordinary matter are allowed.
- **Assumptions:** classical general relativity, dust with positive density, cosmological constant not negative, smooth initial data, maximal globally hyperbolic developments, units G = c = 1. Numbers for the standard model: H0 = 67.7 km/s/Mpc, matter fraction 0.31, flat.
- **Result:** Theorems 1 to 5 and Corollary 6 in PROOF.md.
- **Failed attempt:** for a general infinite universe, a finite one with the same observations was tried by closing the surface outside the observed part. The energy condition can fail in a thin collar, so Theorem 2(b) is given only for the standard flat model. The direction "finite to infinite" is general.
- **Evidence:** verification.txt (29 PASS lines, 0 problems); programs test_symbolic.py, test_neck.py, test_blackhole.py, test_outer.py, cosmic_numbers.py.
- **Corrections after an independent check (2026-12-23):** the last step of Theorem 5 used an open set that need not exist (now the data are chosen outside a set of measure zero); Theorem 3 had no argument that collapsed shells do not disturb the outer region (added, with test_outer.py); some remarks in sections 3, 6 and 7 claimed too much.
- **Numerical note:** the first version of the test of the outer region gave false alarms. Its time steps were as large as the hole, and near the neck the quantity theta is only about 6m^2. test_outer.py uses no interpolation and a variable that is regular at the neck.
- **Search for earlier work (2026-12-23):** web, arXiv, GitHub, Zenodo. Found: Malament 1977, Manchak 2009, Norton 2011, Ringström 2013, Cinti and Fano 2021, Lesourd 2021, Linford 2026 (arXiv 2603.04159). The text of Cinti and Fano was read only as an abstract.
- **Replay:** `bash verify.sh`
- **Next test:** a closed universe with the same observations for a general infinite one; matter with radiation.
