# Replay: python3 -I member.py
# Exhaustive check that the multiplicity vector of 1_L^G (L = SL(2,4) < G = SL(2,64), computed by sl64.g)
# is not a nonnegative integer combination of the generators of Conjecture 4.1 (arXiv:2205.13597).
# Coordinates: a (trivial), s (Steinberg), c_1..c_32 (degree 63), b_1..b_31 (degree 65).
# Generators: e_a, e_a+e_s, e_{b_j}, U_k = e_s + sum_j e_{b_j} + sum_{l != k} e_{c_l}, V = sum_l e_{c_l}, W = V + e_s.
# Only U_k, V, W touch the c-coordinates; with delta_k = coefficient of U_k, D = sum delta_k, eps, zeta those of V, W:
#   c_k = D - delta_k + eps + zeta. Summing over k: sum_k c_k = 31 D + 32 (eps + zeta).
c=[0]*6+[1]*26           # degree-63 multiplicities from sl64.g
S=sum(c)
sols=[(D,x) for D in range(S+1) for x in range(S+1) if 31*D+32*x==S]
print('sum c_k =',S,'; nonnegative integer solutions of 31D+32(eps+zeta) = sum c_k:',sols)
print('1_L^G in the monoid of Conjecture 4.1:', bool(sols))
