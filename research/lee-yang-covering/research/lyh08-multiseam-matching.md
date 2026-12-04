# Lee–Yang: exact resonant multiseam splitting and one-bridge gap amplification (2026-12-03)
Status: finite, constructive, restricted perturbation theorem. Not a resolution of Conjecture 1. No public release or novelty claim. Primary reference: Watanabe, arXiv:2612.02542v1, Lemma 2.13 (negative gradients), §9.2/Theorem 9.13 (matching root), Corollary 11.9 (qualitative weak implies strict), Lemma B.4 (size-independent weak-link estimate). The single-site weak-coupling matching-polynomial mechanism in §9 is prior; the calculation here assigns arbitrary already-interacting resonant blocks and compares port masses for a cover and its base.

## Arbitrary finite cell topology

Let A index N finite connected ferromagnetic Ising graphs X_i with all internal couplings positive, all having first uniform field zero T. Put F_i(y)=Z_i(iy), D_i=−(d/dt)F_i(t·1) evaluated at T, and p_iu=−∂_uF_i(T·1)/D_i. These are positive probabilities on the vertices of each block (Lemma 2.13). Between cells insert finitely many bonds e from port u_e in i to v_e in j, with tanh J_e=ε κ_e, κ_e>0. Ports may repeat, including repeats across parallel seams. Define w_ij=Σ_{e:i↔j} κ_e p_{i,u_e}p_{j,v_e}. For connected A on ≥2 vertices, the first zero of the result is
t(ε)=T−ρ(A,w)√ε+O(ε),
where ρ is the largest root of μ(x)=Σ_{M matching in A}(−1)^|M| x^{N−2|M|}∏_{ij∈M}w_ij. Coupling changes O(ε) to finitely many internal edges, including new internal seam channels, leave the displayed leading coefficient unchanged.

Proof: divide the glued partition function by ∏cosh J_e, then expand ∏(1+εκ_e σ_u σ_v). Write s=√ε and insert t=T−sx. The partition function of an untouched cell is D_i sx+O(s²), uniformly for bounded complex x. Each touched cell is bounded analytically; a singly touched cell at s=0 inserts σ_u and contributes iD_i p_iu. If q bonds touch b distinct cells, the term starts at power ≥2q+N−b in s, which equals N only if b=2q, i.e. a cell matching. An internal seam touches only one cell and therefore never contributes to this order. The coefficient of s^N is (∏D_i)μ(x) and the quotient by s^N extends analytically at 0. For a fixed finite topology, the original zero at T has multiplicity N, so a fixed isolating complex disk contains exactly N perturbed zeros; a scaled Rouché contour with |x| larger than all roots of μ already captures all N. Uniform convergence on the earlier compact zero-free interval precludes stray first zeros. Ferromagnetic circle theorem locates uniform-field zeros on the real t axis, and the top matching root is simple (Theorem 9.13). Analytic implicit continuation at x=ρ then gives the claimed O(ε) remainder.

## Same-sheet strictification and amplification with a single base bridge

Take arbitrary connected finite m-sheet H→G with m≥2. Write T_H−T_G=Δ, n=|V(G)|; the masses p^G and p^H are evaluated separately, at their own first zeros. Put P_a=Σ_{x over a}p^H_x. Both (P_a) and p^G sum to 1. Make two copies of G with one new bridge connecting corresponding vertices a. Lift by two copies of H, joined by an arbitrary bijection π between the two fibers at a. Projection is a connected m-sheet covering and simple graphs stay simple. At common bridge strength tanh J=ε, the two distinct two-cell splitting formulas give

Δ_new=Δ+[p^G_a−sqrt(Σ_{x over a}p^H_x p^H_{π(x)})]√ε+O(ε).

Choose π minimizing the dot product (reverse the order of the masses); its value is at most the permutation average P_a²/m. Choose a maximizing p^G_a−P_a/√m. Because their sum is 1−1/√m, this gives a coefficient ≥(1−1/√m)/n. Thus every equality witness gives an explicitly wired genuine strict reversal, and a hypothetical reversal can be strictly amplified at the same sheet number. Unlike a universal lower bound on edge coupling, ε_small and remainders can depend on the input cover. Corollary 11.9 already implies equality can be converted in principle; distinguish the explicit weak bridge, optimized permutation and quantitative gain from the known consequence.

