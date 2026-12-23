# Work on the open cases of section 9

Not peer reviewed. The numbers were tested with separate programs.
Notation and equation numbers are those of PROOF.md.

**Standing assumption.** Section 2 of PROOF.md asks for a Lipschitz domain Omega. A body with
a cusp-shaped edge in the water does not have this. Here it is replaced by: each bounded part
of Omega is a finite union of Lipschitz domains, with one-sided traces on the two faces of a
body. At a cusp edge these are the domains above and below the body, continued at the level of
the edge outside the body, where they join. The compact embedding and the trace theorem hold on
each domain, and Omega is connected, so the norm controls H^1 in bounded parts. So Lemma 3 holds
for Omega. Green's formula holds on each piece and the terms on common interfaces cancel, so (3)
and (4) hold.

## Result A: structures with an exact energy balance are not perfect cloaks

**Claim.** Let d = 2. Assume that the right side of (4),
R(U) = int_{D_-}|grad U|^2 - b(U), is <= 0 for every incident wave U that is a
finite sum of plane waves. Then the structure is transparent to plane waves from
at most a finite number of directions. No condition on the outer edge is needed.
This includes every structure with condition (4b) for which no body touches the surface: there
R(U) = 0 for all U. (4b) is meant in the sense of distributions on R^2, with T_1 and T_2 equal
to zero outside P, so there are no extra terms on the edge.

**Proof.** Suppose that it is transparent to infinitely many directions. By
analyticity (end of the proof of Theorem 2) it is transparent to all of them.
Choose w linear in U. By Lemma 3, a(w) >= c||w||^2 with c > 0 if U satisfies a
finite number of linear conditions. For these U, (4) gives
c||w||^2 <= a(w) = R(U) <= 0. So w = 0, u = U, and d_n U = 0 on Gamma.
So the linear map U -> d_n U|_Gamma has finite rank.

With U = H Z, d_n U = Z n_x . grad H + n_z Z' H. Its coefficients are both zero
only if n is vertical and z = -h. Gamma is not contained in z = -h, so the points
of Gamma with z != -h have positive surface measure, and their projections on the
x-plane are an infinite set (the part over a finite set has measure zero). By
Runge's theorem (with the x_i taken as projections of points where n exists) the values of (H, grad H) at any finite number of different
points x_i can be prescribed. So the rank is infinite. Contradiction.

**Consequence.** PROOF.md says after (4b) that "the method of this section gives
no contradiction", and section 9 repeats that the energy identity cannot decide
this case. This is wrong for structures with (4b): a(w) = 0 together with Lemma 3
is already a contradiction. The computed (4b) example is not a perfect cloak.

**Not covered.** Structures for which R(U) > 0 for some U on every subspace of
finite codimension, for example a trench that dominates the body at the edge.

## Result B: the body above a deeper trench, edge that closes smoothly

**Setting.** d = 2, h finite. x_0 is a point of the outer edge, B a ball about x_0.
P n B is one side of a Lipschitz graph, B \ P is in E, and d(x) is the distance of x to
the complement of P. Over P n B the structure is a trench z > -h - eta(x) and one body
b(x) < z < t(x), with eta >= 0 and t >= b. There are a constant level b_0 in (-h,0), a
number p with **1 < p < 3**, and C, such that in P n B

    eta + |b-b_0| + |t-b_0| <= C d^p ,   |grad eta| + |grad b| + |grad t| <= C d^(p-1).   (B1)

Away from B the structure is arbitrary (as in section 2). Near the edge of the body Omega
is not a Lipschitz set, but it is locally the union of two Lipschitz graph domains, above
and below the body. By the standing assumption Lemma 3, (3) and (4) hold for Omega. Let

    M(x) = int_trench Z^2 dz - int_body Z^2 dz = eta - (t-b) cosh^2 k_0(b_0+h) + O(d^(2p)).

**Claim.** If M >= eps_0 d^p in P n B, or M <= -eps_0 d^p in P n B, for some eps_0 > 0,
then the structure is transparent to plane waves from at most finitely many directions.

Let also eta + (t-b) >= c_0 d^p near x_0, with the same p, and let q = cosh^2 k_0(b_0+h).
Then a perfect cloak is not possible if eta >= (q+delta)(t-b) near x_0, or if
eta <= (q-delta)(t-b) near x_0, for some delta > 0. So a trench that is deeper than the body
is thick by a factor above q is excluded, and also one with a fixed factor between 1 and q.

**Proof.** Assume transparency to all plane waves. S(H) = int_{P n B} d^p |grad H|^2.
B_s = ball of radius s about x_0, with 2s < radius of B. c is the constant of Lemma 3
for Omega; it does not depend on s. kappa(s) denotes numbers that tend to 0 for s -> 0.
"Finitely many conditions" are linear conditions on H; their number may depend on s, not on
M_0 (dimension) and eps below. Constants C do not depend on s unless written C_s.

