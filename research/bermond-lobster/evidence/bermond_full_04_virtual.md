# An α bridge for two long outer runs and a single middle star

A bare site is E. A site H_x carries just one off-spine head, with x≥1 children. All widths are independent. This note uses the row convention and two-letter insertion of 04_runs §§1–2. No asymptotic result is needed.

**Claim.** The block E H^r E H_b E H^s E has a 1→1 α row for any odd r,s≥3. This is a sufficient block, not the entire lobster conjecture.

It suffices to prove the case r=s=3, since the two-letter insertion and its reversal grow both outer runs independently while preserving the ports. Write the row as

    E H_x H_d H_y E H_b E H_{y'} H_{d'} H_{x'} E.

Reverse if necessary so min(d,y)≤min(d',y'); the reverse row is obtained by complementing both axes. Use consecutive rank sets from 0 in colors A and B. Start the spine in color A. Each edge has score the sum of its ranks. A row is α when the scores are 0 through the order minus 2 exactly once. Its input is the rank of its first site, and its output the corank of its last.

## 1. A normal row with several outputs

For E H_x H_d H_y E the ports 1→q are available whenever

    q = 0 or q = 2+j,  0≤j≤min(d,y).

In color A list the spine ranks 1,r,z and the heads u,v of H_x,H_y; all other A ranks among 0..d+4 are children of K, the B head at H_d. A B-word in order of increasing rank has X,Y the sites H_x,H_y, K the head just specified and letters x,y the children of u,v. Superscripts are repetitions.

For q=0 take (r,z,u,v)=(d+3,d+4,0,d+2) and B-word
x^(x−1) X K x y^y Y. This is exactly the 04_runs pump on E H_y E with site ranks 1,y,2, head 0 and children 0 through y−1.

For q=2+j first set d=j. Take (r,z,u,v)=(3,2,0,4+j), B-word
x^(x−1) X K x y^j Y y^(y−j). Children of K occupy A4..A(3+j). After scores 0..x−2, X gives scores x−1,x,x+2; K gives x+3..x+3+j and the next x gives x+1. The first j copies of y give x+6+j..x+5+2j, Y gives x+4+j,x+5+j,x+6+2j and any remaining y finish the interval.

Grow d from j to its true value: shift every A rank ≥2 up by d−j, inserting d−j fresh children of K at the opened interval. Indeed K has B rank x, and every old incidence (i,t) in A,B has i≥2 iff i+t≥2+x. The new scores therefore fill the opened interval exactly. The output is still q.

## 2. A shared E, not an independent port

The left piece E H_x H_d H_y E H_b E has an extra *formal* last site E. Let a=d+6, N=x+y+b+4. Use ranks A0..a−1, B0..N−1, and let the formal E have A rank a+q. Require input 1 and exactly the scores 0..a+N−1. We will realize some q=0 or q∈[2,2+min(d,y)].

By §1 and reversal, E H_{y'} H_{d'} H_{x'} E has a row q→1. Raise its A ranks by a and B by N. Its first E is exactly the formal E; identify the two, not adding an edge. All new scores start at a+N and the rank intervals are complete. The initial and terminal ports are both 1, as claimed.

For the left piece record (r,z,u,v,w). Its successive A spine vertices are 1,r,z,a+q. The three A heads at H_x,H_y,H_b are u,v,w. The remaining d unused A ranks below a are the children of K. The B-word uses X,Y,Z for the sites H_x,H_y,H_b, respectively, K as before, x,y,b for the children of u,v,w. Thus the sets of incident A ranks in each column are exactly

    X: {1,r,u}    Y: {r,z,v}    Z: {z,a+q,w}
    K: {r} together with all its children
    x: {u}        y: {v}        b: {w}.

Three direct cases suffice before using the small table:

* If y≤d take q=y+2. First use d=0, (r,z,u,v,w)=(3,4,0,5,2), and x^(x−1) X K x b^(b−1) Z b Y y^y. The prefix through the last x gives 0..x+3. The next b's give x+4..x+b+2. Z gives x+b+3,x+b+5,x+b+9+y, the next b gives x+b+4, Y gives x+b+6..x+b+8, and y^y fills x+b+9..x+b+8+y. Raise d by the same A cut at 2 as in §1, including the formal rank in the shift.
* If y=d+1 take q=0, (r,z,u,v,w)=(2,d+5,0,d+3,d+4), B-word x^x X K y^d Y y b^b Z. The A children of K are 3..d+2. The prefix through K gives 0..x+d+3. Relative to x the following d copies of y give d+5..2d+4, Y gives d+4,2d+7,2d+5 and y gives 2d+6. The final b^b Z gives the remaining consecutive scores.
* If b=2 or 3 take q=b, (r,z,u,v,w)=(d+3,d+4,0,d+2,d+5), B-word x^(x−1) X K x y^y Y Z b^b. The normal row of §1 with q=0 is followed by a star with head the new last A rank; Z itself is the next B rank. The bridge to Z and this star continue the scores, and the edge to the formal E is the required final score.

## 3. The remaining virtual rows

Each line below has the columns

    id, initial d, q, A cut h, five digits rzuvw, B-word, insertions, base multiplicities xyb.

A zero h requires d exactly its initial value. Otherwise permit any greater d by opening the A cut before h at K and including the formal site in the shift. An insertion j:word permits any number of copies of that word immediately before zero-based B position j of the seed. Several words at one place can be inserted successively.

    1 1 3 0 43602 YyyZKxX 0:y,3:b 120
    2 1 0 0 36025 XbxyxYKZ 0:x,5:y,7:b 211
    3 2 2 0 74302 YyyybyZKX 0:y,6:xxy,6:b 041
    4 2 3 8 74205 YyyyxyZXbK 0:y,6:x 141
    5 1 5 7 63402 YyyxyyZxxXxK 0:y,6:xxyy,6:xby,6:b 440
    6 3 4 0 63802 YyybyZKxXx 0:y,5:b 231
    7 1 3 7 63042 XyxxxZYyK 0:x,5:yyxx,5:ybx,5:b 320
    8 1 5 7 63402 YyybyZxxXxK 0:y,5:xxyy,5:xby,5:b 331
    9 2 3 8 76302 YyyyyyZxXK 0:y,6:xxy,6:b 150
    10 4 2 10 94502 YyyybybyxbyXbZxK 0:y,8:b 264
    11 2 4 0 63702 YyybyxZybKX 5:b 142
    12 2 3 0 43072 XbxKbxyybZyyY 3:b 243
    13 2 3 0 73064 XKxyxxyZyyY 0:x,6:b 340
    14 2 0 0 27056 XyyxxxKyyYyZ 0:x,1:yyxxx,11:b 350
    15 2 3 0 52704 yYyxyyKyyxxZxXx 9:b 560
    16 2 4 0 52704 yYyxyyKyyxxZxXxx 9:b 660

Here is a finite verification of the templates, also implemented by finite() in the companion script. Start with M empty. For each B position t, M records used scores at least t, subtracting t. If S is the incident A set listed in §2, require S disjoint from M and 0 in their union. Replace M by that union with 0 removed and each remaining element decreased by 1. For every seed this gives M={0,…,a−1} at the end; all A ranks other than the formal rank are in range, and no vertex has two labels. Each of the 38 listed insertions returns the same M at its insertion point, so repetition preserves the result.

For h>0 put k equal to the zero-based position of K. Check (i<h) iff (i+t<h+k) on each incidence. For an insertion at j≤k, every A label in the strict prefix before j and in the inserted word is <h. For j>k all labels in the suffix starting at j and in the inserted word are ≥h. These checks suffice: in the first case k moves with the suffix and all inserted incidences are strictly below the threshold; in the second case k is fixed and the later scores only increase. Thus the cut works after all repetitions, giving each further child a new rank and exactly one new score as in §1.

## 4. Exact coverage

After §2 one has y≥d+2 and either b=1 or b≥4. In the list below use single-letter loops to supply the remaining deficits after any indicated multiletter loops. This is an unbounded coverage argument, not extrapolation from sample widths.

* d=1: row 1 when x=1, row 2 otherwise.
* d≥2 and b=1: row 4.
* Now d≥2, y≥4, b≥4. If x≥y+1 take row 7; use floor((y−2)/2) copies of yyxx, and one ybx if y is odd. This uses y+1 copies of x in total; x and b can be increased singly.
* Thus x≤y. If d=2, even x with y≥4+x/2 uses row 3, odd x with y≥5+(x−1)/2 uses row 9. Supply all extra x by xxy. Otherwise y≤7 and the exact remaining (x,y) pairs are:
  - (1,4),(2,4): rows 11,12 respectively;
  - (3,4),(4,4): row 13;
  - (3,5),(4,5),(5,5),(7,7): row 14, using yyxxx once only for (7,7);
  - (5,6),(6,6): rows 15,16 respectively.
* Finally d≥3, y≥5. For x≥3 take row 8 for odd x, row 5 for even x. Add xxyy until x is attained; the y multiplicity is then x≤y. For x=1 use row 9. For x=2 use row 6 when d=3, otherwise row 10, where y≥6.

In each case q=0 or 2≤q≤min(d,y)+2. Thus §2 applies, proving the claim.

## Replay

Run python3 bermond_full_04_virtual.py without disabling assertions. The sixteen rows and 38 cycles with their cut conditions are finite proof checks. As a separate regression, the program constructs 21,090 rows covering every branch and tests both rank intervals and all 1,952,651 edges.
