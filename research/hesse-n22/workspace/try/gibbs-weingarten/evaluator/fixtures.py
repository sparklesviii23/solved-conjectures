"""Export archived contacts and reproducible adversarial families for the C++ runner."""
import argparse
import csv
import json
from pathlib import Path
from runpy import run_path

import numpy as np


HERE = Path(__file__).resolve().parent
TRY = HERE.parents[1]


def outer(rays):
    return rays[:, :, None] * rays[:, None, :].conj()


def contact(name, c, rays, costs, group, metadata=None):
    c = np.asarray(c)
    rays = np.asarray(rays)
    costs = np.asarray(costs)
    d = rays.shape[1]
    traces = np.trace(costs, axis1=1, axis2=2).real
    costs = costs * (d / (c @ traces))
    assert np.max(abs(np.sum(c[:, None, None] * outer(rays), axis=0) - np.eye(d))) < 1e-10
    assert np.max(abs(np.linalg.norm(rays, axis=1) - 1)) < 1e-10
    assert np.min(c) > 0 and np.min(traces) > 0
    assert np.max(abs(costs @ rays[..., None])) < 1e-8
    assert np.min(np.linalg.eigvalsh(costs)) > -1e-9
    gamma = 1 / np.max(np.linalg.eigvalsh(costs))
    return dict(name=name, group=group, c=c, rays=rays, costs=costs, gamma=gamma, metadata=metadata)


def original():
    tests = TRY / 'flag-sos-engine-v2' / 'original-tests' / 'test_real_tuples.py'
    for spec in run_path(str(tests))['generate_all_tuples']():
        yield contact(spec['name'], spec['c'], spec['psis'], spec['A'], 'archived')


def hesse():
    omega = np.exp(2j * np.pi / 3)
    return np.array([np.roll([0, 1, -omega**k], x) for x in range(3) for k in range(3)]) / np.sqrt(2)


def tetrahedron():
    signs = np.array([[1, 1, 1], [1, -1, -1], [-1, 1, -1], [-1, -1, 1]]) / np.sqrt(3)
    return np.array([[np.sqrt((1+z)/2), (x+1j*y)/np.sqrt(2*(1+z))] for x, y, z in signs])


def flagged_hesse():
    rays = np.zeros((10, 4), complex)
    rays[:9, :3] = hesse()
    rays[9, 3] = 1
    h, m, e = np.linalg.svd(rays[[0, 1, 3], :3], compute_uv=False)
    v = (4 * ((h + m)/(3 - e))**2 - 1)/3
    b = -17/25
    c = (1-v)*(1+4*b+e)/4
    plane = np.diag([1, 1, 1, 0])
    flag = np.eye(4) - plane
    costs = np.concatenate((v*(plane-outer(rays[:9]))-(v*(b+e)+c)*flag, [(v*(1+b)+c)*plane]))
    return contact('flagged_hesse_exposing', [1/3]*9+[1], rays, costs, 'benchmark')


def flagged_tetrahedron(d):
    flags = d - 2
    rays = np.eye(d, dtype=complex)[np.r_[np.zeros(4, dtype=int), np.arange(2, d)]]
    rays[:4] = 0
    rays[:4, :2] = tetrahedron()
    x = 1/np.sqrt(3)
    h = np.sqrt(1-x*x)
    k = 2*(d-1)-flags*(1-x)
    ell = 2*k-2*flags*h*h
    q = (ell - np.sqrt(ell**2 - 4*k*k*x*x))/(2*k*k)
    g = (1-x+h/np.sqrt(1-2*flags*q))/2
    b = -4/5
    v = 1-d*q
    c = q*(1+d*b+flags*g)
    plane = np.eye(d)
    plane[2:, 2:] = 0
    costs = np.concatenate((v*(plane-outer(rays[:4]))-(v*(b+g)+c)*(np.eye(d)-plane),
                            [(v*(1+b)+c)*plane]*flags))
    return contact('doubly_flagged_tetrahedron_exposing', [.5]*4+[1]*flags, rays, costs, 'benchmark')


def double_tetrahedron(a=None):
    rays = np.zeros((8, 4), complex)
    rays[:4, :2] = tetrahedron()
    rays[4:, 2:] = tetrahedron()
    group = 'adversarial'
    if a is None:
        p = np.sqrt((1+1/np.sqrt(3))/2)
        q = np.sqrt(1-p*p)
        c = (2*p*q+np.sqrt(4*p*p*q*q-(1+2*p*p)*(2*q*q-1)))/(1+2*p*p)
        a = c/((1+2*p*p)*c-2*p*q)
        group = 'benchmark'
    plane = np.array([np.diag([1, 1, 0, 0])]*4 + [np.diag([0, 0, 1, 1])]*4)
    name = 'two_orthogonal_tetrahedra_exposing' if group == 'benchmark' else f'double_tetrahedron_a{a:g}'
    return contact(name, [.5]*8, rays, a*(plane-outer(rays))+(1-a)/2*(np.eye(4)-plane),
                   group, {'a': float(a)})


