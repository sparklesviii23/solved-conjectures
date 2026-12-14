# Isbell's Gordon game: short traps against every static reply rule

This is a structural negative result about a family of strategies, **not** a resolution of Isbell's conjecture. In Niu, [arXiv:2612.15582v1](https://arxiv.org/pdf/2612.15582v1), §5.2 reports a finite test of affine replies. The rule studied below may be any function at all, but initially it is required to be the *same* function on every possible opening; normalization is a distinction, not a technicality.

**Theorem.** Let p≥11 be prime. In the additive Gordon game on the field of p elements, for any fixed response map f from nonzero increments to nonzero increments, White can make Black's prescribed response illegal by Black's third turn at the latest. At p=7 two such prescriptions actually win.

Write the initial position as 0. The moves must have distinct nonzero increments and distinct destinations (also distinct from 0). If White chooses increment a then Black is prescribed increment f(a); a failed prescription does **not** imply that Black has no different legal move.

**Proof.** Suppose there is no such trap in three rounds. For every a we have b=f(a) distinct from 0,a,−a, by the first round. With White increments a then −a, the third position is b, and this second White move is always legal. Therefore
\[
 f(-a)\notin\{a,b,-b,a-b\}. \tag{1}
\]
The first two exclusions prevent repeated increments; the latter two prevent repeated positions 0 and a.

Let c=f(b). White could play b first, then a, and thus force the already used reply b, unless the second White move a is illegal. The possibilities are c=a (used increment), c=−a (return to b), or c=−a−b (return to zero). If c=−a, applying this trichotomy to b gives f(−a) in {b,−b,a−b}, contrary to (1). Therefore
\[
 f^2(a)\in\{a,-a-f(a)\}. \tag{2}
\]
The functional graph of f consequently consists of:
1. ordinary 2-cycles;
2. directed 3-cycles with labels summing to 0;
3. a 2-cycle with one incoming leaf, again with the three labels summing to 0.

Indeed if c≠a then c=−a−b and f(c) is b or a. A cycle with three labels cannot receive an extra incoming edge, since a predecessor t of a must be b or −a−b by (2), and b already points elsewhere. For a 2-cycle a↔b the only possible further predecessor of either vertex is −a−b. No path can lead to a cycle from distance two or more by the same trichotomy on a,b,c.

### Eliminating 3-vertex components

In either kind of 3-vertex component take labels (a,b,h) with f(a)=b and h=−a−b. Then f(h) is already a or b. Take an arbitrary exterior d and write e=f(d), s=d+e; both d,e are outside the component. Consider the White moves a,d,h. After a,b the position is −h. The choice of d is legal unless d=−b. Its response e must be legal by assumption. The positions now are 0,a,−h,−h+d,−h+s. The next White increment h is unused and would land at s. Thus unless
\[
 d=-b,\qquad e=-h,\qquad s=a,\qquad\text{or}\qquad s=-h, \tag{3}
\]
the move h is legal and its prescribed answer repeats an increment. Here s≠0 follows from the first-round test applied to d.

For a directed 3-cycle each of its three cyclic choices of (a,b,h) must satisfy (3). The union of the alternatives s=a and s=−h can hold for at most one choice, since the label set C of the cycle is disjoint from −C. The two remaining choices require both d and e to belong to −C. This is impossible as d is any exterior label and p−1>6.

For a leaf h pointing to a member of a↔b, use both orientations (a,b,h) and (b,a,h). Each exterior directed pair d→e must satisfy at least one of
\[
 s=-h,\quad e=-h,\quad (d,e)=(-a,2a),\quad (d,e)=(-b,2b).
\]
For an exterior 2-cycle apply this also with d and e reversed. If s≠−h, the possibility e=−h fails in the reverse direction since d≠e and −h is neither −a nor −b. The same excludes d=−h. The two exceptional ordered pairs cannot be reverses of each other, as this would force 3a=0. Consequently every exterior 2-cycle has sum −h. No other leaf-component can exist, as its leaf would have to be h. There are no directed 3-cycles by the preceding argument. All remaining labels are thus pairs summing to −h. Their number is strictly between 0 and p. Together with the zero-sum triple this contradicts the sum 0 of all nonzero field elements.

### Eliminating only 2-cycles

The map f is now a fixed-point-free involution. For each pair a↔b the element h=−a−b must be one of a,b. Otherwise start with White increment t=f(h), then the response h, then White a. All four labels t,h,a,b are distinct. The third position t−b is distinct from 0,t,t+h, but the fourth position is t again. This contradicts successful responses.

Thus every pair has the form (x,−2x) with unique representative x. Let X be the set of representatives, of size m=(p−1)/2. The sets X and −X are disjoint by (1) since f(x)=−2x and f(−x)=2x would be opposites. Both −X and −2X are the complement of X in the nonzero field, whence 2X=X and the sum of X is zero.

There must exist distinct x,y in X with z=x+y in X. In fact for any fixed x∈X, if no such y existed then
\[
 x+(X\setminus\{x\})=(-X)\setminus\{-x\},
\]
since 0 and −x are excluded (−x and −2x are not in X) and the sizes agree. Taking sums yields (m−2)x=x, impossible for m≥5 and m<p.

Exchange x,y if necessary to have y≠2x (they cannot each be twice the other). The White increments −2z,x,y and Black's prescribed replies z,−2x,−2y use disjoint pairs of increments. The positions in order are
\[
 0,\ -2z,\ -z,\ -y,\ -2x-y,\ -2x,\ -2z .
\]
Each White move is legal unless the rule has already failed. To check the second White move, y=2z would give x=−z, excluded by X∩(−X)=∅. For the third White move, y≠2x was arranged and z≠2x follows from x≠y. The final Black reply repeats the first position reached by White, as required.

### Sharp small exception and normalization caveat

For p=7 exactly two raw-increment maps survive; one consists of cycles 1→2→4→1 and 6→3→5→6, the other reverses both. The companion Python file tests every first-round-playable map at p=5 and 7 against all legal White choices. At p=7 three rounds suffice because the sum of all six nonzero steps is zero and position 0 cannot be revisited, so a game cannot have six legal moves. No other prime claim depends on this finite test.

The theorem above does not exclude a strategy which remembers White's opening a and uses a different map d↦a f(d/a) for the remainder. Such maps also fail in some regimes, treated separately if established.
