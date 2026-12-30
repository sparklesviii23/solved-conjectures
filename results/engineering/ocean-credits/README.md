# Do ocean carbon removal credits add up?

**Short answer.** No. If the CO₂ uptake of each project is calculated in a separate model run, the sum is larger than the real uptake of all projects together. For projects that remove dissolved CO₂ from seawater, this is proved for every ocean circulation, every weather and every emission path. For projects that add alkalinity, it is proved under a condition that can be tested with the runs that already exist. These statements are for a given CO₂ content of the air, which is the usual method for credits. The error then goes in the same direction for each project, so it does not cancel when many projects are added. It is small today and grows with the total removal.

**Status.** Proved for the model in [PROOF.md](PROOF.md). The size of the effect is a numerical estimate from a simple ocean model. Not peer reviewed.

## The question

The ocean takes up CO₂ from the air when the CO₂ pressure of the surface water is low. Two methods use this:

- **Ocean alkalinity enhancement:** a project adds a base (for example dissolved minerals) to the water.
- **Direct ocean removal:** a project takes dissolved inorganic carbon (DIC) out of the water.

The uptake occurs over months to years and over a large area, so it cannot be measured directly. It is calculated: one model run with the project, one run without it. The difference is the credit. Each project has its own pair of runs.

The method assumes that the effects of different projects can be added. Yankovsky et al. (2025) and Zhou et al. (2026) state this assumption and test it with models for single projects. Zhou et al. also describe why it is not exact: both methods make the return to equilibrium slower. No proof of the direction of the error for many projects was found in the literature (see [problem.md](problem.md)).

## Results

1. **The curvature of seawater chemistry (Theorem 1).** At constant alkalinity the CO₂ pressure is a strictly convex function of DIC, in every state. The complete chemistry with borate and water is included.
2. **Separate runs over-count (Theorem 2).** Under the condition that follows, the sum of the separate runs is at least as large as the combined run, in each part of the ocean, at each time. For DIC removal there is no condition. For alkalinity, the condition is that a number Θ is not negative at the sea surface. Θ is calculated from the separate runs and needs no new run. It also gives a limit for the error. Θ is not negative if the water with the project does not have too much DIC.
3. **Linear methods over-count more (Theorems 3 and 4).** This includes impulse response functions that are calculated for the correct place, time and baseline. A project that is divided into parts, with a separate run for each part, does not get less credit, and usually gets more. An explicit bound for the error is given.
4. **How to share the credit (Theorem 5).** Three rules give a sum that is exactly correct: credits in the order of the start dates, the Shapley value, or a common reduction factor. These sums are exact without a condition. The last rule needs only one additional run for all projects together.
5. **The emission path has an effect (Theorem 6).** Each project takes up more CO₂ if the air has more CO₂ (for alkalinity, with a condition of the same type as in result 2). A credit that is calculated with emissions that are too high is too large. Schwinger et al. (2024) found this effect in an Earth system model.
6. **The limits of the rule (Proposition 7, Theorem 8).** The condition for alkalinity cannot be removed: there is an example in which the sum is slightly too small. If the CO₂ in the air responds to the projects, the sign of the error can change after some years. In the examples this effect is small.

## How large is the error?

Simple global ocean model, 24 projects at the coasts, 50 years:

| planned removal | separate runs: year 5 | year 50 | linear method: year 5 | year 50 |
|---|---|---|---|---|
| 1 Gt CO₂ per year | +0.3 % | +0.2 % | +1.4 % | +0.4 % |
| 5 Gt CO₂ per year | +1.8 % | +0.9 % | +7.5 % | +1.9 % |
| 10 Gt CO₂ per year | +3.7 % | +1.9 % | +15.6 % | +4.1 % |

(Alkalinity addition. The numbers for DIC removal are similar at the start and smaller later.)

For the small projects of today the error is negligible, so separate runs are a good approximation. At a scale that is important for the climate, it is a systematic error of some percent.

## What this can be used for

- A registry can calculate Θ from the runs that it already has. If Θ is not negative at the sea surface, this effect can make the sum of the credits too large, but not too small. The integral of Θ limits the error.
- One combined run for all projects each year is sufficient to correct all credits with one factor.

## Limits

- The projects do not change currents, temperature or biology. The precipitation of minerals is not included.
- The ocean model for the table is coarse. The size of the error depends on it. The sign does not, for DIC removal. For alkalinity the condition Θ ≥ 0 is necessary.
- For alkalinity, the condition was true in all global runs here. It is not proved for the real ocean.
- Many ocean models use advection schemes that are not exactly linear or monotone. In these models the rule is true only up to the numerical error of the scheme.

## Files

| File | Content |
|---|---|
| [PROOF.md](PROOF.md) | all statements and proofs |
| [paper.pdf](paper.pdf) | paper with an introduction, figures and all proofs (13 pages); source `paper_main.tex`, `build_paper.sh` |
| [problem.md](problem.md) | the question, sources, earlier work |
| `chem.py` | seawater CO₂ chemistry with first and second derivatives |
| `test_theory.py`, `test_bounds.py`, `test_random.py` | tests of the theorems, with 400 000 chemical states and 3000 random oceans |
| `counter.py`, `atmosphere.py` | the two examples for the limits of the rule |
| `ocean.py` | the global model for the table |
| `scan_states.py` | range of the chemical conditions for surface seawater |
| `verification.txt` | saved output of all tests |
| `verify.sh` | runs all tests (about one minute); `verify.sh ocean` also repeats the table |

Run `PY=python3 bash verify.sh`. It needs numpy, scipy and mpmath.

## Credit and reuse

If you build on this work, please credit Vlad-Andrei Pomirleanu and cite the result or the specific file you used. If you are unsure how to cite it or need different terms, [please get in touch][reuse-contact].

© 2026 **Vlad-Andrei Pomirleanu** · [MIT for code and formal proofs](../../../LICENSE) · [CC BY 4.0 for original text and figures][cc-by]

[reuse-contact]: https://github.com/sparklesviii23/solved-conjectures/issues/new
[cc-by]: https://creativecommons.org/licenses/by/4.0/

[↑ Solved Conjectures · The whole ledger](../../../README.md#ledger)
