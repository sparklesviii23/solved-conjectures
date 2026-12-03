#!/usr/bin/env python3
"""Compute empirical envelopes, separation rankings, and transition brackets."""
from __future__ import annotations

import argparse
import csv
import itertools
import json
import math
from collections import Counter
from pathlib import Path

from coverage import GROUPS

ROOT = Path(__file__).resolve().parent
# Largest root of 72 v^3 - 36 v^2 - 18 v + 1.
HESSE = 0.7931284138572722
HARD_WIDTH = 0.0005
TETRAHEDRON = 0.79845220447136
THRESHOLD = 0.75
DISPLAY_TOL = 1e-5
BLUE_CUTOFF = (math.sqrt(88) - 1) / 24
TARGETS = ("v_true", "v_120_zero_bias")
META = {"frame_id", "n", "regime", "regime_id", "path", "t", "geodesic_path",
        "geodesic_t", "source", "seed", "eps", "epsilon", "index", "corpus_index",
        "frame_index", "phase_t", "parseval_residual", "outcomes"}
GEOMETRY_FIELDS = set(" ".join(GROUPS[:20]).split())


def value(row, key):
    try:
        number = float(row.get(key, ""))
        return number if math.isfinite(number) else None
    except (ValueError, TypeError):
        return None


def records(rows, key):
    return [(row, result) for row in rows if (result := value(row, key)) is not None]


def minimum(rows, key):
    samples = records(rows, key)
    if not samples:
        return None
    row, result = min(samples, key=lambda pair: (pair[1], pair[0]["frame_id"]))
    lower = value(row, key + "_lo")
    upper = value(row, key + "_hi")
    if upper is None:
        upper = value(row, key + "_upper")
    return {"value": result, "frame_id": row["frame_id"], "regime": row.get("regime"),
            "finite_n": len(samples), "numerical_lower": lower, "numerical_upper": upper}


def bin_label(sample, edges):
    if sample is None:
        return None
    return sum(sample > edge for edge in edges)


