# The full two-pair boundary at weights 0.58–0.62

**Exact.** For every rank-one qutrit POVM with five traces in $[29/50,31/50]$ whose rank-two Parseval complement contains two disjoint pairs of parallel rays, the projective-simulation visibility is strictly above $4207/5000=0.8414$. All endpoints, assignments of the pairs, and allowed complex frames are included. A single simulation reproduces the measurement for every admissible cost. No part of this boundary family remains uncovered. This result leaves the general five-ray interior at these weights open.

## Why four weight coordinates describe every frame in the family

**Exact.** Relabel the five outcomes so the pairs are $(0,1)$ and $(3,4)$, with singleton 2. Denote the four paired complementary weights $1-c_i$ by $a,b,d,e$ in that order. Set $s=a+b$ and $t=d+e$. Their independent range is $[19/50,21/50]^4$ before imposing the singleton constraint. The singleton qutrit trace is $c_2=s+t-1$. Proving a bound on this whole cube covers the requested slice $29/50\le c_2\le31/50$. The cube is physically valid throughout, with $0.52\le c_2\le0.68$.

Let $Z$ be the five-by-two complementary isometry. Rephasing rows within a pair makes the relative amplitudes real and positive. Write $Z=HC$, where the three orthonormal columns of $H$ have disjoint support on the three groups. On the first pair the group column is $(\sqrt{a/s},\sqrt{b/s})$, on the singleton it is 1, and on the second pair it is $(\sqrt{d/t},\sqrt{e/t})$. The collapsed matrix $C$ is a three-by-two isometry. Hence $I-CC^*=ww^*$ and the group row norms fix $|w|^2=(1-s,c_2,1-t)$. Rephasing each group lets us choose these three components nonnegative. The qutrit space is spanned by the two within-pair antisymmetric unit vectors together with $Hw$. These give a common real qutrit basis for the entire cube. Any other realization with the same weights changes only the common unitary or outcome phases, which preserve projective simulability.

In this basis the first two effects occupy coordinates $(1,3)$, the last two occupy $(2,3)$, and the singleton is $c_2$ times the third coordinate projector. For the first pair put
$$
 f=\frac{b}{a+b},\qquad k=\frac{\sqrt{ab(1-a-b)}}{a+b}.
$$
Their two-by-two blocks are
$$
 \begin{pmatrix}f&k\\k&1-a-f\end{pmatrix},
 \qquad
 \begin{pmatrix}1-f&-k\\-k&f-b\end{pmatrix}.
$$
The second pair has the same formula with $d,e$. This representation includes both pairs coinciding exactly in the complement. It removes the angle variables that are needed away from the boundary.

## Exact corner certificates and interpolation

At all 16 vertices of the four-weight cube, the checker proves projective simulability at $w=171/200=0.855$. A stored record is an integer mixture of triples of positive semidefinite unit-trace qutrit slots whose sum is the identity after normalization. The checker verifies the exact leading principal minors, slot traces and total normalization, and assigns the slots to the specified labels. Such triples are projectively simulable. If one slot has rank one, the other two act on its orthogonal plane, where they can be diagonalized jointly. If all three slots have rank at least two, their supported traceless Hermitian perturbation spaces have total real dimension at least nine. Requiring the perturbations to sum to zero imposes at most eight conditions, excluding an extreme point. Convexity yields a projective simulation, including repeated labels by classical postprocessing.

Write $D_v(A)=vA+(1-v)\operatorname{tr}(A)I/3$. For the rounded corner mixture $M$, the checker verifies that all five effects $D_3(D_w(E_j)-\alpha M_j)$ are positive for a stored rational $0<\alpha<1$. They sum to $(1-\alpha)I$. Any POVM is projectively simulable at visibility $1/3$. Sample one of its spectral projectors with probability its eigenvalue divided by three, report its label on a successful projection, and on failure draw label $j$ with probability $\operatorname{tr}(E_j)/3$. This realizes the residual exactly.

At any point, draw the cube vertices with independent endpoint probabilities that reproduce each coordinate's mean. Denote the resulting multilinear interpolation of the vertex effects by $\bar E_j$. Convexity provides a simulator for $D_w(\bar E)$. The traces interpolate exactly. The singleton effect is affine, so it has zero error. Each of the other four effects depends on only two coordinates, and its interpolation error is a traceless two-by-two matrix with diagonal error $\delta f$ and off-diagonal error $\delta k$, up to signs. Its operator norm is $\sqrt{(\delta f)^2+(\delta k)^2}$.

For either scalar function $g=f,k$ on the pair square with side $h=1/25$, successive one-dimensional linear interpolation gives
$$
 \lVert \bar g-g\rVert_\infty\le\frac{h^2}{8}
  \left(\lVert\partial_a^2 g\rVert_\infty+\lVert\partial_b^2g\rVert_\infty\right).
$$
The checker uses automatic differentiation with outward fixed-point intervals on an $8\times8$ subdivision of this square to bound the derivatives. The vertex interpolant always uses the outer endpoints. Combining the two entry bounds gives the uniform operator error
$$
 \varepsilon=\frac{2865457516084989423}{2361183241434822606848}.
$$

Apply $D_3$ to $D_v(E_j)-(v/w)D_w(\bar E_j)$. The result is $(1-v/w)c_j I/3+3v(E_j-\bar E_j)$. For the four paired labels, $c_j\ge c_{\min}=29/50$. For the singleton the residual is a positive scalar multiple of $I$. Thus each residual is positive semidefinite at
$$
 v=\frac{w c_{\min}}{c_{\min}+9w\varepsilon}>\frac{4207}{5000}>\frac34.
$$
The residuals sum to $(1-v/w)I$. The same universal one-third simulation fills this remaining mass. This establishes the bound for all weights in the closed family.

## Computation and replay

**Float proposals.** The cloud RTX PRO 6000 Blackwell Server Edition ran the unrestricted five-label feasibility solver in float64. The solver uses all 35 unordered triples with repeated outcomes allowed. It targeted 0.858 and proposed a simulator for each vertex. All 16 GPU proposals passed exact checking after 150 Douglas–Rachford iterations. GPU solver and proposal checking took 0.57 seconds. The full cloud cell took 10.73 seconds. The proof archive uses only the GPU-generated records.

**Exact validation.** The self-contained archive passed under isolated Python on the cloud and in an empty temporary directory under /tmp on the local machine. Both replays rejected a missing corner, a corrupted slot, an incorrect relative sign in the pair, an invalid residual mixture weight and a false 0.85 overclaim for the interpolation bound. The archive has SHA-256 3462a2b5562df15c629f40df8a52b3d51c54d628f5902d020f2c2f7583179d79. The Quadrillion workspace retains the run in n22-two-pair-family-580. The GPU was released after verification.

Run the standalone verifier from the project root. The archive contains all proof code and data. Rebuilding the archive from its saved corner records also replays the five mutations.

```sh
proof_dir="$PWD/try/qutrit-five-two-pair-580"
(cd /tmp && python3 -IS "$proof_dir/verify_two_pair_family.pyz")
python3 "$proof_dir/bundle.py"
```

To regenerate fresh corner candidates with CUDA PyTorch and NumPy installed on an RTX PRO 6000, run the proposal and packaging steps in a scratch directory.

```sh
run_dir="$(mktemp -d)"
cp "$proof_dir"/*.py "$run_dir/"
(cd "$run_dir" && python3 gpu.py && python3 bundle.py)
```
