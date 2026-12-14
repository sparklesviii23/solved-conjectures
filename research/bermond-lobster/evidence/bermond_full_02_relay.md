# A moving difference reserve for arbitrary singleton-arm multiplicities

Lane 02, 14 December 2026. Internal proof candidate. Extends 02_nestedarms. Not a resolution of all lobsters or a priority claim.

**Theorem.** Let T be any tree of order n≥2. Give its old vertices any direct leaves, any P new heads with arbitrary positive numbers of their own leaf children, and any number H of additional two-edge arms, in any distribution on the old vertices. An arm is a new head with a single leaf child. Suppose some old vertex X has at least

    C (n+P)

of the H arms, with C a sufficiently large absolute constant. Then the resulting tree is graceful. It is possible to put X at zero, every original vertex and the P named heads at labels O(n+P). There is no condition on the numbers of arms elsewhere. In particular H≥Cb(n+P) suffices when arms occur at b owners.

The proof needs 02_arms, 02_rootarms, 02_tune, 02_macro §§1–5, and 02_nestedarms §§1–3 (and their dependencies, including 02_centered). Unlike 02_nestedarms §4, the present construction uses just **one** fixed window of dormant labels. Their missing differences are relayed independently across an arbitrary number of layers. Thus there is no logarithmic cost. All intervals are half-open.

## 1. Interface and base

Use the preparation in 02_nestedarms §4: spend O(n) X arms to place T with X at zero, O(n+P) more to attach the P extra heads as leaves, deferring their children, then use 02_macro §1 to prepare all direct demands. These operations cost another O(n+P) X arms and leave the possible final direct-leaf gap in exactly the form used in 02_nestedarms. Denote by a=O(n+P) the order just before preparing direct demands, and f=O(a) the resulting fixed core order. All remaining arm owners are at labels <a; f≥a. Assume a≥2. Keep the gap pending until the last layer, and direct leaves at X until the very end.

Let I=[f,f+a). Temporarily add an X-leaf at each label of I, which also pays exactly I in differences. At base order

    A=f+a+2v

attach v genuine X arms with v≥2(f+a)−1, without changing any old label, using 02_arms. Delete the temporary leaves and their edges. The result is an actual tree, built up to the current order, with occupied labels [0,A) except I, and occupied lengths [1,A) except a set Z of size a, Z⊂[a,A). At this base Z=I. This will be the inductive interface; I does not change as A increases, but Z may move.

## 2. Internal layer

For A at the interface, put d=2A−1. The number h of arms to add in an internal layer satisfies

    h=4d+g even,       40a≤g<40a+34.

They may be in any distribution on labels below a; **none need start at X**. Take d sufficiently large compared with a throughout. The new order parameter is A′=A+2h. The new arms occupy exactly [A,A′) as labels. They are to pay
    Z ∪ ([A,A′) ∖ Z′)
as differences, for a new reserve Z′ of size a. In particular no label or length assigned earlier will change.

Set
    t=h/2,   s=t−d,   B=A+t−a,   J=A+t,   L₄=B+d.
Arrange all h owners in decreasing order allowing ties over the two consecutive bands of heads H₄∪H₅ and H₇∪H₈, with the following data:
    u=first owner,
    N₄=2d+1−u+e−a,        N₇=h−N₄,
    L₇=L₄+N₄+s+a,
    E₄ and E₇ the holes in the two bands' first differences.
The bands start at L₄,L₇ and have sizes N₄,N₇. Here e is the number of holes E₄ strictly below 4.5d. Just as in 02_macro §2, this is determined by the first ⌊1.1d⌋ positions, since L₄=3.5d+O(a), each owner is <a and N₄=2d+O(a). Each first difference is its head label minus its assigned owner. If w is the first owner of the second band, then
    |E₄|=u,   |E₇|=w,    Z′= E₇ ∪ [L₇−a,L₇−w).
Indeed E₇ lies in [L₇−w,A′). This time E₇ need not avoid the top: **these differences are left unpaid**, and |Z′|=a.

Write b=d−u−a. Partition the label interval from A as
    T₁     T₂         T₃     H₄     H₅     T₆      H₇       H₈
    s+e    d−a−e      d      d+1    b+e    s+a     s+u−e    s+a−1.
Thus T₁,T₂ stop at B, and H₄ starts at L₄. After first edges and exclusion of Z′, the remaining second differences are precisely
    Z,  Z₁=[A,A+d−a),   Z₂=[A+d−a,J),   Z₃=[J,L₄−u),
    Z₆=[L₄+N₄,L₇−a),   E₄.

First use all the incoming differences Z. List them in strictly decreasing order z_i for 0≤i<a. Use
    x_i=L₄+i,    y_i=x_i−z_i
as head and tip. Here x_i∈H₄ and y_i∈T₃ because a≤z_i<A≤d. The x_i and y_i are strictly increasing. Assign each z∈E₄ below 4.5d to H₅−T₁ and each other z∈E₄ to H₇−T₂. Reserve the one negative arm H₄−T₆ of magnitude z₋∈Z₂ near 2d as in 02_macro §3. These assignments still have Ω(d) choices apiece: the interval centers have not moved except by O(a), and O(a) earlier roles may be excluded. For the four positive residual rows the counts now agree:
    H₄,T₃,Z₁: d−a;    H₅,T₂,Z₃: b;    H₇,T₁,Z₆: s;    H₈,T₆,Z₂: s+a−1.

