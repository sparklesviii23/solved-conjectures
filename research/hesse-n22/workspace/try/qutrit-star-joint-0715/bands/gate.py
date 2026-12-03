"""Check the pair and planted lower bounds used by the band solver."""
from fractions import Fraction as F
from itertools import combinations

from inherited import inherited
from joint_kernel import BETA, binary_screen, inputs, radical, star_direct

V = F(143, 200)


def verify_gate(archive=None):
    with inherited(archive) as moment:
        from pairs import polynomials
        raw, same, bx, by, U, W = polynomials(V)
        alpha = (1 - V) / 3
        scores = []
        for label, data in inputs(moment):
            w, s, ov, directed = data.w, data.s, data.x, data.p
            binary_passes = set(binary_screen(V,data))
            normal_checks = 0
            for i, j in combinations(range(len(w)), 2):
                for a, b in ((i,j),(j,i)):
                    x = ov[a][b]
                    if x == 1 or (a,b) in binary_passes:
                        continue
                    ratio = s[b]/s[a]
                    assert directed[a][b]-ratio*directed[b][a] > (2*alpha-(1-alpha)*ratio)*(1-x)
                    normal_checks += 1
            print("Common-normal Gate 0", label, normal_checks, "strict binary failures")
            m = min(s)
            star = raw - V + 3 * V * same * sum(pi**3 * t for pi, t in zip(w, s, strict=True))
            # Retention equals the constant CP multiplier, so rho = 0.
            conditional, planted, uncond = alpha - V*m/3, alpha, 2*alpha - V*m/3
            for i, j in combinations(range(len(w)), 2):
                x, y, z = ov[i][j], directed[i][j], directed[j][i]
                t, u = s[i], s[j]
                a, b = t*y, u*z
                mass = 3*w[i]*w[j]
                star += mass * (t * star_direct(w[i], w[j], x, y, bx, by, U, W)
                                + u * star_direct(w[j], w[i], x, z, bx, by, U, W))
                ell = (1-radical(1-x)[0])/2
                conditional += mass*(alpha*(t+u)*(1-x)/2-ell*(a+b))
                uncond -= mass*ell*(a+b)
                planted += mass*((alpha-BETA)*(t+u)*(1-x)+(BETA-(1-BETA)*x)*(a+b))
            score = F(24,25)*star+F(3,100)*conditional+(planted+uncond)/200
            assert score >= F(1,100), (label, score)
            print("Band-kernel Gate 0", label, "surplus >=", F(score.numerator*10**6//score.denominator, 10**6))
            scores.append(score)
        assert len(scores) == 7
        return min(scores)


if __name__ == "__main__":
    verify_gate()
