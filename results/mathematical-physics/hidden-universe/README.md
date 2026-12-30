# Can anybody ever find out what the whole universe is like?

**Short answer.** No, if the observer has not seen all of space. In the standard infinite model, everything that an observer will ever see is also compatible with a finite universe of each closed shape. In each universe, the observations are also compatible with being inside a black hole of arbitrarily small mass. There is also one universe that contains every possible sky of such observers, to any accuracy.

**Status.** Proved for classical general relativity with dust and a cosmological constant $`\Lambda\ge0`$. Not peer reviewed.

## The question

Light had only a limited time to reach us. We see a ball of about 46 billion light years radius (today's distance). Because the expansion accelerates, the part that can ever be seen has a limit too: about 63 billion light years. What is outside?

Malament (1977) and Manchak (2009) showed that an observer cannot find the global structure of a spacetime. The general construction of Manchak cuts spacetimes into pieces and joins infinitely many of them, with holes between them. Cinti and Fano (2021) object that such spacetimes are not physically reasonable. So the question is: **Is the result still true if each universe must be a complete solution of the Einstein equations, developed from smooth initial data, with ordinary matter and without holes?**

## Results

1. **Finite or infinite (Theorem 2).** Take the standard flat, infinite, expanding model. For each closed three-dimensional shape there is a *finite* universe with this shape in which an observer sees exactly the same, from the big bang to the infinite future. At one time, the density differs from the uniform one by as little as one wants at each point.
2. **Inside a black hole (Theorem 3).** Take any universe and an observer who has not seen all of space. There is a second universe with the same observations, in which the observer and all that he or she sees are behind the horizon of a black hole. Outside there is an ordinary expanding universe. No signal ever goes from the observer to the outside. The mass of the hole, measured from outside, can be as small as one wants.
3. **One universe with every sky (Theorem 4).** There is one universe that contains, for each observer who has not seen all of space, in each universe with the same $`\Lambda`$, an observer with the same complete past after the initial surface, up to an arbitrarily small error. From outside it can look like the standard model with small black holes. Behind each horizon there is a different world.
4. **But not exactly (Theorem 5).** No universe contains all skies exactly. Six numbers that can be measured at one event are sufficient to show this.
5. **What can be known (Corollary 6).** Observations can show that something exists. They can never show that something exists nowhere, if a hidden region can contain it. "There is no exact copy of the world that I see" is such a statement.

## Why it is true

With dust, the initial state of a universe must obey only an inequality: the energy density must be larger than the momentum density. An inequality gives freedom. A small region that the observer never sees can be changed into the entrance of a tunnel, and any other universe can be attached there. The proof gives the tunnel explicitly. It collapses so quickly that nothing passes through it.

## Numbers for the standard model

| quantity | value |
|---|---|
| distance seen until today | 46 billion light years |
| distance seen in the whole future | 63 billion light years |
| largest radius of a closed universe with 0.001 % more density beyond the horizon | 8200 billion light years |
| hole with the mass of the sun | radius 3 km; it replaces cosmic matter in a ball of 590 light years radius |

## What is known and what is new

That nearly uniform universes can have each closed shape is known (Ringström 2013). Methods to join initial data are known (Gromov and Lawson 1980; Chruściel, Isenberg and Pollack 2005). A large closed universe behind the horizon of a small black hole is a known example, sometimes called a "bag of gold" (Marolf 2009). That observers cannot probe hidden topology is known for isolated systems (Friedman, Schleich and Witt 1993). A search of the literature, arXiv, GitHub and Zenodo on 23 December 2026 did not find Theorems 3, 4 and 5 in this form, or the exact form of Theorem 2. No priority is claimed.

## Limits

See section 7 of [PROOF.md](PROOF.md). In short: the model is classical and contains dust and $`\Lambda`$ only. The theorems say what observations can prove. They do not say what is probable, and they do not say that we live in a black hole.

## Files

| file | content |
|---|---|
| [PROOF.md](PROOF.md) | statements and proofs |
| [paper.pdf](paper.pdf) | paper with an introduction, two figures and all proofs; source `paper_main.tex`, `build_paper.sh` |
| [problem.md](problem.md) | the question and its sources |
| `verify.sh`, `verification.txt` | all tests (about one minute) and their saved output |
| `test_symbolic.py` | formulas, Einstein equations for the dust solution, independence of the six numbers |
| `test_neck.py` | the change near a point, for six data sets without symmetry |
| `test_blackhole.py` | the tunnel, the shells and light rays that try to escape |
| `test_outer.py` | light rays from the outer universe, followed back in time to the edge of the hole |
| `cosmic_numbers.py` | the table above |

## Credit and reuse

If you build on this work, please credit Vlad-Andrei Pomirleanu and cite the result or the specific file you used. If you are unsure how to cite it or need different terms, [please get in touch][reuse-contact].

© 2026 **Vlad-Andrei Pomirleanu** · [MIT for code and formal proofs](../../../LICENSE) · [CC BY 4.0 for original text and figures][cc-by]

[reuse-contact]: https://github.com/sparklesviii23/solved-conjectures/issues/new
[cc-by]: https://creativecommons.org/licenses/by/4.0/

[↑ Solved Conjectures · The whole ledger](../../../README.md#ledger)