def rare_family(d, eps):
    p = (1-eps)/(2-eps)
    rays = np.eye(d, dtype=complex)[np.r_[[0, 0, 0], np.arange(2, d)]]
    rays[1:3, :2] = [[np.sqrt(p), np.sqrt(1-p)], [np.sqrt(p), -np.sqrt(1-p)]]
    costs = eps**2 * (np.eye(d)-outer(rays))/(d-1)
    costs[0] = outer(np.eye(d)[1:2])[0]
    return contact(f'rare_d{d}_eps{eps:g}', [eps, (2-eps)/2, (2-eps)/2]+[1]*(d-2), rays,
                   costs, 'adversarial', {'eps': eps})


def draw_frame(d, n, seed):
    rng = np.random.default_rng(seed)
    mode = seed % 6

    def draw(shape):
        return rng.normal(size=shape) + (0 if mode == 0 else 1j*rng.normal(size=shape))

    raw = draw((n, d))
    if mode == 1:
        raw *= np.exp(rng.uniform(-3, 1, (n, 1)))
    frame = np.linalg.qr(raw, mode='reduced')[0]
    c = np.sum(abs(frame)**2, axis=1)
    rays = frame / np.sqrt(c[:, None])
    Q = np.eye(d)-outer(rays)
    rank = [1, d-1, 1, d-1, d-1, d-1][mode]
    factors = Q @ draw((n, d, rank))
    A = factors @ factors.conj().transpose(0, 2, 1)
    A /= np.trace(A, axis1=1, axis2=2).real[:, None, None]
    if mode == 5:
        A = Q/(d-1)
    else:
        width = [4, 2, .5, .25, 0, 0][mode]
        A *= np.exp(rng.uniform(-width, width, n))[:, None, None]
    return contact(f'random_d{d}_n{n}_seed{seed}', c, rays, A, 'adversarial',
                   {'d': d, 'n': n, 'seed': seed, 'mode': mode})


def centered_tight_frames():
    for d in (3, 4):
        identity = np.eye(d, dtype=complex)
        frames = [(f'coordinate_d{d}', identity, np.ones(d))]
        # Complete mutually unbiased bases in d=3 and simultaneous Pauli
        # eigenbases in d=4.
        phase = np.exp(2j * np.pi / d)
        F = phase ** np.outer(np.arange(d), np.arange(d)) / np.sqrt(d)
        frames.append((f'two_mub_d{d}', np.vstack((identity, F)), np.full(2*d, .5)))
        if d == 3:
            X = np.arange(d)
            bases = [identity] + [F * (phase ** (a * X**2))[None, :] for a in range(d)]
            frames.append(('complete_mub_d3', np.vstack(bases), np.full(d*(d+1), 1/(d+1))))
        else:
            # Joint Pauli eigenbases with mutually disjoint nonidentity commuting classes.
            I = np.eye(2)
            X = np.array([[0, 1], [1, 0]])
            Y = np.array([[0, -1j], [1j, 0]])
            Z = np.diag([1, -1])
            bases = [
                (np.kron(X, I), np.kron(I, X)),
                (np.kron(Y, I), np.kron(I, Y)),
                (np.kron(Z, I), np.kron(I, Z)),
                (np.kron(X, Y), np.kron(Y, Z)),
                (np.kron(X, Z), np.kron(Y, X)),
            ]
            mats = [np.linalg.eigh(a+2*b)[1].T for a, b in bases]
            frames.append(('complete_mub_d4', np.vstack(mats), np.full(d*(d+1), 1/(d+1))))
        for name, rays, c in frames:
            yield contact(name, c, rays, (identity-outer(rays))/(d-1), 'adversarial')


def orbit_contact(d, fiducial, name, generator):
    fiducial = np.asarray(fiducial) / np.linalg.norm(fiducial)
    phases = np.exp(2j * np.pi / d) ** np.arange(d)
    rays = np.array([np.roll(phases**k * fiducial, j) for j in range(d) for k in range(d)])
    return contact(name, np.full(d*d, 1/d), rays, (np.eye(d)-outer(rays))/(d-1),
                   'adversarial', generator)


def structured_orbits():
    fiducial = [0.40084839132434086, 0.15440391488017485-0.1289816979352452j,
                -0.5578338408973448-0.5017457233224643j, 0.3113893644531788+0.37276402538721903j]
    row = orbit_contact(4, fiducial, 'wh_d4_sic', {'fiducial': 'numerical SIC'})
    overlap = abs(row['rays'] @ row['rays'].conj().T)**2
    assert np.max(abs(overlap - (.8*np.eye(16)+.2))) < 1e-14
    yield row
    generator = np.random.default_rng(20261142)
    for d in (3, 4):
        for k in range(32):
            seed = generator.normal(size=d) + 1j*generator.normal(size=d)
            yield orbit_contact(d, seed, f'wh_d{d}_j{k}', {'sequence_index': k})
    for d in (3, 4):
        for n in (d+1, d+2, 2*d):
            # Parseval by taking d columns of the n-point Fourier matrix.
            k = np.arange(n)
            rays = np.exp(2j*np.pi*k[:, None]*np.arange(d)[None, :]/n)/np.sqrt(d)
            yield contact(f'fourier_d{d}_n{n}', np.full(n, d/n), rays,
                          (np.eye(d)-outer(rays))/(d-1), 'adversarial')


