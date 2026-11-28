# Observable selection: false near-stack targets, binary deletion witnesses, and a stronger obstruction

We continue the exact triple-only conditional detector of PASS03-INTERNAL-ATTACHMENT.md. The full Francis–Semple conjecture remains open. Every accepted false record (a,b,W) has b a tree leaf, p its parent, and h→p→v a near-stack of reticulations h,v, with v the other child of p. Write t,u for h's parents, chosen so that a is the literal other child of t, and q for v's other parent. Then W⊆C_v, and either W=V_v or W∩V_v is empty. The finite census through n=7 found only W=V_v; it is not known here whether the disjoint branch exists.

## 1. A common binary reduction is not a sound selector

On deleting b in a false record, the restricted displayed **tree** set is exactly the set of switchings of a compressed nonbinary DAG. Remove b and suppress p. The reticulation h now has the single child v; replace h and its arc to v by direct arcs t→v and u→v, retaining q→v. In every switching the surviving v-parent is q if v originally uses q, and t or u according to h's choice otherwise. The unused upper path carries no remaining leaves and suppresses. Other reticulation choices are unchanged. Conversely all three compressed choices arise. Thus the equality of displayed trees, and hence of displayed triples, holds exactly. It does not imply that these triples cannot come from a different binary DAG.

Explicit counterexample, with original false record (a,b,W)=(2,0,{1,4}):
```
6→1 6→4 7→0 7→8 9→2 9→10 11→3 11→8
12→11 12→5 13→12 13→10 14→9 14→13 8→6 10→7
```
An admissible realizing binary reduction has arcs below, with remaining leaf labels [1,2,3,4,5] renumbered to [0,1,2,3,4]:
```
5→0 5→3 6→1 6→7 8→2 8→7 9→8 9→4 10→6 10→9 7→5
```
They share precisely the restricted 16 triples after b's removal. This is not confined to singleton records or networks with ordinary cherries. Both networks have the same pendant two-leaf block W. Replace that block in both by the six-leaf cherry-free gadget in PASS02-EXACTLY-ONE.md, with its root identified with the block head. For triples involving one gadget leaf use the original outside/block triplet; with two gadget leaves they pair against any exterior label; with three use the gadget's own display data. All original acceptance conditions for (a,b) persist with W equal to the whole gadget leaf set, and both DAGs remain admissible. None of the gadget's roots parents a reticulation, so no forbidden near-sibling adjacency is introduced. This produces an exact nonsingleton, cherry-free false candidate on ten leaves whose reduced triples are realized by an admissible nine-leaf binary network. An independent deterministic replay checks every condition and the 120-triple restricted equality using only graph checks and switching enumeration:
`python fs_observable_selector_witness.py`.

## 2. The lower other parent is always on u's side

In a switching of all reticulations except h,v, let M=MRCA(t,u). The positions of t,u,q and their stable branch witnesses do not change as h,v toggle: these positions cannot be below the toggled vertices, by normality, acyclicity and the indegree-one suffixes. In particular q cannot be an ancestor of either t or u (then q→v would be a shortcut via h,p), so it cannot be M or be above M. It is either on the t-side, on the u-side, or outside M's descendant subtree.

For any c∈W, retain a path v⇝c and choose v through q; choices along v⇝c do not affect t,u,q or stable witnesses. Set h through u, putting b below u. If q were on the t-side, a,c would group against b, violating W1's exclusion of ac|b. If q were outside M, choose a stable u witness z: az|c would be displayed, and visibility outgroup transfer with c∈W would require az|b. Yet az|b is absent in *every* switching because b follows exactly one of t,u, grouping with its witness a or z. Hence q is always in the u-side of M. This does not say q is always below the specific node u.

## 3. A sharp direct-compression analysis in the visibility branch

Suppose **u dominates q**, so q is below u in every switching. In the compressed ternary DAG, discard u→v. This loses no triples. Fix all remaining switching choices first. Relative to the resulting switched subtree rooted at v:
- If no queried leaf is inside it, its attachment is immaterial.
- If at least two queried leaves are inside it, they form a clade; the three-inside case is entirely internal.
- If exactly one queried leaf, c, is inside it, compare the other two leaves x,y. If both are below u, u-attachment gives xy|c and t-attachment gives the same, since t,u are incomparable. If exactly one is below u, the u- and q-attachments both group it with c against the outsider. If neither is below u, the u- and q-attachments are indistinguishable for this triple, as t/u/q choices change only the subtree of v.

