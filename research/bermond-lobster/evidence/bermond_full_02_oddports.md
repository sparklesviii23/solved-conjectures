# Exact odd-width interface for three isolated sites

Cloud research, no priority claim. This gives a finite certificate for a reusable interface, not an obstruction to ordinary gracefulness. It uses worker 05's front masks and worker 04's four templates for 2→3. The companion is 02_oddports.py.

## 1. Statement

A bare site is E. At H_a there is a single off-spine head with a terminal children. For positive a,b,c use the seven-site word

    E H_a E H_b E H_c E.

The even-indexed spine sites and the three heads form one color A of size 7; the other color B has size N=a+b+c+3. Use independent ranks 0 through the color size minus 1. Require every edge sum from 0 through N+5 once. This is an α labeling: take ordinary labels 6−i on A and 7+j on B to get the differences one greater than these sums. The ports p,q are the rank of the initial E and the corank (6 minus the rank) of the terminal E.

**Universal interior relation.** For *all* positive widths, every p,q from {1,…,5} of opposite parity is available. This can be used at any interior position: if a preceding α block has terminal corank p, raise both rank sets here by the corresponding preceding color sizes, aligning colors so the bridge connects unlike colors. The bridge score is one after the previous maximum, and the new internal scores follow immediately. The final corank is q. Thus there is no need to force 1→1 on this block.

**Exact relation when a,b,c are all odd.** Then p+q must be odd: every A vertex other than the endpoints has even degree, every B vertex has odd degree, so the parity of the total scores minus the B rank sum is p+q, whereas the required difference is 6N+15. For opposite parities normalize by (p,q)↦(6−p,6−q) with the same widths (complement both ranks) and (p,q;a,b,c)↦(q,p;c,b,a) (reverse and complement). We may thus take p≤q and p+q≤6. If p≥1 the answer is always yes. If p=0, use exactly these tests:

* q=1: b≤2c+1 or a≤max(4b+c−2,4b+2c−7).
* q=3: c=2b−1, or both of the following hold:
    * a≤max(4c−1,3b+4c−6,4b+3,4b+3c−2);
    * it is **not** the case that 3≤c≤b and a=4b+3c−4.
* q=5: impossible. Indeed the endpoints have A ranks 0,1 and are both leaves on distinct neighbors. The first must be at B0 to realize score 0, leaving score 1 impossible.

For example (a,b,c)=(25,5,1) cannot start at port 0 for **any** terminal port. At 0→3 the isolated hole already occurs for (17,3,3). All the opposite-parity interior choices still work. These failures are only about the stated orientation and interface.

## 2. Finite templates

Write h,k,l for the three head ranks in order and r,t for the two internal E ranks. The A ranks along the spine are p,r,t,6−q. In B-rank order write 1,2,3 for the H sites, and a,b,c for leaves at the respective heads. A row with a loop j:w permits arbitrary copies of the indicated word just before zero-based position j, including the end. All indicated insertions have independent nonnegative multiplicities.

    Row pq hklrt word        loops
    A 14 04635 12acb3 0:a 3:b 6:c
    B 12 26035 3cccb12 0:c 4:a 7:b
    C 12 26305 1c32 1:a 4:b
    D 12 03625 12b3 0:a 1:bba 2:bcb 4:c
    E 12 03526 12bb3 0:a 1:bba 3:bc
    F 12 03526 1c2ab3 0:a 4:bc
    G 12 30526 2babbc1ca3 0:b 5:aab
    H 12 50632 2ba1cbc3 0:b 1:baabb
    I 23 60451 2abbb3ac1 0:b 6:c 9:a
    J 23 64051 321 1:bc 3:a 0:c 2:abcab
    K 23 14605 21cbca3 2:b 7:c
    L 23 16405 1ca32 5:b
    M 01 23614 1b23 1:a 3:cbb 4:c
    N 01 16342 1aa3b2 1:aabaa 2:ac 6:b
    O 01 16234 1a3cb2 1:abaaa 6:b
    P 01 16423 13abb2 1:baaaa 1:caa 3:c 6:b
    Q 03 42516 12abc3 3:bcc 4:a
    R 03 16425 13abc2 1:caa 1:baaaa 3:c 6:b
    S 03 12645 1aa2ca3 1:aacaa 3:b 7:c
    T 03 15624 12bac3 1:baaa 1:caaaa 6:c
    U 03 15642 1aa2bacc3 1:aaba 1:aacaa 9:c
    V 03 16254 1aaa32 1:aaaba 4:c 6:b
    W 03 16542 1aa3b2 1:aabaa 1:aaca 4:cba 6:b

The finite proof check is as follows. The neighbor sets in A for symbols 1,2,3 are {p,h,r}, {r,k,t}, {t,l,6−q}; for a,b,c they are {h}, {k}, {l}. Start with empty mask M. For a column with neighbor set S require M disjoint from S and 0 in their union, then remove 0 from the union and subtract 1 from every other member. Every base ends in M={0,…,5}. Each loop returns to precisely the same mask it began with at the stated position. This and use of all A ranks are checked in finite(). Indeed before column j all scores below j have been paid exactly once; M records previously used scores at least j with j subtracted. Thus the checks prove the claims under arbitrary repetition, even for multiple loops at one position.

Here are the arithmetic choices; undiscussed residual counts use the single-letter loops.

