# Exact calibration

## Tetrahedral landmarks

Let $P_i$ be the qubit ray projectors of a tetrahedron and use effects $P_i/2$. For dimension $d=3$ or $4$ with $\ell=d-2$ flag lines, define

```text
x = 1/sqrt(3), h = sqrt(1-x²)
k = 2(d-1) - ell(1-x), L = 2k - 2 ell h²
q = (L-sqrt(L²-4k²x²))/(2k²), p = ell q
g = (1-x+h/sqrt(1-2p))/2
H(z) = 1-(1-x)z+h sqrt(1-2z), T = H(p)+2pg
```

The quadratic gives $h^2(1-2p)=(1-kq)^2$. The verified positive signs imply $H(p)=2(1-(d-1)q)$. The threshold is $1-dq$.

### Compression bound

For two columns associated with distinct tetrahedral rays, choose phases so the overlap is $x$, and write the rays in their orthonormal sum and difference basis as $\sqrt{(1+x)/2}\,e_+\pm\sqrt{(1-x)/2}\,e_-$. Compress both column projectors to the qubit block and denote their mean leakage by $z$. Their compressed matrices are positive and sum to at most the identity. Averaging the relaxed feasible set by ray swap and conjugation gives equal diagonals $a,c$ and opposite real off-diagonals $\pm t$. We have $a,c\le1/2$, $a+c=1-z$, and $|t|\le\sqrt{ac}$. The total ray score is at most $(1+x)a+(1-x)c+2h\sqrt{ac}$.

The unconstrained optimum under $a+c=1-z$ has $a=(1-z)(1+x)/2$. For $z$ near $p$ this exceeds $1/2$ and the best feasible value uses $a=1/2$, giving $H(z)$. The relaxed optimal value is concave in $z$ by the convex matrix constraints and affine trace slice. Its tangent at $p$ has slope $-2g$, so adding the leakage term $2gz$ gives the global bound $T$.

For each qubit block, take witnesses $P_i+gF$ on its useful labels, where $F$ projects onto its orthogonal complement. One useful column scores at most $1$. Two columns on a repeated label score at most $1+g$. For three useful columns, include their labels in a tetrahedral triple with mean Bloch vector $s$. The matrix $Y=((1+2\sqrt2/3)I+s\cdot\sigma)/2$ dominates the three ray projectors, since each Bloch vector is at distance $2\sqrt2/3$ from $s$. It also obeys $Y\ge gI$. Before the optional scalar shift of the witness, the score is at most $3g+\operatorname{tr}(Y-gI)=1+2\sqrt2/3+g$, by positivity and the sum bound on the qubit-compressed projectors. Four useful columns have score at most $2+2g$ by taking $Y=I$ in the same argument.

### Orthogonal flags

The one-flag qutrit and two-flag ququart thresholds are $0.79845220447136\ldots$ and $0.78558330492978\ldots$, respectively. These calculations replay the archived `try/Master-ladder.md` proof.

Choose an active flag line $f$ uniformly and label the orthogonal columns $e_+/\sqrt2\pm[\sqrt{1/2-p}\,e_-+\sqrt p\,f]$ by their respective tetrahedral rays. Assign their orthogonal completion $\sqrt{2p}\,e_--\sqrt{1-2p}\,f$ to the active flag label. For $d=4$, append the spare flag, assigning its column to its own label with probability $1-2q$ and the active flag label with probability $2q$. Average over flag signs and the tetrahedral rotation group. Each useful label has trace $1/2$, each flag component $q/2$, and ray score $H(p)/4$. The ray stabilizer forces its diagonal form in the ray and its orthogonal qubit line. Each flag effect has plane block $qI_2$ and mass $q$ on the other flag line when present. These are the moments of the depolarized target at $1-dq$.

With $b=-4/5$, the witness is $W_i=P_i+gF+bI$ on the useful labels and zero on flags. The compression and count bounds give the global ceiling $T+2b$. The displayed simulator attains it and the target score has slope $2(1-1/d)-2\ell g/d>0$.

Merging both sharp flag outputs gives a five-outcome ququart with a rank-two flag. Both flag witnesses are zero, so the upper witness also survives merging. This ququart threshold is $0.78558330492978\ldots$. The benchmark $0.79845220447136\ldots$ belongs to the five-outcome **qutrit**.

