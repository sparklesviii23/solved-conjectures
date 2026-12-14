# Two junctions facing one another

This is a sufficient construction of an α-labeling of a lobster with **arbitrary positive widths at arbitrarily many heads** and many direct leaves on one side. It is not an unrestricted result. The two active junctions act in opposite directions; a special arrow in a permutation determines which of them receives all the requests. Only the analytic argument proves the statement. The Python replay is separate.

## 1. Statement

Use the notation and two-color convention of 04_apron §§1–2. Thus the spine is
\(X_1,Z_1,\ldots,Z_{k-1},X_k\), \(k\ge3\), and every site may have any numbers of direct leaves and true heads with positive numbers of child leaves. Write \(T\) for the total number of children of X-heads, \(G\) for the number of Z-heads, \(C_i\) for the number of children of Z-heads at \(Z_i\), \(z_i\) for direct leaves at \(Z_i\). The B vertices are all the Z sites, their head-children, and the X sites' attached heads and direct leaves; write \(B\) also for their number. All other vertices have color A.

Choose consecutive junctions \(Z_j,Z_{j+1}\), each with at least one genuine head. Reverse the spine if needed so \(C=C_j\ge D=C_{j+1}\ge1\). The \(m\) off-spine neighbors of \(X_{j+1}\) have child counts \(w_1,\ldots,w_m\), zero on direct leaves. Set
\[
 b=C+D+m+1,\qquad f=\gcd(b,w_1,\ldots,w_m).
\]
In particular \(f=b\) when \(m=0\). Give the Z blocks signs + through j and − thereafter. Use any of the ordinary B orders in 04_apron §2. Write \(R=R_j\), so \(R_{j+1}=R+b\). Define
\[
 A_0=\sum_{\text{all nonlocal X-heads of B rank }P}
     (\text{child count})(P-R)\pmod b.
\]
Nonlocal means not at \(X_{j+1}\). The changes below do not change any of these ranks. Take \(A_0\) in \(0,\ldots,b-1\).

**Theorem.** Suppose \(z_i\ge (B-1)(G+3T+2)\) for every i. Either test below suffices:
1. \(f\mid A_0\).
2. \(\gcd(C,D,b)\mid A_0\), and for every prime power \(p^e\Vert b\) all the local widths are divisible by \(p^{\min(e,\nu_p(A_0)+1)}\). Here test 2 need be used only for \(A_0\ne0\).

In particular:

* Any \(A_0=0\), or any \(f=1\), is covered without more arithmetic. This includes arbitrary widths and extra direct leaves at the two active Z sites and the middle X, with no true heads at other X sites.
* If \(b\) is prime there is no restriction. More generally for prime-power \(b\) it suffices that \(\gcd(C,D,f)\) divides \(A_0\). In fact if \(f\nmid A_0\), the valuation of \(A_0\) is smaller than that of f, so the latter assertion is test 2.
* If the local X has only direct leaves or no off-spine neighbors then \(\gcd(C,D,b)\mid A_0\) suffices for **every** b. It is automatic if \(m=0\).

There is no lower bound on direct leaves at X. As before only the amounts actually used on Z are needed, with arbitrary extras. In particular if no other Z has true heads then only the two active Z junctions need a supply.

## 2. Two facing gaps and the central scores

All the B ranks strictly between \(R\) and \(R+b\) can be permuted freely for the following rule. Split the offsets \(1,\ldots,b-1\) into sets \(U,V,F\) of sizes \(C,D,m\) for the left Z-head children, right Z-head children, and local X neighbors, respectively. Write \(v_i\) for the local offset of neighbor i. The total request displacement is
\[
 S=A_0+\sum_i v_iw_i\pmod b .
\]
There is one actual request per X-head child, displacement \(a=P-R\) on the left, \(b-a\) on the right, where P is its parent's actual rank. Neither is zero, since those two ranks are Z sites. Every gap except the active two is ordinary as in 04_apron §3, the next Z in the indicated direction providing its donor. The two active gaps use **each other** as donors, at oriented distance b. Use the first \(g_i b\) slots in both as in the start of 04_exclusion §3 (here \(g_i\) is the number of heads at \(Z_i\)). The initial pending sets are U in the forward direction and \(-V\) in the backward direction, since the latter uses actual distances \(b-v\). All set arithmetic from now on is modulo b, except for actual ranks.

