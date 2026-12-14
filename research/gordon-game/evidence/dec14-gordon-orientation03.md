# Gordon: directed exit pressure after a mixing prefix

Private note, 14 December 2026. The opponent here is entirely unrestricted after the warm stage, including seeing and targeting the chosen origin, and the subsequent play is deterministic. This yields stringent exit control and an orientation test, **not a proof of the winner**. In particular an exit whose opposite cost has gone can still resist. The warm hypothesis itself is supplied by uniform play but so far is not known to be enforceable against an unrestricted opponent.

## 1. Statement

Ordinary coordinates: v is current, D unused nonzero costs, Q unvisited labels. Use d in D and q=v+d in Q; delete d,q from their respective sets, set v=q. Translate any chosen unvisited target to 0 (translation acts on v,Q only). Write

    O=D∩Q,   T=D∩Q∩(−D),   R=Q minus ((−D)∪{0}).

O is the set of exits from 0. The members of T will be called paired exits, since their negatives also remain available as costs. Landing in R gives no immediate access to 0. A subscript 0 denotes the starting board in these coordinates.

Fix 0<r≤10^(−18) independent of p. Suppose D₀,Q₀ each have density r+o(1), and satisfy the following pseudorandomness hypothesis: for any at most 8 prescribed membership tests of D₀ and Q₀ at nonconstant affine maps of a common variable, the fraction of arguments satisfying the tests is the product Bernoulli-r prediction plus o(1), uniformly in all these tests. An identical set and identical map is tested just once (incompatible prescriptions are disallowed). Opposite slopes are distinct, and the two sets at the identical argument are distinct tests. Require also o(1) nonconstant normalized Fourier coefficients of all these pattern indicators. Only finitely many accuracy levels depending on r are needed. This is a nonvacuous hypothesis, see §6.

For any such board on A's turn and all sufficiently large p, A can enforce the following against every subsequent choice of B for N=floor(100r²p) A–B rounds.

* The target remains unvisited, and both players always have at least .002r²p legal moves.
* At the end, |O|≤130r³p and |T|<K(r), with K(r) a constant independent of p.
* There is a subsequence X=(v₁,...,v_n) of the distinct A starts after B moves, 97r²p≤n≤100r²p, such that, for all but <K(r) final exits d,

      #{(j,i): j<i, v_i+d=v_j} ≥ .8 r n.                       (1)

  More precisely the same estimate in aggregate holds on every subset of at least K(r) final exits. Thus surviving exits must be frequent differences of X with a strong prescribed temporal orientation, not just frequent differences of the whole initial set.
* Let e_i be the B cost which reached v_i. Outside the bounded collection of forbidden rays in §2, any final exit d already in R₀ has no i<j with v_i+e_j=d. For all but <K(r) of these exits,

      #{(j,i): j≤i, v_i+e_j=d} ≥ .8 r n.                        (2)

If O is empty then landing on 0 wins immediately, but the above conclusions do not force O empty, or ensure such a landing.

## 2. Filler pools and danger guards

The fixed initial pools G⊂D₀ and F⊂R₀ are formed by independent additional marks, each present with probability .1, separate fields for the two pools. Choose and fix a realization obeying the ensuing bounded-order estimates. These follow from the initial hypothesis and bounded differences: for prescribed affine tests each mark changes at most boundedly many summands, and one takes a union bound over polynomially many tests. At exceptional arguments where distinct affine maps agree, the discrepancy costs O(1/p). Put g=.1r and f=.1r(1−r); these are the limiting pool densities.

For the current board define

    L(z)=#{d∈G∩D: z+d∈F∩Q}.