*Waves.* Let Q_2 be P \ B_s with the bounded components of its complement, and Q_1 a small
disc in B_s n int P. As in Theorem 2, Runge's theorem gives for each G in a space of dimension
M_0 a sum of plane waves H, linear in G, with ||H-G||_{C^2(Q_1)} <= eps||G|| and
||H||_{C^2(Q_2)} <= eps||G||. H is not controlled in P n B_s \ Q_1. All estimates below hold
there without control. Put e = C_s eps ||G||.

*Step 1, Hardy.* Let alpha > -1. In coordinates along the graph and s' = height over the
graph (s' ~ d), the one-dimensional Hardy inequality gives, with K a compact set in int P that
has a Lipschitz boundary (a finite union of balls),
int_{P n B_s} d^alpha |H|^2 <= C int_{P n B_2s} d^(alpha+2)|grad H|^2 + C_s int_K |H|^2.
If H is orthogonal in L^2(K) to the first Neumann eigenfunctions of K (finitely many
conditions), the last term is at most a small multiple of int_K |grad H|^2 <= C_s S. Hence,
with alpha = 1 (here p < 3) and alpha = p,

    int_{P n B_s} (d + d^p)|H|^2 <= kappa(s) S + e^2 .                                   (B2)

*Step 2, the right side of (4).* Over P n B it is int M |grad H|^2 + M_2 |H|^2 with
|M_2| <= C d^p. Over Q_2 it is at most e^2. By (B2), up to kappa(s) S + e^2, R(U) is
int_{P n B} M |grad H|^2.
If M <= -eps_0 d^p: a(w) = R(U) <= -(eps_0-kappa)S + e^2, and a(w) >= 0 after finitely many
conditions (Lemma 3). So S <= C e^2. Go to step 5.

*Step 3, the load.* Let M >= eps_0 d^p, l(v) = int_Gamma conj(v) d_nU dS. We show

    |l(v)| <= ( (kappa(s) S)^(1/2) + e ) ||v|| .                                         (B3)

The part of Gamma over Q_2 gives e||v||. Use a cut-off chi(x) = 1 on B_s, 0 outside B_2s;
the terms with 1-chi are over Q_2. Bed: d_nU dS = -div(m grad H) dx up to sign, with
m = sinh(k_0 eta)/k_0. Body: with mu = int_b^t Z dz and Z'' = k_0^2 Z, the fluxes on the
two faces add up to div(mu grad H) dx, and the flux on the lower face is
g = Z'(b) H - Z(b) grad b . grad H. With v+, v- the traces above and below, j = v- - v+,

    l_body = int conj(v+) div(mu grad H) dx + int conj(j) g dx .

(a) *Divergence terms.* Let f = m grad H or mu grad H. Take a Whitney partition of P n B:
cubes Q_i of side r_i ~ d, partition functions phi_i, |grad phi_i| <= C/r_i. Since
div(phi_i f) has integral 0, v may be replaced by v - v_i (mean on the enlarged cube), and
||v-v_i||_{L^2(Q_i*)} <= C r_i^(1/2) [v]_{H^(1/2)(Q_i*)}. Summing,
|int conj(v) div f| <= C ||v|| ( int |f|^2/d + d |grad f|^2 )^(1/2).
By (B1), |f|^2/d <= C d^(2p-1)|grad H|^2 and d|grad f|^2 <= C d^(2p-1)|grad H|^2 + C d^(2p+1)|D^2H|^2.
The derivatives of H solve the Helmholtz equation, so Caccioppoli's inequality on each
cube gives int d^(2p+1)|D^2H|^2 <= C int d^(2p-1)|grad H|^2. Since d^(2p-1) = d^(p-1) d^p and
p > 1, the bracket is at most C s^(p-1) S + e^2.

(b) *Jump term.* j is in H^(1/2)(B) with norm <= C||v||, and is zero outside P.
The complement of P has positive density at the edge, so int |j|^2/d <= C ||j||^2_{H^(1/2)}.
So |int conj(j) g| <= C||v|| ( int d|H|^2 + d^(2p-1)|grad H|^2 )^(1/2), and (B2) applies.

(c) *Cut-off.* div f = div(chi f) + div((1-chi)f) and g = chi g + (1-chi)g. The second parts are
supported over Q_2 and give e||v||. Apply (a) and (b) to the first parts, with the norms of v
and j on the fixed ball B. So the constants in front of ||v|| do not depend on s. The
derivatives of chi only occur over Q_2.

*Step 4.* a(w) = -l(w), and a(w) >= c||w||^2 after finitely many conditions. So
a(w) <= sup_v |l(v)|^2/(c||v||^2) <= (2/c)(kappa S + e^2). With step 2,
(eps_0 - kappa - 2 kappa/c) S <= C e^2. Fix s so small that the bracket is >= eps_0/2.
So S <= C e^2.

*Step 5.* Now s and the number N of all conditions are fixed. Take M_0 > N and G != 0 for
which all conditions hold. On Q_1, d >= c_s, so S^(1/2) >= c||grad G||_{L^2(Q_1)} - C eps||G||
>= (c' - C eps)||G||, c' > 0, because a constant G that solves the Helmholtz equation is 0 and
the space of G has finite dimension. For eps -> 0 this contradicts S <= C_s eps^2||G||^2.
So not all directions are transparent, and by analyticity at most finitely many are. QED

**Numerical test** (`check_trench.py`, not used in the proof). Axisymmetric body and trench,
h = k_0 = 1, b_0 = -0.5, thickness 0.1 (1-r^2)^p, angular mode n. As n grows, the wave
concentrates at the edge. The ratio trench/body that makes the mode transparent should tend
to cosh^2(0.5) = 1.27154. At n = 80 it is 1.343, 1.299, 1.324 for p = 1.5, 2, 2.5. The distance
to the limit decreases as n^-0.53, n^-0.97, n^-0.67 from n = 40 to 80; the factors s^(p-1) and
s^(3-p) in the proof with s ~ 1/n suggest 0.5, 1, 0.5. For the controls p = 1 and p = 4 it is
1.692 and 6.25 and increases with n.

**Not covered.** (i) Exact balance at leading order, eta/(t-b) -> cosh^2 k_0(b_0+h) (also from one
side), or a ratio that oscillates about this value, or a thickness that is not comparable with
one power d^p. (ii) Edges with p <= 1 (wedge, round or vertical edge of the
body) when the trench dominates: there a(w) and R(U) have the same order. (iii) p >= 3.
(iv) A body edge whose level b_0 changes along the edge. (v) More than one body at the edge.

## Results C to G

**Notation.** O is the set of openings: the points of the plane z = -h that are in Omega and
below which there is added fluid. O is open in the plane. P_+ is the closure of the projection of D_+, E_+ is the
unbounded component of its complement, and hat P_+ = R^2 \ E_+ is the outline of the bodies with
holes filled. E' is the unbounded component of the complement of the closure of
proj(D_+) u O. A tunnel can go below E'.

**Lemma C0.** (i) If w has zero far field, then w_0 = 0 in E', also above tunnels. Lemma 3 holds
with E' in place of E. (ii) *Free continuation.* Let U' be any function in H^1(D_-) with bounded
support and U' = U on O, and U' = U in S. Let w = u - U' in Omega. If the structure is transparent
to U, then

    a(w) = int_{D_-} |grad U'|^2 - b(U).                                                 (C1)

*Proof.* (i) Over E' the layer S is undisturbed and has the flat bed, so Lemma 1 applies. In the
tunnels |grad w|^2 is only an additional positive term. (ii) Let
L(v) = int_{Gamma, z>-h} conj(v) d_nU dS + int_{D_-} grad conj(v) . grad U'. Since d_zU = 0 on
z = -h, Green's formula in S n Omega and the equation for u give a(w,v) = -L(v) for v in V. Green's
formula for conj(u) and U in S n Omega leaves the term of conj(u) at the openings, which is
int_{D_-} grad conj(u) . grad U'. So L(u) = 0, as in (3). Hence a(w) = -L(w) = L(U'), and
int_{Gamma,z>-h} conj(U) d_nU = -b(U) by Green's formula in D_+. QED

### Result C: tunnels, and dug parts that reach outside the bodies

**Claim.** If an opening lies in E_+ (outside the outline of the bodies), the structure is
transparent to at most finitely many directions. In particular this holds for every structure with
D_+ empty and D_- not empty, and for an outer edge that is only a tunnel below an intact bed, if the tunnel
has an opening outside the outline of the bodies. No condition on the edge is needed.

**Proof.** Use (6) of PROOF.md with D_1 = D_- (all of it) and D_2 empty:

    a_1(w) + int_{D_-} |grad u|^2 = -L_+(w) - conj L_+(u),   L_+(v) = int_{Gamma, z>-h} conj(v) d_nU dS,

where a_1 is the form of S \ D_+ and w = u - U is only needed in S \ D_+. Let Q_1 be a closed disc in
O n E_+ and Q_2 = hat P_+. The complement of Q_1 u Q_2 is connected. Take the waves of Theorem 2, near G at Q_1 and
at most eps||G|| near Q_2. U is not small above the other openings and tunnels, but L_+ contains
only the bodies, which are over Q_2. Let zeta(x) = 1 near Q_2 with support where H is small. Since d_zU = 0 on z = -h,

    L_+(v) = int_{S n Omega} (zeta grad conj(v) . grad U + conj(v) grad zeta . grad U) - K int_F zeta conj(v) U .

grad zeta is not zero only in E_+, where the water has its full depth, so ||v|| controls each term, and no trace on Gamma
is needed (S \ D_+ can have cusps where a body touches z = -h). Lemma 3 for S \ D_+ depends only on the shape near F, which is
the same as for Omega. So the right side is at most C eps||G|| ||w|| + C eps^2||G||^2.
As in case 2 of Theorem 2, after finitely many conditions ||w|| and ||grad u||_{L^2(D_-)} are at
most C eps||G||, so G is within C eps||G|| of a constant on Q_1. Contradiction. QED

### Result D: steep body edges, any trench

**Claim.** Let x_0 be in the boundary of E_+ and let P_+ n B be one side {sigma > 0} of a
Lipschitz graph, with d the distance to E_+. Let the total vertical thickness of the bodies over x be at
least c_0 d(x)^p in B with **p < 1**, and h finite. Then the structure is transparent to at most finitely many directions, for
every dug part D_- (any depth, any shape, with tunnels). This includes bodies with vertical sides
(p = 0) and round edges (p = 1/2).

**Proof.** By Result C we can assume that all openings are over hat P_+. Assume transparency to all
directions, and take B_s, Q_1, Q_2 = (P_+ \ B_s with holes filled), H, G, e as in Result B, and
S = int_{P_+ n B} d^p|grad H|^2.

*Continuation near x_0.* Let y be the depth below z = -h. For x near x_0 let A(x,y) be the mean of H over a
ball of radius c y around the point with the same graph coordinate as x and the height
|sigma(x)| + C y. For suitable c, C the ball is in {sigma > 0}, and A(x,0) = H(x) for sigma > 0. Each point with
distance d to the edge is used only for y <= C d. So
int |grad A|^2 dx dy <= C int d |grad H|^2 dx. With a cut-off at the depth y = s this is

    energy <= C int_{P_+ n B_Cs} d |grad H|^2 + C_s int_{P_+ n B_Cs} |H|^2 + e^2 ,       (D1)

with s so small that B_Cs is in B.

A is defined on both sides of the edge, so it is also a continuation into tunnels that leave
the outline. Over Q_2 use zeta U with a cut-off zeta that is 1 near Q_2; its energy is at most e^2. A partition
between the two gives U' with U' = U on O.

*Hardy.* By (B2) with alpha = 0 (allowed since p < 2), after finitely many conditions,
C_s int|H|^2 <= kappa S + e^2. Here the inner estimate is used on a fixed s: Hardy on the strip d < t with
t << s gives the factor t^(2-p), and the rest is an integral over a compact set. (Order of the constants: s, then t,
then the conditions, then the dimension of the space of G, then eps.) Also d <= C s^(1-p) d^p. So the energy of U' is at most kappa(s) S + e^2. The term K int_{F_b}|H|^2 is bounded in the same
way. Since Z >= 1, int_{D_+}|grad U|^2 >= c_0 S - e^2 (over B). So (C1) gives a(w) <= -(c_0-kappa)S + C e^2, and a(w) >= 0
after finitely many conditions. Step 5 of Result B gives a contradiction. QED

*Meaning.* The water in a trench can answer only with the energy of a boundary layer, however deep
the trench is. A steep body edge removes more than that.

### Result E: hulls that are tangent to the water surface at the waterline

**Claim.** (i) Theorem 2 and Results B to D stay valid if a hull is tangent to the surface at some places, if x_0 is
not there, there is water only below the hull near these places, and Omega is Lipschitz there. (Theorem 1(a) is not
included: N_b can be infinite. A solid that rises to the waterline with a thin layer of water above it, as a flat beach, is not included.) (ii) Let P n B be one side of a Lipschitz graph and let the outer edge near x_0 be the waterline of a hull that fills -beta(x) < z < 0 over
P n B, with no dug part over B. If beta >= c_0 d^p with p < 2, or beta >= A d^2 with A > 4K and an
edge of class C^1, then the structure is transparent to at most finitely many directions. (iii) The same holds if the
structure over B is a flat plate on the surface without draft (beta = 0, a dock). Here P is the closure of
proj(D_+ u D_-) u F_b, and D_+ u D_- can be empty if F_b has interior points.

**Proof.** (i) A hull with water only below it leaves a Lipschitz domain, also at a tangent
waterline. Only (4a) used the condition of section 2, and it is needed only over B, since U is small over Q_2.
(ii) Hardy with alpha = 0: K int_{F_b n B_s}|H|^2 <= kappa S + e^2 for p < 2. For p = 2 the
one-dimensional inequality int_0^inf |f|^2 <= 4 int_0^inf r^2|f'|^2 gives, near a C^1 edge and up to a compact part,
K int|H|^2 <= (4K/A)(1+kappa) int beta|grad H|^2. Use only the layer -min(beta, A d^2) < z < 0 of the hull, where Z tends to Z(0) at the edge. So b(U) >= c S - e^2, and case 1 of Theorem 2 applies.
(iii) On the plate d_nU = d_zU = K H Z(0). So l(v) = K Z(0) int_{P n B} conj(v) H dx up to e||v||. The trace is in H^(1/2)(P n B), which is
compact in L^2, so after finitely many conditions |l(v)|^2 <= (kappa int_{P n B}|H|^2 + e^2)||v||^2, and
a(w) <= (1/c) sup|l(v)|^2/||v||^2 as in step 4 of Result B. But (4) gives a(w) = K Z(0)^2 int_{P n B}|H|^2 up to
e^2. So int_{Q_1}|H|^2 <= C e^2, a contradiction. QED

### Result F: why the bed scatters more from other directions

**Claim.** Let the structure be a vertical circular post of radius a and a bed as in Theorem 5(b)
(supported in the ring r_1 < |x| < R, even in x_1 and x_2) that is transparent to e^{+-ik_0x_1}Z. There are
c, a_0, delta > 0 (depending on K, h, n >= 6, r_1, R) such that ||m||_{C^n} <= delta and a <= a_0 imply

    ||m||_{C^n} >= c a .

For the beds that the proof of Theorem 5 constructs, the largest amplitude over all incident and outgoing directions is at
least c a, while for the post alone it is at most C a^2. So for a thin post the beds of Theorem 5 that hide it from
one direction increase the largest scattering by a factor of at least c/a. The bound ||m|| >= c a is for every small bed of this
type, the statement on amplitudes only for the constructed beds.

**Proof.** Take c-function phi = (cos k_0x_2, 0) in (9). grad H_1 . grad cos k_0x_2 = 0, so

    int m grad(v_1-H_1) . grad cos k_0x_2 dx = -e(phi).

Over r < r_1 the bed is flat and the post is vertical, so the vertical modes decouple and p solves the Helmholtz equation in a < r < r_1 with
d_rp = 0 at r = a. So p = sum A_l (J_l(k_0r) - q_l Y_l(k_0r)) cos l theta, q_l = J_l'(k_0a)/Y_l'(k_0a), with q_0 = O(a^2),
q_l = O(a^(2l)) for l >= 1, and A_0 = I + O(||m|| + a^2), I = int Z^2. By the Wronskian, e(phi) = -pi k_0^2 a^2 I (1 + O(||m|| + a^2|log a|)). (The part l >= 2
is O(a^4).) The influence of the post on v_1 in the ring is O(a^2): all vertical modes decouple in a < r < r_1, and the post changes the
Dirichlet-to-Neumann map at r_1 by the relative size |J_l'/Y_l'| or |I_l'(k_ja)K_l(k_jr_1)/(K_l'(k_ja)I_l(k_jr_1))|, which is <= C a^2 for
all l, j. The inverse is bounded uniformly for ||m||_{C^n} <= delta, since this set is compact in C^{n-1} (Lemma 8 with n-1), and interior Schauder
estimates give the bound in C^1. So
||v_1-H_1||_{C^1} <= C(||m|| + a^2) by Lemma 8. Hence c a^2 <= C||m||(||m|| + a^2), and ||m|| >= c a.
In the proof of Theorem 5 the amplitude for incident alpha and outgoing alpha' is a fixed nonzero multiple of
eps (alpha.alpha') hat m_t(k_0(alpha'-alpha)) + O(eps^2), with maximum >= c eps, and ||m||_{C^n} <= C eps.
(PROOF.md derives this for standing fields; the outgoing amplitude differs by O(eps^2).) So it is >= c a. QED

