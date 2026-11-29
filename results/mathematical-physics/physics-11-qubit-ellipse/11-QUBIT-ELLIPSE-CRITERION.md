# Physics #11: an exact invariant-ellipse test for rank-three binary processes

## Statement

Let the complete law of a binary stream have a minimal real linear realization (V,x₀,ℓ,A₀,A₁) of dimension three: p(w)=ℓ A_w x₀, where words apply updates in chronological order, ℓx₀=1, and ℓ(A₀+A₁)=ℓ. Minimal means the states A_w x₀ span V and the effects ℓA_w span V*. The latter two properties also show that ℓ(A₀+A₁)=ℓ follows from consistency of the law if not given.

The following are equivalent:

1. A fixed binary instrument on one complex qubit, with a density matrix as initial state, generates the law. Each outcome map is completely positive and their sum preserves trace.
2. There is a nondegenerate filled ellipse E in the affine plane ℓ=1 containing x₀ such that each A_a preserves the cone K={t x : t≥0, x∈E}.
3. The law has such a qubit realization with a real symmetric initial state and real Kraus operators.

Thus compatibility goes beyond rank: it is precisely an invariant-ellipse question. This theorem works for stationary or nonstationary laws, uses exact probabilities, and does not presume that every qubit implementation uses a three-dimensional reachable subspace.

## Necessity, including a qubit with unreachable or unobservable directions

In an arbitrary qubit implementation, let R be the real span of its reachable unnormalized states in Herm(2). The minimal predictive space is the quotient of R by N, the states invisible to all future traces. To see this directly, send a state to the vector of all future trace evaluations. Its image has dimension three (the Hankel rank) and is spanned by the images of reachable states. This quotient intertwines both update maps and sends trace to ℓ. The reachability span has dimension either 3 or 4. The unobservable subspace has trace zero, since the empty word is a future.

If dim R=3, the quotient has no kernel. The normalized positive states in R form the intersection of a two-dimensional affine plane with the Bloch ball. It contains two distinct normalized reachable states (otherwise R could not have dimension three); their midpoint is strictly inside the ball. This intersection is a nondegenerate elliptical disk. Each completely positive update preserves its conical hull because it preserves R and positivity.

If dim R=4, use the image of the entire normalized Bloch ball in the quotient. It is a nondegenerate ellipse, since the trace-one ball projects affinely onto a two-dimensional plane with surjective linear part. The positive cone is invariant before projecting, and the quotient intertwines both updates, so the projected cone is invariant too. The initial state lies in it in both cases. This step is essential: looking only for a three-dimensional invariant subspace in a particular supplied qubit implementation would not be a necessary test.

## Sufficiency and a constructive certificate

Identify E affinely with the usual unit disk, then extend linearly so that K identifies with the cone of real symmetric positive semidefinite 2×2 matrices and ℓ is trace. Concretely normalized states in the disk are (I+r₁σ_x+r₂σ_z)/2, with r₁²+r₂²≤1. Let T_a be the induced positive real-linear map on Sym(2).

Use Calderón’s theorem on nonnegative biquadratic forms with a factor of dimension two. The form q(y,x)=yᵀT_a(xxᵀ)y is nonnegative on all real x,y, so it is a sum of squares of real bilinear forms yᵀB_j x. Comparing y coefficients and using that xxᵀ spans Sym(2) gives T_a(X)=∑_j B_j X B_jᵀ on the entire space. The same real matrices define a completely positive map on all complex 2×2 matrices. Because the sum preserves trace on the real symmetric subspace, the real symmetric matrix ∑_{a,j} B_jᵀB_j−I pairs to zero with every symmetric X, hence is zero. Thus completeness holds on all complex inputs. The real initial density matrix and these Kraus maps reproduce every word.

## Exact decision and data length

Choose coordinates (t,z)∈R×R² with ℓ(t,z)=t. Parametrize the ellipse by center c∈R² and a symmetric positive definite Q∈R^{2×2}. Its closed cone is t≥0 and (z−tc)ᵀ Q(z−tc)≤t². Thus feasibility amounts to five real unknowns (c,Q), the initial membership test, and, for each letter, checking that whenever (1,z) lies in the ellipse its update (t′,z′) satisfies t′≥0 and (z′−t′c)ᵀQ(z′−t′c)≤t′². This includes zero-probability updates: if t′=0 the inequality forces z′=0. Exact real quantifier elimination decides the system for rational or real-algebraic inputs. A feasible ellipse plus positive semidefinite Gram matrices for the two sums of squares is a constructive affirmative certificate. On the negative side quantifier elimination provides an exact algebraic decision; short human-readable obstructions need not exist for all inputs. This is not asserted to be a convex optimization or an efficient noise-robust test.

For known rank three, word probabilities through **length five** suffice in the ideal exact setting. The spans of states from prefixes of length ≤j and effects from suffixes of length ≤j strictly grow until they stabilize, hence reach full dimension by j=2. Find three prefix and suffix basis words of lengths ≤2 giving an invertible Hankel submatrix H_{ij}=p(u_j v_i). The shifted blocks H^a_{ij}=p(u_j a v_i) give A_a=H⁻¹H^a in the prefix-state basis, ℓ_j=p(u_j), and x₀=H⁻¹(p(v_i))_i. This uses length at most five. Without the rank-three promise, short data alone do not prove the rank bound. Equivalently, after the real reduction, two realizations of dimension at most three that agree through length five agree forever, since the direct-sum difference has dimension at most six.

## Exact examples on both sides

No: take the stationary law obtained by choosing a uniform phase of the infinite periodic output 001001…. It has a three-state classical cyclic implementation. Its length-three phase words 001, 010, 100 distinguish the three possible phases, and the subsequent period repeats that same word. The associated Hankel block is positive diagonal, so its rank is exactly three. After conditioning on these three prefixes, the qubit would have three states whose corresponding length-three future word can be distinguished with certainty. They must have pairwise orthogonal supports: probability one forces support inside the eigenvalue-one subspace of the corresponding effect, and probability zero inside its kernel. Three nonzero pairwise orthogonal supports cannot fit in dimension two.

Yes: take real Kraus matrices K₀=diag(3/5,4/5), K₁=R diag(4/5,3/5), where R has rows (3/5,−4/5) and (4/5,3/5). Completeness is immediate. Take initial state with all entries 1/2. The three states ρ, K₀ρK₀ᵀ, K₀²ρ(K₀ᵀ)² span Sym(2) by a Vandermonde determinant on 9/25,12/25,16/25; the empty-word, 0, and 10 effects span since the first two span the diagonal and K₁ᵀK₀ᵀK₀K₁ has nonzero off-diagonal. Thus the rank is exactly three. The replay verifies the matrices and rank examples using rational arithmetic.

## Sources and scope

General CP realization: Monràs and Winter, https://arxiv.org/abs/1412.3634. Identifiability and minimality: https://arxiv.org/abs/2509.03004. The positivity-to-real-Kraus step invokes the classical nonnegative biquadratic form theorem: A. P. Calderón, “A note on biquadratic forms,” Linear Algebra and its Applications 7 (1973), https://www.sciencedirect.com/science/article/pii/0024379573900529. This note gives the rank-three/qubit reduction and does not claim publication priority or address noisy inference or larger quantum memories.
