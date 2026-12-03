# An eight-ray family with a uniform all-cost certificate

**Exact.** Take the two four-ray tetrahedral frames specified by orientation 70 in families.py. The second is a Gaussian-rational unitary image of the first. Normalize the vectors by √3. Give each first-quartet ray weight 3λ/4 and each second-quartet ray weight 3(1−λ)/4. For every λ in [1/3,2/3] and every PSD contact cost of positive weighted trace S, G2 loss/S is at most 13/160. This leaves 1/480 below 1/12.

**Exact.** For any λ in that interval, move each unit ray by at most 29/1600000 in Euclidean norm and each weight by at most the same absolute amount, preserving Parseval. The strict all-cost bound G2 loss/S < 1/12 still holds. One may align phases, relabel, or apply a common unitary first. All center weights lie in [1/4,1/2]. The eleven earlier neighborhoods have no eight-ray center. Their extra-ray extension allows at most 1/2000 total additional weight. Thus even the perturbed family is outside those certified regions.

## Cloud search (float)

The NVIDIA RTX PRO 6000 Blackwell Server Edition evaluated 512 reproducible orientations at nine weight splits and nine costs per split (41,472 evaluations), using float64/complex128. The score was actual G2 loss for the tested cost divided by S, using the existing whole-frame loss routine. One cost was isotropic and eight were random contact-plane costs with varied anisotropy and orbit bias. The five highest orientation scores were:

| Orientation | Highest observed loss/S |
|---:|---:|
|70|0.06263246328540169|
|113|0.06239208314224313|
|343|0.062132176599727945|
|320|0.06205945352151298|
|475|0.06171269560268222|

All five peaks occurred with isotropic costs at λ=1/2. An independent challenge generated 1,024 generic eight-ray Parseval frames by whitening complex Gaussian columns. Of these, 823 had every weight at least 0.1. All 823 had eight linearly independent ray projectors at numerical Gram-eigenvalue tolerance 1e−12. Nine costs per retained frame gave maximum 0.062040465018020886. A further 1,024 randomly perturbed orientation-70 frames, with continuous random λ and nine costs each, peaked at 0.06263553237821366. Each perturbation passed the radius check. For 737 of these nearby frames the smallest eigenvalue of the projector Gram matrix exceeded 1e−12. The previous cost-dependent irreducibility gates were not imposed. The ranking is conditional on the families, sample sizes and cost ensembles searched. Optimal loss over all costs remains unknown.

## Exact proof

The checker reconstructs both quartets over Gaussian rationals, verifies that each unnormalized column has squared norm three, and checks their separate Parseval sums. For each of the 56 triples, the certificate fixes a convex mixture of anchor completions and the polar basis. G2 is bounded by the cost of the mixture, since it includes the polar basis and minimizes over plane completions for each anchor. Summing the assigned projectors by label and compressing to that label's contact plane bounds every PSD contact cost.

After dividing the label matrix by its own weight, a triple's scalar mass is the product of the other two weights times the squared unit-column determinant. This product is quadratic in λ. In Bernstein form on the interval the three coefficients are the left-end product, the mean of the two cross-end products, and the right-end product. Their matrix polynomial is a convex combination of the three coefficient matrices. The verifier checks all three compressed coefficient matrices for each label against (13/160)I using rational Schur complements. The determinant scaling for unnormalized columns is 1/27. The certified polar residual calculation is inherited from the earlier fixed-frame verifier and polar factors are invariant under the common positive normalization. Mutating the bound to 1/1000 fails.

For the perturbation, let ρ ≤ h=1/1000 and d be the absolute unit-column determinant at the center. Hadamard and telescoping give |d′−d|≤3ρ. For the normalized mass, its absolute variation divided by ρ is bounded by 2(1/2+h)(d+3h)²+(3/4)(2d+3h). For the compressed-projector variation the checker uses the anchor and polar estimates in the previous neighborhood proof, weighted by at most d²/4 times the mixture fraction. Summing these slopes by label and adding them times ρ to the exact central bound gives the stated radius. Increasing the radius past the computed sufficient limit by rounding to the next grid point triggers the second mutation check. Both exact checks and both rejection tests ran on the cloud host CPU. CUDA performed the floating-point searches. The GPU was released.

## Reproduction

From the project root, using an environment with PyTorch, NumPy and SciPy for the search and fitting:

```sh
d="$PWD/try/qutrit-eight-ray-families"
export PYTHONPATH="$PWD/try/qutrit-whole-frame-budget"
python3 "$d/search.py"
python3 "$d/solve.py" 70
(cd /tmp && python3 -IS "$d/verify_tube.py" && ! python3 -IS "$d/verify.py" mutate && ! python3 -IS "$d/verify_tube.py" wide)
python3 "$d/extra_search.py" 0.000018125
```

The exact commands can also use the saved certificate directly. Full numerical rankings and generic/tube worst samples were saved in the cloud workspace under n22-eight-ray-search. The project includes the winning certificate and the deterministic orientation generator.
