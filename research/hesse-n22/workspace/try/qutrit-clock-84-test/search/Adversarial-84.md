# Adversarial 84-clock search

An exactly enclosed complex equal-weight Parseval frame has 84-clock visibility at most **772268/1000000**. This is below the Hesse value \((1+4\cos(\pi/9))/6 \approx 0.793128413857\). The lowest floating-point objective in the recorded search was **0.771500991225**. The universal \(3/4\) question remains open.

## Visibility program

For a clock basis \(b\), let \(Q_{bc}\) be its rank-one column projectors for \(c=0,1,2\). Write \(x_{bci}\ge 0\) for the joint mass of choosing basis \(b\) and reporting label \(i\) on column \(c\). Impose \(\sum_i x_{bci}=p_b\) independently of \(c\) and \(\sum_b p_b=1\). The effect equations are

\[
\sum_{b,c} x_{bci} Q_{bc}=I/9+v\left(P_i/3-I/9\right).
\]

The implementation maximizes \(v\) using SciPy HiGHS. It uses the first eight effect equations, with the ninth recovered by normalization. These marginal weights are equivalent to distributions on all \(9^3\) deterministic label maps for each chosen basis.

The dual is a Hermitian tuple \(A\) in a gauge with \(A_8=0\) and positive depolarizing slope. For a library of bases \(\mathcal B\), the exact affine dual upper endpoint is

\[
 \frac{
 \max_{b\in\mathcal B}\sum_c\max_i\operatorname{tr}(A_iQ_{bc})
       -\sum_i\operatorname{tr}(A_i)/9
 }{\sum_i \operatorname{tr}\bigl(A_i(P_i/3-I/9)\bigr)}.
\]

The numerical code checks this expression against the floating-point primal optimum for the 84-clock library. Each numerical evaluation also solves with the 36 additional pair bases given by \(P_i-P_j\). For retained candidates it computes the 84 cost-dependent clock bases from \(T_i=A_i-\operatorname{tr}(A_i)I/3\) and fits their union with the isotropic clocks, with and without the 36 pair bases. A common sign reversal of the \(T_i\) leaves the polar eigenbasis unchanged.

## Adversarial families

- The phased SIC sweep samples 25 points from \(0\) through \(2\pi/9\), including both endpoints. Norm-preserving unitary mixes of two rays deform SICs while leaving the frame operator fixed.
- Generic real and complex starts use Gaussian rays. Retractions alternate ray normalization and the matrix polar rescaling that sets the frame operator to \(3I\). A Newton fallback inside the unit-ray manifold addresses slow convergence near reducible frames. Local steps remove normal components before retraction.
- Structured starts include real three-plane frames, six icosahedral rays with an added orthonormal triple, reducible axis plus plane frames, clustered perturbations of three nearly coinciding orthonormal bases, cyclic harmonic frames, and three complex cyclic orbits.
- Irregular clusters are initialized by near-duplicating one to three random rays. The multiplicity panel probes \(3+2+2+2\), \(3+2+2+1+1\), \(3+2+1+1+1+1\), \(2+2+2+1+1+1\), and \(2+2+2+2+1\). Local refinement varies each cluster center and its internal splitting separately, including shrink steps toward coincident rays.
- The structured reducible-cluster panel starts from three copies of an axis and plane rays with multiplicities \(2,2,1,1\). The four plane Bloch vectors have heights \(c,c,-2c,-2c\) and azimuths \(0,\pi,\phi,\phi+\pi\), so the six plane projectors, counted with multiplicity, sum to three times the plane projector. The scan varies both angles and perturbs in the full complex qutrit frame manifold.
- Singular stress tests include rational Hesse pair rotations and projected perturbations of the icosahedral extension. Recorded rank and simple-phase margins distinguish well-conditioned candidates from those sensitive to the completion convention.
- The field **min_triple_max** stores the lowest, over all triples, of their maximum overlap amplitudes. Values above \((\sqrt{88}-1)/24\) identify candidates outside the earlier single-triple sufficient criterion. The three near-double cluster example and the strictly real leader are outside that criterion. The two lowest certified upper bounds come from frames that pass the overlap threshold, which concerns an unrestricted orthogonalization of one triple.

