# One bare vertex between nonempty runs: a local contact theorem

Let H_c denote a spine vertex carrying just one head with c leaf children, c≥1. Let E denote a bare spine vertex. A run is a nonempty string of H's; its length counts spine vertices, not child leaves. Consider

    R₁ E R₂ E … E Rₖ.

All c are independent and unbounded unless restricted below. This is an ordinary graceful-labeling theorem, not a claim of universal α-labelability. It uses the two-site pair, the insertion and short templates also used in 04_runs, plus new directed contact rows with the same mask principle as in lane 05. All finite certificates and their verification are self-contained in the companion Python file.

## 1. Statement

Consider a directed contact X → Y of two odd-length runs read in the direction of the arrow. Let a be the last width in X and b the first in Y. Call the contact covered when **at least one** of the following holds:

* b=2;
* b is odd and b≤2a+1;
* Y has at least three sites, with initial widths b,z,c, and it is NOT the case that z=1, a is odd, b≥4 and a≤b≤c simultaneously.

**Theorem.** It suffices that every pair of consecutive internal odd-length runs be covered in both directions. Internal means the first and last runs are excluded; the two runs in the pair must be next to one another, separated only by E. In the reverse test reverse the order within each run. No tests on even runs or adjacent to them are needed.

Thus, for instance, there are no restrictions on even runs. The odd internal runs may independently be singletons with widths 1,2,3, or have any odd length ≥3 with second and penultimate widths at least 2 and all other widths arbitrary. No restriction on how many odd runs occur in a row.

**Stronger form.** In either chosen orientation, test the pair (R_{i−1},R_i) only for 3≤i≤k−1 and only when both lengths are odd. Skip the forward test if R_i has width 2 in some odd position. Skip the reverse test if i=3 or R_{i−1} has width 4 in some odd position. Positions within a run start at 1. Failure of these tests says nothing about nongracefulness.

## 2. Rank paths and preliminary rows

An α row uses consecutive ranks starting at zero separately on the two tree colors, and its edge sums are exactly 0 through its order minus 2. Its ports p→q are the first spine rank and the final spine corank (class maximum minus rank). Reversing and complementing both classes exchanges the ports.

A graceful prefix using 0,…,m may extend at an endpoint labeled p or m−p by a row of input p. Complement the prefix so its endpoint is m−p. If the first row color has size n, shift all old labels up by n, send the first color rank x to n−1−x, and the second color rank y to m+n+1+y. The bridge has length m+1, the new row has lengths m+2 plus its edge sums, and its endpoint has label q or the complement. A row alone starts by using the same formula with m=−1 and no bridge. Several α rows with matched ports may therefore be used as a sequence; a reversed sequence is formed from the reversed order of the rows, each reversed and rank-complemented.

For H_c alone the site, head and children can be given first color rank p, opposite rank 0, and all remaining first color ranks respectively. Thus p→c−p whenever p≤c. For H_c H_d the first site and second head have A ranks p,0; the second site and first head have B ranks d+1−p,d+1. Use remaining ranks for the respective children. This gives p→p for p=1,2: the bridge has sum d+1, and the heads fill the smaller and larger sums. It follows that:

* Every even run passes either port 1 or 2 unchanged. An odd run passes p unchanged if it has a width 2p in an odd position: use this single site between pairs.
* The first run can always start with exit 1 or 2. In an odd run, start with an ordinary star whose head is label 0 and site is label p, leaving all remaining labels to its children, then take pairs. This does not assert an α starter at p=2 when c=1.
* Every final run accepts 1; use pairs and if needed a last single star.

We also need these rows from 04_runs:

    R E       free → 1
    E R E     1 → 2,  2 → 1,  and 1 → 1 for even R
    E R E S E 1 → 1.

Here is how to verify them. For the short cases take each run of length one or two and every width initially 1. The eight rows in 'templates' give the word, spine ranks, head ranks, first-child ranks, cut positions and output (None if free). Input 1 is fixed. The first family above uses reversal of E R; lengths (2,1) in the last family use reversal of (1,2). The check 'base' verifies all ranks and sums, and for each head h with opposite-axis cut t, that every old edge has rank ≥t in that axis iff its score is ≥t+h. Cut positions preserve required ports. Two cuts in the same axis are strictly ordered like their score cuts; for different axes (t,h),(u,g), we have h<u iff g≥t iff t+h<u+g. Insert the c−1 extra children before rank t on their axis. Each old score moves by exactly the preceding insertions (including equality); each new head interval begins at t+h plus the total size of the strictly earlier score cuts, either because they move this head or because they move its new children. So simultaneous growth is valid.

To increase the initial run by two after a bare E at A rank 1, keep that E, shift all other A ranks by d+2 and B ranks by c+2, and insert sites S=B_{c−1},T=A_{d+3} just after E. The head of S is A₀; its children fill B₀ through B_{c+1} except B_{c−1},B_c. The head of T is B_c; its children fill A₂ through A_{d+1}. These two stars and ES,ST fill 0,…,c+d+3: ES contributes c and ST contributes c+d+2. The old edge out of E is replaced by the edge out of T to the corresponding old neighbor. Every old sum increases by c+d+4. Both ports are preserved, so arbitrary even increments follow at the leading bare E or by reversal at the final E.

## 3. The directed contact

When X → Y is covered, the string E X E Y has a matched sequence of α rows

    1 → (2 if b=2, else 1).

For b=2 take E H_a E with ranks B₁,A_a,B₂, first head B₀, children A₀ through A_{a−1}; this gives 1→0. Append H₂ at 0→2, then pairs in Y.

