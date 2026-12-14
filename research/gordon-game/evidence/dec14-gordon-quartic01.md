# Gordon: a quartic exit bound after a mixing prefix

Private note. Dependency: orientation03.md §§1–4. This still assumes a mixing prefix, does not close the endgame, and does not prove Isbell. The opponent is unrestricted once this supplied board is reached.

## 1. Claim

Use ordinary coordinates with an unvisited target translated to 0. D,Q are unused increments and unvisited vertices. O=D∩Q gives the exits from 0 and T=O∩(−D) the paired exits. Assume the starting board of orientation03 §1, with fixed r≤10^(−18) and |D₀|/p,|Q₀|/p→r. In particular all compatible affine patterns of at most eight bits on a common variable have Bernoulli-r densities up to uniform o(1), and o(1) normalized nonconstant Fourier coefficients. A is next to move. Use its 100r²p rounds (with floors) and preserve all its conclusions. In addition A can ensure

    |O| ≤ 2·10^14 r⁴ p.                                        (1)

Outside the initial paired set and the forbidden rays below, the bound is 2·10^5 r⁴ p. These are fixed-density results for sufficiently large p; arbitrarily small fixed tolerances depending on r suffice. The original initial density of O is about r².

## 2. Controlling filler landings

Use exactly the marked pools G,F and red guard of orientation03 §§2–3, and its success rule. In the absence of a success choose a uniform valid filler. The pool marks can also be required to preserve the o(1) nonconstant Fourier bounds of the indicators

    A_v(q)=1_F(q)1_G(q−v)

simultaneously for every v. This follows by the given pattern hypothesis and independent marks, exactly as for the unweighted counts; a single mark affects a bounded number of terms of each test. Their densities are gf+o(1), with g=.1r, f=.1r(1−r), and every filler menu contains ≥.002r²p options under the bans.

Write ν for the empirical probability measure on **all** A filler landings in this interval. With probability tending to one, simultaneously for every nonnegative function J on G with ∑_ξ|Ĵ(ξ)|≤1,

    E_ν J ≤ 5 E_G J + o(1),                                     (2)

where E_G here means the whole-field mean. To avoid overloading the pool notation, subsequent E without subscript denotes this whole-field mean. Indeed for each fixed character the realized sum over filler moves differs from the sum of its one-step conditional means by o(p), simultaneously by bounded martingale differences. Being a filler is determined before A's fresh draw. There are at least 97r²p fillers. By Fourier expansion these realized averages can be replaced uniformly by the conditional averages, with o(1) error, for all such J, even adaptively chosen after the play. On an individual filler turn started at v,

    E[J(q) | past] ≤ E[J A_v]/(.002 r²)
                   ≤ (gf E J+o(1))/(.002 r²),

using nonnegativity and the Fourier bound, uniformly in v and J. This proves (2). One may take explicit errors p^−1/4 on normalized martingale sums and then use any fixed small tolerances throughout. Since (2) holds with positive probability against every adversary and the game has perfect information, the needed guarantee against unrestricted play also holds deterministically: a forced failure strategy for the adversary would contradict this bound.

## 3. A finite smoothing fact

For X⊆Q₀ let x=|X|/p. For any fixed δ>0 there exists 0≤P≤1 with

    ‖Fourier(1_X−r P)‖∞ ≤ δ,       |E P−x/r|≤δ/r.                (3)

If S⊆O₀=D₀∩Q₀ has density s, likewise 0≤B≤1 satisfies

    ‖Fourier(1_S−r² B)‖∞ ≤ δ,      |E B−s/r²|≤δ/r².              (4)

Both assertions hold uniformly for all retrospective subsets for sufficiently large p. Here is a direct proof, without any regularity input. For an indicator f under consideration, take all its Fourier modes of modulus ≥δ/8; their number is ≤64/δ². Split each corresponding nonzero phase into boundedly many equal bins of diameter much smaller than δ. Take the conditional average f′ on the common refinement cells. One needs to control Fourier coefficients even at new frequencies: a single such partition need not suffice. If some coefficient of f−f′ still exceeds δ/2, adjoin bins for that character. The L² energy of the conditional average increases by at least (δ/4)², by testing against the bounded piecewise-constant approximation to the character and orthogonality to the previous cells. Hence a bounded number of refinements suffices.

