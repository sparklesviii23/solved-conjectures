# Gordon: terminal signatures and the sharp p=17 activation requirement

Private 2026-12-14 checkpoint. This is a restriction on proposed steering strategies, not the full conjecture.

## 1. Exact two-ply trap relation

Use signed positions as in dec14-gordon-universal: D is the set of unused increments, Y the negatives of unvisited positions, k=ΣD. At a White turn, suppose White takes d=k−v into v∈Y and Black replies b=v−z to a distinct z∈Y using a different available increment. The three labels d,b,−b are distinct, since d=−b would revisit k, and p is odd.

For each z put F_z=D∩(z−Y), computed *before both moves*. White faces no legal move after the reply if and only if

    F_z ⊆ {d,b,−b}.

Indeed deleting d,b removes precisely those increments; deleting v removes the potential edge z→v with cost −b; deleting z removes no nonzero edge out of z. Thus any immediate two-ply trap uses a target with |F_z|≤3. For a given z cover all legal White choices v by the rule above, retaining only valid Black pairs (b,z). If the union of these covers includes every White choice, Black wins in at most one further turn from this White position. The condition is also necessary for a win so bounded.

The cover of a preexisting sink F_z=∅ consists of all legal v with v−z∈D subject to v≠z and v≠(k+z)/2. With |F_z|=1, say F_z={f}, there are at most three candidates for v: k−f, z+f and z−f. With |F_z|=2, there are at most two: if F_z is opposite these are z±f; otherwise d must be one of the two entries. With |F_z|=3, there is at most one: there must be an opposite pair and d is fixed by the remaining entry.

## 2. No single simple terminal mechanism suffices

Call the signature of a Black win the subset in (1) for the actual final White and Black moves, i.e. code s=1[d∈F_z]+2[b∈F_z]+4[−b∈F_z]. A strategy covers a set of codes if every play against it is a Black win and its signature lies in that set. Allow a code s when the mask of 0…255 has its bit s set. The family of sufficient masks is upward-closed.

**Exact result for p=17.** A mask suffices if and only if it contains all five codes {0,1,2,4,6} and at least two of {3,5,7}. In particular every winning Black strategy needs at least seven of eight possible mechanisms, although each of the three indicated exceptions can separately be avoided.

Proof by finite recursion. For a given mask, at each White turn require that every White move admit some Black reply. If the reply ends the game immediately, its code must be allowed. Otherwise recurse on the next White turn. An absent Black reply fails. The initial White move is normalized to 1 since scaling by any nonzero field element preserves the code. Two moves remove two entries of each set, so the verification terminates. At White turns D determines the endpoint and D,Y suffice for memoization. The companion dec14-gordon-sinks.js is a standalone Node replay with *absolute* positions, computing the final signature by restoring both old sets, enumerating all hypothetical edges out of the endpoint and testing which removed labels they used. It is independent of the grouped-round signed recursion dec14-gordon-sinks.py. The three minimal sufficient masks 127,223,247 all passed. The eight maximal insufficient masks 254,253,251,239,191,95,119,215 all failed. By monotonicity this tests all 256 masks.

## 3. Protecting one predesignated vertex

In signed coordinates at an arbitrary turn with a marked z∈Y, put a=k−z and U=(Y−z)∖{0}. If U⊆D, and d=a/3 is legal, playing d to z+2d forces the opponent on their next turn either to play to z or to allow immediate access to it (if that opponent has any move at all). Indeed a reply to z+u with u≠0 costs 2d−u. It cannot have u=d, since d was just spent. If u≠d, then u was available in D before and cannot equal 2d−u, so the move onward to z is legal. This is a targeting statement only, not an assertion that going to z wins. For example, take z=−2 after opening 1 and response 1/2, p≥7. Then a=1/2, the condition holds, and d=1/6 is legal.
