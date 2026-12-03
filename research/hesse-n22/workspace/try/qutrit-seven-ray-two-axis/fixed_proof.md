# Exact all-cost certificates from a fixed ray and a two-axis rotation

**Exact claim.** Each entry of [the certificate data](fixed_records.json) defines seven complex rays and a positive rational projector radius. At the center and throughout its closed neighborhood, every admissible cost has a response with visibility at least $3/4$ obtained by a two-axis rotation with three distinct labels. When the data supply a rational conditioning witness, the checker proves the strict conditioning inequality at the center as a separate statement. The response itself works throughout the neighborhood, including for geometries on the conditioning boundary or beyond it.

## Why these rotations belong to the tested rule

For distinct labels $i,j,l$ with linearly independent rays, take the normalized projected Löwdin start anchored at $q_i$. Its other columns form an orthonormal basis of $Q_i=I-P_i$. Permitting an arbitrary complex rotation of these two columns sweeps all ordered orthogonal projectors in that plane. An element of $U(2)$ and a complex Givens rotation differ only by column phases in their action on ordered projectors.

Consequently any Hermitian $X$ with $P_iX=0$, $0\preceq X\preceq Q_i$ and $\operatorname{tr}X=1$ produces the valid mixed block $(P_i,X,Q_i-X)$ on labels $(i,j,l)$. Its spectral decomposition on the plane expresses it as a probability mixture of two allowed rotated bases, swapping the two plane eigenvectors for the second basis. The data mix these blocks with explicit positive masses. Write $E_i$ for the resulting simulated effect and $t_i=\operatorname{tr} E_i$.

For radius $r>0$, the verifier checks exactly, for every used label,
$$
 Q_i E_i Q_i\prec_{Q_i} (1/12-2r)t_i Q_i .
$$
Here strict order is restricted to the plane. Unused labels have $E_i=0$. At the central rays this already proves the stronger visibility $3/4+6r$. Since every allowed cost has $Y_i=Q_iY_iQ_i\succeq0$, adding the labelwise trace inequalities proves a nonnegative expected payoff. At least one of the rotated bases used in the mixture has nonnegative payoff against that cost.

## Why the whole neighborhood is covered

Let $\|P_i'-P_i\|_{\rm op}\le r<1/2$ for every label. For a block anchored at $i$, transport all three columns by the same direct unitary rotation $V_i$ taking $P_i$ to $P_i'$. Its eigenvalues are $1,e^{\pm i\theta}$ where $\sin\theta=\|P_i'-P_i\|$. For any unit vector $u$, $\operatorname{Re}\langle u,V_i u\rangle\ge\cos\theta$, so its rank-one projector moves in operator norm by at most $r$. In comparing leakage at label $j$, conjugate back by $V_j^*$. Applying the triangle inequality twice shows that each projector transported this way differs from its original by at most $2r$. Summing its masses gives an increase of at most $2rt_j$ in compressed leakage. The certified central margin pays this increase.

The starts remain well defined. For each triple with unit representatives $A=[q_i,q_j,q_l]$, the checker establishes $4|\det A|^2>54r^2$. The product of its two largest singular values is at most $3/2$, so its least singular value exceeds $\sqrt6 r$. Under the perturbation, choose the phases so that the distance of each pair of representatives is at most $\sqrt2 r$. Then $\|A'-A\|_{\rm op}\le\sqrt6 r$. The perturbed triple remains nonsingular. This verifies membership in the allowed rotation rule for every used block in the closed neighborhood.

**Exact free labels.** If the certificate uses blocks on only three or four labels, the radius applies only to those labels. Every other ray can move arbitrarily because it has zero simulated effect and is absent from every used start. Files with a name ending in `-core` followed by indices implement this case. On CPU joint descent 23, the three-label version uses indices 1, 2 and 3, with radius 21/40000. On the geometry `weighted-negative-candidate-0`, 14 anchored blocks establish an all-cost radius of 1513/1000000.

## Exact hardest-case outcomes

All 56 finalist rows from the two cloud stages have all-cost anchored-rotation certificates, covering 37 distinct ray-coordinate lists. [GPU-to-certificate index](fixed_cloud_index.json)

| Case | Active labels in the small certificate | Projector radius | Other labels |
|---|---|---:|---|
| First GPU minimum G1, polish-g0-84-53 | 1, 2, 3 | 0.000805 | Arbitrary |
| First GPU minimum weighted, polish-g5-7-61 | 0, 4, 5 | 0.005496 | Arbitrary |
| Targeted GPU minimum G1, hard-maximum-0 | 0, 2, 3 | 0.000519 | Arbitrary |
| Targeted GPU minimum weighted, weighted-2-weighted | 3, 5, 6 | 0.002275 | Arbitrary |
| Rational two-witness separation | 1, 2, 3 | 0.009087 | Arbitrary |

The last row uses the exact Gaussian-integer ray lines of [the weighted counterexample](cpu_witness.json). Its three-block mixture achieves the central all-cost visibility bound $3/4+6(0.009087)=0.804522$. Thus this same configuration admits a successful actual-rule response for every admissible cost even where the prescribed volume-weight average is negative for the recorded cost and first weight witness. The radius theorem holds for arbitrary choices of the other four rays.

