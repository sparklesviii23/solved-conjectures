# Gordon: avoiding the sparse centers

Joint 01 + 03 auxiliary result, based on dec14-gordon-thinning.md, dec14-gordon-cap03.md and dec14-gordon-dyn03.md. This is a strategy for **duration and sign control**, not for the winner of Gordon's game.

Let λ₀ be the unique solution in (1/2,2/3) of
\[
            (2\lambda_0-1)^{3/4}=1-\tfrac32\lambda_0,
 \qquad \lambda_0=0.549322156118\ldots .
\]
The left side increases and the right side decreases, with strict opposite inequalities at the endpoints.

**Theorem.** For each λ<λ₀ and s>0, for all sufficiently large primes p, either designated player B can force at least ⌊λp⌋ legal moves and fewer than sp unmatched sign pairs throughout that interval. There is a constant c=c(λ)>0 such that the number of legal choices at the current turn stays ≥cp throughout; all but fewer than M=M(λ) possible labels maintain a representation count ≥cp as well. In particular one can take the sign-pair count o(p) asymptotically for fixed λ by diagonalization.

Notation: T spent increments including 0, V negatives of visited labels including 0, t=|T|=|V|, D,Y respective complements, F=D∩(−D), S=D∖F. A move from current negative x uses d∈D to y=x−d∈Y. Write
\[
 N_z=|D\cap(z-Y)|,\qquad I_z=|D\cap(Y-z)|.
\]
The first number counts outward moves at z if current, the second possible predecessors in Y from which z can be reached, ignoring whether z itself is available. Every N_z is nonincreasing, changing by at most two per move. Also \(I_z\le N_z+|S|\): reflect every d counted by I_z for which −d remains available. We prove the theorem for \(1/2<\lambda<\lambda_0\), which suffices.

## 1. A bounded exceptional set

Put \(u=1-\lambda_0\). Use the function H of thinning.md. Direct substitution of the defining equation gives \(H_{\lambda_0}(u)=u\): writing \(z=2\lambda_0-1\), it uses \((2/3-\lambda_0)z^{1/4}=2z/3\). Since H is increasing in its parameter, take q>0 sufficiently small that
\[
      a=\lambda+4q<1,\qquad
      H_a(u)+3q<1-\lambda,\qquad q<1/10 .
\]
Get ρ>0 from thinning.md (A) with error q. This choice is independent of the sign target still to be specified. Take an integer M large enough that, for all large p,
\[
  p^M\sum_{j=0}^{\lfloor p/(2qM)\rfloor}\binom pj <\exp(\rho p).
\]
This follows, for example, from the usual binomial sum estimate \(x\log(e/x)\to0\) as \(x=1/(2qM)\to0\). Set \(0<\delta\le q^3\) small enough that \(4\delta<1-2u\).

Here is the prelisted family of early tests, with the one-sided argument explicit. For every M-element set Z of possible centers take the M-regular bipartite graph with left and right copies of G and edge d∼y if d+y∈Z. For every set R of at most p/(2qM) vertices on the left form the right container \(A=G\setminus\Gamma(R)\). Keep all such A of size at most ap. The above bound permits these tests.

