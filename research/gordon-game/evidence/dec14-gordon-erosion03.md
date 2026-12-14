# Gordon: perforated monotone return certificate and the forcing hurdle

Private follow-up to dec14-gordon-lag03.md, not a proof from the opening.

## 1. A certificate with arbitrary holes

Use ordinary coordinates. The current player will be called W, the responder B. Suppose the current location x and all unvisited vertices Y belong to an arc [0,L] (after translation and choice of generator), with 2L<p. Write
\[
 P=D\cap[1,L],\quad Q=(-D)\cap[1,L],
\]
where D is the set of unused increments in the chosen coordinate. Ignore all larger jumps. If Q is empty use only direct terminal tests. Otherwise put m=min Q and suppose
\[
 L<2m,\qquad x<m .
\]
Let H be the initially unavailable low slots x<z≤L−m and h=|H|. Put \(P_0=P\cap[1,L-x]\). If \(P_0=\varnothing\), W is already stuck. Otherwise a sufficient condition for B to win is
\[
 |Q\cap[1,d)|\ \ge\ |P_0\cap[1,d]|+h\qquad(d\in P_0).             \tag{1}
\]
In particular the certificate does not require either the vertex region or paired color region to be intact. A translation step or fixed offset size is not prescribed.

**Proof.** W can only move forward from the current low i<m; all legal jumps belong to P₀ since the low indices will increase from x. The smallest element of P₀ is strictly greater than m by (1), so a landing j=i+d is strictly above m. In decreasing order scan currently unused q∈Q with q<d. If j−q is initially unavailable, discard that q for the rest of the strategy; otherwise use −q and land at i'=j−q. Then i<i'≤L−m<m. No previous W landing can interfere, nor any earlier B choice by strict increase. Every discarded q charges a distinct vertex of H: within one scan the failed low slots increase, and the successful move goes strictly beyond all of them. This also applies to the last, possibly unsuccessful scan. Thus at most h choices are discarded.

Suppose a first failure occurs. Delete all discarded q retrospectively from the original Q. By (1) all of P₀ can still be assigned distinct q<d, by pairing the sorted lists in order. Moreover, for any order of requests d∈P₀, taking the largest unused q<d preserves feasibility: if the present assignment gave d a smaller q', move q' to the old owner of q (if any). After the retrospective deletions our actual choices, even in the failed scan, are precisely this greedy prescription. This is a contradiction. Returning from every W move proves B's win by finiteness.

More generally it suffices that all W-accessible exits from the increasing low starts land in a disjoint high set via colors from P₀, that the candidate q<d always land in the prescribed low region above the current i, and that the two color sets are disjoint. The argument requires no assumptions on parts of the board that are unreachable by this prescription.

## 2. A one-shot alternative for arbitrary low sets

Let S include x, with all other members unvisited. Let N=Y∩(S+D) be disjoint from S. For each y∈N, let Lᵧ comprise all possible z∈S∖{x} with z−y∈D but z−y∉N−S. If |Lᵧ|≥|N| for every y, B wins: assign distinct z to the y, with all z−y distinct. This is possible over a prime field by the elementary polynomial grid argument. Write h=|N|; if h=0 there is nothing to prove. The polynomial
\[
 \prod_{i<j}(X_i-X_j)((X_i-y_i)-(X_j-y_j))
\]
has degree h(h−1) and coefficient ±h!≠0 of \(\prod_i X_i^{h-1}\) by the two Vandermonde expansions. On arbitrary h-point sublists of the Lᵧ this coefficient is the sum of the values on the product grid weighted by the reciprocals of the products of the corresponding univariate node differences, by interpolation on monomials. (Every other monomial of total degree at most h(h−1) has one exponent below h−1, hence contributes zero.) Therefore some grid point gives the assignment. W always goes from S to N and B returns along the assigned response, whose color W cannot consume. Even if the large-list test fails, any such explicit assignment still certifies the win.

## 3. Why a fixed-sum sleeve cannot simply start early

For any fixed η>0, either player can hit every length-⌈ηp⌉ progression of visited positions in Oη(log p) initial moves, by dec14-gordon-lag03.md §3. After that negligible prefix the duration strategy of dec14-gordon-avoid.md can still be implemented for any fixed λ<λ₀: the initial sign stock is o(p), allowed at the start of the first thinning block, the initial used sets change the initial normalized size bounds only by o(1), and the finitely many ODE error margins can be chosen before p. Equivalently one may advance all block boundaries by that negligible prefix size. No independence of the earlier adversary is required.

A response prescription b=δ−d for every opposing d advances the endpoint by δ on every round. The case δ=0 is illegal. Once the early test has succeeded, no such policy can run for ⌈ηp⌉ rounds consecutively, even for a shift chosen after seeing the board: the subsequent destinations form a wholly unvisited progression of that length. In particular, along one adversarial line a winning strategy cannot require this policy to become permanent before a time (λ−3η)p. For the same reason a bounded number of changes of shift cannot cover a positive-length interval of the forced play, by taking η small relative to its length and the change bound. If an activation precedes the early test, the argument applies to the part after the test. No such obstruction to the flexible ordered-Hall certificate in §1 is inferred.

This both isolates a real-play obstacle to the prescribed-interval construction and gives sufficient later criteria tolerant of scattered prior losses. The transition from an arbitrary opening strategy to either certificate against all opposing play is not established.
