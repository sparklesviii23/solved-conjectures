"""Standalone finite Gibbs and power-law audit entry point."""

from decimal import Decimal, ROUND_CEILING, ROUND_FLOOR, localcontext
from fractions import Fraction as F
import json
import pkgutil

from canonical_dual import verify as canonical_dual
from design_caps import verify as designs
from fixtures_exact import BENCHMARKS, repaired, structured
from gibbs_interval import Gibbs, I, SCALE
from hesse_laplace import verify as hesse_laplace
from hesse_power import verify as hesse_power
from power_audit import verify as powers


BETAS = (1,2,4,8,16,32)


def show(interval):
    with localcontext() as ctx:
        ctx.prec = 12
        ctx.rounding = ROUND_FLOOR
        lower = str(Decimal(interval.lo)/Decimal(SCALE))
        ctx.rounding = ROUND_CEILING
        upper = str(Decimal(interval.hi)/Decimal(SCALE))
    return [lower, upper]


def benchmarks(data, contacts):
    for name in BENCHMARKS:
        g = contacts[name] = Gibbs(*structured(name))
        target = F(3,4) if g.d == 3 else F(13,20)
        rows = []
        for beta in BETAS:
            row = {"beta": beta, "z": {}, "partition_visibility": {}}
            priors = {"c": "frame", "cs": "trace"}
            for label, weights in data["benchmark_priors"][name].get(str(beta),{}).items():
                priors[label] = [I(F(weight)) for weight in weights]
            for label, prior in priors.items():
                terms = g.weighted_terms(beta, prior)
                row["z"][label] = show(g.partition_terms(beta,target,terms))
                row["partition_visibility"][label] = g.threshold(beta,terms)
            rows.append(row)
            if name == "hesse_sic_iso":
                assert g.partition(beta, F("0.670825"), "frame").hi < SCALE
                assert g.partition(beta, F("0.670825"), "trace").hi < SCALE
        yield name, {"visibility": str(target), "rows": rows}


from refined_upper import upper as refined_upper

def candidates(data, contacts):
    for row in data["candidates"]:
        d, name, beta, prior = (row[key] for key in ("dimension","name","beta","prior"))
        if name not in contacts:
            spec = structured(name) or repaired(d, data["decimal_proposals"][name])
            contacts[name] = Gibbs(*spec)
        g = contacts[name]
        prior_value = {"c": "frame", "cs": "trace"}.get(prior)
        if prior_value is None:
            prior_value = [I(F(weight)) for weight in row["weights"]]
            assert min(w.lo for w in prior_value) > 0
        interval = g.partition(beta, F(row["target"]), prior_value)
        if interval.hi>=SCALE:
            w=g.c if prior_value=="frame" else [c*s for c,s in zip(g.c,g.s)] if prior_value=="trace" else prior_value
            cap=refined_upper(g,beta,F(row["target"]),w)
            interval=I.raw(interval.lo,min(interval.hi,cap.hi))
        assert 0 <= interval.lo <= interval.hi < SCALE
        loan = {key: row[key] for key in ("dimension","name","beta","prior","target")}
        loan["provenance"] = "repaired decimal contact" if name in data["decimal_proposals"] else "algebraic contact"
        loan["z"] = show(interval)
        loan["z_below_one"] = interval.hi < SCALE
        yield loan


def main():
    data = json.loads(pkgutil.get_data("__main__", "replay_data.json"))
    contacts = {}
    exact_powers = hesse_power()
    invariant_powers = powers()
    for k, row in invariant_powers["hesse_primal_and_dual"].items():
        assert exact_powers["equal_prior"][k] == row["contact_score_visibility"]
    print(json.dumps({
        "finite_design_and_arbitrary_prior_isotropic_cap_cells_1e_6": designs(),
        "hesse_laplace_exact_cells": hesse_laplace(),
        "power_law": invariant_powers,
        "hesse_power_exact_cells": exact_powers,
        "canonical_dual_ceiling": canonical_dual(),
        "benchmark_z": dict(benchmarks(data, contacts)),
        "search_source": data["source"],
        "search_finalists_z": list(candidates(data, contacts)),
    }, indent=2))


if __name__ == "__main__":
    main()
