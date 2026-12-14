# Gordon game: forcing a color out of two

Research note, not a conclusion about Isbell's winner conjecture. Use ordinary positions in F_p. T is the set of spent colors together with zero, V the visited positions, and |T|=|V|=t at the initial turn of the designated player. All arbitrary-prefix claims allow either side to be that player. Survival through the horizons below follows already from the lower bound p−|T|−|V| for the number of legal moves.

## 1. Directed triangle closure

Let a,b be distinct nonzero colors. For a set V of t vertices consider the least set C containing V and closed under

    x+a,x+b∈C  ⇒  x∈C.

Say (a,b) is separated at scale t if

    m a ≠ n b  for all 1≤m,n≤t.                           (1)

If so, |C|≤t(t+1)/2. More precisely it is covered by triangles

    D(A,h)={A+i a+j b: i,j≥0 integers, i+j<h},

of total side length Σh≤t.

Start with t singleton triangles. If their union is not closed, choose a missing x with y=x+a and z=x+b in the union. They cannot be in a common triangle of side h: a representation of y with i≥1, or of z with j≥1, already puts x inside; and representations y=A+j b, z=A+k a would imply (k+1)a=(j+1)b, contrary to (1).

Merge the two triangles containing y,z, of sides h,g, using representations y=A+i a+j b and z=B+k a+l b. In integer coordinates relative to x the old triangle origins are (1−i,−j), (−k,1−l). Put

    u=min(1−i,−k),  v=min(−j,1−l).

Both ≤0. Every point of both triangles has coordinate sum at most max(h−i−j,g−k−l); also −u≤i+k and −v≤j+l. Thus after subtracting (u,v) the sum is at most max(h+k+l,g+i+j)≤h+g−1, with both coordinates nonnegative. The same triangle of side h+g includes the missing x at (−u,−v). Mapping these integer coordinates back to the field is valid even if other lattice points coincide. The number of triangles falls; the construction terminates with a closed superset. The triangular-number size bound follows.

For b=−a and p>2t the sharper |C|≤2t holds: in cyclic order of step a, fill each single-point gap in V; no longer gap can change.

## 2. One of two prescribed colors

For separated a,b at scale t, put H=t(t+1)/2, or H=2t for b=−a and p>2t. Provided p>12H+4, the designated player can force at least one of these two colors spent in at most H+1 rounds. A round comprises one designated move and one reply. Already-spent colors count as achieved.

Whenever one of a,b is available, play it. Otherwise, at the current position x, both x+a and x+b are in the visited set. Choose a legal move landing at y outside C, avoiding all points of distance ±(a−b) from C and from previous designated landings. This is possible: before round H+1 the current visited and spent counts are each at most t+2H, and the extra exclusions cost at most 3H+2H. The stated inequality is sufficient.

All designated turn starts, as long as both targets are denied, lie in C. Indeed any visited parent x+a or x+b is either in C (initial, or an earlier such start) or is a designated landing. An isolated landing cannot form the needed pair with the other parent. Thus both parents lie in C, which is closed. The starts are distinct, proving the result. In particular one sign of any prescribed pair can be forced from any prefix of size t with p>24t+4, in O(t) moves.

## 3. Many prescribed colors

For an arbitrary target set A of size m≥2, put L=t+2m, H=L(2L+1). If p>10⁴ L⁶, in H+1 rounds the designated player can force the remaining unspent targets to be pairwise nonseparated at scale 2L. In particular if (1) holds with 2L in place of t for every pair, at most one target is left.

At every start x, take an unspent target if possible (a success); otherwise call the round a failure and choose a generic legal landing y. Make these generic landings mutually separated for each ordered pair a,b of distinct targets: their differences must never be i a+j b with |i|,|j|≤4L. This is possible because the additional exclusions cost at most H m²(8L+1)² and ordinary legality costs at most 2(t+2H). Suppose separated a,b at scale 2L remain unspent at the end.

Take as seeds all initial vertices and both the designated start and the designated landing of each successful round. There are at most L seeds. Every failure start lies in the closure under §1 of these seeds together with the generic landings. Indeed both x+a and x+b were visited earlier at each failure start. A turn start that was itself visited as the preceding opponent's landing is classified by its own turn, so there is no extra unlisted vertex feeding a failure.

We explain why arbitrarily many generic landings do not inflate this bound. Run the triangle merger on all seeds and generic landings together, counting multiplicities if two seed designations coincide. At every point each triangle contains among its assigned ancestors at most one generic landing; and its side length counts all assigned singleton ancestors. This holds initially. A first merge violating it would combine two triangles each with one generic landing and together at most L ordinary seed ancestors. The merged triangle of side at most L+2≤2L would contain both generics, contradicting their spacing. Thus the no-common-triangle argument of §1 is always valid (all current sides ≤L+1). At the end, every triangle with at least one seed contributes to a total side length ≤2L. A remaining generic-only singleton contributes no failure start since vertices cannot repeat. So at most H=L(2L+1) starts of failures and successes together were possible; all success starts are seeds. This contradicts H+1 rounds.

## 4. Boundary of this method

When a and b point in the same short rational direction, unrestricted triangle closure can fill the entire field already from a short seed set: e.g. a=1,b=2, V={0,1}. This does not preclude a successful forcing policy in the actual game. It says that such a policy must use spent-color information or extra constraints on the order of visits, not just the implication defining C.
