"""Exact checks on the Haar trace-invariant evaluator."""

from collections import Counter
from dataclasses import dataclass
from fractions import Fraction as F
from functools import lru_cache
from itertools import permutations, product
from math import comb, factorial

from invariants import column_moment, primal_rare_qutrit_limit
from obstructions import (dual_obstruction, primal_flag_trace,
                          primal_rare_qutrit_finite_upper, uniform_gibbs_transfer_temperature)


@dataclass(frozen=True)
class Q:
    """a + i sqrt(3) b."""
    a: F = F(0)
    b: F = F(0)

    def __add__(self, other):
        other = other if isinstance(other, Q) else Q(F(other))
        return Q(self.a + other.a, self.b + other.b)

    __radd__ = __add__

    def __mul__(self, other):
        if isinstance(other, Q):
            return Q(self.a*other.a-3*self.b*other.b, self.a*other.b+self.b*other.a)
        return Q(self.a*other, self.b*other)

    __rmul__ = __mul__

    def conj(self):
        return Q(self.a, -self.b)


def sphere_simplex(powers):
    value = F(factorial(len(powers)-1), factorial(sum(powers)+len(powers)-1))
    for x in powers:
        value *= factorial(x)
    return value


def independent_moments(k):
    # All three columns test one common rank-one projector, with a fourth
    # test on column one.
    p = lambda word: 1
    assert column_moment((k,k,k), p) == sphere_simplex((k,k,k))
    assert column_moment((k,k,k), p, True) == sphere_simplex((k+1,k,k))
    # Two columns test P, the last tests an orthogonal Q. Conditional on
    # the P row, the Q row is uniform in its two-dimensional complement.
    def independent_pq(word):
        return int(len({i == 2 for i in word}) == 1)
    for inserted in (False,True):
        target = sum(F((-1)**j*comb(k,j),k+1)*sphere_simplex((k+inserted,k,j)) for j in range(k+1))
        assert column_moment((k,k,k), independent_pq, inserted) == target

    # Two rank-one projectors at a varying overlap, checking the mixed
    # moment with one column carrying an identity factor.
    for overlap in (F(0), F(1,4), F(2,3), F(1)):
        def trace(word):
            active = tuple(i for i in word if i != 2)
            if not active:
                return 3
            return overlap**(sum(a != b for a,b in zip(active,active[1:]+active[:1]))//2)
        answer = F()
        for power in range(k+1):
            moment = F(2*factorial(k)*factorial(power),factorial(k+power+2))
            moment *= sum(comb(k,j)*comb(power,j)*overlap**j for j in range(min(k,power)+1))
            answer += F((-1)**power*comb(k,power),k+1)*moment
        assert column_moment((k,k,k), trace) == answer


def hesse_power(k):
    omega = (Q(1), Q(F(-1,2),F(1,2)), Q(F(-1,2),F(-1,2)))
    vectors = []
    for shift, w in product(range(3), omega):
        v = (Q(), Q(1), w*(-1))
        vectors.append(tuple(v[(i-shift)%3] for i in range(3)))
    gram = [[sum(a.conj()*b for a,b in zip(va,vb))*F(1,2) for vb in vectors] for va in vectors]
    def cycle(indices):
        term = Q(1)
        for a,b in zip(indices,indices[1:]+indices[:1]):
            term *= gram[a][b]
        return term
    buckets, representatives = Counter(), {}
    for inds in product(range(9), repeat=3):
        a,b,c = inds
        key = (cycle((a,b)), cycle((b,c)), cycle((a,c)), cycle(inds))
        buckets[key] += 1
        representatives[key] = inds+(a,)
    normalizer, moment = Q(), Q()
    for signature,count in buckets.items():
        inds = representatives[signature]
        @lru_cache(maxsize=None)
        def trace(word):
            return cycle(tuple(inds[i] for i in word))
        normalizer += column_moment((k,k,k), trace)*count
        moment += column_moment((k,k,k), trace, True)*count
    assert normalizer.b == moment.b == 0
    return normalizer.a/9**3, (3*moment.a/normalizer.a-1)/2


def planar_dimension_three_design():
    # Independent phase averaging kills every term whose bra and ket counts
    # differ in a coordinate when the total homogeneous degree is <= 3.
    amplitude_orbits = ((F(3,20),(F(1),F(0),F(0))),
                        (F(2,5),(F(1,2),F(1,2),F(0))),
                        (F(9,20),(F(1,3),F(1,3),F(1,3))))
    for powers in product(range(4),repeat=3):
        if sum(powers) > 3:
            continue
        moment = F()
        for mass, seed in amplitude_orbits:
            orbit = set(permutations(seed))
            moment += mass*sum(x[0]**powers[0]*x[1]**powers[1]*x[2]**powers[2] for x in orbit)/len(orbit)
        assert moment == sphere_simplex(powers)


DUAL_CASES = (
    (3,2,"0.670825",10**6),(3,3,"0.670825",10**7),(3,4,"0.670825",10**9),
    (3,6,"0.670825",10**14),(3,8,"0.75",10**16),
    (4,2,"0.56100229",10**8),(4,3,"0.56100229",10**11),
    (4,4,"0.56100229",10**14),(4,6,"0.65",10**19),
)


def verify():
    output = {"hesse_primal_and_dual": {}, "flagged_qubit_design_primal_flag_trace": {}}
    for power in (2,3):
        independent_moments(power)
        z, score = hesse_power(power)
        output["hesse_primal_and_dual"][str(power)] = {
            "reduced_Z": str(z), "contact_score_visibility": str(score)
        }
        _, flag_trace = primal_flag_trace(power)
        assert flag_trace == {2:F(8865,8837), 3:F(11949,11897)}[power]
        output["flagged_qubit_design_primal_flag_trace"][str(power)] = str(flag_trace)
    planar_dimension_three_design()
    output["flagged_ququart_design_primal_flag_trace"] = {}
    for power in (2,3):
        _, flag_trace = primal_flag_trace(power,dimension=4)
        assert flag_trace == {2:F(19560,19457),3:F(448743760,444168943)}[power]
        output["flagged_ququart_design_primal_flag_trace"][str(power)] = str(flag_trace)
    beta = uniform_gibbs_transfer_temperature(3,'0.2','0.25')
    assert beta == 124200
    output["example_transfer_temperature_d3_v_0_2_from_0_25"] = str(beta)
    for case in DUAL_CASES:
        assert dual_obstruction(*case)[0], case
    output["finite_all_weight_all_gamma_dual_obstructions"] = [list(case) for case in DUAL_CASES]
    output["qutrit_primal_rare_limit"] = {}
    for k, target in ((2,(F(3,14),F(5,14))), (3,(F(43591,218958),F(29395,72986)))):
        ratio, visibility = primal_rare_qutrit_limit(k)
        assert (ratio, visibility) == target
        epsilon = F(1,100000)
        cap = primal_rare_qutrit_finite_upper(k,epsilon,ratio)
        assert cap < F(1,2)
        output["qutrit_primal_rare_limit"][str(k)] = {
            "limiting_cost_over_trace": str(ratio), "limiting_visibility": str(visibility),
            "finite_epsilon": str(epsilon), "finite_visibility_upper": str(cap),
        }
    return output