Allow left and right intermediate pending sets L and \(-N\) of sizes C and D, respectively. Use all requests on **one** side. On the left perform legal exclusion moves of increments a from U to L, leaving \(N=V\); or on the right use increments \(b-a\) from \(-V\) to \(-N\), leaving \(L=U\). Equivalently the right moves use increments a from V to N in left-residue coordinates. The single-replacement or zero-sum criterion in 04_exclusion §1 is sufficient, with actual slots as in §3 of that note. Intermediate sets are allowed to contain zero. A step congruent to zero uses the full positive or negative multiple-of-b packet, not deletion of the request.

Now choose \(0\le d,g<b\) such that
\[
               (L-d)\ \dot\cup\ (N+g) = U\ \dot\cup\ V.
\]
Advance the left wave by d rows, giving each row \(i=0,\ldots,d-1\) a donor if \(i\in L\) and a native leaf otherwise. Similarly advance the right wave g rows with oriented set \(-N\). Thus the pending sets in the respective directions are \(L-d\) and \(-N-g\): advancing over an occupied residue carries its target to the following round. Neither set now contains zero.

To check the join explicitly, let x be the actual A rank of \(X_{j+1}\). The left wave has filled its interval strictly below \(x+R\), and its remaining marks are \(x+R+(L-d)\), using representatives 1 through \(b-1\). The right wave has filled its interval strictly above \(x+R+b\), and its remaining marks are \(x+R+(N+g)\). Indeed a right-oriented distance u gives actual score \(x+R+b-u\). The middle X fills the two boundaries \(x+R,x+R+b\) by its spine edges and the remaining scores \(x+R+F\) by its off-spine edges. Together the two gaps and the middle X therefore fill precisely the interval from the score at \(X_j Z_j\) to the score at \(Z_{j+1} X_{j+2}\), inclusive. The neighboring ordinary gaps, and B blocks of all other X sites, fit exactly as before. Each partial advance costs at most \(b-1\) slots; each request costs at most \(3(B-1)\) slots, and ordinary rows at most \((B-1)G\) overall. Prefix any unused native leaves to the relevant gap in its own oriented order. This proves the claimed budget.

## 3. Weighted sum test