Every resulting cell C satisfies E 1_C 1_{Q₀}=r μ(C)+o(1), and similarly for O₀ with r², uniformly. Approximate each interval by a fixed finite trigonometric polynomial bounded by 1 with arbitrarily small L¹ error, for example its Fejér sums; each nonzero phase is uniform on the p-grid, and on these grids the errors converge to the circle errors. Products preserve bounded complexity and the total error is bounded by the sum of the individual errors. The stated uniformity then follows from the initial Fourier hypothesis for Q₀ and O₀. Clip f′ at r or r² respectively; by domination on the bounded number of cells this changes L¹ norm by o(1). Dividing by the appropriate constant gives (3),(4). In any normalized average E_{v,d}a(v)b(d)c(v±d) with the other two factors bounded by 1 in modulus, replacing one factor by a function within δ in Fourier supremum costs at most δ by Parseval and Cauchy–Schwarz. Reflections do not matter.

## 4. Pairing the two orientation inequalities

Use X=(v₁,...,v_n), n=xp, the subsequence of starts of filler turns after the first A turn in orientation03 §3. Let e_i be the B cost that reached v_i, so the immediately preceding A landing is

    q_i=v_i−e_i.                                                (5)

All v_i are distinct, as are all e_i. Write E₁ for the set of these e_i. Take S the final exits d lying in R₀=Q₀ minus ((−D₀)∪{0}), outside all nonzero red labels and their forbidden rays z−D₀. If its density s is already ≤2·10^5r⁴ there is nothing more to show here. Otherwise |S|≥K(r) for the orientation argument. By (1),(2) there, forgetting chronology and using symmetry of autocorrelation for the first inequality, we have

    E_{v,d}1_X(v)1_S(d)1_X(v−d) ≥ .8 r x s,
    E_{e,d}1_{E₁}(e)1_S(d)1_X(d−e) ≥ .8 r x s.                  (6)

Use (3),(4) on the last two factors, keeping the first indicator unchanged. Choose δ so small relative to r, x≥97r² and the assumed lower bound for s that, after division by r³x, each resulting average is ≥.79 s/r². Thus

    n^−1 Σ_i E_d B(d) P(v_i−d) ≥ .79 s/r²,
    n^−1 Σ_i E_d B(d) P(d−e_i) ≥ .79 s/r².

The means need not be independent. The pointwise inequality ab≥a+b−1 on [0,1] and E B≤1.01s/r² imply

    n^−1 Σ_i E_d B(d) P(v_i−d)P(d−e_i) ≥ .57 s/r².              (7)

Discard indices where the A landing in (5) came from a success. Their proportion is ≤2/97 by orientation03 §3. Each discarded summand costs at most E B≤1.01s/r², so the remaining normalized sum is still ≥.54 s/r². Using B≤1 and changing variables t=v_i−d bounds each retained summand by

    J(q_i),       J(q)=E_t P(t)P(q−t).

Each retained q_i is a different occurrence of a filler landing. There are at most 100r²p such landings overall, and J is nonnegative with ∑_ξ|Ĵ(ξ)|=∑_ξ|P̂(ξ)|²≤1. Apply (2), **adding back all filler landings**, so there is no conditioning on the next outcome being a stall. We obtain

    .54 s/r² ≤ (100/97) · 5 (E P)² + o(1)
              ≤ (100/97) · 5 (1.01 x/r)² + o(1).

Since x≤100r², this contradicts s>2·10^5 r⁴ for large p.

## 5. Exclusions

Every remaining exit outside this argument is either itself one of fewer than M=10^12 red labels, or belongs to one of the M+1 groups

    S_z=O_final∩(z−D₀)

indexed by a nonzero red z or z=0. The latter case includes all initially paired exits, not just those still paired. Each group lies inside O₀∩(z−D₀), a set with density r³+o(1) and o(1) nonconstant Fourier coefficients uniformly by the hypothesis. For a group with |S_z|≥K(r), only the first orientation inequality is needed. It gives

    .8 r x μ(S_z)
       ≤ E_{v,w} 1_X(v)1_X(w)1_{O₀∩(z−D₀)}(v−w)
       ≤ r³ x²+o(1)

by a Fourier expansion. Therefore μ(S_z)≤125r⁴+o(1); the same is automatic for smaller groups. Summing over all groups and §4 proves (1).

This argument uses unrestricted choices after the supplied prefix, but not an arbitrary opening history, and nowhere guarantees an empty exit set or final hit. Its essential step is to pair the two *oppositely signed* shift tests at the **same** actual B move after smoothing them, rather than treating them as independent or requiring the projection to preserve the chronology.
