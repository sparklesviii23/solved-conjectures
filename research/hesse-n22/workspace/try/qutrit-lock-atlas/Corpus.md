# Corpus, geodesics, and eight-outcome census

The generator uses seed `20261130` and builds 755 frames spanning ten strata. Each frame stores unit row kets `rays`, positive POVM traces `weights`, an outcome count `n`, and a stable `frame_id`. Only the first `n` positions in each row of the padded arrays are active. Their effects are $E_i=c_i|\psi_i\rangle\langle\psi_i|$, with $\sum_i E_i=I_3$ and $\sum_i c_i=3$. The maximum Frobenius closure residual over the corpus is $1.62\times10^{-12}$. [Generator](generate_corpus.py) · [Corpus arrays](data/corpus.npz) · [Corpus metadata](data/corpus_meta.jsonl)

| Stratum | Frames | Construction |
|---|---:|---|
| Hesse perturbations | 79 | The Hesse SIC and 13 tangent perturbations at each of $0.001,0.01,0.05,0.1,0.2,0.4$, with both equal-weight and unequal-weight tightening |
| Phased SICs | 30 | Weyl–Heisenberg orbits of $(0,1,-e^{it})/\sqrt{2}$ at uniform $t\in[0,\pi/9]$ |
| Archived landmarks | 60 | Ten anchor fixtures and five perturbations per fixture at scales $0.0003,0.001,0.003,0.01,0.03$ |
| Reducible $1+2$ | 64 | Planar multiplicities $(2,2,1,1),(2,2,2),(2,1,1,1,1),(1,1,1,1,1,1)$, plus three copies of the flag, with equal- and unequal-weight splitting |
| Near collisions | 80 | Twenty frames per combination of two or three designated pairs and equal or unequal weights. The corpus overlaps of these pairs range from 0.90063177 to 0.99988932. Each remaining pair has squared overlap at most 0.90. |
| Jointly real | 60 | 30 real equal-weight tight frames and 30 real unequal-weight tight frames |
| Extreme unequal weights | 80 | Complex Gaussian rows scaled over a random logarithmic range and tightened, keeping only frames with $c_{\min}<0.01$ and $c_{\max}>0.90$ |
| Random equal-weight | 100 | Complex Gaussian columns alternately projected to equal row norms and column orthonormality |
| Random unequal-weight | 100 | Polar factors of complex Gaussian matrices |
| Outcome census | 102 | 17 frames per $n\in\{4,5,6,7,8,10\}$, combining 6 equal-weight, 8 unequal-weight, and 3 real draws |

All frames in the two random complex strata have full spark and rank eight in the traceless Hermitian projector coordinates. The generators sample targeted strata and do not assign a measure to the full cone space. The $n=10$ rows provide overcomplete controls.

## Archive anchors

| Frame | Archive quantity |
|---|---|
| `R03-000` | `relabel_low_frame.npy`, polar leakage with arbitrary relabelling |
| `R03-006` | 0.74725 intended-label polar leakage frame |
| `R03-012` | 0.7627 finite two-pair split reconstructed at $t=3\times10^{-4}$ |
| `R03-018` | 0.77128 bound for the fixed-marginal clock-plus-pair library |
| `R03-024` | 0.7899 Gurvits first-power determinant matrix-marginal frame |
| `R03-030` | 0.6232 squared determinant matrix-marginal counterexample |
| `R03-036` | Shared tuple at $m=63/100$, with physical group weights $6/25,23/60,113/300$ |
| `R03-042` | Five-outcome flagged tetrahedron at unrestricted visibility 0.79845220447136 |
| `R03-048` | Coincident two-pair limit and archived splitting directions for the first-order model |
| `R03-054` | Separately archived finite split with certified 84-clock fixed-marginal interval $[0.762245,0.763248]$ |

The labels 0.74725, 0.7627, 0.77128, 0.7899 and 0.6232 refer to the named restricted methods. The independent replay rebuilds the archived geometry, recomputes their original objectives on the stored rays and runs the exact archival checks where available. Run `python landmark_replay.py` with NumPy, SciPy, Clarabel and CVXPY. [Replay script](landmark_replay.py) · [Replay results](data/landmark_replay.json)

## Geodesics

The path metric is the standard complex Grassmann metric on the 3-plane spanned by the columns of the weighted Parseval matrix $Y_{i,:}=\sqrt{c_i}\psi_i^\mathsf{T}$ in $\mathbb C^9$. A right unitary rotates every ray together and changes none of the intrinsic observables. The metric uses principal angles and fixed endpoint label and phase representatives. The points are closed-form samples of the Grassmann geodesic, computed in floating point.

Given starting and ending isometries $A,B$, take $A^\dagger B=U\operatorname{diag}(\cos\theta)V^\dagger$, $P=AU$ and $Q=BV$. The horizontal lift has columns $P_j\cos(t\theta_j)+Z_j\sin(t\theta_j)$, where $Z_j=(Q_j-P_j\cos\theta_j)/\sin\theta_j$ for a nonzero principal angle. Multiplication on the right by $U^\dagger$ matches the starting representative. Squared row norms of the lift yield the weights and row normalization yields the rays. Each path uses $t=j/24$, including both endpoints. Adjacent Grassmann distances on each path agree to $2.5\times10^{-14}$.

| Path | Start | End |
|---|---|---|
| G1 | Hesse | Flagged tetrahedron represented by nine active labels by splitting each planar effect into two equal copies |
| G2 | Hesse | Equal-weight reducible $1+2$ frame with planar multiplicities $(2,2,1,1)$ |
| G3 | Hesse | Equal-weight jointly real nine-ray frame, up to overall unitary |
| G4 | Hesse | Archived exact-duplication two-pair limit `R03-048`, up to overall unitary |

All path weights are positive. Splitting an effect into proportional copies preserves unrestricted visibility because stochastic splitting and deterministic coarsening give projective simulations in the two directions. [Path arrays](data/geodesics.npz) · [Path metadata](data/geodesics_meta.jsonl)

## Eight-outcome census

The multistart search made 821 successful numerical solves of the unrestricted qutrit SDP across 21 optimization starts and 19 controls. The optimized starts include random complex, random real followed by complex descent, near-flagged, deliberately skewed, clustered, deleted-SIC, and archived-descent starts. The search uses L-BFGS and the envelope derivative from the SDP dual in a smooth polar-factor chart. The archived direct Clarabel formulation represents all projectively simulable qutrit POVMs with its triple, oriented binary, and constant-outcome blocks.

The lowest value was **0.7984522050389461**, from a complex Gaussian start. The primal-dual objective gap was $8.4\times10^{-12}$, with primal residual $2.05\times10^{-9}$. Labels 1, 2, 3, and 6 form an almost coincident flag with combined weight approximately one. The other four labels have weights approximately $1/2$, mutual squared overlap approximately $1/3$, and negligible overlap with the flag. Thirteen starts and controls came within $10^{-6}$ of the flagged benchmark. All six deleted-SIC and reweighted-deleted-SIC solutions converged near 0.8032719. The best value agrees with the flagged tetrahedron reference to within $6\times10^{-10}$. This finite search leaves a global eight-outcome lower bound open.

Replay the dataset and census from the atlas directory with `python generate_corpus.py` and `python search_n8.py --jobs 5`. [Census report](data/n8_global_min_report.json) · [Minimizing frame](data/n8_best.npz) · [Search log](data/n8_search.log)