Assume \(f\mid A_0\). Consider the b coefficients
\[
 w_1,\ldots,w_m,\quad w_*=-\sum_i w_i,\quad 0^{C+D}.
\]
Apply the cyclic distinct-residue criterion of Grynkiewicz, Philipp and Ponomarenko, [Arithmetic-Progression-Weighted Subsequence Sums, §4, (4.2)–(4.3)](https://arxiv.org/pdf/1102.5351#page=18), with target \(-A_0\). A zero coefficient can be taken first, so the ordinary condition is exactly \(f\mid A_0\). If the exceptional structure occurs, all but two coefficients equal some a and the other two are \(a\pm u\) with u invertible. Since at least two coefficients vanish and \(b\ge3\), necessarily \(a=0\) (otherwise \(2u=0\)). The exception then affects only the target zero.

Except for that last case, choose a permuted assignment of residues giving the target and translate all residues together to put \(w_*\) at 0. The sum is unchanged. Use the positions of the \(w_i\) as F; assign the remaining C+D nonzero residues to U and V. Thus \(S=0\); take \(d=g=0\). If any individual request has nonzero increment a modulo b, pick any available residue r, put it in U and exclude \(r+a\) from U. There is room since \(D\ge1\). This breaks the period of that increment so the zero-sum case of 04_exclusion §1 works on the left. If none has nonzero increment, use just the multiple-of-b packets.

For the exception \(A_0=0\) and two coefficients \(u,-u\), put the local coefficients and \(w_*\) in the interval \([0,C+m-1]\), the positions of \(u\) and \(-u\) differing by the least absolute representative of \(-D/u\). This is feasible. The interval has \(C+m\) places and \(m\ge1\), \(C\ge D\). Thus \(2(C+m-1)\ge b-1\) except possibly when \(C=D,m=1\), where \(b=2(D+1)\). In this even case the forbidden midpoint \(D+1\) is not \(-D/u\), since multiplication by any unit fixes the midpoint. Take V to be the next D places, \(C+m,\ldots,b-2\), and put everything else in U, including \(b-1\). Translate to put \(w_*\) at zero. Then \(S=-D\), \(d=0,\ g=1\); \(V+1\) takes the first position of V out and adds the following point of U. Send this latter point to the former by the left-side single-replacement rule. This completes test 1.

## 4. Hall's difference theorem and one exceptional arrow

Suppose \(A_0\ne0,\ \gcd(C,D,b)\mid A_0\). Take \(d,g\) with \(Cd-Dg=A_0\bmod b\). By Hall's theorem on differences of bijections of a finite abelian group there is a permutation of the b residues whose increments have the tagged list
\[
            (-d)^C,\quad (+g)^D,\quad 0^m,\quad A_0 .
\]
The size is b and sum zero, as required [M. Hall Jr., A combinatorial problem on abelian groups, Proc. Amer. Math. Soc. 3 (1952), 584–587; see also the statement in the introduction here](https://arxiv.org/pdf/2605.16478). Repeated increments still have separate occurrences. Translate domain and image together so the exceptional arrow of increment \(A_0\) goes from \(x=-A_0\) to 0. Write L,N,F for the respective origins of the first three groups of arrows. Hence
\[
 (L-d)\dot\cup(N+g)\dot\cup F=\{1,\ldots,b-1\}.
\]
As \(x\ne0\), zero belongs to L or N but not F. In that one set replace 0 by x to obtain the initial U,V; the other remains unchanged. Now \(U,V,F\) partition all nonzero residues.

Assign the local neighbors to F in any order with positions \(v_i\), and let \(K=\sum_i w_i v_i\). The test 2 hypothesis gives
\[
                    \gcd(A_0-K,b)=\gcd(A_0,b):
\]
on a prime power where \(A_0\) vanishes, so does K; on every other one K is divisible by a strictly higher power of the prime. Thus some unit \(\lambda\) satisfies \(\lambda(A_0-K)=A_0\bmod b\), by dividing by the common prime-power factors and using the Chinese remainder theorem. Scale all residue sets, d and g by \(\lambda\), taking ordinary representatives for ranks. The nonlocal sum remains \(A_0\), the local one becomes \(\lambda K\), and the target change on the one modified side is \(\lambda A_0=A_0+\lambda K=S\). The single-replacement rule at that side restores the scaled L,N, so §2 applies. In particular this works with no fixed points when \(m=0\). More generally any assignment with the same gcd identity suffices.

## 5. Replay

Run python3 bermond_full_04_faces.py with assertions enabled. The script uses only standard Python. It builds actual trees, permutes ranks as above and reconstructs the complete sets of vertex labels and edge differences independently. Tests include full signed requests, mirrored right moves, composite orders with equal tagged increments, and arbitrary extra direct leaves. For some profiles outside the two stated tests it also tries the unit-step option \(v_i=\pm i g\) with \(A_0+\sum v_iw_i=-Dg\) and V a consecutive D-block followed by a free point in that cyclic order. These are explicitly marked unit and are not necessary to the theorem.

    Counter({'zero': 872, 'sum': 725, 'exception': 507, 'right': 282, 'left': 59, 'unit': 9}) 740429

There are 2,454 constructed trees with 740,429 checked edges, not a bound on the size or number of the trees in the result.