*Published examples:* bed heights 0.112 for a = 0.1 and 0.17 for a = 0.15 are consistent with the scaling. They are not a test of the
lower bound, since they come from one family of beds, and the second bed is not stored.

### Result G: energy loss at the structure

**Claim.** Let the structure absorb energy: on a non-empty open part of Gamma the condition is d_nu = i sigma u with
sigma > 0 (time factor e^{-i omega t}), or a non-empty open part of the free surface has d_zu = K(1+i sigma)u. Then the structure is not
transparent to any incident wave U != 0, from any direction. For a plane wave the forward amplitude has the bound

    |A(0)| >= P_abs / (2 I (2 pi k_0)^(1/2)),   P_abs = int sigma|u|^2 (times K on the surface),

where w_0 ~ I A(theta) e^{ik_0r} r^(-1/2) and I = int Z^2.

**Proof.** Green's formula gives Im int_{|x|=r} conj(u) d_ru = -P_abs. If the far field is zero, the propagating part of u is
that of U, whose flux is zero, and the local modes have no flux for r -> infinity. So P_abs = 0, u = 0 and d_nu = 0 on the absorbing part,
and u = 0 by unique continuation (continue u by zero through the open part). But the propagating part is U. The bound is the optical theorem:
P_abs + k_0 I int|A|^2 dtheta <= 2 I (2 pi k_0)^(1/2)|A(0)|. QED

