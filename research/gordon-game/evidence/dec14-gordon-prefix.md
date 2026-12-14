# Gordon game: even remembering a bounded opening does not suffice

This strengthens the static obstruction of dec14-gordon-static.md. It applies to arbitrary functions, not just affine maps, and allows different functions after different initial histories. It is not a solution of Isbell's conjecture.

**Theorem.** In the Gordon game on the additive field of p elements, fix any legal history of q increments. Name the player who moves next W and the other player B, regardless of their original roles. Suppose that from now on B uses a fixed prescription f(d) depending only on the most recent increment d of W. Put
\[
 J=4q+3,\qquad M=6J+q+3=25q+21,\qquad L=\max(9q+24,5q+30).
\]
If \(p>ML+2q+1\), W can make B's prescription fail in at most \(J+1=4q+4\) further rounds. In particular, even a rule normalized by the opening increment, or one chosen after a fixed number of opening moves, cannot work for all primes. The result says that the *time of freezing such a rule* must grow at least on the order of the square root of p. It does not lower-bound memory in bits, and does not imply that B cannot win adaptively.

**Proof.** Translate the current position to 0. The old visited set K has size q+1 and contains 0. The step alphabet D consists of all unused increments, of size p−1−q, and the legal opening steps of W now form \(S=D\setminus K\), of size at least p−1−2q. For contradiction assume the prescription always survives the stated horizon. For each \(a\in S\), write \(b=f(a)\) and \(s_a=a+b\). Then \(b\in D\setminus\{a\}\), and \(s_a\notin K\). Let \(H=\{s_a:a\in S\}\), \(h=|H|\).

## 1. No very frequent round sum

Suppose \(s\in H\) occurs for more than M choices of a. All such replies have the form a→s−a. After one arbitrary opening round, we can insert any j≤J rounds of sum s, choosing the W steps to preserve one specified unused step and avoid one specified vertex as a W destination if needed. Indeed, before the next insertion when i≤J new rounds have been completed, avoiding the 2i already consumed increments by both members of the pair rules out at most 4i candidate first steps. Reserving one further unused step costs at most two. Avoiding all old and new positions except the current one as the next W destination costs at most q+2i further choices, plus one to protect a specified vertex. This costs at most \(6i+q+3\le M\). If B fails earlier we already have a contradiction. No assumption that the prescribed B destinations are safe is needed.

For \(1\le k\le J\) let \(t_k=-ks\). These nonzero elements are distinct. None can be \(f(a)\) for \(a\in S\): otherwise, after that first pair add k rounds of sum s. The final B position would repeat the first W destination a.

For \(q+3\le k\le J\), the following stronger fact holds. If \(t_k\) is unused immediately after an opening pair a,b, we can make it a legal W choice after some \(j<k\) inserted rounds of sum s. Indeed, choose \(0\le j<k\) such that
\[
 z=a+b+(j-k)s\notin K\cup\{a\}.
\]
There are at most q+2 forbidden j. The vertex z also differs from all \(a+b+i s\), \(0\le i\le j\), since \(0<k+i-j\le k<p\). Use the preceding insertion construction, reserving \(t_k\) and avoiding z as a W destination. Then the W step \(t_k\) lands at z. Thus if the prescribed answer to \(t_k\) had been consumed in the opening pair, it fails by round \(j+2\le J+1\).

There are \(3q+1\) such k, and at most \(2q\) of their nonzero labels are absent from S. For each \(t_k\in S\), its prescribed answer b belongs to \(D\setminus S\). Otherwise start with the pair \(b,f(b)\); the label \(t_k\) is different from b by opening legality and from \(f(b)\) by the preceding missing-image property. The stronger fact then gives a trap. Moreover two different such labels in S cannot have the same answer b: play one first and apply the stronger fact to the other. This requires more than q different elements of \(D\setminus S\), impossible.

It follows that each sum has multiplicity at most M. Consequently \(h\ge |S|/M>L\).

## 2. Transferring a short trap from a fresh virtual board