Mark z red as soon as L(z)<gf p/2, and keep it red. There are <M=10^12 red labels in the whole interval. Here and below this also holds at any partial prefix of the interval under arbitrary play. To prove it, consider any set Z of M labels on the final or partial board. The initial L values are each (gf+o(1))p. The required patterns cause no coincidences: G(d) uses D₀(d) and F(z+d) uses Q₀(z+d),D₀(−z−d). Let a(d)=E_{z∈Z}1_F(z+d), b(q)=E_{z∈Z}1_G(q−z). Then

    E_d 1_G(d)(a(d)−f)² ≤ gf/M+o(1),
    E_q 1_F(q)(b(q)−g)² ≤ gf/M+o(1).

These are just the pair expansions; for two distinct shifts the off-diagonal tests factor by the same affine-map check. Each side has lost at most 200r²p members. Thus by Cauchy–Schwarz the mean decrease of L(z)/p over Z is at most

    200r²(f+g) + 2 sqrt(200r² gf/M) + o(1) < .1gf.

This proves the bound by monotonicity.

On A's turn forbid any landing q itself red or on any ray z−D₀ of a currently red z≠0. Forbidding z=0's ray is unnecessary, since A uses only R₀. The current A start v initially has L(v)=(gf+o(1))p. On subsequent A turns it has L(v)≥gf p/2−4: the previous A ban prevented B from reaching any already-red label, and the two intervening plies change L by ≤4. For each red z≠0 the initial number of filler choices blocked on that ray, for any v, is at most

    #{q∈F: q−v∈G, z−q∈D₀} ≤ (fg r+o(1))p.

Indeed −q and z−q are different maps; the third D₀ test at q−v has the opposite slope. Thus the intersection is controlled even if z=v. Since Mr≤10^(−6), there are still ≥.002r²p legal filler choices after all bans. At B's turn the selected q was not red before A moved and L(q) decreased by at most two, giving the same legal lower bound. A landing in R₀ always prevents B moving to 0. The rays in (2) refer to **all** nonzero labels ever marked red; we also exclude those labels themselves in that claim.

## 3. A's rule

At each turn A only uses unbanned landings in R₀ which remain available. If possible do any of the following:

1. use a cost in O;
2. use cost −d for d∈T;
3. land at a member of O.

Otherwise make any legal move with cost in G and landing in F under the bans (a filler). The first three types together are called successes. Every success decreases |O|+|T| by at least one; in particular the second type removes d from T even if d is still an exit. No move can increase this sum. Pseudorandomness gives |O₀|+|T₀|=(r²+r³+o(1))p≤2r²p. Thus at most 2r²p successes occur, and after omitting the first A turn, the starts of all filler turns give the required X. These are distinct B landings, hence in Q₀. The B costs immediately preceding these turns are e_i. Keep the temporal ordering of this subsequence.

## 4. A mean estimate and the orientation test

For any set S of ≥K(r) distinct field elements, the following holds with U any set, regarded as unnormalized labels and μ(U)=|U|/p:

    (1/(p|S|)) Σ_{u∈U,d∈S} 1_A(u±d)
        = μ(U) a + error.                                    (3)

Here A is any of Q₀,D₀,F,G, or Q₀∩(z−D₀) for arbitrary z (including z=0), and a is respectively r,r,f,g,r². Reflections of these sets and U may also be used. The absolute error may be chosen <10^(−4)r³/(M+10). Indeed the indicator averages over S have L² deviation from their respective means at most sqrt(1/K(r)+o(1)), by expanding the square using autocorrelations at distinct shifts. Every listed autocorrelation factors by the assumed pattern estimates: the D₀ tests for Q₀∩(z−D₀) have equal slopes and distinct offsets. Cauchy–Schwarz proves (3). Choose K(r) sufficiently large, then p. The estimate is uniform even for completely retrospective U,S.

Suppose S is any subset of ≥K(r) final exits. At every v_i the cost d∈S was available. Count potential landings v_i+d∈Q₀. Write x=n/p and normalize pair counts by p|S|. The initial count is rx up to (3)'s error. Exclude the following:

