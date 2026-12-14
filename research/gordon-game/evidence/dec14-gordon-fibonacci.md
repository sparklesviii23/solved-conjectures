# Gordon game: arbitrary fixed color–destination reserves fail by the second round

This is a strategy obstruction, NOT a winner theorem. Python 3.10+ replay: `python3 dec14-gordon-fibonacci.py` with assertions on, standard library only. All deductions for arbitrary primes use symbolic integer identities or exact finite algebraic certificates, not extrapolation.

## 1. What is excluded

Use negative coordinates: at current position s, let D be the unused nonzero increments, Y the negatives of all unvisited positions, P=s−Y the current unoccupied offsets. Move d∈D∩P spends d and lands at s−d; a reply e spends e and lands at s−d−e. At a White turn allow Black to choose **any** bijection π:D→P, not necessarily linear, before White reveals d. Black asks only that for every White choice d there be some distinct e∈D with

    {π(d),π(e)}={d,d+e}.                                         (1)

Then exactly those two matched color–position pairs are removed. The pairing need not persist even one more round: a new one from scratch is permissible. This constraint is stronger than just being a legal reply but considerably looser than prescribing local cross-replies.

**Theorem.** Let p≥11 be prime. Normalize White's first move to 1. Whatever legal reply r Black makes (r∉{0,1,−1}), at the next White turn no such π exists. At p=7 precisely r=2,3 permit a reserve. Thus the class cannot supply an Isbell proof. This says nothing against unrestricted, possibly highly adaptive responses.

The two sets in the theorem are

    D=F_p\{0,1,r},      P=F_p\{0,−r,−1−r}.

## 2. Fibonacci cover

Draw the arrows i→π(i) on D∪P. Apart from fixed points, they are paths from D\P to P\D and cycles. At every nonfixed internal vertex d of a path or cycle, (1) forces e=π⁻¹(d), π(d)=d+e. So all such strings satisfy the Fibonacci rule. If instead π(d)=d, we need e with π(e)=d+e. This e must be a source. Indeed e cannot be fixed, and if it were internal then its predecessor would have to be d, conflicting with π(d)=d. Distinct fixed vertices use distinct sources. Prepend each fixed d to its assigned source e; the next vertex e+d now obeys the Fibonacci rule. Thus we obtain a disjoint path/cycle cover, every label used once; an original source may be the second vertex of a path, but only when its first vertex is a fixed point. Conversely such covers with fixed prepends give precisely (1) by undoing the prepends. Two-vertex paths have no internal equation.

For a path terminating at a sink L let C be its penultimate vertex and put c=C+L. If its initial ordered pair is (x,y), the Fibonacci map R(x,y)=(y,x+y) iterates through all ordered pairs and then to (c,c+L). For n=1,2,3,5,6,7 the replay gives and symbolically verifies homogeneous integer polynomials H_n with

    H_n(R(x,y))−H_n(x,y)=k_n x^n,    k_n=1,1,2,22,4,638 respectively.

Here H_1=y, H_2=x(y−x), H_3=−3x³+3xy²−y³. Sum over the entire cover. Cycles telescope; each path summand H_n(start)−H_n(c,c+L) equals minus k_n times the sum of nth powers of that path's vertices. Since n<p−1, the nonzero field elements have total nth power zero. Hence

    Σ_paths [H_n(start)−H_n(c,c+L)]=k_n Σ_{j∈F_p*\(D∪P)}j^n.       (2)

No division by k_n is used. A further invariant Q(x,y)=y²−xy−x² obeys Q(R)=−Q. Thus the two ends of each path have equal Q up to a sign.

## 3. One shared missing label

For r=−2 or −1/2 exactly one source and one sink remain. Write u=−r, sink L, omitted nonzero label j. Use (u,a) for ordinary start or (a,u) with a fixed prepend; (2) gives c=y−L−j from n=1.

* r=−2: (u,L,j)=(2,−2,1). For ordinary start, n=2,3 require 4a=3 and 5a²+5a−9=0. Substitution forces 39=0. For fixed prepend the equations are a²−2a−5=a³−4a−21=0. Reduction gives 5a=11, then 114=0.
* r=−1/2: (u,L,j)=(1/2,1,−1/2). For ordinary start n=2 gives a=0, impossible. For fixed prepend n=2,3 require 4a²−2a+1=8a³−2a−3=0. The first gives 8a³=−1, so a=−2 and 21=0.

Only primes 13,19 from these cases require the small replay below.

## 4. Two sources

Now r(r−1)(r+1)(2r+1)(r+2)≠0. Let the two starts be A=(−r,a) or (a,−r), B=(−r−1,b) or (b,−r−1). The choices with prepends are encoded by bits 1 and 2 of mask. For sinks 1 and r the terminal pairs are (c,c+1) and (d,d+r), with predecessors C=c−1 and E=d−r. Equation (2), n=1, says d=A_y+B_y−r−1−c, so only the four variables a,b,c,r remain. Write F=π(−r), G=π(−r−1); these equal a,b except that a fixed prepend changes the respective formula to a−r or b−r−1.

There are 4×2×4=32 cases: mask, association of sources to sinks, and two signs for Q. Seven integer polynomial equations per case come from these two signed Q relations and (2) for the other five n. Each case has one product goal (in `gen`), proved zero by the replay. It also checks each factor against this exhaustive list of valid contradictions or triggers:

* r, r−1, r+1, 2r+1, r+2 are nonzero. F,G are distinct in P and C,E lie in D. Any fixed slot lies in D∩P and is distinct from F,G,C,E. Thus the corresponding differences cannot vanish.
* Q0=c+r=0 implies C=−r−1 and hence G=1. In each case using Q0, imposing these two extra equations forces C=0 by a further checked implication.
* Q1=E−F=0 implies F∈D∩P with predecessor −r and successor r; thus F=2r by the Fibonacci rule. In each case using Q1, imposing these two extra equations forces a=0, impossible at a path start.

Those extra eleven tests give 43 polynomial implications in total. A zero product entails at least one zero factor over a field. Any unresolved characteristics are handled by exact direct cover search.

### Certificate mechanics

The script is a proof generator and verifier, requiring no Gröbner library. Each stored polynomial row is known to vanish at every candidate point. New rows are a linear combination of prior rows or multiplication by a variable. The integer pass divides out common factors and may scale the target to cancel leading monomials. It records a multiple of every nonzero integer whose invertibility it used. A target reducing to zero therefore vanishes in all prime characteristics except possibly divisors of that recorded integer. This argument only requires soundness of row operations; no completeness or degree-bound theorem is needed. Two monomial orders allow intersection of their exception sets by gcd. In the remaining composite modulus, the modular pass uses only invertible leading coefficients. A nonunit pivot splits the modulus into two proper factors and restarts the proof separately; coprimality is unnecessary because every prime divisor belongs to at least one factor. The final unresolved moduli are exactly 11,13,19.

For those primes `tiny` directly enumerates every Fibonacci path and cycle by first two labels, adds the possible fixed prepend equal to the second label minus the source, and performs exact disjoint cover search. None exists. For sharpness the same test on p=7 gives precisely r=2,3.

## 5. Contrast at the initial position

At the empty board D=P=F_p*, there are no sources, so every matched reserve is a union of Fibonacci cycles. For p odd such a reserve exists iff 5 is a square modulo p (allow zero). If α²=α+1 then π(d)=αd works. If not, over the quadratic extension the two distinct eigenvalues of R are Frobenius conjugates of common order N not dividing p−1. Every nonzero vector then has period N, so all cycles have length N and cannot partition p−1 labels. The second-round impossibility holds even when the initial obstruction is absent.