At any later time \(t\le\lambda p+O(1)\), suppose M centers have \(N_z\le\delta p\), and use their Z. There are at most Mδp edges from D to Y. Remove from D every vertex having >q²M neighbors in Y; at most δp/q²≤qp are removed. Call the remainder D′. Starting with the entire right side, as long as some d∈D′ has >2qM surviving neighbors record it and erase its surviving neighbors from the right side. At most p/(2qM) vertices are recorded and at most qp/2 labels of Y are erased. With R the recorded set, final right side A, all d∈D′ have at least (1−2q)M neighbors outside A. Therefore
\[
 \frac{|A|}{p}\le 1-(1-2q)\frac{|D'|}{p}
    \le \lambda+3q+o(1)<a.
\]
The list thus includes A, and \(|A\cap Y|/p\ge1-\lambda-q/2-o(1)\). But by (A), on reaching t=up+O(1) all listed A have \(|A\cap Y|/p\le H_a(u)+q<1-\lambda-2q\), and these intersections can only shrink. Earlier than up+O(1), the trivial bound \(N_z\ge p-2t\) suffices. Consequently, after the early strategy succeeds, **in every continuation** through the stated horizon fewer than M centers ever satisfy \(N_z\le\delta p\). The word "ever" is justified by monotonicity.

## 2. Gradual hazard thresholds

The current position might be exceptional. A fixed threshold does not suffice to handle consecutive weak turns because forbidding all the predecessors of the exceptional centers might then remove every option. Instead put
\[
 T_j=\delta/(10M)^j,\qquad 0\le j\le M+2.
\]
These real thresholds with subscripts are not the spent set T. Choose a second-stage sign target \(s_2>0\) much smaller than both s and \(T_{M+2}\), for instance \(s_2<\min(s,T_{M+2})/100\). Choose the first-stage target smaller than \(s_2/200\) in applying (A). This order is legitimate by ρ's independence. Divide at a full round boundary near up; the next W move is safe by the trivial bound.

Before a B reply let j be the number of *previous* B turns in this second stage at which the then-current label x had \(N_x\le\delta p\); call such turns weak. There are fewer than M altogether since every x is distinct. Let J count those weak turns **including** the current turn. At the current turn take
\[
      Z=\{z:N_z\le T_{J+1}p\}.
\]
Allow only destinations
\[
           y\in Y\setminus\bigl(Z+(D\cup\{0\})\bigr). \tag{1}
\]
All sets here are read immediately before B's move. This is a 0–1 multiplier, not a change of the game rules.

Inductively, the current B turn has
\[
                    N_x\ge T_{j+1}p-4 .
\]
This holds at the first turn. After any allowed reply, \(y\notin Z\), so W has at least \(T_{J+1}p-2\) choices at y. Every possible W destination is outside Z as well: reaching z would require \(y\in z+D\) already before B's move. Thus the next B turn has count \(>T_{J+1}p-4\), which is exactly the induction since the next j equals J. In particular the threshold decreases only upon encountering another weak B turn.

Check the supply. On a weak turn the upper bound on the number of forbidden destinations is
\[
       |Z|+\sum_{z\in Z}I_z
       \le M(1+T_{j+2}p+|S|).
\]
The fresh menu before restriction has at least \(N_x-|S|\) candidates. On a nonweak turn it has at least \(\delta p-|S|\), and the same forbidden bound with \(T_{j+1}\le T_1\) applies. In either case, while the sign threshold is respected, at least \(T_{M+1}p/2\) fresh options survive (allowing one transient sign change within a round and taking p sufficiently large). This ensures all required lower bounds, not merely the existence of a single legal choice.

## 3. The second-stage strategy

Use the weighted sign controller of dyn03 §§1–3 with (1), the target \(s_2\) above and the allowed small first-stage initial stock. To verify the fixed modulus assumption, J increases fewer than M times. While J is constant, Z increases monotonically and has size <M, so there are only a bounded number of changes of Z, at most \(O(M^2)\) in total. Between changes the available board and D lose at most two labels each per round. Thus the symmetric difference of the masks over h rounds is at most \(2(M+1)h\), a fixed modulus in normalized time. Finite jumps pose no problem for the controller. The lower fresh mass in §2 is fixed independently of any menu thresholds. The policy may stop at first violation of sign or menu supply; the latter cannot occur before the former by the above induction. No circular assumption of survival through sparse turns is being made.

By the controller, B can ensure the required sign cap. By §2 both players then have a linear number of options at every current label through the horizon. The first phase and phases joined at full rounds cost only bounded rounding error, and their sign targets leave ample slack. Take for example \(c=T_{M+2}/4\). This proves the theorem. It does not show which player makes the final move.
