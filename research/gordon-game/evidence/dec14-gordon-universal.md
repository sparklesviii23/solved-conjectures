# Gordon positions: a reachability theorem and two Geography embeddings

Research note, 2026-12-14. A method boundary for Isbell's conjecture, not the empty-board conjecture itself.

Work in F_p for odd prime p. Let D be unused nonzero increments, Y the negatives of unused absolute destinations, both of size r. Current signed position is k=ΣD, the negative of the actual endpoint. A move to y∈Y requires d=k−y∈D and deletes y from Y and d from D; k becomes y. The player who cannot move loses. In particular k∉Y.

## 1. Reachability through an arbitrary prefix

Take any fixed legal q-move prefix from 0, with used increments T, visited absolute vertices V₀ including 0, and last vertex x. For **all sufficiently large primes**, if q+r+1≤√p, the prescribed residual board (D,Y) of size r is reachable after that prefix if and only if

* D,Y are nonzero sets with D disjoint from T;
* −Y is disjoint from V₀, and −k belongs to neither −Y nor V₀.

Indeed these conditions are necessary: there are p−1−q−r>0 intervening steps. For sufficiency let C=F_p^*∖(T∪D) and V=F_p∖(V₀∪(−Y)∪{−k}). Then |V|+1=|C|=p−1−q−r≥p−√p and ΣC=−x−k. Apply Theorem 6.9 of A. Müyesser and A. Pokrovskiy, *A random Hall-Paige conjecture*, [full text](https://discovery.ucl.ac.uk/id/eprint/10205648/1/Pokrovskiy_s00222-025-01328-x.pdf): in the directed difference coloring, the two distinct endpoints x,−k outside V have a rainbow Hamilton path on V∪{x,−k} with colors C. This is exactly the desired continuation. The condition excluding the identity color is automatic here. The theorem is existential; this does not supply a polynomial-time algorithm for the intermediate history.

Thus an arbitrary compatible late board cannot be excluded by a sparse *fixed* opening alone. This is a reachability assertion with cooperative play during the gap. It is not controllability against adversarial choices.

## 2. Complexity of supplied positions

Consider the promise problem with input p,D,Y encoded explicitly, promised a reachable board. Determine if the **side now to move** can win. This is PSPACE-complete, already in either of the following two disjoint promised families:

1. D∩Y=∅, D∩(−D)=∅.
2. D=Y, D∩(−D)=∅.

In each, r can be polynomially small relative to p (r+1≤√p). The same constructions work after any fixed legal q-step prefix by avoiding its labels and taking p sufficiently large. The claim is not hardness for p alone or for input required to contain the actual move history.

Membership is depth-r minimax in polynomial space. For hardness use directed vertex Geography, see Lichtenstein and Sipser, *GO is Polynomial-Space Hard*, [§3, Definition 3 and Theorem 2](https://personal.utdallas.edu/~dxd056000/cs6382/Lichtenstein_Sipser_go.pdf). To match their convention of an initial forced placement, start our graph at an extra already occupied root with a single outgoing edge to the distinguished vertex. The first graph move now places the marker there. Future moves follow arcs to unvisited vertices.

Discard loops, repeated arcs, arcs into the already visited root, and all vertices not reachable from the root. Replace each arc by a directed path of length three with two new private internal vertices. This preserves outcome: a move toward an unvisited old endpoint traverses the path in three turns and hands the turn to the opponent; trying to reach an already visited endpoint gets stuck after two moves, losing for the chooser. At any reachable old vertex an outgoing arc has not been attempted before. The expanded oriented graph has no undirected triangle and no reciprocal pair. Denote its root by o, its n vertices by v and its e≥n−1 directed arcs by uv.

Give each v a formal independent coordinate A_v. Use B_uv=A_u−A_v for each arc, and C_uv=B_uv/2. Set k=A_o. The coefficients are over F_p, p>5. All A_v have total coefficient one and all B,C have total coefficient zero in the A variables. Any at most three distinct edge vectors B are independent: the corresponding edges form a forest, so recursively eliminate leaves. In particular all labels are pairwise distinct, nonzero, and no two are opposite. Among A,B,C, **all** formal relations z=x+y (including x=y) are

* A_u=A_v+B_uv on arcs;
* B_uv=C_uv+C_uv.

Indeed a relation with a vertex on the left must have exactly one vertex on the right, and the difference of two distinct vertex vectors determines the unique arc or is absent. For a relation among edge labels use forest independence, reducing to 1=1/2+1/2 on one edge.

### 2.1. The disjoint family

Take D₀={B_uv}, Y={A_v:v≠o} plus e−n+4 independent new inert destination variables. Add three inert increments G₁,G₂,G₃ to D₀ to form D, with G₁,G₂ independent new variables and G₃=k−ΣD₀−G₁−G₂. Then r=e+3 and k=ΣD. No new required formal coincidence involves these variables. In particular for any relation of the form z=x+y involving a G, cancellation would require equal net coefficients of all three G's before the substitution. The signs +,+,− make this impossible unless they cancel identically and a remaining nonzero label would vanish. The same argument rules out pairwise equalities, opposite pairs and zero. Independent inert destination labels have no effect.

At signed vertex A_u the only legal options are to unused A_v with increment B_uv. This label is still unspent if u is reached for the first time. The game is exactly the expanded Geography game, with no options involving the dummy labels.

### 2.2. The full-intersection family

Take D₀={A_v:v≠o}∪{B_uv,C_uv}, add the same three inert increments with adjusted G₃, and put Y=D. Now r=n+2e+2. At a simulated live vertex A_u the options from an arc uv to an unvisited v are the intended move to A_v using B_uv and its twin to B_uv using A_v. Neither option exists once A_v has been visited. Any intended play leaves all C labels intact. A twin move immediately loses: the opponent uses C_uv simultaneously as increment and destination from B_uv, and C_uv admits no continuation. Consequently the outcome at every position of intended play agrees with that of the expanded graph, by backward induction. This is an outcome-preserving reduction rather than a literal equality of game trees.

### 2.3. Specialization and reachability

Avoid all nonidentical formal equalities, zero labels, opposite pairs and all unintended two-sum relations among the coordinates present, including k. Avoid also D∩T and −(Y∪{k})∩V₀. This excludes at most O((r+1)^3+(q+1)(r+1)) proper affine hyperplanes in independent variables. Constants in this estimate are absolute. Take p greater than that number and (q+r+1)^2, also above the fixed threshold in §1. Assign variables successively, each time avoiding the one bad value for each equation in which this variable is the last unassigned one with nonzero coefficient. This deterministic greedy algorithm uses polynomially many field operations. By §1 every such board is reachable after the given prefix.

For the complexity claim use q=0. Bertrand's postulate and trial division allow a prime of polynomial magnitude exceeding the requirements by choosing the lower bound to be a sufficiently large constant times (r+2)^4. The absolute threshold implicit in §1 is a fixed constant independent of the input. Thus a polynomial reduction exists; this observation does not provide a numerical value for the reachability threshold. Additional independent inert labels before the three checksum entries permit either parity of r if desired. Since the number of prior moves is p−1−r≡r (mod 2), either side can be specified.

## 3. A separate exact halving regime

For z∈Y define N_z=|D∩(z−Y)|. Suppose N_z=0 (a sink). As sets only shrink, moving to z always wins immediately. Assume the current position k cannot reach z, and write a=k−z, U=(Y−z)∖{0}, R=U∩D, B=D∖U, C=U∖D. We have U∩(−D)=∅ and |B|=|C|+1.

Any move to z+u with u∈R loses immediately to the move to z, **unless** a−u=u. Therefore except for immediately losing options the only moves are:

* halving H if a/2∈R: replace a by a/2 and delete this entry from R;
* switch S to c∈C with d=a−c∈D: replace a by c and remove c from C. If d∈R, transfer d from R to C; if d∈B remove it from B.

No viable move increases |C|. At |C|=0 this gives an exact winner test: count the successive available halvings. Odd means win, even means loss. Any nonhalving move returns an immediate win to the opponent. At |C|=1 the transfer branch acts on (a,c) by (c,a−c), and a B-consuming branch reduces to the preceding halving test.

Even |C|=0 has no bounded lookahead. For the explicit prefix with increments 1,2, fix r≥2, 0≤L≤r−2 and take a=2^(r+3), k=100ra, z=k−a, R={a/2^j:1≤j≤L}∪{2a+i:0≤i<r−1−L}, b=k−ΣR. Put D=R∪{b}, Y={z}∪(z+R). Choose p>4k sufficiently large for §1. There is at least one padding term >a, so 3a<b<z. Then D∩Y=∅, D∩(−D)=∅, a∉D, N_z=0 and C=∅, and §1 applies. The only legal move at each stage of the first L turns is the matching halving: two available powers sum to the current offset only by equality, and the padding and b are too large. No legal move exists thereafter. For the same p,r,k,z, choose L and L+1 arbitrarily large to get opposite winners and identical forced prefixes of these local game trees. This does not exclude strategies using global inspection of the board.

## 4. Replay

The companion dec14-gordon-universal.py checks the algebraic move identities and outcomes on all 4,165 directed loopless graphs of orders 1 to 4, including disconnected ones (the disjoint construction is tested whenever the displayed padded count suffices), and all 7,140 trap profiles 2≤r≤120, 0≤L≤r−2. It retains arcs into the root but skips them as permanently unavailable. It uses a large fixed prime and radix-separated labels for this finite test, not the polynomial greedy specialization. There is no claim that this particular finite prime exceeds the external theorem's threshold. Output: graphs 4165 trap profiles 7140.
## 5. Addendum: even one unpaired increment is insufficient

The supplied-position problem remains PSPACE-hard with D∩Y=∅ and exactly one unpaired increment. Again start with a rooted simple directed graph, n vertices, e≥n−1 arcs. Here do not subdivide it in advance. Take independent vertex labels, including k at the root, and adjoin private independent coordinates a,b on each arc u→v. Introduce a private terminal vertex ℓ=a+b−u (using signed labels for vertices). Include in D the step k and all pairs ±(u−a),±(a−b),±(b−v). Thus ΣD=k, r=6e+1. Use as Y all nonroot vertex labels (including the three on each gadget) and 3e+2−n independent dummies. All signed vertex labels have total coefficient one; paired increments have total coefficient zero, and the unpaired k is distinct from every member of Y. As in §2.3 avoid all nonformal coincidences.

The only possible undirected adjacencies ignoring the prohibition on revisiting the root are u−a−b−v and b−ℓ per gadget. Indeed among independent variables each difference is unique; a difference involving ℓ and an outside vertex, including a different leaf, has at least two private coordinates plus further uncanceled terms (the two-leaf case has four private coordinates). Differences with a and b are b−u, which is absent, and a−u, which is present. The unpaired k cannot equal any difference. In particular the only repeated edge costs are on u−a and b−ℓ.

A forward traversal u→a consumes u−a, disabling b→ℓ. Hence a→b is forced and b→v is forced exactly if v is unvisited. A reverse attempt v→b from an untouched gadget loses immediately to b→ℓ. Along simulated graph play a gadget is either untouched or its b is already used. Traversal has odd length, and choosing an arc to a previously visited vertex gets stuck after two turns. Thus outcomes agree. The companion's checkpairs tests 4,078 graphs n≤4 with e≥n−1. This addendum does not say which player can steer prefixes to any of these positions.