At singular contrasts, the numerical SVD chooses one unitary completion. At repeated polar eigenphases, the numerical Schur form chooses one eigenbasis of the degenerate space. These numerical objectives concern the resulting libraries. The three exact separating witnesses certify that all 84 contrasts are invertible and all polar factors have simple spectra.

## Recorded results

The final snapshot contains 10,511 successful evaluations in 10,573 records, including repeated starts across exploratory and refined runs. The remaining 62 entries record nonconvergent projections. The table gives finite-sample minima or selected certification inputs. Values in this table are floating-point LP objectives.

| Candidate | Clock only | Clock + pair | Clock + cost clocks | All three libraries |
|---|---:|---:|---:|---:|
| [Lowest near-reducible local trial](lowest-numerical.json) | 0.771500991225 | 0.773096464193 | 0.787767835921 | 0.787880982318 |
| [Structured reducible cluster](reducible-best.json) | 0.772265648085 | 0.773751601530 | 0.786200898784 | 0.786340754226 |
| [Stable random \(3+2+2+1+1\) partition](stable-partition-sub-Hesse.json) | 0.775714345471 | 0.776620378261 | 0.793154448264 | 0.793216700837 |
| [Three near-double clusters](sub-Hesse-refined.json) | 0.779383225899 | 0.813459946293 | 0.799343454333 | 0.815426203829 |
| [Strictly real cluster](local-real-strict.json) | 0.823674131313 | 0.823893116674 | 0.826068756863 | 0.826072850309 |
| [Full-rank near-Hesse fixture](full-rank-near-Hesse.json) | 0.793128433019 | 0.793128433019 | 0.793128433207 | 0.793128433207 |

The lowest floating point comes from a proposed shrink step during complex cluster refinement. Its smallest contrast singular value is about \(1.02\cdot10^{-10}\), and its smallest phase chord gap about \(9.94\cdot10^{-5}\). The step was logged but did not meet the optimizer's \(10^{-8}\) lower singular-value threshold for accepting the next iterate. The strictly real row has exactly zero imaginary entries throughout the underlying ray and perturbation data. The sampled phased SIC minimum agrees numerically with the known Hesse visibility.

## Rational separating witnesses

The gzip files define genuine equal-weight Parseval frames through a verified contraction near their nominal rational projectors. The verifier uses the same enclosure for the target effect tuple and each contrast. It checks the contrast ordering, proves invertibility, bounds each polar factor and its rank-one eigenprojectors, and maximizes each column score over all nine labels. The upper endpoint follows from outward bounds on the maximum support and the depolarizing slope.

| Exact data | Tested visibility | Strict rational separating margin | Certified upper bound |
|---|---:|---:|---:|
| [Structured reducible cluster](reducible-dual.json.gz) | \(387/500\) | \(1/2000\) | \(772268/1000000\) |
| [Stable random partition](partition-dual.json.gz) | \(779/1000\) | \(1/500\) | \(775715/1000000\) |
| [Three near-double clusters](sub-hesse-dual.json.gz) | \(7931/10000\) | \(1/100\) | \(782031/1000000\) |

The rational dual costs are general Hermitian support witnesses for the prescribed libraries. The associated exact centers are the implicit solutions specified by the rational frame records. The decimal rays linked above are the numerical search precursors. The added-clock columns in the numerical table do not constitute exact primal certificates.

## Replay and records

[Search driver](adversarial.py) exposes the full, singular, clusters, partitions and reducible panels. [Cluster refinement](refine_clusters.py) takes a saved candidate and records altered centers and split directions. The landscape files store the numerical objectives and conditioning diagnostics. The later panel files ending in **rays-and-duals.jsonl.gz** store each successful candidate's rays and Hermitian dual. The later local JSONL gzip files combine objectives, rays and duals in a single record. Leader JSON files additionally store the floating-point primal clock bases and report weights.

Run the [dual verifier](verify_sub_hesse.py) with Python's standard library from a checkout. With no file arguments it checks the three near-double cluster witness. Pass one or more gzip paths to choose other witnesses. The recorded numerical search used NumPy 2.5.5 and SciPy 1.18.1. For example, from this directory run

~~~sh
uv run --no-project --with numpy==2.5.5 --with scipy==1.18.1 python3 -B adversarial.py --panel partitions --rounds 250 --refine 60 --refine-families 4
~~~