* 1→4: row A.
* 1→2: rows B,C for c≥3 and c=1 respectively. For c=2, odd b≤2a+5 uses D: split (b−1)/2 between a copies or fewer of bba and at most two bcb. At b=2 use F with one bc. Even 4≤b≤2a+4 uses E with two bc and (b−4)/2 copies of bba. For larger b choose G when a is even, with (a−2)/2 copies of aab; choose H when a is odd, with (a−1)/2 copies of baabb. The required b counts 3+(a−2)/2 and 2+3(a−1)/2 respectively are within the available b.
* 2→3: if a≥2,b≥3 use I. If c≥b use J with b copies of bc. For a=1 use K when c≥2 and L otherwise. The only case left is a≥2,b=2,c=1, using J with one abcab and no bc.

The complement/reversal operations in §1 reach all opposite-parity interior pairs. These constructions require no odd-width restriction.

## 3. Sufficiency at an extreme port, odd widths

At 0→1 with b≤2c+1 use M with (b−1)/2 copies of cbb. Otherwise b≥2c+3.

* At c=1, row O gives a=1+4i and N gives a=3+4i for 0≤i≤b−1 (take one ac in N). This reaches every odd a≤4b−1.
* At c≥3, P gives a=1+4i+2j with 0≤i≤b−2 and 0≤j≤c. This covers every odd a≤4b+2c−7. If c=3, the remaining endpoint 4b+1 is given by N using b−1 copies of aabaa and three ac.

At 0→3 use Q for c=2b−1, taking b−1 copies of bcc. Otherwise the following coverages apply.

* R gives every 1+4i+2j with 0≤i≤b−1 and 0≤j≤c−1. In particular if c≥3 this is the full odd interval through 4b+2c−5.
* W gives a=3c+2+4i, 0≤i≤b−1, by using c copies of aaca and i copies of aabaa. It also gives a=3c+4i, 0≤i≤b−2, via one cba, c−1 copies of aaca, i copies of aabaa.
* If c=1, use R at 1 and V for 3+4i, 0≤i≤b; the first W family supplies the intervening terms up to 4b+1. If b=1 and c≥3, use S for 3+4i, 0≤i≤c−1, and T for 1+4i, 0≤i≤c−1.
* Now b,c≥3. T gives 3b−2+4i for 0≤i≤c−1 and U gives 3b+4i for 0≤i≤c−2 (respectively b−1 copies of baaa or aaba). Together with R this covers all odds through 3b+4c−6. For c>b+4 this already suffices. Otherwise W covers the odd interval 3c,…,4b+3c−2 except 4b+3c−4; there is no gap at the bottom. The exceptional value is covered by T/U when c≥b+2.

## 4. Necessity at an extreme port, odd widths

Here is a small finite proof of the linear upper bounds, valid for arbitrary word lengths. Use the front mask M of §2 and a second six-bit mask F recording occurrence of 1,2,3,a,b,c. Allow the first three symbols only once; a,b,c must each occur at least once. For fixed q=1 or 3 and each of the 120 A orders h,k,l,r,t left after fixing 0,6−q, form this finite directed graph of at most 4096 states. Keep precisely states reachable from the empty pair and with a route to the pair of full masks. The accepting walks are exactly the possible column orders over all positive widths. This uses the necessity of the front rule too: once a column is passed no future incidence can supply the missing score at that column.

A certificate for a bound ia+jb+kc≤D on such walks assigns integer potentials P to the kept states, zero at the start and ≤D at the terminal. On every symbol-edge u→v require P(v)≥P(u)+weight, with weights 0,0,0,i,j,k. Summing proves the bound on arbitrary walks. The script regenerates potentials by repeated relaxation for the number of kept vertices; it checks **every inequality**, including all cycles, rather than deducing the claim from termination of the relaxation. graph(), potential() and bounds() implement precisely the following finite checks. Counts exclude orders with no accepting walks.

At q=1 there are 17 orders:
* Two with h≠1 have b−2c≤1.
* Nine with h=1,k≤4 have a−2b−4c≤−1.
* Four with h=1,k>4,l≤3 have a−4b−c≤−2.
* Two others have a−4b−2c≤−7.

In the second case, if b≥2c+3 then 2b+4c−1≤4b+c−2. These are the bounds in §1.

At q=3 there are 19 orders. One with h≠1 has both c−2b≤−1 and 2b−c≤1, i.e. c=2b−1. In the other 18 write u=k−2,v=l−2. The checked potential gives a≤ub+vc+D with

    u≤4, v≤4, u+v≤7,
    u+3v+D≤11, 3u+v+D≤15,
    3u+5v+D≤25, 3u+7v+D≤31.

In all but one order 3u+3v+D≤15. In the exception hklrt=16542, D≤−2. The bounds at (b,c)=(1,3),(3,1) propagate by increasing c or b alone, respectively, to 4c−1 and 4b+3. Those at (3,5),(3,7) propagate by increasing both variables equally, and for c≥b+4 also by increasing c further; the respective bounds are 4b+3c−2 and 3b+4c−6. For 3≤c≤b use (3,3) and increase both equally, then b alone. This gives 4b+3c−6 except for order 16542, where it gives 4b+3c−2.

In that exceptional order let Y,Z be the B ranks of 2,3. The site 1 has rank 0 by the required first score. Double-counting scores with multiplicity gives

    2(Y+Z) = (6−h)a+(6−k)b+(6−l)c+12−r−t.

At a=4b+3c−4 and hklrt=16542, this makes Y+Z=2N−5, so Y−Z∈{−3,−1,1,3}. Each is impossible: the translates by Y and Z of {4,6,2} and {2,5,3}, respectively, would overlap. This proves the exact hole and completes necessity.

## 5. Replay

Run Python 3 on 02_oddports.py with assertions enabled. It verifies the 23 templates and 65 loops, and the 17/19 order checks above. Separately it expands 16,282 positive-width examples (612,379 ordinary edge differences); these regressions do not replace the unbounded coverage arguments.
