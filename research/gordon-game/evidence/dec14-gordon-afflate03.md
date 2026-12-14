# Gordon: late separation and persistence with sparse but sufficiently large menus

Private supplement (14 December 2026) to dec14-gordon-aff03.md. No numerical solver is used. This is a strategy result conditional only on the indicated menu sizes, not an unconditional game-winner result.

## 1. Statement

At an arbitrary signed board let r₀ be the number of unused colors. Use the coordinates and α_g of aff03. Let L≤r₀ be a positive integer with L/√r₀ tending to infinity. The designated player B can force α_g≥10^(−20)L simultaneously for **all** affine bijections g within 3·10^(−10)L further plies, unless the game has ended or some B turn has fewer than L legal choices before completion. The requirement on L can equivalently be replaced by L≥C√r₀ for a sufficiently large absolute constant C.

The designation can then maintain at least 10^(−21)L through subsequent play until a first such shortage, with no restriction on opponent play. In particular for any fixed c>0, L=⌊cp⌋ suffices; the result also works with L=o(p). Every center z then has at most r−10^(−21)L decompositions z=d+y with d∈D, y∈Y, at all times after the initial preparation while this guarantee persists: apply g(y)=z−y. It is an upper bound, not a lower bound on choices.

## 2. The phase choice

We give details because the legal subsets need not be Fourier uniform. Work in F_p. For an integer s between 1 and p/2 define the tent

    H_s(x)=|[0,s−1]∩(x+[0,s−1])|/s.

It takes values in [0,1], is supported at |x|_p<s, its Fourier coefficients (normalized by 1/p) are nonnegative and sum to H_s(0)=1. Its mean is s/p. Therefore a product of dilated tents with a common center before dilation has Fourier ℓ¹ norm at most one and mean at least the product of the means: before translating the center, all Fourier coefficients are nonnegative and the zero-frequency contribution includes the product of the zero frequencies.

For any function F with Fourier ℓ¹ norm ≤1, and any E⊆F_p with m=|E|, uniform nonzero ξ satisfies

    E_ξ |Σ_{d∈E} F(ξd) − m·mean(F)|² ≤ 2m.

Indeed expand into nonzero frequencies; for each, the mean square of the corresponding character sum is at most pm/(p−1) by orthogonality. Use the triangle inequality for the root mean square and the Fourier norm bound.

At the start of a targeting block form all E_k=D∩(k−Y), where k ranges over the then-current vertex and the at most r₀ unvisited vertices. A future B start can only have one of these k and cannot repeat one. For |E_k|≥L and nonnegative F≤1 of mean ≥μ=10^(−7), the probability that fewer than μ|E_k|/2 entries have F(ξd)>0 is ≤8/(μ² L). Thus for one or two prescribed tests there is one fixed phase ξ for which all but O(r₀/L) possible starts pass all required tests. The implicit constant is absolute. In particular the number of exceptions is o(L) under the stated scale, and ξ is chosen afresh before the block.

For g(t)=ct+β and c≠2 use the product of three tents of width ⌊p/100⌋ in the argument w−u and its c and c⁻¹ multiples, where |(2−c)u|_p=(p−1)/2. These tests imply exactly the clean-move phase bounds of aff03 §4 **in the scaled coordinates**, multiplying k,d,y,β and all subsequent coordinates by ξ. When c=2 use two separate tests on w/2, tents of width ⌊p/1000⌋ centered at ±⌊3p/400⌋. Both means exceed μ. For every scaled starting position at least one entire support has z=w/2 within p/100 of zero and farther than or equal to p/200 from ξ(k+β/2), since the two centers are nearly .015p apart. This supplies the two requirements of aff03 §5.

## 3. Target one arbitrary g

Put n=⌊10^(−10)L⌋. Take any one targeting block of N=⌊n/100⌋ or ⌊n/10⁶⌋ rounds. We guarantee

    α_g(final) ≥ N/200.

At a B turn with at least L choices, the corresponding initial E_k has size at least L. At most 4N of these choices have ceased to be legal by the time k occurs. In addition, over the currently legal list there are at most 2α_g nonclean membership failures (d∈g(V) or g(y)∈T), plus the one possible equality d=g(y) from aff03. If c=−1 and k=β, treat that turn as exceptional. Otherwise choose any eligible clean move in the prescribed phase, using an arbitrary fallback if no such move exists.

To verify this, suppose α=α_g(final)<N/200. Then throughout the block α_g≤α+2N≤3N. At every nonexceptional start the supply μL/2 exceeds 4N+6N+1, so the fallback is never used there. Let b be the number of exceptional turns, at most O(r₀/L)+1=o(N). The retrospective matching argument of aff03 §3 now misses at most A=α+2b of the W arrivals and also at most A of the W colors. For c≠2, the two separate inequalities placing a W color near incompatible centers can fail for at most 4A+b+2 indices altogether, contradicting N≤4A+b+2.

