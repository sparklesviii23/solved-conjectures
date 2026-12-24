# ALGEBRA-58: depth of powers of the m-path ideal of a cycle

Source: S. Bălănescu and M. Cimpoeaş, "Depth and Stanley depth of powers of the path ideal of a cycle graph", arXiv:2303.15032, Conjecture 2.6.

**Setting.** S = K[x_1, …, x_n], K a field, indices mod n. For n > m ≥ 2, the m-path ideal of the n-cycle is

    J = J_{n,m} = ( u_i : i ∈ Z_n ),   u_i = x_i x_{i+1} ⋯ x_{i+m−1}.

Let d = gcd(n, m).

**Conjecture 2.6.** depth(S/J^t) ≥ d − 1 for every t ≥ 1.

**Status: PROVED.** Steps 2–3 can be replaced by the self-contained Theorem A in alt_route.md, which uses only Hochster's theorem; check_report.md gives precise statements of the results cited below. With the paper's Theorem 2.5 (depth(S/J^t) ≤ d − 1 for t ≫ 0) this gives lim_t depth(S/J^t) = d − 1.

## Step 1. J is normal

For a monomial ideal I with generators x^{a_1}, …, x^{a_r}, the integral closure of I^t is spanned by the monomials x^v with

    v ∈ t·conv(a_1, …, a_r) + R^n_{≥0}.

So I is normal (every power integrally closed) iff the following holds: for every integer vector v ≥ 0 and every t, if there are real λ_i ≥ 0 with Σ λ_i = t and Σ λ_i a_i ≤ v, then there are integers with the same properties.

For J, a_i is the indicator vector of the cyclic interval {i, …, i+m−1}. Write the indices as 1, …, n. Set S_0 = 0 and S_k = λ_1 + … + λ_k, so S_n = t. The coverage of position p is

    c_p = Σ_{i = p−m+1}^{p} λ_i (cyclic)
        = S_p − S_{p−m}              if p ≥ m,
        = S_p + t − S_{n−m+p}        if p < m.

The real point λ therefore gives a real solution S of the system

    S_{k−1} − S_k ≤ 0                (k = 1..n),
    S_n − S_0 ≤ t,   S_0 − S_n ≤ −t,
    S_p − S_{p−m} ≤ v_p              (m ≤ p ≤ n),
    S_p − S_{n−m+p} ≤ v_p − t        (1 ≤ p < m).

Every inequality has the form S_a − S_b ≤ (integer). Such a difference-constraint system is feasible iff its constraint graph has no negative cycle. When it is feasible, the shortest-path potentials from an added source give a solution, and those potentials are integers because all weights are integers. (Equivalently: the constraint matrix is the transpose of a network matrix, hence totally unimodular.)

An integer solution S gives integers λ_k = S_k − S_{k−1} ≥ 0 with Σ λ_k = t and coverage ≤ v. Then x^v is divisible by Π u_i^{λ_i} ∈ J^t. So \bar{J^t} = J^t for all t, and J is normal.

## Step 2. The Rees algebra and the associated graded ring are Cohen–Macaulay

Since J is normal, the Rees algebra R(J) = S[Jτ] = K[x_1, …, x_n, u_1τ, …, u_nτ] is integrally closed. It is an affine semigroup ring, so it is a normal affine semigroup ring and is Cohen–Macaulay by Hochster's theorem.

If R(I) is Cohen–Macaulay, then gr_I(S) is Cohen–Macaulay. This is Huneke's result (graded/local setting; we use it for the homogeneous maximal ideal localisation, which does not change depths of graded modules).

## Step 3. Burch's inequality with equality

For an ideal I with gr_I(S) Cohen–Macaulay, Eisenbud–Huneke gives

    depth S/I^t ≥ dim S − ℓ(I)   for all t ≥ 1,

with equality for t ≫ 0. Here ℓ(I) is the analytic spread. (Burch's inequality ℓ(I) ≤ dim S − inf_t depth S/I^t holds in general; for a Cohen–Macaulay associated graded ring it is an equality, and the inf is a lower bound for every t.)

## Step 4. The analytic spread of J is n − d + 1

J is generated in the single degree m. So its fibre cone is the toric ring K[u_1, …, u_n], whose Krull dimension is the rank of the n × n circulant 0/1 matrix A with rows a_i.

The eigenvalues of A are λ_k = Σ_{j=0}^{m−1} ω^{jk}, k = 0..n−1, ω = e^{2πi/n}.
- λ_0 = m ≠ 0.
- For k ≠ 0, λ_k = (ω^{km} − 1)/(ω^k − 1), which is 0 iff n | km, iff (n/d) | k.

There are exactly d − 1 values k ∈ {1, …, n−1} with (n/d) | k. Since A is a circulant, it is diagonalisable over C, and rank A = n − (d − 1). So ℓ(J) = n − d + 1, and dim S − ℓ(J) = d − 1.

## Conclusion

Steps 1–4 give depth(S/J^t) ≥ n − ℓ(J) = d − 1 for all t ≥ 1. This is Conjecture 2.6. Equality holds for t ≫ 0, by Step 3 or by the paper's Theorem 2.5.

## Checks to run

- Step 1: random integer v and t, comparing LP feasibility with integer feasibility (difference constraints).
- Step 4: rank of the circulant for n ≤ 60.
- Depth(S/J^t) for small (n, m, t) in Singular. Earlier runs: n ≤ 12, t ≤ 5 (depth_*.log); all ≥ d − 1.
