from fractions import Fraction as F
from joint_kernel import evaluate, inputs
from pairs import polynomials


def verify(moment):
    v = F(29, 40)
    theta = tuple(F(n, 200) for n in (192, 6, 1, 1))
    scores = []
    for name, data in inputs(moment):
        data.validate()
        score, branches = evaluate(v, polynomials(v), data, theta)
        print("0.725 Gate 0", name, "surplus >=", F(score*10**6//1, 10**6),flush=True)
        assert score > 0
        scores.append(score)
    assert len(scores) == 7