Consider now a virtual game starting at 0 with step alphabet D but with only 0 visited. A static map on D has no right to use an element outside D. We claim f must work in this virtual game for the first three rounds.

First observe that in the actual position no value of f has more than q+3 preimages in S. For two different preimages a,d of b, the move d after the opening pair a,b must be blocked, since its response b is gone. Thus \(d\in (K-s_a)\cup\{-b\}\). Adding a itself gives the bound. The same argument in the virtual game, if f survives two rounds there, gives the bound 2 on all fibers in D: the naive bound 3 improves to 2 because for distinct preimages a,d one has \(a+d+b=0\), unless \(d=-b\), which is impossible by the first virtual round.

Suppose a virtual trap would first make B fail on round ℓ. Let Q be its increments up to and including the last W move, and P its nonzero positions through that move. Both sizes equal \(r=2\ell-1\). Prepend to the actual play an opening pair \(a,b=f(a)\) with
\[
 a\notin Q,\quad b\notin Q\cup(-P),\quad s_a\notin K-P.
\]
Then shift the virtual trap by \(s_a\). Its used steps avoid a,b. Its translated positions avoid K and also a since \(b\notin-P\). A failed final B response in the virtual game is still a failure in the actual one: it repeats a virtual step, uses a step outside D, or reaches an already visited translated vertex. If a B failure comes earlier this is sufficient.

If the fiber bound on S is c, the displayed conditions rule out at most \(r+2rc+(q+1)r\) different values of \(s_a\): the first two inequalities exclude this many candidates at most, and the third excludes at most \(|K||P|\) sums. With \(r\le3,c=q+3\) this is at most \(9q+24\), so all virtual traps of length ℓ≤2 transfer. The virtual fiber bound is therefore 2. With \(r\le5,c=2\) the cost is at most \(5q+30\), so all virtual traps of length ℓ≤3 transfer. Each transfer takes at most four actual rounds, a contradiction.

## 3. Palette bound on the fresh virtual board

The first two sections of the static proof (through elimination of 3-vertex components) apply on the virtual alphabet D with the following clarifications. In deriving (2) there, the use of W moves a then −a is only needed in the branch \(f^2(a)=-a\), so −a is guaranteed to belong to D in that branch. The classification and the cyclic-triple argument then hold unchanged since \(|D|>6\). A leaf-triple similarly forces all exterior components to be pairs summing to the same value −h₀, where h₀ is its leaf. On a restricted alphabet one need not argue by the total sum: there would be at most two distinct round sums in the entire virtual game, contrary to \(h>L\).

Thus f consists of disjoint 2-cycles on D. Write H′ for the set of all distinct corresponding pair sums, \(h'=|H'|\ge h\). Choose one representative pair for each such sum. Take two distinct sums s,u and let \(y=-s-u\). Then either \(y\notin D\) or y is a member of one of the two representative pairs.

Indeed, if not, start with the third pair \(t=f(y),y\), reaching \(w=t+y\). Interchange s and u if necessary so that \(u\ne w\). Play the pair d,e of sum s in an orientation with \(d\notin\{-w,-y\}\); one exists since otherwise \(s=-w-y\), implying \(u=w\). This W step is legal. Assuming no prior B failure, the positions are now \(0,t,w,w+d,w+s\). Use the pair a,b of sum u, orienting it so \(a\notin\{-s,-e\}\); this is possible since otherwise \(u=-s-e\), forcing \(e=y\). Its first destination \(w+s+a=t-b\) is neither 0 nor t, as b belongs to a different pair and is nonzero. It is also none of \(w,w+d,w+s\) by the orientation and \(a\ne0\). But the final B destination is t. This contradicts the virtual three-round property.

There are at most \((q+1)h'/2\) unordered pairs of different sum values with \(-s-u\notin D\), since the complement of D has q+1 elements. At most \(2h'\) other unordered pairs can have \(-s-u\) in one of the two chosen representative pairs: fixing a sum and one of its two labels determines the other sum. It follows that
\[
 \binom{h'}2\le (q+1)h'/2+2h',
\]
so \(h'\le q+6\), impossible. This proves the theorem.
