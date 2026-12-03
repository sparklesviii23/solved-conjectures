"""Replay archived qutrit landmarks using the original solvers and exact verifiers."""
import contextlib
import io
import json
import os
import subprocess
import sys
import warnings

for variable in ("OPENBLAS_NUM_THREADS", "OMP_NUM_THREADS", "VECLIB_MAXIMUM_THREADS"):
    os.environ.setdefault(variable, "1")
sys.dont_write_bytecode = True

import numpy as np

from generate_corpus import ROOT, TRY, archive_landmarks, hesse, read_json


@contextlib.contextmanager
def archive_import(relative):
    path = str(TRY / relative)
    sys.path.insert(0, path)
    try:
        yield
    finally:
        sys.path.remove(path)


@contextlib.contextmanager
def quiet_archive():
    with warnings.catch_warnings(), contextlib.redirect_stdout(io.StringIO()):
        warnings.filterwarnings("ignore", message="Solution may be inaccurate.*")
        yield


def projectors(rays):
    return rays[:, :, None] * rays[:, None, :].conj()


def comparison(metric, measured, *, target=None, band=None, atol=0, source=None):
    measured = float(measured)
    if band is None:
        band = (target, target)
    lo, hi = map(float, band)
    return dict(metric=metric, value=measured, reference=[lo, hi], atol=atol,
                passed=bool(np.isfinite(measured) and lo-atol <= measured <= hi+atol),
                replay_source=source)


def exact_replay(path, expected):
    result = subprocess.run([sys.executable, "-B", str(TRY / path)], cwd=ROOT,
                            capture_output=True, text=True, timeout=180, check=False)
    return dict(metric="exact_archive_verifier", replay_source=path, expected_text=expected,
                passed=result.returncode == 0 and expected in result.stdout,
                verifier_output=result.stdout[-1800:].strip(),
                verifier_error=result.stderr[-500:].strip())