Thus every triple obtained using u is obtained with t or q. Suppress u now as it has lost its outgoing reticulation arc. This gives an admissible binary realizing network: the other original child w of u is nonreticulate, has no reticulation child by no-near-siblings, and suppression changes just its incoming edge; no new forbidden near-sibling occurs. Replacing t→h→p→v by t→v makes only that existing ancestry explicit, and q lies under u, so t,q remain incomparable and no shortcut into v occurs. Any newly apparent shortcut into another retained reticulation would expand to a pre-existing path, since the new arcs are contractions of retained paths. Tree-child is preserved by replacing u with w and by t having literal leaf child a.

Conversely, suppose W meets V_v (equivalently W=V_v by the dichotomy) and **u does not dominate q**. Select a switching where q is not below u. By §2 q is on the u-side, and q cannot be above u, so q,u are incomparable in this switching. Choose c∈W=V_v, stable z below u's non-h branch, and a stable m below q's non-v branch. These labels are distinct whenever q is not below u in the chosen switching. With compressed v entering at u, cz|m is displayed. This orientation is impossible under either remaining attachment *in all switchings*: entering at t makes z,m pair on the u-side; entering at q puts c,m in the two branches of q, so either z below q joins m's non-v branch, or z outside q leaves c,m paired. Therefore deleting u→v strictly loses a triple when u fails to dominate q in this branch. This is optimality only of the direct two-parent compression, not uniqueness or nonexistence of a different binary realizing DAG.

## 4. A stronger induction filter survives one structural subcase

An observable algorithm might recursively realize the restricted signature when possible and demand a *legal* reattachment of b at (i) the edge into a and (ii) an edge whose admissible head has visibility W. This is stronger than mere binary membership. The legal extension exists for an actual reticulated cherry. If u dominates q in a false record, §3 supplies a specific admissible binary realizing network. Under a minimum-size equal-signature-counterexample argument, it would be the only realizing network up to label-preserving isomorphism. Its vertex t, the literal parent of a, already parents v. Subdividing its edge into a by a new parent of a reticulation creates two forbidden near-sibling reticulations, irrespective of where the other attachment is placed. Consequently **the legal-reattachment filter excludes every false record with u dominating q, conditional on the smaller-order induction hypothesis**. This holds regardless of which visibility branch W occupies.

The residual problem is precise: can a false record with q always on the u-side but not dominated by u have *some other* admissible binary realizing reduction supporting a legal reattachment? The direct compression fails if W=V_v, but that is not enough to decide the residual question. Also, a recursive mechanism must either recurse through an admissible realizing reduction or reject, so proof of lower-order uniqueness (not just a reconstruction heuristic) is essential.

### Exhaustive small-order audit of legal reattachment

`fs_observable_selection_audit.cpp` constructs the exact admissible binary signature catalogue at n−1 independently of the candidate filter, then inspects each accepted false record in the exhaustive n catalogue. It checks exact restriction membership, tries every legal directed attachment edge with the prescribed W, and checks the relevant degree, tree-child, normality and no-near-sibling conditions after adding b. The n−1 catalogue is already known to be injective in this finite range from the previous exact audit, so one representative per signature suffices here. Results (records, not distinct graph counts):

| n | Networks | False records | Binary restriction | Nonsingleton binary restriction | Cherry-free nonsingleton binary restriction | Legal-reattachment false records |
|---|---:|---:|---:|---:|---:|---:|
| 5 | 1,350 | 240 | 120 | 0 | 0 | 0 |
| 6 | 39,465 | 10,440 | 5,040 | 360 | 0 | 0 |
| 7 | 1,582,560 | 559,440 | 265,860 | 26,460 | 7,560 | 0 |

The scan also verifies the near-stack and descendant-set fakes classification, and reports zero W∩V_v=∅ cases in these three orders. It is finite corroboration only and does not establish legal-reattachment soundness or eliminate the disjoint visibility branch in general. Replay: `g++ -O3 -std=c++17 fs_observable_selection_audit.cpp -o /tmp/fs_observable_selection && /tmp/fs_observable_selection 7`; complete terminal output is in `fs_observable_selection_audit_v3.txt`.
