"""Freeze recoverable numerical trial finalists as Gaussian-rational ray/cost tuples."""

from hashlib import sha256
from itertools import combinations
from pathlib import Path
import gzip
import json

import numpy as np


def complex_array(values):
    values = np.asarray(values)
    return values[..., 0] + 1j*values[..., 1]


def integer_pairs(values, scale=10**11):
    return np.rint(scale*np.stack((values.real, values.imag), axis=-1)).astype("int64").tolist()


def freeze(data, basis_scale=10**11):
    frame = complex_array(data["frame"])
    costs = complex_array(data["cost"])
    rays_data = integer_pairs(frame)
    factors = []
    for cost in costs:
        eigenvalues, eigenvectors = np.linalg.eigh(cost)
        positive_factor = eigenvectors*np.sqrt(np.maximum(0.0, eigenvalues))
        factors.append(integer_pairs(positive_factor.reshape(-1)))
    polar = []
    for triple in combinations(range(9), 3):
        matrix = frame[list(triple)].T
        matrix = matrix/np.linalg.norm(matrix, axis=0)
        u, _, vh = np.linalg.svd(matrix)
        basis = u @ vh
        basis[:, 2] = 0
        polar.append(integer_pairs(basis.reshape(-1), basis_scale))
    return dict(rays=rays_data, factors=factors, polar=polar)


def load_named():
    here = Path(__file__).resolve().parent
    archived = here.parent.parent / "qutrit-075-direct"
    inputs = sorted((archived/"search").glob("*.json")) + [archived/"fixture"/"wh_diagnostic.json"]
    records = {}
    for path in inputs:
        contents = path.read_bytes()
        data = json.loads(contents)
        if {"frame", "cost"} <= data.keys():
            records[str(path.relative_to(archived))] = {
                "sha256": sha256(contents).hexdigest(), "physical": freeze(data)
            }
    return records


def load_recovered(run):
    here = Path(__file__).resolve().parent
    records = {}
    with gzip.open(here/(run+"-recovered.jsonl.gz"), "rt") as source:
        for line in source:
            data = json.loads(line)
            trial = str(data["trial"])
            assert trial not in records and data["archived_b1"] == data["replay"]["b1"] > 0
            records[trial] = freeze(data, basis_scale=2048)
    return records
