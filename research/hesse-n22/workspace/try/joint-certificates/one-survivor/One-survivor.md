# Exactly one of the 165 qutrit multisets can pass at the Hesse threshold

There exists a single physical qutrit tuple with nine positive, linearly independent rational rank-one effects that satisfies **164 of the 165 strict dual certificates** at the exact Hesse visibility. Its only passing label multiset is $(0,1,2)$. Relabeling makes any prescribed multiset of three distinct labels the lone survivor. Consequently for each of the 84 distinct-label multisets, the subsystem obtained by omitting it is feasible even if every other multiset and the full physical-contact constraints are imposed. This is a restriction on how a proof by incompatibility can work. The tuple itself passes the projective test.

## Construction

Use a three-by-nine matrix of orthonormal rows. Begin with $[I_3,0]$. For $k=0,\ldots,5$, multiply on the right by a rational Householder reflector $I-2vv^*/(v^*v)$. Its $3+k$ coordinate is $50000000$, its three leading coordinates have real parts near $100000$ and small imaginary parts, and its other coordinates vanish. The verifier specifies every entry as an integer. Each additional column is small and points almost along $u=(1,1,1)/\sqrt3$. The first three columns remain close to the three coordinate axes.

For the nine resulting columns $x_i$ let $E_i=x_ix_i^*$ and $P_i=E_i/\operatorname{tr} E_i$. Row orthonormality gives $\sum E_i=I_3$ exactly. Each trace is strictly positive. The determinant of the Hermitian coordinates of the nine normalized $P_i$ has residue 567 modulo 1009, so they are independent and span all Hermitian matrices. In particular the tuple has no common proper invariant subspace. Put $A_i=I-P_i$. All nine costs have rank two, have trace two and annihilate their effects.

For three reported labels, passing means that the total assigned projector fidelity is at least $1+2v$. The projectors have four limiting types, namely the three coordinate rays and the flat ray $u$. For up to two different types, use the sum of their limiting projectors as a majorant before padding. For two different coordinate rays and the flat ray use a permutation of the following matrix, where the last coordinate is the omitted coordinate ray:
$$
 Z_0=\frac1{100000}
 \begin{pmatrix}
 105839&10975&15861\\10975&105839&15861\\15861&15861&45527
 \end{pmatrix}.
$$
Add $I/1000$ to each proposed majorant. For all 164 multisets other than $(0,1,2)$ the checker tests strict positive definiteness of $Z-P_i$ against the *actual rational rays* in that multiset. Thus even the unrestricted three-slot discrimination cost has total fidelity less than $\operatorname{tr} Z$. The largest trace is $51501/20000=2.57505<1+2(0.79)$. In the original failure certificates take $Y=I-Z$ and all three scalar multipliers zero. These 164 certificates hold simultaneously already at $0.79$ and continue to hold at Hesse.

For the omitted multiset, assigning coordinate column $e_j$ to label $j$ gives fidelity greater than $1+2(0.999)$. Hence it passes at Hesse. All three comparisons with the benchmark use its isolating cubic in the verifier. No unitarity or score is inferred from proximity to a limiting tuple.

Run `python3 -IS verify.py` in this directory. [Standalone arithmetic](verify.py)

The same single-survivor statement holds for genuinely anisotropic costs with unequal traces. Independently replace $A_i$ by $A_i+D_i$ with $D_i$ Hermitian supported on $P_i^\perp$ and $\|D_i\|_{\rm op}\le 1/1000$. All costs remain positive on that complement, and each trace changes by at most $2/1000$. In any multiset the prior dual matrix can be decreased by $I/1000$. The lower bound on strict cost surplus at $v=0.79$ loses at most $(3+2(1-v))/1000$, less than its original margin $0.00495$. On the surviving assignment the actual cost increases by at most a factor $1+1/1000$, since $A_i$ is the complement projector. The coordinate basis still passes at $0.999$. This provides independent open choices of both complementary eigenvalues and their axes on all nine labels.