## Reproduction

The fitting stage uses the existing numerical environment with NumPy, SciPy, CVXPY and Clarabel. The first command refits the distributed records to a temporary output. It also accepts any JSON list with fields name, r and weights and optional list of active labels in allowed. For the shipped proof, run the following from the experiment folder. The r field stores real and imaginary arrays, both seven by three. Fitting searches for a positive mixture over at most 105 triples with a designated anchor. It uses a Lorentz cone for each plane split and each label's leakage. The checker uses the supplied Gaussian-integer coordinates when present. For the other records it reads the binary64 coordinates as exact dyadic rationals. It forms normalized rational projectors, projects the encoded split onto the correct plane and corrects its trace exactly. It proves all positivity inequalities using rational principal minors.

~~~sh
python3 fixed_fit.py fixed_records.json /tmp/rotation-refit.json
python3 fixed_bundle.py
seven_checker="$PWD/fixed_verify.pyz"
(cd /tmp && python3 -IS "$seven_checker")
(cd /tmp && python3 -IS "$seven_checker" --mutations)
~~~

The three mutations remove the leakage budget, introduce a component along the anchor in a plane effect, or enlarge the claimed radius. [Standalone checker](fixed_verify.pyz) · [Replay](fixed_replay.log) · [Rejected mutations](fixed_mutations.log)

## Exact polar-rotation neighborhoods of all Hesse seven-subsets

Every independently perturbed configuration at projector distance at most $r=1/180$ per ray from any Hesse seven-subset has a successful full G1+ response to every cost. Throughout the same neighborhoods, the subfamily that keeps any one of the input rays fixed as a basis axis fails for the equal isotropic costs. The distance allows arbitrary common unitary conjugation and relabeling before comparison.

**Failure with an input ray fixed.** At Hesse all distinct pairwise amplitudes have magnitude $1/2$. For equal isotropic costs the required total fidelity is $5/2$. Repeated labels have fidelity sum at most two because they span at most a plane. If the fixed axis is assigned to another ray, the total is at most $1/4+2$. If the axis uses its matching label, each of the two remaining distinct target rays has squared projection $3/4$ on the complement. Their normalized projections have inner-product magnitude $c\ge(1/2-1/4)/(3/4)=1/3$. The best orthogonal plane pair has fidelity sum $(3/4)(1+\sqrt{1-c^2})$, by diagonalizing the difference of the two normalized projectors. Hence the total is at most $7/4+1/\sqrt2<5/2$. For the perturbation, transport the candidate basis back by the direct unitary on its fixed ray. Each column and each target projector moves by at most $r$, increasing each fidelity by at most $2r$. The original strict deficit survives $6r$.

**Success with the polar starts.** The accompanying standalone checker replays the archived proof that a positive mixture of 22 polar starts gives every used label compressed leakage ratio $\tau_H=(1-v_H)/3$ with $v_H>0.7931284$. Use the same weights on the perturbed polar starts. For each used unit-column matrix $A$, $2A^*A$ has diagonal entries two, squared off-diagonals one and characteristic polynomial $x^3-6x^2+9x-3$. The three leading principal minors of $2A^*A-(23/50)I$ are positive. Thus $\sigma_{\min}(A)>\sigma=479/1000$. Choose each column phase to minimize distance to its original ray. Its Euclidean displacement and the operator-norm displacement of its direct aligning unitary are at most $b=1001r/1000$, since their squared chord distance is at most $2r^2/(1+\sqrt{1-r^2})$. Put $e=\sqrt3 b$, so $\|A'-A\|_F\le e$.

For polar factors $U,U'$ with least singular values $\sigma_A,\sigma_{A'}$ of the respective inputs, taking the real Frobenius inner product gives
$$
 \operatorname{Re}\langle U-U',A-A'\rangle_F
 \ge \tfrac12(\sigma_A+\sigma_{A'})\|U-U'\|_F^2 .
$$
Indeed, the two positive polar factors pair respectively with $I-\operatorname{Re}(U^*U')$ and $I-\operatorname{Re}(U'^*U)$, both positive semidefinite. Thus each perturbed polar column moves by at most $2e/(2\sigma-e)$ after the chosen phase adjustment. For a unit leakage test vector perpendicular to a perturbed label, transport it back to the original label by its direct unitary. Each tested amplitude changes by at most $b+2e/(2\sigma-e)$. On taking the normalized weighted Euclidean norm of these amplitudes across all columns assigned to this label, the triangle inequality gives the bound
$$
 \sqrt{\tau_H}+b+2e/(2\sigma-e)<\sqrt{1/12}.
$$
The last comparison uses outward rational square-root bounds. It proves the required leakage bound simultaneously for every label. Each new polar start belongs to the full rule by choosing the identity two-axis rotation. [Isolated Hesse verifier](fixed_hesse.pyz) · [Hesse replay](fixed_hesse_replay.log) · [Hesse mutations](fixed_hesse_mutations.log)