This is a model of losses at the structure. Viscosity in the whole sea damps the incident wave itself, and is not
covered.

## Result H: wedge-shaped edges

**Setting.** d = 2, h finite, no body touches the surface near x_0. x_0 is a point of the outer edge (boundary of E) where the edge is C^2,
sigma is the distance to the edge, positive inside, and P is {sigma > 0} near x_0. Near x_0 the structure is a trench z > -h - eta(x) and one body
b < z < t, with functions that are C^1 up to the edge and

    eta = gamma sigma + o(sigma),  b = b_0 + beta_1 sigma + o(sigma),  t = b_0 + beta_2 sigma + o(sigma),  beta_2 > beta_1,  gamma >= 0,

with the matching first derivatives, -h < b_0 < 0, where b_0, beta_1, beta_2, gamma are the values at x_0 (the edge level has derivative zero along the edge at x_0).
Elsewhere the structure is arbitrary, with the standing assumption.

**Model numbers.** In the (s,z) plane let T_g = {z > -g max(s,0)} and let W = {s > 0, beta_1 s < z < beta_2 s}. Let e(s) = exp(-s). For real v let
||v||_1^2 = int |grad v|^2 + v^2, and

    q(g)   = (g/2) - E(g),            E(g) = max_v [ -||v||_1^2 (T_g) - 2 int_{z=-gs, s>0} v d_n e ],
    q_W    = (beta_2-beta_1)/2 + E_W, E_W  = max_v [ -||v||_1^2 (R^2 \ W) - 2 int_{dW} v d_n e ],

