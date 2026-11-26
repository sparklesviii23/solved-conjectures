# Removing all no-common-cherry cases at k=3, n≥22

Use Counting_Proof.md for the charge, construction, and notation. At n=22 the charge per oriented missing split is 36. All five bounds increase by at least two for each increase of n≥22, so inequalities at 22 persist. The refinements for some s=2 rows below are only needed at 22. At n≥23 the checker also verifies the simpler unrefined estimates with credits.

## Refinements at n=22

If s=2 and w=7, the weighted deficit is also seven. By the equality case all increasing tips have the same state. For f,t of (4,0),(5,1),(7,3) the four direction values are respectively (1,1,1,1),(2,1,1,1),(2,2,2,1), so at least 2,2,3 of the initially excluded T leaves overlap the nonincreasing set of U.

Suppose w=6,q=0 and f≤5. Increasing leaves in other old uncut components are unaffected by an initial gain p, since the old cut messages into those components remain fixed. If p has three conflicts among the originally increasing selected tips, the new optimum has at least ten nonincreasing leaves (six old, the inverse, and three new), weighted at least eleven. It attains the equality bound, and all increasing leaves now belong to one uncut component. If p's old component contained at least five increasing leaves and another old component also had an increasing leaf, this is impossible. The first component retains at least one increase because at most four originally increasing tips can become nonincreases (including p). The other component retains its increases. Among all sixteen initially increasing tips at least eight are in components that contain at least five of them, because there are at most three old components. At least three such tips survive the f exclusions. Thus when increasing leaves occupy multiple components, at least three selected first tips have at most two new conflicts. The unordered conflict count drops by at least one. If increasing leaves occupy just one component, they have the same state and the preceding overlap applies instead.

These arguments raise the s=2 bounds for (4,0),(5,1) to 37 and 29. At w≤5 use g≥13 or 12 (respectively), yielding at least 39 or 30. At w=7 use the overlap for the same bounds. At w=6 the counts are at least 36 and 28 before the extra conflict saving or overlap. For q≥1 the regular q formula gives 42 or 33. For (7,3) use w≤6 to get at least ceil(9*3/2)=14, or the three overlaps at w=7 to obtain at least 17.

For t=2 with both cherry branches on the same endpoint of e, those four leaves form the smaller split side and are all initially excluded in T. With q=0, at least two of these four leaves are nonincreasing in U. The two cuts divide U into a middle component with two ports and two end components with one port each. If the minority is the two end units they each contain two leaves, both sensitive. If the minority is the middle, the path between its ports has length at most three. At length one, its two attached rooted branches receive 2 and 2, and have sizes two and two, or one and three. At length two, all three attached branches receive 1 and at least two are direct leaves. At length three, all four branches are direct leaves, and the two attached to the ports receive 1. In every case at least two minority leaves are nonincreasing.

With this minority size four and q=0, if w=6 or 7, all gains have the majority state. If the weighted deficit is seven, use equality as above. Otherwise it is six, there are two units of loss, and no decreasing flips. Gains in both colors would require two old components with one unit of loss each. In such a component with gains, the unique loss vertex must have input (1,0,0), as the other loss-one triple (1,1,0) has no zero-zero edge. The two zero-zero branches at that vertex lead to leaves, since they cannot meet another loss or a marked port. With j ports the balance gives 2j-1 neutral leaves as well. A middle minority with gains would therefore have at least 5 leaves. For a minority in both end components one has at least three and the other at least two. Both contradict the minority size four. Hence all four initially excluded minority leaves overlap at w=6 or 7. These overlaps yield g≥22-f-3 with q=0. With q≥1 use P2 directly. Thus for f=5,t=2 or f=6,t=2 at the same endpoint, the s=2 bounds are at least 29 and 25, respectively.

## Paying the deficits

Each broken cherry split has f≤5 (f=6 would force a tree on six leaves) and uses q=2. Its surplus above 36 can help an adjacent missing split, because by assumption there is no common cherry. If two cherry branches share an endpoint, each of their splitting edges has f≤5 and only one contributing-two direction. Each surplus is at least six, reserved for the one non-cherry edge at that endpoint. When t=3 for the non-cherry split, these same-end cherry splits instead have f=4,t=1 (the fourth direction cannot itself be a direct leaf at n=22), giving twelve surplus each. If no two cherry branches of a non-cherry split share an endpoint, each adjacent cherry split has f≤4,t=0: the other direction at its attachment contributes at most one, and the opposite endpoint of e has at most one direct leaf since e is not a cherry split. Each surplus is at least sixteen, hence eight available to each of at most two non-cherry edges. When f≤3 this increases to eleven available per edge. For f=6,t=2 with the cherries at different endpoints, both other directions contribute one. They cannot both be direct leaves, since that gives a six-leaf tree. At least one of the adjacent cherry splits then has f≤3, providing eleven units alongside the other eight.

After the refinements, the rows requiring credit are as follows. The lower column is the minimum over all initial U scores. Rounding is upward where the construction gives a fractional bound.

| f,t | Placement | Lower | Credit |
|---|---|---:|---:|
| 3,1 | any | 34 | 8 |
| 4,1 | any | 29 | 8 |
| 4,2 | same endpoint | 25 | 12 |
| 4,2 | different endpoints | 25 | 16 |
| 5,1 | any | 29 | 8 |
| 5,2 | same endpoint | 29 | 12 |
| 5,2 | different endpoints | 21 | 16 |
| 6,2 | same endpoint | 25 | 12 |
| 6,2 | different endpoints | 18 | 19 |
| 6,3 | any | 14 | 24 |
| 7,3 | any | 14 | 24 |

Every row beats 36 and no credit is spent twice. At n=23 use charge 40 (the weaker 2n-6). The unrefined bounds suffice with adjacent-cherry credit as follows: in a same-end pair, each surplus is at least 8, or 15 when the non-cherry split has t=3. With no same-end pair, each surplus is at least 23 and can pay eleven to each of up to two edges. The same table checks then propagate to all n≥23.