def replay(run_exact=True):
    metadata = [json.loads(line) for line in (ROOT / "data/corpus_meta.jsonl").read_text().splitlines()]
    with np.load(ROOT / "data/corpus.npz") as data:
        assert list(data["frame_id"]) == [m["frame_id"] for m in metadata]
        anchors = {}
        for i, m in enumerate(metadata):
            if m["frame_id"] == "R01-000" or m.get("exact_landmark"):
                n = data["n"][i]
                anchors[m["landmark"]] = (m["frame_id"], data["rays"][i, :n], data["weights"][i, :n])

    archived = list(archive_landmarks())
    geometry = [("Hesse SIC", None, hesse()), *archived]
    reports = {}
    for name, path, archived_frame in geometry:
        frame_id, rays, weights = anchors[name]
        effect_ref = archived_frame.effects
        effects = projectors(rays) * weights[:, None, None]
        reports[name] = dict(frame_id=frame_id, archive_source=path, checks=[
            comparison("archived_effect_max_entry_error", abs(effects - effect_ref).max(),
                       target=0, atol=2e-12, source=path),
            comparison("archived_POVM_closure", np.linalg.norm(effects.sum(axis=0) - np.eye(3)),
                       target=0, atol=2e-9),
        ])

    names = list(reports)
    hesse_name, relabel, intended, clock_split, joined, weyl, d2, shared, flag, clock_limit, clock_finite = names

    def check(name, metric, value, *, target=None, band=None, atol=0, source=None):
        reports[name]["checks"].append(comparison(metric, value, target=target,
                                                   band=band, atol=atol, source=source))

    with archive_import("qutrit-disproof-hunt"):
        from full_sdp import FullSDP

    for name, target, band, atol in (
        (hesse_name, (1 + 4 * np.cos(np.pi / 9)) / 6, None, 1e-6),
        (intended, 0.82487, None, 3e-5),
        (shared, None, (0.808755, 0.808770), 0),
        (flag, 0.79845220447136, None, 1e-6),
    ):
        _, rays, weights = anchors[name]
        value = FullSDP(len(rays)).solve(projectors(rays) * weights[:, None, None])
        check(name, "unrestricted_fixed_POVM_SDP", value, target=target, band=band, atol=atol,
              source="qutrit-disproof-hunt/full_sdp.py")

    with archive_import("qutrit-three-quarters-nullstellensatz"), quiet_archive():
        from leakage_ansatz import ansatz_value
        from leakage_relabel import value as relabel_value
        for name, polar_target, joined_target in ((relabel, 0.77354, 0.80569),
                                                   (intended, 0.80176, 0.81856)):
            _, rays, _ = anchors[name]
            check(name, "polar84_relabel_kernel_leakage", relabel_value(rays, False, True),
                  target=polar_target, atol=2e-5, source="qutrit-three-quarters-nullstellensatz/leakage_relabel.py")
            check(name, "polar84_pair36_relabel_kernel_leakage", relabel_value(rays),
                  target=joined_target, atol=2e-5, source="qutrit-three-quarters-nullstellensatz/leakage_relabel.py")
        _, rays, _ = anchors[intended]
        check(intended, "polar84_intended_kernel_leakage", ansatz_value(rays),
              target=0.74725, atol=2e-5, source="qutrit-three-quarters-nullstellensatz/leakage_ansatz.py")

    with archive_import("qutrit-clock-84-test/reducible-limit"), quiet_archive():
        from coupled import model, real_frame, vis_pvm
        P, library, center, direction, _ = model(np.load(TRY / reports[clock_limit]["archive_source"]))
        check(clock_limit, "coupled_first_order_84_clock_fixed_marginal_LP", vis_pvm(library, P),
              target=0.762709, atol=3e-6, source="qutrit-clock-84-test/reducible-limit/coupled.py")
        for name, fixture in ((clock_limit, center), (clock_split, real_frame(center, direction, 3e-4))):
            error = abs(projectors(fixture) - projectors(anchors[name][1])).max()
            check(name, "independent_archive_ray_projector_error", error, target=0, atol=3e-10,
                  source="qutrit-clock-84-test/reducible-limit/coupled.py")

    with archive_import("qutrit-clock-84-test/search"):
        from adversarial import proposal

    clock_reference = read_json(TRY / reports[clock_finite]["archive_source"])
    for name, clock_target, pair_target in (
        (clock_split, 0.762762, 0.78551325),
        (clock_finite, clock_reference["clock"], clock_reference["pair"]),
        (joined, 0.77126477, 0.77126663),
    ):
        lp = proposal(anchors[name][1])
        for code, target, metric in (
            ("clock", clock_target, "84_clock_fixed_marginal_LP"),
            ("pair", pair_target, "84_clock_plus_36_pair_fixed_marginal_LP"),
        ):
            check(name, metric, lp[code], target=target, atol=3e-6,
                  source="qutrit-clock-84-test/search/adversarial.py")
    check(joined, "joined_certificate_interval_on_numerical_replay",
          lp["pair"], band=(0.77000, 0.77128),
          source="qutrit-pair-library/verify_joined.py")

    with archive_import("qutrit-partition-lemma/search"):
        from partition_sdp import PartitionSDP
    for name, alpha, band, target in (
        (weyl, 1, (0.789921, 0.789924), None),
        (d2, 2, None, 0.623242),
        (d2, 1, None, 0.861619),
    ):
        value = PartitionSDP().solve(anchors[name][1], alpha=alpha)["v"]
        check(name, f"Gurvits_D{alpha}_fixed_matrix_marginal", value,
              band=band, target=target, atol=0 if band else 4e-6,
              source="qutrit-partition-lemma/search/partition_sdp.py")

    with archive_import("qutrit-moment-profile/moments"):
        from fractions import Fraction
        from shared_tuple import family

    F = Fraction
    c, x, _, _ = family([F(k, 100) for k in (48, 35, 63)],
                         [F(k, 100) for k in (48, 50, 49)] * 3, F(63, 100))
    _, rays, weights = anchors[shared]
    check(shared, "shared_tuple_independent_overlap_squared_error",
          abs(abs(rays @ rays.conj().T)**2 - np.array(x, float)).max(), target=0,
          atol=1e-12, source="qutrit-moment-profile/moments/shared_tuple.py")
    check(shared, "shared_tuple_independent_weight_error",
          abs(weights - np.array(c, float)).max(), target=0, atol=1e-12,
          source="qutrit-moment-profile/moments/shared_tuple.py")

    if run_exact:
        for name, verifier, expected in (
            (clock_finite, "qutrit-clock-84-test/reducible-limit/verify_coupled.py", "center v >= 152449/200000"),
            (joined, "qutrit-pair-library/verify_joined.py", "120-basis threshold in [0.77000, 0.77128)"),
            (weyl, "qutrit-partition-lemma/search/exact_weyl.py", "'1': ('789921/1000000', '197481/250000'"),
            (d2, "qutrit-d2-global/verify_d2_global.py", "exact bound 0.623243168"),
        ):
            reports[name]["checks"].append(exact_replay(verifier, expected))
        with archive_import("qutrit-four-mechanisms"), quiet_archive():
            from track3.shared_primal import verify as verify_shared
            lower, upper = map(float, verify_shared())
        check(shared, "recomputed_exact_shared_primal_lower", lower, target=0.808755,
              source="qutrit-four-mechanisms/track3/shared_primal.py")
        check(shared, "recomputed_exact_shared_dual_upper", upper, band=(lower, 0.808770),
              source="qutrit-four-mechanisms/track3/shared_primal.py")

    checks = [c for r in reports.values() for c in r["checks"]]
    return dict(passed=all(c["passed"] for c in checks),
                checks_passed=sum(c["passed"] for c in checks), checks_total=len(checks),
                exact_verifiers_requested=run_exact, landmarks=reports)


if __name__ == "__main__":
    import argparse

    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--numerical-only", action="store_true")
    args = parser.parse_args()
    result = replay(run_exact=not args.numerical_only)
    (ROOT / "data/landmark_replay.json").write_text(json.dumps(result, indent=2, allow_nan=False) + "\n")
    print(f"{result['checks_passed']}/{result['checks_total']} archived landmark checks passed")
    for name, report in result["landmarks"].items():
        for check in report["checks"]:
            if not check["passed"]:
                print(f"{name}: {check}", file=sys.stderr)
    sys.exit(0 if result["passed"] else 1)
