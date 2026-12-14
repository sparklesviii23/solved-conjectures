# Gordon: simultaneous shelter and attack after a mixing prefix

Research note on the scope of fixed-target steering. This concerns arbitrary subsequent opponents from the mixing board of orientation03.md. It does **not** force a win, since a player can change target, or play beyond the shielding window.

## 1. Shielding lemma

Work in ordinary coordinates. With unused costs D, unvisited vertices Q and current v, choosing d∈D with v+d∈Q spends both and moves to v+d. Start on the designated player's turn with D₀,Q₀ satisfying orientation03 §1, for fixed 0<r≤10^(−18). Choose any subsets P⊂D₀, U⊂Q₀, of total size ≤.001/r. They may be chosen after seeing the board.

For N=floor(.0005 rp) complete rounds the designated player A can guarantee that **every** member of P and U remains unspent in its respective stock, against arbitrary choices of the other player B. During all these rounds the legal menus for both sides contain ≥.2 r²p choices. In particular for any target z∈Q₀ and any chosen list of costs d in D₀ with z+d∈Q₀, one can protect both the target and all its listed exits subject to 1+2 times the list length ≤.001/r. There are initially (r²+o(1))p such costs.

Proof. Throughout these rounds let

    L(w)= #{d∈D:w+d∈Q}.

Mark w red when L(w)<r²p/2; red marks persist. Put M=ceil(.1/r). There are fewer than M red labels ever. To see this, take any M shifts Z at the end or a partial prefix. Initially the rows have density r²+o(1). Writing a(d)=E_{w∈Z}1_{Q₀}(w+d) and b(q)=E_{w∈Z}1_{D₀}(q−w), the affine hypothesis gives

    E_d 1_{D₀}(d)(a(d)−r)² ≤ r²/M+o(1)
    E_q 1_{Q₀}(q)(b(q)−r)² ≤ r²/M+o(1).

In each stock at most .001rp labels are erased. Cauchy–Schwarz bounds the total decrease of the average row density by

    .002r² + 2 sqrt(.001 r³/M) + o(1) ≤ .202 r²+o(1).

Red marks therefore cannot number M.

At every A turn choose an available q=v+d subject to

* d∉P, q∉U, and q is not red;
* q+c∉Q₀ for every c∈P;
* w−q∉D₀ for every w in U or currently red.

For fixed v and c∈P the first kind of ray q+c∈Q₀ excludes at most (r³+o(1))p initial candidates, since c≠0. For each w the second kind excludes at most the same number: D₀ at q−v and w−q has opposite slopes. There are at most (.101/r)+1 such rays, and direct label exclusions cost O_r(1). The starting row is always at least r²p/2−4, since B cannot reach any already-red label and two moves reduce each row size by at most four. At the initial turn this follows from the hypothesis, and on B's turns from the exclusion of a red q at A's immediately preceding turn. Thus A always has at least .2r²p compliant choices for large p. After A moves, B cannot spend c∈P or reach w∈U, as the second and third bullets test the entire initial stocks. This proves the claim.

## 2. Simultaneous pressure during the first rounds

For any z∈U one can retain the exit-pressure conclusions of orientation03, including |O|≤130r³p and |T| bounded, at the same time as the shelter conclusion. Here O={d∈D:z+d∈Q}, T=O∩(−D). The pressure starts immediately and runs for floor(100r²p) rounds, after which the mere size conclusions persist by monotonicity. During that initial part we assert only the menu bound .002r²p, not the stronger .2r²p in §1. The temporal orientation conclusions continue to hold with the exceptions specified below.

Translate positions by −z and likewise translate U, so that 0∈U. For the initial pressure stage use the rule in orientation03, adding all P,U exclusions above. Its filler-row red marks are defined using G,F there, with <10^12 exceptions. For the transition also retain the full-row red guard of §1 as detailed below. For every c∈P the extra ray deletes at most (gf r+o(1))p initial filler candidates, by testing Q₀ at q and q+c; for w∈U the same bound applies from the opposite-sign D₀ tests as in orientation03, except w=0 whose entire ray is already excluded. Thus all menu estimates there remain true at the asserted .002r²p. The extra exclusions of individual labels cost only O_r(1).

In the orientation03 §4 proof of (1), apply the argument to final exits outside P. In addition to the earlier forbidden rays we now discount Q₀∩(Q₀−c), c∈P, and Q₀∩(w−D₀), w∈U. The former has density r²+o(1), with pair correlations r⁴+o(1) at displacements other than 0,±c, sufficient for (3) by replacing 1/K with 3/K in the variance bound. Choose the error in (3) at most 10^(−4)r³/(10^12+|P|+|U|+10), increasing the finite K(r) as necessary. The extra losses are then ≤.001rx plus the summed errors, leaving the constant .8 unchanged: the original estimate had at least (.9−4/97−10^(−6)−o(1))rx before the small additive errors. The same proof for −d applies to final paired exits d outside P∪(−P), giving the same bounded conclusion after adding back O_r(1) labels. In (2) one excludes the additional forbidden vertices U, both new kinds of rays, and the possibility d−v_i∈P, which costs at most |P| contacts per d. The shrinkage conclusion still has the 125-to-130 slack for restoring the excluded labels.

To switch to §1 after the pressure stage, the full row L at the next A turn must meet the .2r²p demand there; it need not exceed r²p/2 if only the filler red guards are used. For this reason **add the §1 full-row red exclusions during the pressure stage as well**. On that short prefix there are fewer than 10^12 full-row red marks, by the same variance computation with the deletion bound 200r²p; the mean decrease is ≤400r³+2 sqrt(200r⁴/10^12)+o(1)<.1r². Replacing 10^12 by 2·10^12 everywhere in this section takes care of both red collections without changing any stated inequalities. Both guards propagate from the initial board, so the §1 rule thereafter starts from an admissible row.

## 3. What this rules out

In particular a player trying to force a sink at a specified unvisited target after the other side can start the shield is up against a strategy keeping that target and at least one exit intact for a fixed positive fraction of the residual game. If the attacker acts first, then for any such target not hit on that very turn the defender can still start the shield: one move changes the bounded-order initial estimates by o(1), and the subsequent reservations are made on the updated board. The statement does not concern an attacker who chooses a new target late in play or who can force a qualitatively different warm state.