def dual_needles():
    for d in (3, 4):
        for N in (100, 1000):
            rare = 1/N**4
            axes = [0]+list(range(d))
            rays = np.eye(d, dtype=complex)[axes]
            costs = (np.eye(d)-outer(rays))/(d-1)
            costs[0] = 0
            costs[0, 1, 1] = N
            yield contact(f'dual_needle_d{d}_N{N}', [rare, 1-rare]+[1]*(d-1), rays,
                          costs, 'adversarial', {'N': N})


def adversarial():
    for d in (3, 4):
        for n in range(d, d*d+1):
            for seed in range(20261100, 20261112):
                yield draw_frame(d, n, seed)
        for eps in [.2, .08, .03, .01, .003]:
            yield rare_family(d, eps)
    for a in [0, .1, .2, 1/3, .5, 2/3, .8, .9, 1]:
        yield double_tetrahedron(a)
    yield from centered_tight_frames()
    yield from structured_orbits()


def screening_seeds(screen_path):
    keys = ('visibility', 'derivative_visibility', 'log_z_at_target', 'log_z_at_old_target', 'target_score')
    rows = list(csv.DictReader(screen_path.open()))
    minima = {}
    for row in rows:
        for key in keys:
            value = float(row[key])
            if not np.isfinite(value):
                continue
            selector = (row['d'], row['method'], row['law'], row['parameter'], key)
            best_value, _ = minima.get(selector, (np.inf, None))
            if value < best_value:
                minima[selector] = value, row['name']
    return {name for _, name in minima.values()}


def local_neighbors(row):
    c, rays, costs = (row[k] for k in ('c', 'rays', 'costs'))
    n, d = rays.shape
    rng = np.random.default_rng(sum(map(ord, row['name'])) + 116492)
    for move in range(18):
        frame = np.sqrt(c[:, None]) * rays.astype(complex)
        if move % 3 != 0:
            amplitude = .025 if move % 3 == 1 else .12
            for _ in range(n):
                i, j = rng.choice(n, size=2, replace=False)
                angle = rng.normal(scale=amplitude)
                phase = np.exp(2j*np.pi*rng.uniform())
                C, S = np.cos(angle), np.sin(angle)*phase
                frame[[i,j]] = np.array([[C,S],[-S.conj(),C]]) @ frame[[i,j]]
        weights = np.sum(abs(frame)**2, axis=1)
        new_rays = frame / np.sqrt(weights[:, None])
        comp = np.eye(d)-outer(new_rays)
        new_costs = comp @ costs @ comp
        traces = np.trace(new_costs, axis1=1, axis2=2).real
        jitter = rng.uniform(.03, .25)
        mix = rng.uniform(0, .18)
        new_costs = (1-mix)*new_costs + mix*traces[:, None, None]*comp/(d-1)
        new_costs *= np.exp(rng.uniform(-jitter, jitter, n))[:, None, None]
        yield contact(f'local{move}_{row["name"]}', weights, new_rays, new_costs, 'refined',
                      {'parent': row['name'], 'move': move})


def write_contacts(path, rows):
    with path.open('w') as out:
        for row in rows:
            rays, costs, c = row['rays'], row['costs'], row['c']
            out.write(f'{row["name"]} {row["group"]} {rays.shape[1]} {len(c)} {row["gamma"]:.17g}\n')
            cvalues = np.column_stack((c, rays.real, rays.imag, costs.real.reshape(len(c), -1),
                                       costs.imag.reshape(len(c), -1)))
            np.savetxt(out, cvalues, fmt='%.17g')


def read_names(path):
    return set(path.read_text().split())


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('output', type=Path)
    parser.add_argument('--all', action='store_true')
    parser.add_argument('--select', type=Path)
    parser.add_argument('--refine', type=Path)
    parser.add_argument('--with-needles', action='store_true')
    parser.add_argument('--needle-only', action='store_true')
    args = parser.parse_args()
    rows = list(original()) + [flagged_hesse(), flagged_tetrahedron(4), double_tetrahedron()]
    fixtures = rows.copy()
    candidates = list(adversarial()) if args.all or args.select or args.refine else []
    if args.refine:
        seeds = screening_seeds(args.refine)
        candidates += [variant for row in fixtures+candidates if row['name'] in seeds
                       for variant in local_neighbors(row)]
    if args.with_needles:
        candidates += list(dual_needles())
    if args.needle_only:
        rows = list(dual_needles())
    if args.all:
        rows += candidates
    if args.select:
        names = read_names(args.select)
        assert names <= {row['name'] for row in fixtures+candidates}
        rows += [row for row in candidates if row['name'] in names]
    write_contacts(args.output, rows)
    info = [dict(name=row['name'], group=row['group'], dimension=row['rays'].shape[1],
                 labels=row['rays'].shape[0], generator=row['metadata']) for row in rows]
    args.output.with_suffix('.json').write_text(json.dumps(info, indent=2)+'\n')


if __name__ == '__main__':
    main()