* landings in Q₀∩(−D₀), or on a forbidden ray of any ever-red label. These contribute ≤(M+1)r²x plus the summed errors by (3). Also remove landing 0 and red labels themselves at cost O(M/p), since the v_i are distinct.
* landings in F: at most fx plus the error. This excludes all prior A filler deletions.
* landings already spent by A successes, or by B moves not leading to X. Let W be the union of all such landing labels; μ(W)≤4r²+O(1/p). Since every v_i∈Q₀, these potential contacts are at most

      (1/(p|S|)) Σ_{w∈W,d∈S} 1_{Q₀}(w−d) ≤ r μ(W)+error.

Every remaining potential landing must have been spent by an earlier v_j with j<i, since otherwise the filler turn i would have admitted a success. The normalized surviving count is at least

    rx − (M+1)r²x − fx − 4r³ − .001r³ − o(1) ≥ .8 rx

using x≥97r². This proves (1) in aggregate; any ≥K(r) exceptions to the individual version would contradict it by taking those exceptions as S.

The identical argument applies to −S whenever S consists of final **paired** exits. Their negatives were playable as costs throughout, and an available landing would have permitted a success of type 2. The two lower bounds then sum to ≥1.6rx, whereas their sum is at most

    (1/(p|S|)) Σ_{v∈X,d∈S} 1_{Q₀}(v+d) ≤ rx+error,

because the two chronological orientations count disjoint ordered pairs of X at a given displacement d (reverse the indices for the −d count). Hence |T|<K(r).

For (2), take S in the stated subfamily. Every d∈S lies in R₀ and was an unvisited, unbanned exit at every v_i. If d−v_i were an available cost, that would be a success of type 3. In particular e_j=d−v_i with j>i is impossible. Initial cost contacts d−v_i∈D₀ have normalized count rx up to error. Those spent by A fillers account for ≤gx plus error. The other costs not in the list e_i belong to A successes or B moves not leading to X; by (3) with Q₀ they account for ≤4r³ plus error and O(1/p). This gives the asserted .8rx lower bound, now allowing e_i itself because it was spent immediately before v_i.

## 5. Shrinkage of the whole exit set

The initial O₀ has density r²+o(1) and o(1) nonconstant Fourier coefficients. Hence by the Fourier expansion and Cauchy–Schwarz,

    p^(−2) Σ_{i,j} 1_{O₀}(v_j−v_i) ≤ r² x² + o(1).

If |O|≥K(r), (1) on S=O gives a lower bound for the same sum of .8 rx |O|/p, since every displacement has just one value. Therefore |O|/p≤1.25 rx+o(1)≤125r³+o(1), proving the stated bound in all cases.

## 6. Origin and limitation

For the fixed-order hypothesis of §1 one may use independent uniform legal play on **both sides** from the opening until the first A turn at floor((1−r)p) or later. Apply the local mixing lemma lateatt03 §2 to order eight. Every pattern has the indicated independent Bernoulli law, even for different bits at the same argument: in the uniform formal marginal update each present bit is lost at rate 1/(p u) up to arbitrarily small cumulative error when remaining density is u. The proof for all-present products is the scalar recursion with factor 1−j/(pu) on j bits, followed by inclusion-exclusion; coincident effects have the same O_j(1) exceptional displacements or O_j(1/p) proposed frequencies as in lateatt03. The regular menus have size (u²+o_*(1))p, and the boundedly many exceptional rows do not stall by warm survival. Here o_* can be made any fixed positive accuracy with exponentially small failure, as sufficient for §§1–5, or taken to zero by diagonalization. Changing the position origin to any unvisited target preserves the uniform affine-test assertions. Thus the deterministic post-warm result is nonvacuous for actual histories.

Unrestricted play need not produce this warm distribution. Even on it, (1) and (2) are one-sided: they do not preclude a smaller set of one-sided exits with these orderings. They do not give a deterministic last move or settle Isbell.
