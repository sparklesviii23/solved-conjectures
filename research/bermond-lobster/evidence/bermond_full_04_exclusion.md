# Residue transport through a junction of arbitrary width

Use 04_apron §§1–3 (standard two-color ranks and the ordinary gap construction). This note replaces the flexible gap in §4 and does not require a width-one head. The proof is analytic. Its program is a stress replay, not an exhaustive argument.

## 1. A finite exclusion fact

Work in \(\mathbb Z/b\mathbb Z\), \(b\ge2\). There are \(C\) occupied places \(U\) with \(0<C<b\). For a given multiset of shifts \(a\), an operation moves one token from an occupied \(i\) to an empty \(i+a\). Shifts zero modulo \(b\) are put aside. Let \(S\) be the sum modulo \(b\).

* Suppose \(U'\) differs from \(U\) by replacing exactly \(x\) by \(x+S\). Then every nonzero shift can be used exactly once, ending at \(U'\).
* Suppose \(S=0\), \(U'=U\), and either all shifts are zero modulo \(b\), or at least one shift \(a\) has \(U+a\ne U\). The same conclusion holds.

**Proof.** For the first claim take the directed walk starting at \(x\) with the nonzero shifts as its successive increments in any order. It ends at the specified empty place. Edges are distinct occurrences, even if repeated. Split the walk by removing closed subwalks into a simple directed start-to-end path and simple directed cycles. The union is connected. For a simple path with first vertex occupied and last empty, order its edges as follows. At each internal place, use the incoming edge before the outgoing one if initially empty there, and the outgoing before the incoming otherwise. The precedence graph lies on the path of edges, so has a topological order. Each directed edge then moves an actual token and the only net change is at the endpoints.

Similarly a simple directed cycle can run and return to the same occupied set whenever its vertices are not all in the same state. The same precedence constraints now give an acyclic orientation since both types of vertices occur; on a 2-cycle the two comparisons agree. Attach all the cycles by a rooted spanning tree of their intersections, rooted at the original path. Each child cycle meets the parent at some vertex. At a parent step changing this vertex, the child cycle is nonconstant either just before or just after the step. Indeed a constant cycle cannot contain both the occupied source and empty destination, and changing one of its vertices breaks constancy. Run the child recursively at that instant; it returns its full initial configuration, so other actions are undisturbed. This uses every edge exactly once.

For the second claim with some shift moving \(U\), put that shift first, choosing a starting vertex in \(U\) sent outside \(U\). The whole walk is now closed. Decompose it into simple cycles and start with the one containing the selected first edge. That cycle initially has both states. The same intersection-tree argument completes the proof.

## 2. Choosing the active residues

Choose \(1\le j\le k-3\) after a possible reversal. Use positive orientations at \(j,j+1\), and at all other sites except the last Z; orient that last one negatively. One can also take \(j=k-2\) when the last Z has no true heads, using its positive orientation without a donor. Write
\[
 C=C_j>0,\quad R=R_j,\quad m=d_{j+1}+x_{j+1},\quad b=R_{j+1}-R=C+m+1.
\]
Assign the \(m\) true heads or direct leaves of \(X_{j+1}\) to any distinct offsets \(v_i\in[1,b-1]\) from \(R\). Give the remaining offsets \(U=[1,b-1]\setminus\{v_i\}\) to the \(C\) child leaves of the Z-heads at \(Z_j\). This is the only departure from the ordinary B ordering. The relevant score band now includes also the \(m\) edges from \(X_{j+1}\) to these own B vertices, and ends immediately before the score of its spine edge to \(Z_{j+1}\).

Take all \(T\) X-head children as the requests. Their signed shifts \(a=P-R\) use the actual parent ranks, including the chosen \(R+v_i\) for the local X heads. Let \(S=\sum a\bmod b\). Suppose some \(0\le\delta<b\) gives
\[
          C\delta\equiv S\pmod b,\qquad U'=U+\delta ,
\]
and \(U,U'\) satisfy either of the two hypotheses of §1. This condition is sufficient but not necessary.

**Criterion.** With such choices the lobster has an \(\alpha\)-labeling whenever
\[
                         z_\ell\ge(B-1)(G+3T+1)
\]
at every Z site. Only the actually used direct leaves in §3 are necessary. In particular, when \(j\) is the only junction with any heads, demand is placed only on \(j\) and \(j+1\), irrespective of the remaining sites' direct counts.

## 3. Actual ranks and scores

Start as in §3 of 04_apron at \(j\), giving \(g=g_j\) Z-heads the positions \(t-hb,\ h=1,\ldots,g,\ t=gb\). Their child offsets now belong to the chosen \(U\); they are still distinct nonzero residues and \(<b\). Each starts its own chain of donor steps of size \(b\) supplied by leaves of \(Z_{j+1}\). After the half-open range \([0,t)\) of slots, all targets below \(t\), and precisely the additional targets \(t+U\), have been supplied. No other slot has yet been used. Write \(W\) for the current occupied residue set, initially \(U\). In a fresh set of rows starting at \(t\), an unchanged active residue uses a donor step \(b\) every \(b\) rows, while an unchanged inactive one uses native identity leaves there. These maintain the same frontier mask after any number of complete rounds.

Run the §1 schedule. For an actual nonzero-residue move \(i\to q\) of shift \(a\) write \(i+a=q+nb\), taking representatives in \([0,b-1]\). Put \(h=\max(0,-n)\), \(h'=\max(0,n)\), \(L=1+|n|\). Use \(L\) complete rounds. Subtract \(t\) in the following formulas.
* The \(i\) column uses \(h\) donor steps, then the requested child at \(i+hb\), then native leaves. Its exceptional score is \(q+h'b\).
* The \(q\) column uses native leaves for the first \(h'\) rounds, then donor leaves. All other columns continue as before.

This does exactly the indicated move at the new frontier \(t+Lb\). In particular a negative step can reach a much earlier slot because its destination column was empty, and the assigned scores, not the order of assignment, are what matter.

For a request \(a=nb\ne0\) use the same \(L=1+|n|\). If \(n>0\) select an occupied residue \(i\), install the requested child in the first round (jump \(n\) rounds), put native leaves in the intervening rounds, then a donor in round \(n\) counting from zero. If \(n<0\) use an empty residue: take \(-n\) successive donor steps and the requested child back to the beginning, closing a cycle. In both cases keep other columns unchanged. This explains why reduction modulo \(b\) loses no actual offsets.

At the final frontier \(t\) the pending targets have residues \(U+\delta\). Put the terminal \(X_{j+1}\) at slot \(r=t+\delta\). For each \(0\le v<\delta\), use a donor leaf if \(v\in U+\delta\), native otherwise. This carries exactly the wrapped targets forward once more, giving every target before \(r\) and \(r+U\). The terminal spine edge gives \(r\); the local X incidences give \(r+v_i\). This is the required interval through \(r+b-1\). Slots and target values are those of 04_apron §2, so the next ordinary junction starts at exactly the next score.

Each move consumes \(Lb\le |a|+2b\le3(B-1)\) slots. Together with the ordinary heads in every gap and the last \(\delta\) slots the stated budget follows. Every unused junction-direct demand is prefixed in its own gap before the entire construction; in particular the first head here need not have any fixed global A rank.

## 4. Directly applicable cases

1. If the local \(X_{j+1}\) has **only direct leaves** (or nothing), then changing \(U\) does not change \(S\). It is enough that \(\gcd(C,b)\mid S\), in particular that \(\gcd(C,b)=1\). For \(S=0\) use \(U=\{1,\ldots,C\}\) and \(\delta=0\); a nonempty proper cyclic interval has no nonzero period. Otherwise solve \(C\delta=S\bmod b\). Let \(e\) be the order of \(\delta\), \(C=f e+s\) with \(1\le s<e\). Take \(f\) full orbits under \(+\delta\) not containing 0 and the partial orbit \(\delta,2\delta,\ldots,s\delta\). There are enough such full orbits since \(C<b\). This set avoids 0 and its translate replaces \(\delta\) by \((s+1)\delta=\delta+S\), as required.

2. If \(b\) is **prime**, let \(A\) be the sum modulo \(b\) of the *nonlocal* child displacements only (parents not at \(X_{j+1}\)). If \(A\ne0\), there is no restriction at all on the local X head counts and widths. Enumerate its B neighbors other than spine neighbors by \(i=1,\ldots,m\), writing \(w_i\ge0\) for their child counts. Set \(K=\sum i w_i\). For odd \(b\) choose a sign \(\sigma\in\{1,-1\}\) so \(C-\sigma K\ne0\bmod b\), possible since \(C\ne0\). The only even prime has \(C=1,m=0\), already covered. Take
\[
        \delta=A/(C-\sigma K)\pmod b,\qquad v_i=\sigma i\delta\bmod b.
\]
These are distinct nonzero residues. Crucially \(S=A+\sigma\delta K=C\delta\), using **all** local demands. The omitted set \(\{0,v_1,\ldots,v_m\}\) is a proper consecutive interval in the cyclic order with step \(\delta\), hence so is its complement. Translating the complement by \(\delta\) removes one point and adds one; the difference is \(C\delta=S\). This argument also works for composite \(b\) whenever the displayed congruence has a unit solution. In particular \(A\ne0\) can be arranged for prime \(b\) if any remote X has two B neighbors in its own list with child numbers unequal modulo \(b\): place them at consecutive ranks and exchange if necessary.

3. For arbitrary local widths, whenever they and the remote demands can be arranged so \(S=0\), it is enough that the chosen \(U\) has no proper nonzero period, or that at least one requested shift breaks its period. For prime \(b\) non-periodicity is automatic.


## 5. Replay

Run `python3 bermond_full_04_exclusion.py` with assertions enabled. This deterministic stress check uses no external packages. It tested 4,812 signed shift lists containing 77,703 requests. Then it constructed and checked all names, incidences, label bounds, and edge differences in 1,480 instances (957,897 edges) of case 1 and 1,467 (1,373,877 edges) of case 2. These numbers are finite checks, not the reason for the unbounded result.