### Direct sum of two qubit tetrahedra

For $d=4$, use the same compression bound in both blocks. Witnesses are $P_i+gF$ on all eight labels, with $F$ the complementary qubit block. Pick two distinct rays from each block. In their sum and difference bases, the seed columns are

```text
a+/sqrt(2) ± [sqrt(1/2-p) a- + sqrt(p) b-]
b+/sqrt(2) ± [sqrt(1/2-p) b- - sqrt(p) a-]
```

The bracketed vectors are orthogonal with squared norm $1/2$, so the columns are orthonormal. Independently twirl the tetrahedral rotations in both blocks and average over the sign of one block. Each useful label has trace $1/2$, total leakage $p/2$ uniformly distributed across the other block, and own-ray score $H(p)/4$. The own block is diagonal by the ray stabilizer. Since $p=2q$, the moments match the depolarized direct sum at $1-4q$.

With two columns assigned to each block, the two block scores are at most $T$ each. Counts $1+3$ and $3+1$ have the bound $2+2\sqrt2/3+g$, and counts $0+4$ and $4+0$ have the bound $2+2g$. Both are strictly below $2T$. The target score $1+3v+2g(1-v)$ reaches $2T$ at the simulator and has positive slope. Hence the exact threshold is again $0.78558330492978\ldots$.

## Flagged Hesse

The independently replayed archive verifies all 715 label patterns and the polynomial and isolating interval for the exact threshold. The attaining basis and twirl are in the bundled `Exact-threshold.md` proof.

## Ququart SIC

The exact bracket is **[0.825489, 0.825496]**, of width $7\times10^{-6}$. We use the fiducial in footnote 2 of the paper, which gives about $0.826$. [Cobucci et al., *Maximally non-projective measurements are not always symmetric informationally complete*](https://arxiv.org/html/2508.03652).

Write $D_{xz}=X^xZ^z$ for the Weyl shifts and clocks, where $X|j\rangle=|j+1\bmod4\rangle$ and $Z|j\rangle=i^j|j\rangle$. For the normalized fiducial projector $P$, the effects are $D_{xz}PD_{xz}^*/4$. The Weyl average of any trace-one input is $I/4$, so the effects sum to $I$. The verifier checks the exact overlap square $1/5$ for every nontrivial Weyl displacement by polynomial reduction using $a^2=2$ and $b^4=4b^2+1$ for $a=\sqrt2$ and $b=\phi^{3/2}$.

**Lower endpoint.** The Gaussian-rational Cayley transforms in `sic4-exact.json.gz` are exact projective strategies with rational masses. To obtain the seed of their Weyl twirl, pull each column labeled $a$ back by $D_a^*$, sum its projector with its strategy mass, and divide by $16$. Scale this seed by the fixture's $\lambda$ and subtract it from the target at $0.825489$. That residual has trace $(1-\lambda)/4$. We bound the Frobenius norm of its traceless part with entrywise rational intervals. The same bound holds for other labels by Weyl covariance. The fifteen nonidentity tensor Pauli terms are traceless Hermitian unitaries of Frobenius norm $2$. Measure one of these terms uniformly and classically assign its signs to labels. The exact test guarantees nonnegative postprocessing probabilities, since each Pauli coefficient times $15$ is bounded by the identity coefficient. This realizes the residual at total mixture mass $1-\lambda$.

**Upper endpoint.** One Gaussian-rational matrix $Y$ defines all witnesses $W_a=D_aYD_a^*$. Weyl translation reduces the 3876 label multisets to 252 patterns. For each pattern the verifier checks exact rational inequalities $M+s_a I\succeq W_a$ and confirms that $\operatorname{tr}M+\sum r_as_a$ is within the common ceiling. The labeled projectors have respective traces $r_a$ and sum to $I$, so the ceiling bounds every basis. Weyl conjugation covers each translated pattern. The target score has positive slope $4\operatorname{tr}(YP)-\operatorname{tr}Y$ and strictly exceeds the ceiling at $0.825496$. All interval checks are outward rational enclosures of the fiducial.

`sic4-numerical.jsonl` records the numerical search for strategies and witness. The verifier uses the saved rational and interval certificate and requires only the standard library.