## 3. Repairing the four residual rows

Write S for the sum of [A,A′), U for the sum of the initial head labels, P₀ for the sum of their owners with multiplicity. The total defect (head sum minus tip sum minus difference sum) on the four residual rows is
    M=3U−2S−ΣZ+ΣZ′−P₀+2z₋.
This is because the second differences sum to S+ΣZ−ΣZ′−U+P₀, and the single negative arm contributes defect −2z₋. Choose z₋ in its residue class making M divisible by three, in the usual interval near 2d. In particular M is positive and Θ(ad). For clarity, compare to the formal 02_macro §3 expression with q=m=0 and the same u,e,g,d. Then S is unchanged and
    ΔU=a(−h+s+N₇)
exactly: use U=hL₄+binom(h,2)+(s+a)N₇ and note that the baseline uses L₄+a and N₇−a. Thus ΔU=−ad+O(a²); ΣZ≤aA and ΣZ′=O(ad), and
    M=d(g/2−3e+3u−3)−3ad−ΣZ+ΣZ′−P₀+2z₋+O(a²).
Since u≥e, P₀≤a(4d+g), g≥40a and d/a is sufficiently large, the estimate follows. The comparison is algebraic and does not assume that the baseline placement has the same early holes.

Apply 02_macro §4's H₄–T₃ exchange to lower U by M/3 and repair first differences in Z₃. Exclude the a already assigned heads and tips for Z, as well as the other O(a) prescribed roles. The exchange at L₄ affects no assigned element of Z or Z′ and leaves the first differences distinct. All later adjacent exchanges on the cycle
    H₄/H₅,   Z₁/Z₂,   H₇/H₈,   T₁/T₂
still apply: their interval widths and nominal centers are within O(a) of the same values, and only O(a) exceptions are fixed. After balancing the four defects the 02_centered matching step is unchanged. All input coordinates in each row are nominal intervals with O(a) edits, contained within the allowed slight enlargements of the intervals because the a exceptional small differences Z have already been used. This proves the claimed layer and returns the inductive interface with A′ and Z′.

## 4. The outermost layer

Reserve f+a actual X arms for this last layer. Its other conditions are exactly 02_nestedarms §§1–3, with the same final gap data, d=2A−1, h=4d+g even, 40a≤g<40a+34. The one amendment is that the incoming missing differences are Z rather than I.

Use the a dormant labels I for the high differences E₇ ∪ [L₇−a,L₇−w) exactly as there. All these heads fit by the reserved zero owners. For the a incoming differences Z use the decreasing enumeration x_i=L₄+i, y_i=x_i−z_i of §2 above, which is valid in the outer T₃,H₄ as well. Thus every missing label and every missing difference is restored once. The old positive defect M of 02_nestedarms §3 changes by ΣI−ΣZ; its absolute change is ≤aA, while the previous lower bound is at least 10ad for d/a sufficiently large by the same expansion (and f/A small). All exchanges still apply, and the direct-leaf gap of 02_macro §5 can be inserted as before: the inner tree has all labels and lengths below A and no edge at any unoccupied rank. Finish the deferred X leaves as consecutive maxima.

## 5. Size and owner budget

Let H* denote all arms after the order-f preparation. Choose a large absolute constant D so every step above works once its input A is at least Da/20, including the inequalities on the ratios with f and the fixed matching thresholds. Take the original C sufficiently large that H*≥20Da and at least Da+f+a of H* start at X. For a total of M₀>Da arms to be used from the dormant core outwards, peel the **last** layer by choosing v with
    h=M₀−v even,     d=2(f+a+2v)−1,     40a≤M₀−v−4d<40a+34.
The expression decreases by 34 as v increases by two. Hence v exists in the stated parity class, and
    M₀/18 ≤ v < M₀/17
for D sufficiently large, since f=O(a). Repeat with total v until at most Da remains. The first peel was the outermost layer. For it A=f+a+2v is the input parameter, even though a labels are dormant. For every subsequent peel the rule is the same, since an internal layer adds exactly 2h to its own input parameter. At the bottom the remaining total is between Da/18 and Da and so exceeds 2(f+a)−1.

Give this entire bottom total to X, leave f+a more X arms for the outermost layer, and distribute every remaining arm arbitrarily into the other available places. This uses the actual prescribed owners and is possible regardless of their distribution. The outermost h is large enough for its reserve. Grow from the base up using §§1–4. The proof has no depth-dependent charge and preserves all the old labels asserted in the statement.

## 6. Replay

With 02_macro.py available as macro.py, run 02_relay.py. The compressed interval tests pass 18 internal and eight final layer budgets (including long chains, no internal zero owners, direct gaps, terminal deficits), 3,397,962 exact exchanges, 104 final row hypotheses and 897 separate descent schedules up to depth 385. The replay checks the arithmetic and sparse edits, not any effective threshold or the existence of the transversals below threshold.
