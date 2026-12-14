# Contiguous F ranks starting at −3

Internal cloud lemma, 14 December 2026. Companion script 02_three.py. Dependencies: 04_children, 04_even, 04_m1hole, 04_m1even (including its addendum). This is a permutation theorem for graceful-labeling constructions, not the whole lobster conjecture.

**Statement.** Let G≥3 be odd. Give every rank −3,−2,−1,0,…,G−1 an arbitrary positive multiplicity c_i. Set C=Σ c_i. On [0,C) write
    F_{2j}(x)=x+j,     F_{2j−1}(x)=C−1−x+j.
A permutation using the prescribed counts of these rules exists exactly when
    Σ c_i (floor(i/2)+C[i odd]) ≡ 0 mod 2.                             (1)
No assumption c₀≥2 is needed.

## 1. Erasure and reflection

Necessity follows by summing F_i(x)−x modulo two. Write d,a,b,c for c_{−3},c_{−2},c_{−1},c₀. Reflecting inputs about (C−1)/2 swaps the two multiplicities at each pair (2j−1,2j), and preserves the support since G is odd. All reductions below preserve (1): for the surviving rows, the relabeled maps still have the indicated formulas, and the scalar sums differ by exactly the removed edge contributions and the fixed translations of the surviving inputs and outputs. Equivalently, at any assignment of the rules to domain slots, the parity of the output sum is independent of that assignment, since each displacement is constant mod 2.

Use −1 at 0 and −2 at C−1; their outputs are C−1 and C−2. Subtract one from the remaining inputs. With new order C−2 all remaining indices increase by two. This leaves
    c′_{−1}=d,   c′_0=a−1,   c′_1=b−1,   c′_i=c_{i−2}   (2≤i≤G+1).
If b≥2 and a≥2, the support is now contiguous from −1 and 04_even §1 applies. If b≥2 and a=1, take −1 on the largest remaining input (output zero) and subtract one from all remaining outputs. This lowers every even rank by two, preserving all odd ranks. The resulting ranks are −1 with d−1 copies, then the entire interval 0,…,G positive: G odd is used here. Apply 04_children or 04_even §1. By reflection the result holds also if c≥2.

It remains to treat b=c=1. If an orientation has a≥2 and d odd, the first erasure leaves one hole at 1 and an odd number at −1. Apply 04_m1hole with m=G+2. If d,a are both even and G≥9, apply 04_m1even with m=G+2 instead. Every case having at least one odd d or a has the former orientation, unless d=a=1.

There remain just two families:
* single: d=a=b=c=1, any odd G≥3;
* even: d,a both positive even, b=c=1, G=3,5,7.

## 2. Finite verification

Use the occupancy proof in 04_children, as specialized in 04_neg. Exactly as there, a t-coordinate 0≤t<C is the input t/2 for t even and C−1−floor(t/2) for t odd. A rank i uses output j=(t+i)/2 on matching parities and C−1−f with f=(t−i−1)/2 otherwise. This identity holds also at negative ranks.

At nominal site i, with r extra pairs complete, the origins of (t,j,f) are (i+2r,i+r,r). An ordinary request S advances by (1,1,0), a first extra by (0,0,0), its partner by (2,1,1). At each site 0,…,G−1 put c_i−1 extras and then S. All extras are paired consecutively, starting with the negative prefix below. X,E denote the first and second ordinary extra, U,D are the corresponding extras at rank −3, V,W at −2, A,B at −1. Negative extras are scheduled at nominal site 0. Only final unpaired extras are allowed.

The script stores marks as the symmetric differences from occupied negative rays of the three coordinates. A mark must be free, and is retained after translation of the origins. A debt stores nominal requests minus actual assignments at each relative site. An actual assignment to relative b∈[−3,3] at relative t=a has relative output mark (a+b)/2 or (a−b−1)/2 respectively. Debt gains one at the nominal requested site, loses one at b, and its offsets decrease by one at each S. The restrictions on masks, debt and total cost merely discard witnesses. Terminal states have zero debt, t occupancy exactly the required interval, and complementary output masks: for w unpaired extras the occupancy of j at relative u and f at relative w−1−u must differ. The finite masks of radius two make testing u=−5,…,5 sufficient. This includes the out-of-range permanent marks, so all actual outputs are in range and unique.

For k S's before the partner of an extra at relative rank h (ordinary 0, final initial extra −1 or −2), one may instead mark j at relative zero after s of the k steps and mark t at relative 2s−k−h just before the partner. These marks give exactly one match at the requested rank. Their placement is subject to the same occupancy restrictions. For k>8 use templates k=9,…,16. Require an exact eight-step S loop somewhere in the ordinary stretch, or exact four-step loops in both parts of the delayed stretch, as in 04_children. Inserting any number of these loops, the same number on both sides in the delayed case, preserves the relative masks, debts and 2s−k−h. Thus the same witness works for every larger k in the same residue mod 8.

As in 04_children, maintain the four-bit parity signature of extra requests, relative to the current site modulo four and modulo complement. For a paired extra starting at offset h and ending at k, toggle h and k modulo four then rotate right k. For a singleton S rotate right once. At a completed word ending in S, require terminal occupancy if its signature is 0 or 3; for a word ending after the k≥1 singleton steps of a final unpaired extra, include the virtual partner at the next site in the signature but **not** in the occupancy and require terminal occupancy for signatures 0 or 6. These are precisely (1) by the terminal calculation in 04_children; in the unpaired case toggling the final 0-bit sends {1,7} to {0,6}.

For the single family use U,W, then A as first extra; initial signature before A is 6. The next partner is at k≥1 since c=1. The unbounded run tracks the count of S steps saturated at three. This proves the required terminal checks even at even lengths ≥3 for this family.

For the even family schedule one −1, one −2 and two −3 as two paired extras, in any order (take the union of all orderings). Then use (d−2)/2 repeats of U,D and (a−2)/2 repeats of V,W, followed by V as first extra. The signature before this final V is 12. For each repeated pair step, if the current subset contains a previously considered subset, all its suffix obligations are therefore covered: every step is monotone and the pair does not change the signature. This works separately for both streams. The verifier enforces termination of each such reduction. Here the number of S steps is at most seven, with checks only at 3,5,7. Again k≥1 at the initial unpaired V. We omit k=6: it is impossible for a completed word of the given odd lengths unless G=7 and c₀,…,c₅=1 with c₆≥2. In that event reflect inputs at the beginning, swapping ranks 5 and 6, to obtain initial k=5 instead. The other even-family conditions are unchanged.

The usual antichain test retains a subset obligation only when not covered by a previous smaller subset with the same signature and length counter. A state is discarded by preliminary reverse reachability only if no terminal state can be reached. Finite termination with all checks passing proves existence uniformly, not merely for the displayed example sizes. Run python3 02_three.py with assertions enabled.

    goals 8
    states 19824 16634 [7959, 4801, 3874]
    single 3525
    even 2921