For b=2t+1≤2a+1 write x=a−t and M=a+b+1=x+3t+2. In E H_a E H_b use B₁,A_x,B₂,A_{M−1} for the spine, B₀,B₃ for the heads. Give the first head A₀,…,A_{x−1} and A_{x+3j}, 1≤j≤t, as children. Unused ranks in A₀,…,A_M go to the other head. Its incident sums are [x+4,M+3] except x+3j for 2≤j≤t+1. The first head fills [0,x] and x+3j for 1≤j≤t; the three spine edges fill x+1,x+2,M+1. This gives 1→1. Append pairs in Y.

The remaining case uses E H_a E H_b H_z H_c with 1→1, followed by pairs in Y. Its certificate is §4. In all cases prepend the needed pairs in X after the initial E by the insertion of §2.

## 4. Three-site destination certificate

The following eight rows are checked by 'incid', 'mask', 'classes', 'covers' and 'choose'. In a row the five digits in S are B ranks for the heads at widths a,b,c, the intervening E, and the site H_z. The initial E is B₁. Also e lists the B ranks of the first children of the H_z head (dash = none). The word W in A rank order uses 1,2,3 for the sites H_a,H_b,H_c and 4 for the head at H_z. Lowercase a,b,c represent children of their respective heads.

    S      e   W             loops (position:word)
    03425  -   12b34         0:a  1:bba   3:c
    60437  25  2bb1cba34     0:b  4:aba   6:c
    03256  4   1baab2a34     0:a  5:bab   4:c
    50236  4   2bbcbacb1a34  0:b  5:c    10:caa
    02546  3   1ba2bcb34     0:a  3:b     7:ccb
    40657  23  2bbbb1cabc34  0:b 10:acabc 9:a
    04536  2   1cabaa2bac34  0:a  9:b
    04635  2   12acb43c      0:a  3:b     6:cb

Before letter i (zero based) keep the set M of already used sums ≥i, reduced by i. For that letter let T be the set of neighboring B ranks. Check T has the correct size, M∩T is empty and 0∈M∪T, then replace M by all positive members of M∪T minus 1. The initial set is empty and the final set must be 0,…,4+|e|. This is an exact test for the edge-sum condition here. At each specified position the indicated loop word returns that set to itself, hence arbitrary copies may be inserted, independently. All insertions precede the last two letters; 3 remains penultimate, fixing output 1. For rows ending in 4 the head is last in A and every additional H_z child can be placed at the next B rank with sum just above the previous maximum. Require z≥|e| there and z=|e| in the last row.

To certify all allowed widths, split each of a,b,c into 1,2,3 or ≥4 even or ≥5 odd. Order the unbounded coordinates by (width,index) with indices a,b,c in this order. These give 201 classes. The least vector v for each class is obtained by raising each large coordinate by twos until the order holds. Every vector in the class is v plus a nonnegative combination of twice the indicator of each suffix of this ordering: the extra multiples of two must be nondecreasing along the order, since each adjacent gap at v was minimal with the specified parity and tie rule. Conversely all these additions preserve the class. The comparisons a≤b and b≤c are fixed. For each class and z=1 or z≥2, discard b=2 and the excluded case z=1, a odd, b≥4 and a≤b≤c. For each of the 332 remaining cases 'choose' finds one valid row for which both v minus the counts of W and every suffix generator are nonnegative sums of loop count vectors. The recursive check 'combo' is finite since every step subtracts a nonempty loop. This proves the entire unbounded claim. The extra odd-b inequality of §3 is separate, so it need not be constant on these classes.

## 5. Why the local test suffices

Write A_i for the attainable exit ports after R_i in a prefix, B_i for those after R_i E. It is enough, for i<k, to maintain these facts:

1. 1∈B_i;
2. if 1∉A_i, then i≥2, R_i is odd in length, 1∈A_{i−1} and 2∈B_i.

Here the notation asserts *available constructions*, not a characterization of all possible ports. The two sets may use independent realizations. At i=1 both ports belong to A₁ and 1 belongs to B₁, by §2. For the inductive step:

* If 1∈A_{i−1}, then 2∈B_i using E R_i E. In this case for even R_i one has 1∈A_i from 1∈B_{i−1}.
* If 1∉A_{i−1}, the induction gives i≥3, odd R_{i−1} and 1∈A_{i−2}. Obtain 1∈A_i via B_{i−1} if R_i passes 1 unchanged. Otherwise R_i is odd and has no width 2 at an odd position; §3 on the forward contact, starting at A_{i−2}, therefore gives 1∈A_i.

It remains to obtain 1∈B_i. At i=2 use 2∈A₁ and E R₂ E. At i≥3 if 1∈A_{i−2}, append E R_{i−1} E R_i E. Otherwise i≥4 and both ports 1 and 2 are in B_{i−2}. If R_{i−1} passes 2, use it followed by E R_i E at 2→1. If R_i is even, use 1∈A_{i−1} (by fact 2 for i−1, since 1∉A_{i−2}) and E R_i E at 1→1. In the remaining case both are odd and the reverse contact applies: reverse and complement §3 to pass from some port 1 or 2 at B_{i−2} through R_{i−1} E R_i E to 1. This proves both facts.

Finish via B_{k−1} and the last run accepting 1; for k=1 the starter suffices. This argument needs no search over run lengths.

## 6. Replay

Run python3 bermond_full_02_contacts.py with assertions enabled. The eight short simultaneous cut rows, eight new contact rows, 23 mask loops and all 332 required cone witnesses are the finite part of the proof. Separate regression checks: 1,031 explicit contact expansions, 88,525 edge differences; 4,105 whole words, 1,133,763 edge differences. In each case labels and all ordinary absolute differences are checked directly. No priority claim; the one-run firecracker case is classical.
