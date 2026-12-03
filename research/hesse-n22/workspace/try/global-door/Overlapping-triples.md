# A strict margin for seven qutrit contact rays

Assume equal-trace isotropic costs in dimension three. If a Parseval subframe has at most seven rays, the visibility is at least 0.7934; at most eight rays gives 0.7804 by this particular estimate. For eight rays the sharp general isotropic theorem gives the stronger t₃. These estimates illustrate explicitly how overlapping subsets constrain each other.

Pad to n labels with zero weights. Put u equal to the trial visibility, S²=3(1+2u), C=(S²−3)²/4. Write b_ij=1−tr(P_i P_j), h=c_i+c_j, p=Σc_i², q=Σc_i³. Suppose all triple polar certificates fail. The determinant gate from Complementary-subsets.md first forces every triple determinant below D (0.4161 at n=7, 0.3911 at n=8). Projecting the third ray onto the perpendicular line gives Σ_k c_k det G_ijk=b_ij, including zero for repeated indices. Thus b_ij≤D(3−h). The second elementary symmetric function e of a triple Gram equals the sum of its three b values.

Use sums over unordered distinct triples weighted by the product of their c's. Cauchy–Binet gives Σ det G=1 in this convention. The trace-root identity gives the necessary strict failure inequality 4S²<Σ(C−e)². The right side is bounded as follows. Write w_ij=c_i c_j b_ij. Tightness gives Σ_{j} c_j b_ij=2, implying Σw_ij=3 and Σh w_ij=2p. Direct expansion and collection of pairs sharing a vertex gives

    Σ 1=(27−9p+2q)/6,  Σ e=9−2p,
    Σ e²=12+Σ_{i<j} (3−2h)c_i c_j b_ij².

With m=3/n the last sum is at most D times Σw_ij[(3−2h)(3−h)+(h−2m)²]. Indeed if 3−2h≥0 use the pair bound. Otherwise the bracket is positive for all real h by the discriminant check. Using h²≤2(c_i²+c_j²) gives Σh² w_ij≤4q. Therefore the full right side is at most

    C²(27−9p+2q)/6−2C(9−2p)+12
    +D[27+12m²−(18+8m)p+12q].

Taylor expansion yields q≤3m²+(1+2m)(p−3m), and p≥3m. The checker verifies the upper expression decreases along this last affine bound in p; at p=3m its strict gap below 4S² is rational and positive. This contradicts failure.