with n out of the water. For g > 0, q(g) = min_v { ||v||_1^2(z>0) + ||e+v||_1^2(T_g, z<0) } > 0. So q is increasing in g >= 0, q(g) <= g/2,
and q(g) < 1/sqrt 2 (take e+v = e(s) exp(-sqrt2 |z|) in the trench, cut off at its bed: v = 0 for z > 0). Also q_W >= (beta_2-beta_1)/2.
For a symmetric wedge of total slope beta, q_W = -2 q(-beta/2), with q(g) = g/2 - E(g) also for g < 0.

**Claim.** If the structure is transparent to all plane waves, then at each such point x_0

    q(gamma) = cosh^2 k_0(b_0+h) q_W .                                                    (H1)

If (H1) is false at one point, the structure is transparent to at most finitely many directions. In particular:
- for given b_0 and body wedge at most one slope gamma of the trench is possible;
- this slope satisfies gamma > cosh^2 k_0(b_0+h) (beta_2-beta_1): with equality or less there is no perfect cloak;
- if cosh^2 k_0(b_0+h)(beta_2-beta_1) >= sqrt 2, no trench slope is possible.

**Proof.** *Waves.* The edge is C^2, so there is a disc outside P in E that touches hat P only at x_0, with centre y_0 and radius r_0 smaller than the radius of a second such disc. So |x-y_0| - r_0 >= sigma(x) + c s^2 - C sigma |s| for x in P near x_0 (s = arc length), up to
terms that are small against sigma + s^2, and |x-y_0| - r_0 >= c > 0 for the other x in hat P. Let tau = m/r_0, m = 1, 2, ..., and
H_m = Y_m(k_0|x-y_0|) e^{im theta}/Y_m(k_0r_0). It solves the Helmholtz equation near hat P, whose complement is connected. By Runge's theorem finite sums of plane
waves approximate H_m in C^2 near hat P with an error as small as we want, for example e^{-m^2}. So U = H_m Z can be used in all identities, with this error.
|H_m| ~ (r_0/|x-y_0|)^m. So H_m is concentrated in sigma <~ 1/tau, |s| <~ tau^(-1/2). In this region, after a phase factor of modulus 1,
H_m = g(s) exp(-tau sigma + i tau s)(1+o(1)) and grad H_m = tau(-1, i) H_m (1+o(1)) in the (sigma, s) frame, with |g(s)| = exp(-c' tau s^2)(1+o(1)).
Let N = int|g|^2 ds ~ tau^(-1/2).

*Right side of (4).* int over D_-: int gamma sigma 2 tau^2 e^{-2 tau sigma} dsigma = gamma/2 per unit |g|^2 ds. In the same way for the body with the factor
Z(b_0)^2 = C_0 = cosh^2 k_0(b_0+h). The terms with |H|^2 (without tau^2) are smaller by tau^(-2). So

    R(U)/N -> gamma/2 - C_0 (beta_2-beta_1)/2 .                                           (H2)

*Left side.* We show a(w)/N -> E(gamma) + C_0 E_W. With (H2), a(w) = R(U) gives q(gamma) = C_0 q_W.

(1) *A coercive form.* For delta > 0 there is M with a_M(v) = a(v) + M int_{Omega, |x|<R'}|v|^2 >= (1-delta) int_{|x|<R'}|grad v|^2 + int_{|x|<R'}|v|^2 + c||v||^2 on V.
(Over |x| < R', the trace inequality K int_F|v|^2 <= delta int|grad v|^2 + C int|v|^2; outside, Lemma 2.) The additional form is compact on V.
Let l(v) = int_Gamma conj(v) d_nU dS, so a(w,v) = -l(v). |l(v)| <= C ||grad U||_{L^2(D)} ||v|| <= C N^(1/2)||v|| (the body faces: continue v into the body, bounded in H^1 since a
wedge with positive angle is Lipschitz). Let a_M(w~,v) = -l(v). Then ||w~|| <= C N^(1/2).
For fixed v, l(v)/N^(1/2) -> 0, since D n {supp of the concentration} shrinks to a point, so ||grad v||_{L^2} there tends to 0. So w~/N^(1/2) -> 0 weakly in V and strongly in L^2(|x|<R').
f = w - w~ solves a(f,v) = M int w~ conj(v). Add to w an element of the kernel of a on V (this does not change a(w)) such that f is orthogonal to this kernel. Then ||f|| = o(N^(1/2)) by the Fredholm alternative. So
a(w) = a_M(w~) + o(N), and a_M(w~) = max_v [ -a_M(v) - 2 Re l(v) ].

(2) *Localisation.* Let B_1, B_2 be balls with a small fixed radius rho around (x_0,-h) and (x_0,b_0), and chi_i cut-offs that are 1 in the half balls. Up to exponentially small terms l contains only values of v
in the half balls, so l(v) = sum l(chi_i v). Expand int|grad(chi_i v)|^2 <= (1+delta) int_{B_i}|grad v|^2 + C_{delta,rho} int|v|^2, and take M large. Then
a_M(v) >= (1-3 delta) sum_i int|grad(chi_i v)|^2, since the balls are disjoint. So a_M(w~) <= sum_i max_v [ -(1-3 delta) int|grad v|^2 - int|v|^2 - 2 Re l(v) ], v in H^1 with support in B_i.
For the opposite bound, let v be a function with support in the balls, with ||grad v|| <= C N^(1/2) and ||v||_{L^2} = O(N^(1/2)/tau), as the maximisers have. In general v is not in V, since the balls
reach over E and v_0 is not zero there. Let nu = v_0 over E near x_0, continued to sigma > 0 by reflection at the edge with a cut-off, and v* = v - nu(x)Z(z)/I, I = int Z^2 dz. Then v* is in V.
The support of v has vertical length <= 2 rho, so ||grad nu||^2 <= C rho ||grad v||^2, and ||v*-v|| <= C rho^(1/2)||grad v|| + C||v||_{L^2}. So the replacement changes a_M and l by at most C rho^(1/2) N + o(N), and
a_M(w~) >= sum_i max_v [ -int|grad v|^2 - C_M int|v|^2 - 2 Re l(v) ] - C rho^(1/2) N - o(N).

(3) *Straight wedges.* A map that straightens the edge and the faces has a derivative within omega(rho) of the identity in B_i, omega(rho) -> 0. It changes int|grad v|^2 and l by
relative errors omega(rho) (l by omega(rho) N^(1/2) ||grad v||). For the body use one map that is close to the identity: the differences between b, t and their linear parts have Lipschitz constant omega(rho)
on the union of the two faces, since the wedge angle is positive, so they can be continued with a small constant. For the errors of the load write l as the volume integral of grad conj(v~).grad U over D, with v~ the
continuation of v into the body; the error of grad U is o(N^(1/2)) in L^2(D). After it, the domain is T_gamma x R or (R^2\W) x R, and l is the load of g(s)exp(-tau sigma + i tau s) times Z(-h) = 1 or Z(b_0), up to o(N^(1/2))||grad v||. The part of the
load from Z' has no factor tau and is o(N^(1/2)) as well. In the integrals over the straight faces terms with g' appear; integration by parts in s against e^{i tau s} gives O(tau^(-1/2))N^(1/2)(||grad v|| + ||v||_{L^2}).
The errors can contain ||v||_{L^2}; the term with M absorbs it.

(4) *Fourier transform along the edge.* v = int v_k(sigma,z) e^{iks} dk. The load has the frequencies k = tau + O(tau^(1/2)), with weight |g^|^2. For one k the maximum is, after scaling lengths by tau, the maximum E of the model
with the zero order term k^2/tau^2 -> 1 (the terms C int|v|^2 give C/tau^2 -> 0). By Parseval's formula the maxima tend to N E(gamma) and N C_0 E_W, up to 1 + O(delta) + O(omega(rho)) + O(rho^(1/2)).
(Near k = 0 the maximum is at most C(1+log tau), and |g^|^2 is exponentially small there.) Let tau -> infinity, then rho -> 0 and delta -> 0. This proves the limit of a(w)/N, and (H1).

*Consequences.* q is strictly increasing for g >= 0: if q(g) = q(g') with g < g', the minimiser for g' restricted to T_g is the minimiser for g, and e+v = 0 between the two beds, so in the whole trench by unique
continuation. Then v = -e and v_z = 0 on {z = 0, s > 0}, and by Cauchy uniqueness v = -e in z > 0. This is not in L^2 for s -> -infinity, a contradiction. E(gamma) > 0 for gamma > 0 and E_W > 0. So gamma/2 > q(gamma) = C_0 q_W > C_0(beta_2-beta_1)/2. The last statement follows from q < 1/sqrt 2. QED

**Numerical test** (`check_wedge.py`). For a symmetric body wedge the model gives the critical ratio gamma/beta. It is compared with the full axisymmetric problem
(`check_trench.py`, p = 1), extrapolated to n -> infinity, for h = k_0 = 1, b_0 = -0.5. The full solver does not use the model (only the mesh and
polynomial helpers are common). It uses the modes J_n and not H_m, so it does not test the concentration along the edge: 

| total slope beta | full problem, n = 20, 40, 80 | extrapolated | model |
|---|---|---|---|
| 0.1 | 1.44108, 1.43948, 1.44025 | 1.4410 | 1.4422 |
| 0.2 | 1.67646, 1.68563, 1.69167 | 1.6977 | 1.6988 |
| 0.4 | 2.99956, 3.11669, 3.18476 | 3.2528 | 3.2620 |

For small slopes the ratio tends to cosh^2(0.5) = 1.2715, as in Result B. Numerically sup q = 0.385, so for this b_0 no trench slope balances a symmetric body wedge with a
total slope above about 0.52 (the proved bound is sqrt2/cosh^2(0.5) = 1.11).
A second, separate program for the model gave the same three ratios, and for wedges that are not symmetric, (beta_1,beta_2) = (0,0.2), (0.2,0.4), (-0.3,-0.1), the full problem gave
1.8012, 2.7544, 2.1253 and the model 1.8018, 2.7547, 2.1295.

**What this leaves open.** Wedges for which (H1) holds at every point of the outer edge. Waves that concentrate at one point give no more information
at leading order: near a straight edge the form is invariant under shifts along the edge and under scaling, so it is one number times a fixed form. The next order would be necessary.

## Still open after Results A to H

- One direction in infinitely deep water, three dimensions. There a structure can only remove fluid, so by
  Theorem 1(a) a structure with N(K) = 0 and N_b = 0 is not invisible. This excludes small submerged structures, so the
  method of Theorem 5 cannot start from them. For small bodies that touch the surface a scaling argument suggests the same
  (a(w) = O(a^3), but K int_{F_b}|U|^2 ~ a^2); this is not proved.
- Hiding an arbitrary large body from one direction.
- All directions: exact balance at the edge; wedge-shaped edges with the balance (H1) at every point of the outer edge;
  a tilted thin body (beta_1 = beta_2 not 0) or a flat thin body above a wedge-shaped trench; a wedge-shaped body above a trench with a steeper or vertical side;
  wedges where the outline is not C^2 or the faces are not C^1 up to the edge; dominating
  trenches with p >= 3; changing edge level; hulls with a draft of order d^2 with A <= 4K or smaller, but not zero;
  a tangent hull or a dock with a trench below it at the edge; thickness that is not comparable with one power of d or without
  the gradient bounds (B1); several bodies at the edge above a dominating trench; an outline that is nowhere a Lipschitz graph.
- A lower bound for the scattering that is explicit and valid for all shapes.
- Breaking waves and viscosity in the whole sea (outside this model).
