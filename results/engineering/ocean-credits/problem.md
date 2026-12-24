# Problem

**Question.** The CO₂ uptake of an ocean carbon removal project is calculated from two model runs, with and without the project. If there are many projects, is the sum of these uptakes equal to the uptake of all projects together? If not, what are the sign and the size of the error?

**Model.** Linear conservative transport of DIC and alkalinity, gas exchange in proportion to the difference of CO₂ pressure, equilibrium chemistry of seawater (carbonate, borate, water). See PROOF.md, section 1.

**Units.** Concentrations in mol/kg, CO₂ pressure in atm, time in years. Constants: Weiss (1974) for K0, Lueker et al. (2000) for K1 and K2, Dickson (1990) for borate, Millero (1995) for water, Uppström (1974) for total boron.

**Sources.**

- E. Yankovsky, M. Zhou, M. Tyka, S. Bachman, D. T. Ho, A. Karspeck, M. C. Long: *Impulse response functions as a framework for quantifying ocean-based carbon dioxide removal*, Biogeosciences 22, 5723–5739 (2025), https://doi.org/10.5194/bg-22-5723-2025. The paper states the superposition assumption and tests linearity in one global model.
- M. Zhou, M.-L. Timmermans, E. Yankovsky, M. D. Tyka, M. C. Long: *Global intercomparison of ocean-based geochemical carbon dioxide removal efficiencies*, Nature Communications 17, 11411 (2026), https://doi.org/10.1038/s41467-026-78856-4. The paper assumes that the effects of alkalinity and DIC changes can be added, and tests this with a box model for one place. It describes the mechanism: alkalinity addition and DIC removal both make the return to equilibrium slower and reduce the maximum efficiency. The test is for alkalinity addition together with DIC *addition*. There the error changes its sign with time. This case does not satisfy the condition of PROOF.md, Theorem 2.
- J. Schwinger, T. Bourgeois, W. Rickels: *On the emission-path dependency of the efficiency of ocean alkalinity enhancement*, Environmental Research Letters 19, 074067 (2024), https://doi.org/10.1088/1748-9326/ad5a27. Efficiency increases with the CO₂ of the air in an Earth system model.
- L. T. Bach: *The additionality problem of ocean alkalinity enhancement*, Biogeosciences 21, 261–277 (2024). A different interaction: added alkalinity can reduce the natural release of alkalinity.

**Earlier work.** A search in the literature, GitHub and Zenodo (2026-12-23) found numerical tests of linearity for single projects (the first two papers above), but no proof of the sign of the error, and no comparison of a sum of separate runs with a combined run for several projects. The search cannot exclude that such work exists.
