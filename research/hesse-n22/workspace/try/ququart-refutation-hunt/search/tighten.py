"""Re-fit selected proposals and take a best response to the newly learned witness."""
import argparse
import json
from pathlib import Path
from time import perf_counter

import numpy as np

from oracle import separate, solve
from unconstrained import Proposal, crossing, generate, noise, record, whiten


def orbit_neighborhood(initial, seed):
    """Sample small rotations near exact landmark columns for a denser primal hull."""
    if initial is None:
        return None
    bases, labels = initial
    rng = np.random.default_rng(seed)
    index = np.repeat(np.arange(len(bases)), 10)
    new = bases[index].copy()
    for i, basis in enumerate(new):
        a, b = rng.choice(4, size=2, replace=False)
        u_a, u_b = basis[:, a].copy(), basis[:, b].copy()
        angle = rng.choice([.0005, .004, .015, .04, .07]) * rng.uniform(.5, 1.5)
        cos = np.cos(angle)
        sin = np.sin(angle) * np.exp(2j * np.pi * rng.random())
        basis[:, a] = cos * u_a + sin * u_b
        basis[:, b] = cos * u_b - sin.conjugate() * u_a
    return np.concatenate((bases, new)), np.concatenate((labels, labels[index]))


def tightened(effects, seed, count, initial, progress=None):
    return solve(effects, seed=seed, max_iterations=count, initial=initial,
                 max_patterns=None, random_bases=360, restarts=4, sweeps=26, cuts_per_iter=240,
                 progress=progress)


def independent(witness, effects, starts, seed, tolerance_level):
    result = separate(witness, seed=seed, incumbent=tolerance_level, starts=starts,
                      restarts=8, max_patterns=None, random_bases=1250, sweeps=60)
    return result, dict(crossing=crossing(witness, result.detected_support, effects),
                        detected_support=result.detected_support, screened=result.patterns_screened,
                        optimized=result.patterns_optimized)


def learned_response(source, out, witness_before, bases_before, labels_before, audit, detail,
                     report, polish_iterations, seed):
    # This step uses only the newly learned LP witness. The independent
    # support evaluation stays fixed while trial POVMs change.
    witness = witness_before
    cap = audit.detected_support
    v = np.clip(detail['crossing'], 0., 1.)
    noisy_w = v * witness + (1 - v) * noise(witness)
    gradient = np.einsum('kij,kj->ki', noisy_w[source.owners], source.factors)
    norm = np.linalg.norm(gradient)
    if norm < 1e-12:
        report['fixed_witness_response'] = dict(step=0., original=detail['crossing'], candidate=detail['crossing'])
        return
    trials = []
    for step in [.00875, .0175, .035, .07, .14, .28]:
        factors = whiten(source.factors + step * gradient / norm)
        proposal = Proposal(f'{source.name}-new-witness-response', factors, source.owners,
                            None, source.transfer)
        trials.append((crossing(witness, cap, proposal.effects), step, proposal))
    value, step, proposal = min((t for t in trials if t[0] is not None), key=lambda t: t[0])
    report['fixed_witness_response'] = dict(step=step, original=detail['crossing'], candidate=value)
    if value < detail['crossing']:
        start = perf_counter()
        chosen = np.argsort(audit.scores)[-180:]
        pool = (np.concatenate((bases_before, audit.bases[chosen])),
                np.concatenate((labels_before, audit.labels[chosen])))
        result = tightened(proposal.effects, seed + 2, polish_iterations, pool)
        record(out, proposal, result, perf_counter() - start, save=True)
        cutoff = result.visibility + result.support_offset
        _, detail = independent(result.witness, proposal.effects, result.bases, seed + 3, cutoff)
        report['refitted_response'] = dict(primal=result.visibility, detected=result.support_estimate,
                                           independent=detail, LP_history=result.history, LP_cut_level=cutoff)


def run(source, out, iterations, polish_iterations, seed, response):
    out.mkdir(parents=True, exist_ok=True)
    (out / 'candidates').mkdir(exist_ok=True)
    effects = source.effects
    start = perf_counter()
    initial = orbit_neighborhood(source.initial, seed)
    original = f'{source.name}-tight'
    tightened_proposal = Proposal(original, source.factors, source.owners, initial, source.transfer)
    fitted = tightened(effects, seed, iterations, initial)
    record(out, tightened_proposal, fitted, perf_counter() - start, save=True)
    cutoff = fitted.visibility + fitted.support_offset
    audit, detail = independent(fitted.witness, effects, fitted.bases, seed + 1, cutoff)
    report = dict(name=source.name, initial_primal=fitted.visibility, LP_history=fitted.history,
                  initial_detected=fitted.support_estimate, independent_before=detail, LP_cut_level=cutoff)
    if response:
        learned_response(source, out, fitted.witness, fitted.bases, fitted.labels, audit, detail,
                         report, polish_iterations, seed)
    (out / f'{source.name}.json').write_text(json.dumps(report, indent=2) + '\n')
    print(json.dumps({k: v for k, v in report.items() if k not in ('LP_history', 'refitted_response')}), flush=True)



def resume_response(source, out, polish_iterations, seed):
    path = out / f'{source.name}.json'
    report = json.loads(path.read_text())
    with np.load(out / 'candidates' / f'{source.name}-tight.npz') as stored:
        witness, bases, labels = stored['W'], stored['bases'], stored['labels']
        source = Proposal(source.name, stored['factors'], stored['owners'], None, source.transfer)
    audit, detail = independent(witness, source.effects, bases, seed + 1, report['LP_cut_level'])
    learned_response(source, out, witness, bases, labels, audit, detail, report, polish_iterations, seed)
    path.write_text(json.dumps(report, indent=2) + '\n')
    print(json.dumps({key: report[key] for key in ('name', 'initial_primal', 'fixed_witness_response')}), flush=True)

def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('name')
    parser.add_argument('--iterations', type=int, default=55)
    parser.add_argument('--polish-iterations', type=int, default=42)
    parser.add_argument('--seed', type=int, default=391047)
    parser.add_argument('--response', action='store_true')
    parser.add_argument('--reuse-tight', action='store_true')
    parser.add_argument('--out', type=Path, default=Path(__file__).resolve().parent / 'tightening')
    args = parser.parse_args()
    proposal = next((p for p in generate(args.seed, 1) if p.name == args.name), None)
    if proposal is None:
        parser.error('unknown proposal name')
    if args.reuse_tight:
        resume_response(proposal, args.out, args.polish_iterations, args.seed)
    else:
        run(proposal, args.out, args.iterations, args.polish_iterations, args.seed, args.response)


if __name__ == '__main__':
    main()