Alternative: connect every ordered port pair a (left), b (right) by one new equally weak base bond. Base effective weight is exactly Σ p^G_a p^G_b=1. For each pair choose independently the reverse ordering of the two H port masses; its lifted dot ≤P_aP_b/m, hence total cover weight ≤1/m and coefficient ≥1−1/√m. Costs n² added base bonds. Original graph remains simple if it was simple, since links go between previously disjoint copies. Still no implication that a good cover develops a violation. Upon iteration the derivative normalization, number of bonds, constants and admissible ε depend on the new graph; no argument gives a divergent sum of gains.

## A uniform obstruction to an unbounded square-root gain

At bounded seam strength/incidence per cell, growing the number of copies alone does not remove a fixed underlying inversion. Let all physical blocks equal H, at most d seam incidences per block, max κ_e≤K. For all N and all wirings, first zero ≥ T_H−C_H,d,K √ε, for all sufficiently small ε. Indeed the tensor-product single-block complex measure on any t<T_H has total variation ratio Z_H(0)/F_H(t1). Its worst value on [0,T_H−δ] is asymptotic to Z_H(0)/(D_H δ) as δ↓0, by positivity, compactness and transversality at T_H. A weak link after cosh normalization has sup-norm at most Kε. Lemma B.4 makes the product nonzero on this interval if 6d²Kε sup_t (Z_H(0)/F_H(t1))²<1, uniformly in N. Any fixed C>sqrt(6K)dZ_H(0)/D_H works. Independent leading-coefficient check: for B=max_i Σ_j w_ij, one has ρ≤2√B. On the weighted rooted path tree, the weighted adjacency is S+S* where S sends each parent to its children with coefficients sqrt(w); distinct parents have disjoint child supports and ||S||²≤B. Use the path-tree characterization of ρ. These statements do not compare arbitrary finite nonweak seams.

## Exact leading-polynomial replay

Four disjoint dimers, internal equal/unequal spin weights 5/3 respectively (5 and 3 as integer weights); zero tan T=2. Replace tan t by 2−5sx, which agrees with t=T−sx up to O(s²). Unnormalized spin factors 1+iσ tan(t) differ from actual field exponentials by common nonzero (cos t)^−1 per spin; normalized dimer D=80 and endpoint p=1/2. Seam endpoints indexed 0 through 7 in consecutive pairs, with (u,v,κ)=(0,2,1),(3,4,2),(5,6,3),(7,1,4),(0,2,5),(1,4,6). Expanding 256 spin states in exact Gaussian integers modulo s^5 gives lower coefficients zero and coefficient s^4 equal to 80^4 (x^4−21x²/4+26/16). Thus coefficients for x=0,1,2,3,4 are 66560000, −107520000, −138240000, 1448960000, 7111680000. These five samples suffice by degree ≤4. Work is analytic; numerical experiments do not establish the theorem. JavaScript integer replay below:

function exact(x){
 const z=Array(5).fill(0n);
 for(let m=0;m<256;m++){
 const a=Array.from({length:8},(_,j)=>(m>>j&1)?1n:-1n);
 let wt=1n;for(let j=0;j<4;j++)wt*=a[2*j]===a[2*j+1]?5n:3n;
 let p=Array.from({length:5},()=>[0n,0n]);p[0][0]=wt;
 let times=(fac)=>{let r=Array.from({length:5},()=>[0n,0n]);for(let i=0;i<5;i++)for(let j=0;j<fac.length&&i+j<5;j++){const [u,v]=p[i],[w,y]=fac[j];r[i+j][0]+=u*w-v*y;r[i+j][1]+=u*y+v*w;}p=r;};
 for(let j=0;j<8;j++)times([[1n,2n*a[j]],[0n,-5n*BigInt(x)*a[j]]]);
 for(const [j,l,k] of [[0,2,1],[3,4,2],[5,6,3],[7,1,4],[0,2,5],[1,4,6]])times([[1n,0n],[0n,0n],[BigInt(k)*a[j]*a[l],0n]]);
 for(let j=0;j<5;j++)z[j]+=p[j][0];
 }
 const X=BigInt(x);const predicted=80n**4n*(16n*X**4n-84n*X**2n+26n)/16n;
 if(z.slice(0,4).some(v=>v!==0n)||z[4]!==predicted)throw Error('replay failed');
 return String(z[4]);}
for(let x=0;x<=4;x++) console.log(x,exact(x));
