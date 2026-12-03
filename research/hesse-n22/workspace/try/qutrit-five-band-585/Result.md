# Five-ray qutrit frames with trace weights from 0.585 to 0.615

**Exact.** Every four-ray rank-one qutrit POVM with minimum trace at least $117/200=0.585$ is projectively simulable at visibility $211/250=0.844$. Every five-ray rank-one qutrit POVM with all traces in $[117/200,123/200]$ is projectively simulable at a visibility strictly above $15001/20000=0.75005$. The guaranteed margin over three quarters exceeds $1/20000$. This covers all geometries, phases and boundary cases in the band, simultaneously for every admissible cost.

## Calculation

| Stage | Result |
|---|---|
| Float search | NVIDIA RTX PRO 6000 Blackwell Server Edition, float64, CUDA batches of 32 |
| Candidate provenance | All 2,189 vertices from this CUDA run, with 1,174 accepted at 120 iterations and 1,015 at 480. Zero CPU solver fallbacks. Adaptive runner time 14.8 seconds. |
| Exact four-ray cover | 1,731 closed boxes and 2,189 distinct vertices |
| Exact boxes by side length | 1,271 of side 1/128, 443 of side 1/64 and 17 of side 1/32 |
| Standalone validation | Isolated Python on the cloud and in a new local directory under /tmp |
| Injected errors rejected | Missing vertex, nonpositive slot, incorrect binary-test coefficient, invalid root enclosure, overstated visibility |
| Archive SHA-256 | 309a4538cf31823c81a59a69dba239ebc96aed2bda926272802910bcb66d8084 |

The cloud workspace stores the run in n22-five-band-585. The GPU was released after the cloud verification. The local archive contains the checker and all corner records.

## Why this proves the full band

**Exact four-ray step.** After rephasing and permuting the frame vectors, the four-ray Gram matrix is $I-zz^*$ with real nonnegative ordered coordinates of $z$. The minimum-trace condition is $z_4^2\le83/200$. The verifier partitions the resulting stereographic chart into closed boxes. In each box it checks rational projective simulators at every vertex, then uses a uniform interpolation error bound for the interior. Both the domain test and the interpolation budget use the new trace floor of $117/200$. The three classes of vertex certificates use visibility $0.845$, $0.85$ and $0.86$. The accepted boxes prove $0.844$ everywhere. [Chart, simulation and interpolation derivation](../qutrit-five-equal-cover/Result.md)

**Exact five-ray step.** Write $c_i$ for the effect traces and $P_i$ for their unit-trace projectors. Delete ray $i$ and normalize the other four. The surviving trace at $j$ is
$$
c_j\left(1+\frac{c_i}{1-c_i}\operatorname{tr}(P_iP_j)\right)\ge c_j\ge117/200 .
$$
Each deletion therefore has the proved four-ray visibility $b=211/250$. The weighted reduction combines those simulations with binary projective tests. Their mixed-projector terms cancel, leaving signal $bE_j$ and a label-dependent scalar multiple of the identity. Adding label-only random outputs equalizes the noise in proportion to the five traces. [Weighted deletion and cancellation formulas](../qutrit-five-near-equal-band/Result.md)

For $l=117/200$ and $h=123/200$, concavity of $\sqrt{1-c}$ under $\sum c_i=3$ gives
$$
\lambda\le[2+2\sqrt{1-l}+2\sqrt{1-h}+\sqrt{2/5}]^{-1}.
$$
The worst vertex for this denominator has traces $(l,l,3/5,h,h)$. Setting $g(c)=1/\sqrt{1-c}-1$, a common white-noise coefficient is bounded above by
$$
1-b+\lambda_{\max}(1-l)[(1+2b)g(h)-(1-b)g(l)] .
$$
The checker uses outward rational square-root bounds in this expression. After normalization its exact visibility lower bound is
$$
\frac{145117418482865262683542168105550977293}{193476487028872539695044573954231015750}>\frac{15001}{20000}>\frac34.
$$
This bounds the optimal visibility from below. [Derivation of the normalization bound](../qutrit-five-band-590/Result.md)

## Reproduction

Run the following from the repository root. The first command group replays the self-contained archive. Rebuilding the archive from its saved records also runs the five mutation checks.

```sh
proof_dir="$PWD/try/qutrit-five-band-585"
(cd /tmp && python3 -IS "$proof_dir/verify_band_585.pyz")
python3 "$proof_dir/bundle.py"
```

To regenerate the corner records on an RTX PRO 6000, use a scratch folder and an environment with CUDA PyTorch, NumPy, SciPy and Clarabel. The CUDA proposal uses an overshoot of 0.00075 at the lowest corner level and 0.0025 elsewhere. Only the exact checker decides acceptance.

```sh
proof_dir="$PWD/try/qutrit-five-band-585"
run_dir="$(mktemp -d)"
cp "$proof_dir"/*.py "$run_dir/"
cp try/qutrit-five-equal-cover/propose.py try/qutrit-disproof-hunt/full_sdp.py "$run_dir/"
(cd "$run_dir" && OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python3 gpu_cover.py && python3 bundle.py)
```