def feature_bins(rows, field, count):
    samples = sorted(result for _, result in records(rows, field))
    unique = sorted(set(samples))
    if len(unique) <= count:
        return unique[:-1]
    cuts = {samples[(len(samples) * i - 1) // count] for i in range(1, count)}
    return sorted(cut for cut in cuts if cut < samples[-1])


def envelope(rows, fields, bins):
    groups = {}
    for row in rows:
        indices = tuple(bin_label(value(row, field), bins[field]) for field in fields)
        if None not in indices:
            groups.setdefault(indices, []).append(row)
    out = []
    for indices, group in sorted(groups.items()):
        spec = {field: {"bin": index, "observed_min": min(value(row, field) for row in group),
                        "observed_max": max(value(row, field) for row in group)}
                for field, index in zip(fields, indices)}
        out.append({"bins": spec, "n": len(group),
                    **{target: minimum(group, target) for target in TARGETS}})
    return out


def auc(scored):
    """Probability a hard row sorts ahead of another row, with half credit for ties."""
    wins = total_previous = 0
    for _, group in itertools.groupby(sorted(scored), key=lambda item: item[0]):
        labels = [hard for _, hard in group]
        positives = sum(labels)
        negatives = len(labels) - positives
        wins += negatives * (total_previous + positives / 2)
        total_previous += positives
    positives = sum(hard for _, hard in scored)
    return wins / (positives * (len(scored) - positives))


def average_ranks(samples):
    indexed = sorted(enumerate(samples), key=lambda item: item[1])
    ranks = [0.0] * len(samples)
    start = 0
    for _, group in itertools.groupby(indexed, key=lambda item: item[1]):
        ties = list(group)
        rank = start + (len(ties) + 1) / 2
        for index, _ in ties:
            ranks[index] = rank
        start += len(ties)
    return ranks


def pearson(x, y):
    mean_x = math.fsum(x) / len(x)
    mean_y = math.fsum(y) / len(y)
    dx = [a - mean_x for a in x]
    dy = [b - mean_y for b in y]
    scale = math.sqrt(math.fsum(a * a for a in dx)) * math.sqrt(math.fsum(b * b for b in dy))
    return max(-1.0, min(1.0, math.fsum(a * b for a, b in zip(dx, dy)) / scale))


def correlations(rows, fields):
    out = {}
    for field in fields:
        out[field] = {}
        for target in TARGETS:
            pairs = [(a, b) for row in rows if (a := value(row, field)) is not None
                     and (b := value(row, target)) is not None]
            result = {"paired_n": len(pairs), "pearson": None, "spearman": None}
            if len(pairs) < 2:
                result["status"] = "insufficient_pairs"
            else:
                x, y = zip(*pairs)
                if min(x) == max(x) or min(y) == max(y):
                    result["status"] = "constant_feature_or_target"
                else:
                    result["pearson"] = pearson(x, y)
                    result["spearman"] = pearson(average_ranks(x), average_ranks(y))
                    result["status"] = "ok"
            out[field][target] = result
    return out


def rank_feature(rows, field, reference):
    samples = [(result, value(row, "v_true") <= HESSE + HARD_WIDTH)
               for row, result in records(rows, field) if value(row, "v_true") is not None]
    positives = sum(hard for _, hard in samples)
    if not 0 < positives < len(samples):
        return None
    center = value(reference, field)
    transforms = {"small": lambda x: x, "large": lambda x: -x}
    if center is not None:
        transforms["close_to_hesse"] = lambda x: abs(x - center)
    candidates = []
    for direction, transform in transforms.items():
        scored = [(transform(x), hard) for x, hard in samples]
        first_nonhard = min(score for score, hard in scored if not hard)
        captured = [score for score, hard in scored if hard and score < first_nonhard]
        candidates.append({
            "field": field, "direction": direction, "hesse_value": center,
            "auc": auc(scored), "evaluated_n": len(samples), "hard_n": positives,
            "isolated_hard_n": len(captured),
            "pure_hard_cutoff_score": max(captured, default=None),
            "first_nonhard_score": first_nonhard,
        })
    return max(candidates, key=lambda candidate: (candidate["auc"],
                                                  candidate["isolated_hard_n"]))


def cell_auc(samples):
    counts = Counter(cell for cell, _ in samples)
    hard_counts = Counter(cell for cell, hard in samples if hard)
    # A fixed Beta(1,19) prior regularizes sparse cells without the held-out label.
    scores = [(-(hard_counts[cell] - int(hard) + 1) / (counts[cell] + 19), hard)
              for cell, hard in samples]
    return auc(scores)


def rank_pairs(rows, fields, bins):
    labeled = [(result <= HESSE + HARD_WIDTH,
                {field: bin_label(value(row, field), bins[field]) for field in fields})
               for row, result in records(rows, "v_true")]
    results = []
    for x, y in itertools.combinations(fields, 2):
        joint = [((cells[x], cells[y]), hard) for hard, cells in labeled
                 if cells[x] is not None and cells[y] is not None]
        hard_n = sum(hard for _, hard in joint)
        if not 0 < hard_n < len(joint):
            continue
        paired_auc = cell_auc(joint)
        x_auc = cell_auc([(a, hard) for (a, _), hard in joint])
        y_auc = cell_auc([(b, hard) for (_, b), hard in joint])
        results.append({"fields": [x, y], "paired_n": len(joint), "hard_n": hard_n,
                        "occupied_cells": len({cell for cell, _ in joint}),
                        "joint_loo_auc": paired_auc, "first_field_loo_auc": x_auc,
                        "second_field_loo_auc": y_auc, "gain_over_best": paired_auc - max(x_auc, y_auc)})
    return sorted(results, key=lambda pair: (-pair["joint_loo_auc"], -pair["gain_over_best"],
                                             pair["fields"]))


def region(row):
    n = value(row, "n")
    triple = value(row, "min_triple_max_amp")
    collision = value(row, "x_max")
    min_weight = value(row, "cone_weight_min")
    max_weight = value(row, "cone_weight_max")
    condition = value(row, "kappa_K")
    if n is not None and n <= 6:
        return "low_outcome"
    if triple is not None and triple <= BLUE_CUTOFF:
        return "ramsey_blue"
    if collision is not None and collision > 0.90:
        return "near_collision"
    if ((min_weight is not None and min_weight < 0.01)
            or (max_weight is not None and max_weight > 0.90)
            or (condition is not None and condition >= 20)):
        return "skewed_or_ill_conditioned"
    if n == 9 and condition is not None and condition <= 1.1:
        return "near_sic_condition"
    return "remaining"


def partition(rows):
    grouped = {}
    for row in rows:
        grouped.setdefault(region(row), []).append(row)
    return {name: {"n": len(group), "support": support(group, include_ids=False),
                   **{target: minimum(group, target) for target in TARGETS}}
            for name, group in grouped.items()}


def support(rows, include_ids=True):
    exact = records(rows, "k_min_at_075")
    lower, upper = {}, {}
    for row in rows:
        frame_id = row["frame_id"]
        point = value(row, "k_min_at_075")
        lower[frame_id] = point if point is not None else value(row, "k_min_at_075_lower")
        upper[frame_id] = point if point is not None else value(row, "k_min_at_075_upper")
    at_most_6 = [frame_id for frame_id, k in upper.items() if k is not None and k <= 6]
    over_6 = [frame_id for frame_id, k in lower.items() if k is not None and k > 6]
    exact_9 = [row["frame_id"] for row, k in exact if k == 9 and value(row, "n") == 9]
    possible_9 = [row["frame_id"] for row in rows if value(row, "n") == 9
                  and row["frame_id"] not in exact_9
                  and (upper[row["frame_id"]] is None or upper[row["frame_id"]] == 9)]
    statuses = Counter()
    for row in rows:
        status = row.get("k_min_at_075_status")
        if not status:
            frame_id = row["frame_id"]
            if value(row, "k_min_at_075") is not None:
                status = "resolved_numerical"
            elif lower[frame_id] is not None or upper[frame_id] is not None:
                status = "bounded"
            else:
                status = "unavailable"
        statuses[status] += 1
    result = {"n": len(rows), "exact_support_n": len(exact), "exact_support_histogram":
              dict(sorted(Counter(int(k) for _, k in exact).items())),
              "at_most_6_n": len(at_most_6), "over_6_n": len(over_6),
              "exact_9_n": len(exact_9), "unresolved_may_require_9_n": len(possible_9),
              "at_most_6_fraction_lower": len(at_most_6) / len(rows) if rows else None,
              "at_most_6_fraction_upper": 1 - len(over_6) / len(rows) if rows else None,
              "statuses": dict(sorted(statuses.items()))}
    if include_ids:
        uncertain_or_nine = set(exact_9 + possible_9)
        profiles = [{"frame_id": row["frame_id"], "regime": row.get("regime"),
                     "lower": lower[row["frame_id"]], "upper": upper[row["frame_id"]],
                     **{field: value(row, field) for field in
                        ("min_triple_max_amp", "x_max", "kappa_K", "reducible_defect",
                         "v_true", "v_120_polar_pair_relabel")}}
                    for row in rows if row["frame_id"] in uncertain_or_nine]
        result.update({"at_most_6_ids": at_most_6, "over_6_ids": over_6,
                       "exact_9_ids": exact_9, "unresolved_may_require_9_ids": possible_9,
                       "nine_label_profiles": profiles})
    return result


def gap_interval(row):
    free = "v_120_polar_pair_relabel"
    balanced = "v_120_zero_bias"
    free_lo, free_hi = value(row, free + "_lo"), value(row, free + "_hi")
    balanced_lo, balanced_hi = value(row, balanced + "_lo"), value(row, balanced + "_hi")
    if None in (free_lo, free_hi, balanced_lo, balanced_hi):
        return None, None
    return free_lo - balanced_hi, free_hi - balanced_lo


def zero_bias(rows):
    visibility = records(rows, "v_120_zero_bias")
    penalty = records(rows, "zero_bias_gap")
    below = [{"frame_id": row["frame_id"], "value": result, "regime": row.get("regime")}
             for row, result in visibility if result < THRESHOLD - DISPLAY_TOL]
    hurts = []
    positive = []
    resolved = []
    for row, result in penalty:
        lower, upper = gap_interval(row)
        item = {"frame_id": row["frame_id"], "gap": result, "regime": row.get("regime"),
                "numerical_lower": lower, "numerical_upper": upper}
        if result > DISPLAY_TOL:
            hurts.append(item)
        if lower is not None and lower > 0:
            positive.append(item)
        if lower is not None and lower > DISPLAY_TOL:
            resolved.append(item)
    resolved_075 = [(row["frame_id"], value(row, "v_120_zero_bias_lo"),
                     value(row, "v_120_zero_bias_hi")) for row in rows]
    below_bracket = [frame_id for frame_id, _, upper in resolved_075
                     if upper is not None and upper < THRESHOLD]
    above_bracket = [frame_id for frame_id, lower, _ in resolved_075
                     if lower is not None and lower >= THRESHOLD]
    return {
        "minimum": minimum(rows, "v_120_zero_bias"), "evaluated_n": len(visibility),
        "below_075_n": len(below), "below_075": sorted(below, key=lambda row: row["value"]),
        "within_tolerance_of_075_n": sum(abs(result - THRESHOLD) <= DISPLAY_TOL
                                       for _, result in visibility),
        "numerical_brackets_below_075_ids": below_bracket,
        "numerical_brackets_at_or_above_075_ids": above_bracket,
        "gap_evaluated_n": len(penalty), "positive_gap_estimate_n": len(hurts),
        "positive_gap_estimates": sorted(hurts, key=lambda row: -row["gap"]),
        "positive_gap_bracket_n": len(positive),
        "positive_gap_brackets": sorted(positive, key=lambda row: -row["gap"]),
        "positive_gap_resolved_n": len(resolved),
        "positive_gaps_resolved": sorted(resolved, key=lambda row: -row["gap"]),
        "negative_gap_estimate_n": sum(result < -DISPLAY_TOL for _, result in penalty),
        "negative_gap_bracket_n": sum(upper < -DISPLAY_TOL for row, _ in penalty
                                      if (upper := gap_interval(row)[1]) is not None),
    }


def basis_pattern(row):
    for fields in (
        ("opt_basis_pattern_3", "opt_basis_pattern_2", "opt_basis_pattern_1"),
        ("opt_basis_pattern_3_distinct", "opt_basis_pattern_2_plus_1", "opt_basis_pattern_1_label"),
    ):
        components = [value(row, field) for field in fields]
        if all(component is not None for component in components):
            ordered = sorted(components, reverse=True)
            if ordered[0] - ordered[1] <= DISPLAY_TOL:
                return None
            return str(3 - max(range(3), key=lambda i: components[i]))
    encoded = row.get("opt_basis_pattern_3_2_1")
    if encoded:
        try:
            components = json.loads(encoded)
            if isinstance(components, dict):
                return max(components, key=components.get)
            return str(3 - max(range(3), key=lambda i: float(components[i])))
        except (ValueError, TypeError, IndexError, KeyError):
            pass
    return None


def states(row):
    gap = value(row, "zero_bias_gap")
    lower, upper = gap_interval(row)
    result = {key: value(row, key) for key in ("active_support_k_opt", "k_min_at_075")}
    if lower is not None and upper is not None:
        gap_state = True if lower > DISPLAY_TOL else False if upper <= DISPLAY_TOL else None
    else:
        gap_state = None if gap is None else gap > DISPLAY_TOL
    result["zero_bias_gap_gt_1e-5"] = gap_state
    result["dominant_basis_pattern"] = basis_pattern(row)
    repeated = value(row, "opt_basis_pattern_2")
    result["basis_pattern_2_plus_1_gt_1e-4"] = None if repeated is None else repeated > 1e-4
    return result


def transitions(rows):
    paths = {}
    for row in rows:
        path = row.get("path") or row.get("geodesic_path")
        if not path:
            continue
        parameter = value(row, "t")
        parameter = value(row, "geodesic_t") if parameter is None else parameter
        if parameter is not None:
            paths.setdefault(path, []).append((parameter, row))
    output = {}
    for path, points in sorted(paths.items()):
        points.sort(key=lambda point: point[0])
        annotated = [{"t": t, "frame_id": row["frame_id"], **states(row)} for t, row in points]
        switches = []
        for field in states(points[0][1]):
            comparable = [sample for sample in annotated if sample[field] is not None]
            for left, right in zip(comparable, comparable[1:]):
                if left[field] != right[field]:
                    switches.append({"field": field, "left": left["t"], "right": right["t"],
                                     "left_frame_id": left["frame_id"],
                                     "right_frame_id": right["frame_id"],
                                     "left_value": left[field], "right_value": right[field]})
        output[path] = {"n": len(points), "switches": switches, "rows": annotated}
    return output


def empirical_report(rows, bins):
    if not rows or len({row["frame_id"] for row in rows}) != len(rows):
        raise ValueError("Expected a nonempty atlas with unique frame_id values")
    corpus = [row for row in rows if not (row.get("path") or row.get("geodesic_path"))]
    reference = next((row for row in corpus if row["frame_id"] == "R01-000"), None)
    if reference is None:
        reference = min(corpus, key=lambda row: value(row, "dist_to_hesse_proj")
                        if value(row, "dist_to_hesse_proj") is not None else math.inf)
    numeric = [field for field in rows[0] if field not in META
               and not field.endswith("_index") and records(rows, field)]
    edges = {field: feature_bins(rows, field, bins) for field in numeric}
    geometry = [field for field in numeric if field in GEOMETRY_FIELDS]
    ranking = [candidate for field in geometry
               if (candidate := rank_feature(corpus, field, reference)) is not None]
    ranking.sort(key=lambda row: (-row["auc"], -row["isolated_hard_n"], row["field"]))
    pairs = rank_pairs(corpus, geometry, edges)
    top = [row["field"] for row in ranking[:6]]
    regimes = {name: [row for row in corpus if row.get("regime") == name]
               for name in sorted(set(row.get("regime", "") for row in corpus))}
    return {
        "method": {"hesse_visibility": HESSE, "hard_cutoff": HESSE + HARD_WIDTH,
                   "hesse_reference_frame": reference["frame_id"], "flagged_tetrahedron": TETRAHEDRON,
                   "display_tolerance": DISPLAY_TOL,
                   "positive_gap_bracket_definition": ("The free-library numerical lower "
                                                       "endpoint exceeds the zero-bias numerical "
                                                       "upper endpoint."),
                   "positive_gap_resolved_definition": ("The free-library numerical lower "
                                                        "endpoint exceeds the zero-bias numerical "
                                                        "upper endpoint by more than 1e-5."),
                   "bins": "Ordered, right-closed quantile bins with tied cut points merged",
                   "ranking": "In-sample AUC for low visibility, including closeness to the reference",
                   "corpus_rows": len(corpus), "all_rows": len(rows),
                   "numeric_fields": numeric,
                   "fields_without_finite_values": [field for field in rows[0]
                                                    if field not in META and field not in numeric]},
        "ranking": ranking,
        "support_as_discriminator": rank_feature(corpus, "k_min_at_075", reference),
        "hard_cutoff_frames": [{"frame_id": row["frame_id"], "value": result,
                               "regime": row.get("regime")}
                              for row, result in records(corpus, "v_true")
                              if result <= HESSE + HARD_WIDTH],
        "univariate": {field: {"upper_edges": edges[field], "envelope": envelope(rows, (field,), edges)}
                       for field in numeric},
        "bivariate": [{"fields": fields, "envelope": envelope(rows, fields, edges)}
                      for fields in itertools.combinations(top, 2)],
        "pair_ranking_method": ("Leave one corpus row out of its joint quantile bin, predict the "
                                "hard-cohort rate with a Beta(1,19) prior, and score AUC. "
                                "Near-duplicate frame families are shared across folds. "
                                "Ranks use pairwise complete rows and are exploratory."),
        "pair_ranking": pairs,
        "jointly_ranked_bivariate": [{"fields": pair["fields"],
                                     "envelope": envelope(rows, pair["fields"], edges)}
                                    for pair in pairs[:10]],
        "correlations": {"corpus": correlations(corpus, numeric),
                         "all": correlations(rows, numeric)},
        "corpus_minima": {target: minimum(corpus, target) for target in TARGETS},
        "regime_minima": {name: {target: minimum(group, target) for target in TARGETS}
                          for name, group in regimes.items()},
        "geometric_partition": partition(corpus),
        "geometric_membership": {row["frame_id"]: region(row) for row in corpus},
        "corpus_support": support(corpus),
        "corpus_support_by_regime": {name: support(group, include_ids=False)
                                     for name, group in regimes.items()},
        "support_visibility_minima": {"corpus": {f"best_{k}": minimum(corpus, f"v_best_{k}subset")
                                                  for k in (3, 4)},
                                      "all": {f"best_{k}": minimum(rows, f"v_best_{k}subset")
                                              for k in (3, 4)}},
        "corpus_zero_bias": zero_bias(corpus),
        "geodesic_zero_bias": zero_bias([row for row in rows if row not in corpus]),
        "geodesic_transitions": transitions(rows),
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--atlas", type=Path, default=ROOT / "data" / "atlas_50.csv")
    parser.add_argument("--out", type=Path, default=ROOT / "data" / "empirical_report.json")
    parser.add_argument("--bins", type=int, default=8)
    args = parser.parse_args()
    if args.bins < 2:
        parser.error("--bins must be at least 2")
    with args.atlas.open(newline="") as handle:
        data = empirical_report(list(csv.DictReader(handle)), args.bins)
    refinements = args.atlas.parent / "geodesic_support_refinements.json"
    if refinements.exists():
        data["geodesic_support_refinements"] = json.loads(refinements.read_text())
    lock_refinements = args.atlas.parent / "geodesic_lock_refinements.json"
    if lock_refinements.exists():
        data["geodesic_lock_refinements"] = json.loads(lock_refinements.read_text())
    sweep = args.atlas.parent / "zero_bias_075_sweep.json"
    if sweep.exists():
        benchmark = json.loads(sweep.read_text())
        data["zero_bias_threshold_sweep"] = {key: item for key, item in benchmark.items()
                                              if key != "rows"}
    args.out.parent.mkdir(parents=True, exist_ok=True)
    tmp = args.out.with_suffix(args.out.suffix + ".tmp")
    tmp.write_text(json.dumps(data, indent=2, allow_nan=False) + "\n")
    tmp.replace(args.out)
    methods = data["method"]
    print(f"Analyzed {methods['all_rows']} rows ({methods['corpus_rows']} corpus) across "
          f"{len(data['univariate'])} scalar fields and {len(data['bivariate'])} pairs")


if __name__ == "__main__":
    main()