For c=2 keep all the notation of aff03 §5 but put z_i=0 on an exceptional B turn, and H_i=0 at any unmatched W landing. Then ||K||≤||H||≤||z|| and ||K−z||²≥(N−A−1−b)/4. The identity W'_i=2U_j for a matched W color uses a clean j by the matching definition and additionally needs an ordinary i. Thus at most 4A+b+2 indices fail. The same energy computation gives

    N−A−1−b ≤ 36(4A+b+2).

Consequently N≤145α+327b+73, again a contradiction. All non-asymptotic inequalities are explicit, so increasing the constant C in §1 suffices in place of the little-oh assumption.

## 4. Simultaneous compression on a pre-existing board

Start with n rounds, keeping the multiplicative-weight construction of aff03 §2 with legal denominator L. Denote the pre-existing spent sets by T₀,V₀. In addition to the counters m_h there, mark each affine g with α_g(initial)≤3n. For each such g keep a counter n_g counting B choices d∈g(V₀). On every B turn the conditional probability of incrementing this counter at a uniform legal color is at most 3n/L, since d∉T₀. Minimize the sum of powers of two of **all** counters. We use log r₀ regardless of p. Even if p is extraordinarily larger than r₀, the following restriction of the counter families suffices.

Live labels throughout a stage belong to its initial sets D₀,Y₀, of common size at most r₀ and at least L when the threshold holds. For a g with α_g(initial)≤3n, at least L−3n≥2 ordered matches g(y)=d with y∈Y₀,d∈D₀ exist, so there are at most r₀⁴ such g. For h the images of two distinct members of D₀ within D₀ again allow at most r₀⁴ maps; omitted nonidentity h can have |P∩h(P)|≤1 automatically since P⊆D₀, and need no counters. Therefore both counter maxima are ≤log₂(2r₀⁴)+n log₂(1+3·10^(−10)+1/L)<n/20 for large enough L. This proves |P∩h(P)|≤n/10 for all nonidentity h and n_g<n/20 for all the marked g.

Any g with α_g<n/10 after this stage must have been marked. At least .85n members of g⁻¹(P) now belong to V∖V₀, which has size 2n. Three such g would require at least 3·.85n−3·.1n>2n vertices. Thus there are at most two, as desired. Apply §3 to them consecutively in the two indicated block lengths. Use arbitrary legal choices in any absent blocks. As in aff03 §6 all losses to untargeted identifications or through later blocks use just the one-per-move Lipschitz bound. At the stage end all α_g are at least 10^(−20)L.

## 5. Persistence by repetition

Simply rerun §4 + §3 in fixed epochs of at most 3·10^(−10)L plies each. We specify a refinement of the choice within every epoch to ensure a lower bound throughout, not just at completed endpoints.

In §4 use as before all legal choices. In a targeting block of §3 use the clean phase menu whenever this has size at least μL/4 and otherwise all legal choices. The proof by contradiction there is unchanged because under its contradictory assumption at least μL/2−10N−1≥μL/4 choices exist on every nonexceptional turn. We may sharpen this to treating every normal phase step as a choice from at least μL/4 colors, regardless of the contradiction assumption.

For any fixed g, ignoring its at most one singular turn, a uniform selection from such a menu hits one of the two membership failures or the equality in §3 with probability ≤(2α_g+1)/(μL/4). On all other rounds α_g cannot decrease: the clean B step raises it by one and the W reply can undo at most one. To control every g with no dependence on the number of epochs, we may impose the same power-of-two potential as §4 **simultaneously** on counters for possible losses. During each epoch consider g with α_g at its start at most 3·10^(−10)L+10^(−20)L; there are ≤r₀⁴ possibilities by the same two-pair argument as long as the menu threshold holds and the remaining sizes are at least L. Other g cannot fall to the smaller claimed bound in the epoch.

Specifically put δ=10^(−20). For each such g count losses only at nonsingular B turns starting with α_g≤2δL: increment when cleanliness for that g fails. The conditional probability of each increment, under a uniform choice in the prescribed menu, is at most

    (4δL+1)/(μL/4) ≤ 3·10^(−12)

for all sufficiently large L. Combine all the counters by normalizing each account 2^m by (1+q)^t at its own probability bound q and number t of relevant rounds so far (using the full epoch for loss counters and only the compression block for the counters of §4). Choose a legal menu entry minimizing the new total. The total never increases, since the conditional expected total under uniform choice cannot increase. This adds only a constant in the logarithm of the number of accounts in §4, preserving those estimates. Each loss counter throughout the epoch is at most

    log₂(3r₀⁴) + 1.1·10^(−10)L log₂(1+3·10^(−12)) < δL/4.

One B–W round can lose at most two, and the unique singular round costs at most two more. Starting at α_g≥δL, the last crossing below 2δL, if any, therefore leaves α_g≥δL−2−2−2·δL/4, still above 10^(−21)L (also allowing one final unpaired step). This applies even in a short incomplete final epoch. At every completed epoch the stronger simultaneous bound δL has been restored. The claim follows.

An additional strategic outcome is a robust obstruction to a state description that would make the two live sets almost affinely equivalent all along a dense-choice segment. No inference on the last move is automatic, since the guarantee is conditional on the number of choices, not on reaching a specified length.
