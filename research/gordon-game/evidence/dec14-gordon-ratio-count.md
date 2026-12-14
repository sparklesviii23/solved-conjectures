# Gordon: a linear number of ratio menu violations at distinct ratios on one path

Private supplement (14 Dec 2026) to dec14-gordon-ratioall.md. Not a winner claim. Notation and all preliminary lemmas are as in that file.

## Theorem

For every fixed κ, ε>0 and integer K≥1 there is c>0, uniform over sufficiently large prime p, all S, |S|≥κp, and all tables M(s) of size ≤K, such that the opponent can force at least cp **distinct** ratios s∈S witnessing a violation b/d∉M(s) along one play of at most εp plies. The same conclusion holds after an arbitrary preassigned o(p)-length legal prefix, counting only the new violations. One may in fact allow an initial prefix of at most c p plies, decreasing c if necessary.

In the quantification, the restricted player need not be attempting to obey the table. The opponent may depend on the table. Forcing the count against arbitrary play follows from finite perfect-information determinacy, so it suffices to contradict any deterministic strategy which guarantees fewer than cp distinct violations on every play.

## Proof

Otherwise take a sequence p→∞, initial preassigned lengths o(p) and deterministic strategies for which every play through εp new plies sees at most o(p) distinct violating ratios. We shorten ε below 1/4 if necessary. We always play far enough from the terminal bound that both sides have unrestricted legal moves.

Discard legally irrelevant candidates as in §1. If a positive proportion of ratios have empty menus, simply play linearly many different ones in the initial rounds, using p−O(t) availability at each row after t moves. Thus we have a subset S′ of fixed positive density κ′, menu length m≥1, and all the thinning properties of §1.

### Setup

Repeat §2 with one small modification to the count of usable triples. Record the ratios on which a violation has actually occurred. At each independent uniform S′-sample, in addition to the (at most 10τ²p/κ′ in expectation per phase) illegal samples, mark those repeating a ratio **previously recorded**. Their expected number is o(p), even after conditioning on past history before each sample, by the uniform assumption on every path. Also mark any sample actually used for play at which a new ratio is recorded; these last marks total o(p) deterministically. Thus with probability bounded below, each phase has at most τp/20 illegal samples and at most τp/100 additional marks. Every triple with no success and with the first two samples legal and unmarked provides the same potential-list witness as in §2. The count is still ≥τp/5 triples, and the Fourier estimates for the full lists are unchanged. Obtain the same O(√p) residuals. Choose P,Q as in §3 and fix the setup history, so all estimates hold.

### Benign and dangerous rows

Write a=κ′δ^m, δ=τ/100 as in §3. Use a suffix of ⌊λp⌋ rounds with λ>0 fixed sufficiently small after τ,δ,m, for instance λ<min(a/100,τ/100), reserving one additional round. At each reached row consider the deterministic strategy's response for each **legal** e=sd with s∈S′. The row is dangerous if at least ap/16 of these give violations, and benign otherwise. At a dangerous row the opponent can force a new violating ratio immediately, since the recorded set has size o(p).

Apply §3 to all observed **benign** rows throughout this suffix tree. For nonexceptional d the initial ap/2 passing e lose ≤ap/8 to omitted target colors, o(p) to omitted vertices, ≤4λp+O(1) to newly spent opponent labels, and ≤ap/16 to legal tests giving violations. Every other passing e is blocked by the setup T or V. Indeed, a legal e passing all actual tests has no legal menu reply. We retain ≥ap/4 setup-blocked labels as required. The same Cauchy and incidence proof gives a fixed union of ≤M lines and an exceptional set D₀ of size o(p) covering every benign row. The conclusions are valid simultaneously at every depth of this suffix, not just along a chosen path. Inclinations giving horizontal positions, vertical lines and the exceptional set Z are as in §4.

### Iterated targets

Repeat the target destruction of §4, choosing a new y* at the start of each attempt, avoiding all currently visited vertices and the O(M) prohibited constants. Once a new violating ratio has been recorded, abandon the current target and begin another attempt. At a dangerous row, always force a new violating ratio before restarting. On every generic repositioning choose s∈S′ **outside the recorded set**; this costs o(p) extra exclusions. If the reply is off-menu it gives a new violation immediately. Otherwise the actual response is from the prescribed columns. If the resulting row is dangerous we may force and restart, even if y* was accidentally visited. Otherwise the benign line cover is valid, hence all the repositioning exclusions in §4 are valid for this actual answer.

On an unrestricted plant of l or on the final hit to y*, no menu restriction is used. Check the new row: if dangerous, force a new violation and restart; if benign the line cover applies. As in §4, the latter case cannot occur on the final hit, since every covered answer has been spent. Throughout, the required exclusions on a repositioning permit a fresh choice since |T|,|V|≤6τp, |D₀|=o(p), and only the K affine menu possibilities of nonconstant output multiply large exclusion sets.

In total there are at most o(p)+1 attempts including any unfinished one. The long parts of the preparation are **not** multiplied by the number of attempts:

* Every actually planted l in D₀ spends that color permanently. At most |D₀| such plants cost a round in the whole play.
* An exceptional reply b∈D₀ on a repositioning, or a horizontal output, causes at most |D₀|+M retries in the whole play by distinctness. A retry due to b=−l costs at most one per l in the whole play, hence ≤|D₀| plus O(M) per attempt. If l is spent on the repositioning itself this is likewise charged only once.
* Each attempt has ≤M further target-specific colors h_j(y*) and ≤M additional bypasses of problematic starts x=B_j−y*. Unproductive partial preparations interrupted by a violation or forced punishment cost at most O(1) per interruption. Scanning already spent colors costs no rounds.

Thus the total number of rounds that could be played by this rule is at most O(|D₀|+(M+1)(1+# distinct violating ratios))=o(p), including partial preparations and each immediate punishment. This is impossible since ⌊λp⌋ rounds are available, with a spare round for the last punishment. This contradiction proves the theorem.

## Consequence and limit

In particular for prescribed normalized virtual-response menus, incompatibility is not confined to an exceptional branch point or a bounded set of ratios. The same realized path can witness linearly many different departures. The table must be fixed in advance. The argument does not rule out arbitrary history-dependent menus or allow a coupled real game to reset a virtual path on every departure.
