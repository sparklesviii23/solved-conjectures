"""Search near duplicated rays, varying center and splitting directions separately."""
import argparse
import gzip
import json
from pathlib import Path
import numpy as np
from adversarial import PAIRS, project, proposal, random_array


def load(path):
    data = json.loads(path.read_text())
    rays = np.array(data["rays"])
    return rays[..., 0] + 1j * rays[..., 1]


def cluster_members(rays):
    overlap = np.abs(rays @ rays.conj().T)
    pairs = PAIRS[overlap[PAIRS[:, 0], PAIRS[:, 1]] > .985]
    clusters = []
    for a, b in pairs:
        group = {int(a), int(b)}
        touching = [prior for prior in clusters if prior & group]
        for prior in touching:
            group |= prior
            clusters.remove(prior)
        clusters.append(group)
    return [sorted(group) for group in clusters]


def trial(rays, clusters, rng, size, split_factor):
    noise = random_array(rng, rays.shape, not np.iscomplexobj(rays))
    proposed = rays + size * noise
    for indices in clusters:
        members = rays[indices]
        inner = members @ members[0].conj()
        aligned = members * (inner.conj() / np.abs(inner))[:, None]
        center = aligned.mean(axis=0)
        offsets = aligned - center
        spread = np.max(np.linalg.norm(offsets, axis=1))
        center_noise = noise[indices[0]]
        split_noise = noise[indices] - noise[indices].mean(axis=0)
        proposed[indices] = center + size * center_noise + split_factor * (
            offsets + np.sqrt(size) * spread * split_noise)
    return project(proposed)


def archive(output, label, rays, record):
    data = proposal(rays, make_witness=True)
    data.update(family=label, record=record)
    output.write_text(json.dumps(data, separators=(",", ":")) + "\n")
    print(f"{output.name} {data['clock']:.12f} min_s={data['min_singular']:.2g}"
          f" pair={data['pair']:.12f} cost={data['with_cost_clock']:.12f}", flush=True)


def refine(args):
    rng = np.random.default_rng(args.seed)
    rays = load(args.input)
    if args.real:
        rays = rays.real
    value = proposal(rays)["clock"]
    stable_minimum = np.inf
    groups = cluster_members(rays)
    prefix = args.output
    print(f"start {args.input.name}={value:.12f} groups={groups}", flush=True)
    with gzip.open(prefix.with_suffix(".jsonl.gz"), "wt") as file:
        for index in range(args.steps):
            phase = index % 200
            size = 10 ** (-4 + 3 * ((index * 27) % 101) / 100)
            split_factor = 1
            if phase % 7 == 0:
                split_factor = rng.uniform(.55, 1.32)
            if phase % 41 == 0:
                split_factor = rng.uniform(.07, .92)
            metadata = dict(sample=index, size=size, split_factor=split_factor)
            candidate = trial(rays, groups, rng, size, split_factor)
            if candidate is None:
                file.write(json.dumps(metadata | {"error": "projection did not converge"}) + "\n")
                continue
            result = proposal(candidate, record_dual=True)
            score = result["clock"]
            file.write(json.dumps(metadata | result, separators=(",", ":")) + "\n")
            if score < value - 2e-12 and result["min_singular"] > args.min_singular:
                rays, value = candidate, score
                archive(prefix.with_suffix(".json"), "cluster-local-refinement", rays, metadata)
            if (score < stable_minimum - 2e-12 and result["min_singular"] > 1e-6
                and result["min_gap"] > .015):
                stable_minimum = score
                archive(prefix.with_name(prefix.name + "-stable.json"),
                        "cluster-local-refinement-stable", candidate, metadata)


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("input", type=Path)
    parser.add_argument("output", type=Path)
    parser.add_argument("--seed", type=int, default=841694)
    parser.add_argument("--steps", type=int, default=450)
    parser.add_argument("--min-singular", type=float, default=1e-9)
    parser.add_argument("--real", action="store_true")
    refine(parser.parse_args())
