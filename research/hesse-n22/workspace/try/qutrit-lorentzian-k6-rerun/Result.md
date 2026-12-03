# Determinant reweighting at k = 6

**A rational nine-ray Parseval frame defeats every nonzero, nonnegative triple weighting that is nonincreasing in the determinant alone.** Its weighted average characteristic polynomial has a real root strictly above 3/5. Its best individual triple has largest eigenvalue 1/3. The obstruction concerns the averaging rule. The existence of a different universally passing interlacing family remains open.

| Status | Nine-ray frame | Uniform root | Strongest affine anti-volume root | Best determinant-prefix root | Best leaf |
|---|---|---:|---:|---:|---:|
| float | Hesse | 0.636735 | 0.500000 | 0.500000 | 0.500000 |
| float | Archived max-min eigenvalue adversary | 0.636735 | 0.634024 | 0.602753 | 0.592473 |
| float | Archived inherited-condition adversary | 0.636735 | 0.618292 | 0.581596 | 0.574190 |
| float | Rational three-basis witness | 0.636735 | 0.698581 | 0.636735 | 0.333333 |
| exact | Rational witness, all nonincreasing weights | | | Weighted polynomial at 3/5 ≤ −31/5250 | |

The affine column uses 1−D/max D and the prefix column tries every distinct cutoff in the unweighted Gram determinant D, reporting real-rooted mixtures. Repeated eigenvalues at Hesse give roundoff at about 2e−8. Hesse and the rational witness have equal weights, so ordering by weighted det S_T gives the same order there. One good leaf exists on all tested frames.

## Exact obstruction

The witness is the union of three rational orthonormal bases, each ray of weight 1/3. Each basis is rotated about (1,1,1) by the unit quaternion with scalar part (1−3z²)/(1+3z²) and all three vector parts 2z/(1+3z²), for z=0, 1/300, 2/300. The verifier checks Parseval and that all nine projective rays are distinct. Sort triples by det S_T. For all 84 prefixes, the average of det((3/5)I−S_T) is strictly negative. The greatest value is −31/5250. Discrete summation by parts expresses every normalized nonincreasing nonnegative weighting as a convex combination of these prefix averages. The monic cubic is eventually positive and has a real zero above 3/5. This remains true even without assuming interlacing. Choosing one complete basis gives S_T=I/3, which attains the best possible leaf since all triples have trace 1.

Applying 1−γ∂ₓ directly to the real-rooted uniform cubic cannot improve its largest root for γ≥0. At its largest simple root r the transformed value is −γp′(r)≤0, while the leading coefficient stays positive. A different differential operator acting on a multivariate generating polynomial needs its own argument connecting its leaves to the physical triples.

## Complex Hermitian step

The determinant pencil det(xI+Σ zᵢAᵢ) with Aᵢ=cᵢuᵢuᵢ* has positive-definite imaginary part in its matrix argument when Im x>0 and every Im zᵢ>0. Hence the determinant cannot vanish there. Its coefficients are real because its values on real arguments are real, and the rank-one update makes each zᵢ enter affinely. This gives the Hermitian stability step directly.

For the uniform family there is a second check. Let A=S_T, t=|T|, and p=det(xI−A). The rank-one determinant lemma and Σ_{j outside T} Aⱼ=I−A give Σⱼ p_{T+j}=(9−t−3)p+(x−1)p′. The trace derivation works at invertible xI−A and extends by polynomial identity. Sibling rank-one updates share an interlacer by Hermitian eigenvalue interlacing. The common linear differential operator taking each child polynomial to its uniform-descendant average preserves real-rootedness of the sibling mixtures, by differentiation and removing the known powers of x−1 as in Lemma 5.3 and Theorem 5.4. This verifies the field extension for uniform sampling. Arbitrary determinant-dependent weights change the child recursion. [Marcus, Spielman and Srivastava, §5](https://arxiv.org/html/1712.07766v1)

The standalone verifier also evaluates the recursion exactly on a complex, rational, differently rephased three-basis frame at 46 internal nodes and four abscissae, sufficient for cubic identity on each fixture node. The four mutations reverse determinant order, duplicate a ray, change the threshold, and drop the imaginary contribution to a cycle product. All four were rejected on the Mac. The Quadrillion run checked the rational obstruction and first three mutations before the complex fixture check was added.

**Next mathematical step.** A passing averaging rule must use information beyond monotonically preferring small determinants. The middle elementary symmetric coefficient e₂ distinguishes important triple spectra even at similar determinants. A candidate using it still needs real-rooted sibling mixtures at every conditional node.

## Reproduce

From the checkout root, with the archived adversarial arrays in try/qutrit-k6-bridge-proof, run

~~~sh
root="$PWD"
(cd /tmp && python3 -IS "$root/try/qutrit-lorentzian-k6-rerun/verify.py")
PYTHONDONTWRITEBYTECODE=1 try/qutrit-lock-atlas/.venv/bin/python try/qutrit-lorentzian-k6-rerun/scan.py
~~~
