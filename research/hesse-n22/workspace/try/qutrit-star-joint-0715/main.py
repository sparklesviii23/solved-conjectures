"""Replay the frozen qutrit proofs and check exactly which trace bands they cover."""

import ast
import hashlib
import json
import re
import subprocess
import sys
from concurrent.futures import ThreadPoolExecutor
from fractions import Fraction as F
from pathlib import Path
from tempfile import TemporaryDirectory
from zipfile import ZipFile


PRIOR_SHA256 = "5e4430fceb49abb5e54ab9eeeb9b2ce6d12cd8ea17e44df79437d5768b7a4b94"
BASE = F(177, 250)
TARGET = F(143, 200)
STRETCH = F(29, 40)
LEVELS = (BASE, TARGET, STRETCH)
INHERITED = {
    BASE: [(F(0), F(1))],
    TARGET: [(F(0), F(8, 25)), (F(33, 50), F(1))],
    STRETCH: [(F(0), F(27301, 100000)), (F(233, 250), F(1))],
}
WEIGHT_BOX = {TARGET: (F(437, 1500), F(563, 1500)),
              STRETCH: (F(991, 3000), F(1009, 3000))}
SUPPORT_SIZES = tuple(range(3, 10))
SLOT_CASES = ("L-coincident", "L-distinct", "H-coincident", "H-distinct")
TRACE_RE = re.compile(r"Verified trace-only coverage at (\S+) (.+)")
WEIGHT_RE = re.compile(r"All m and all E, v (\S+) n (\d+) contact weights c in (\S+) (\S+) row surplus above (\S+)")


def display(ranges):
    return [(str(lo), str(hi)) for lo, hi in ranges]


def merge(ranges):
    merged = []
    for lo, hi in sorted(ranges):
        assert 0 <= lo <= hi <= 1
        if merged and lo <= merged[-1][1]:
            merged[-1] = (merged[-1][0], max(hi, merged[-1][1]))
        else:
            merged.append((lo, hi))
    return merged


def intersect(left, right):
    return merge((max(a, c), min(b, d)) for a, b in left for c, d in right
                 if max(a, c) <= min(b, d))


def replay_inherited(prior):
    with TemporaryDirectory() as tmp:
        executable = Path(tmp) / "prior.pyz"
        executable.write_bytes(prior)
        blank = Path(tmp) / "empty"
        blank.mkdir()
        run = subprocess.run([sys.executable, "-IS", executable], cwd=blank,
                             stdout=subprocess.PIPE, text=True, check=True)
    return run.stdout


def inherited_coverage(stdout):
    print(stdout, end="", flush=True)
    trace = {}
    weights = {}
    for line in stdout.splitlines():
        match = TRACE_RE.fullmatch(line)
        if match:
            level, ranges = match.groups()
            level = F(level)
            assert level not in trace
            trace[level] = [(F(lo), F(hi)) for lo, hi in ast.literal_eval(ranges)]
        match = WEIGHT_RE.fullmatch(line)
        if match:
            level, n, lo, hi, slack = match.groups()
            key = (F(level), int(n))
            assert key not in weights and F(slack) > 0
            weights[key] = F(lo), F(hi)
    for level, expected in INHERITED.items():
        assert trace[level] == expected, (level, trace[level])

    # If all weights are in the narrow box, this support size is either
    # impossible by their sum or already covered by an archived weight proof.
    for level, (lo, hi) in WEIGHT_BOX.items():
        assert weights[level, 9] == (lo, hi)
        for n in SUPPORT_SIZES:
            if n * hi < 3 or n * lo > 3:
                continue
            old_lo, old_hi = weights[level, n]
            admissible_lo = max(lo, 3 - (n - 1) * hi)
            admissible_hi = min(hi, 3 - (n - 1) * lo)
            assert old_lo <= admissible_lo <= admissible_hi <= old_hi, (level, n)
        print("Inherited normalized weight box at", level, lo / 3, hi / 3, flush=True)
    return trace


def verified_bands(archive):
    import joint_kernel
    from bands.gate import verify_gate
    from inherited import inherited

    joint_kernel.verify(archive)
    verify_gate(archive)
    with inherited(archive) as moment:
        import cluster
        import fivefold
        import geometry_rows
        import regular_eight
        import ten_slot
        import virtual_measure
        import virtual_dual
        from bands import replay

        fixtures = {name: json.loads(moment.read(f"fixtures/{name}.json"))
                    for name in ("belt", "heterogeneous", "polar_failure", "portfolio")}
        geometry_rows.verify(fixtures)
        regular_eight.verify_outliers(json.loads(archive.read("geometry/outlier/certified.json")))
        ten_slot.verify_refinement(json.loads(archive.read("geometry/outlier/ten.json")))
        virtual_measure.verify()
        virtual_dual.verify()
        virtual_dual.trace_rescue()
        cluster.verify()
        fivefold.verify()
        results = list(replay.verify(archive))

    certificates = []
    for item in results:
        level, lo, hi, scope = item[:4]
        support = item[4:]
        assert not support or (len(support) == 1 and type(support[0]) is int
                               and support[0] in SUPPORT_SIZES)
        assert all(isinstance(x, (F, int, str)) for x in (level, lo, hi))
        level, lo, hi = F(level), F(lo), F(hi)
        assert level in (TARGET, STRETCH) and 0 <= lo <= hi <= 1
        assert scope in ("all", "L", "H", *SLOT_CASES)
        sizes = tuple(support) or SUPPORT_SIZES
        certificates.append((level, lo, hi, scope, sizes))
        print("Verified new closed trace band", level, lo, hi, scope, sizes, flush=True)
    if not certificates:
        print("No new exact trace-band tables in this archive.", flush=True)
    return certificates


def universal_cover(level, inherited, candidates):
    # A tuple outside the proved weight box has a low or high slot, which
    # either coincides with a minimum-trace slot or is distinct from it.
    cover = [(F(0), F(1))]
    for n in SUPPORT_SIZES:
        for case in SLOT_CASES:
            relevant = [(lo, hi) for v, lo, hi, scope, sizes in candidates
                        if v >= level and n in sizes and scope in ("all", case[0], case)
                        and (scope == "all" or v == level)]
            cover = intersect(cover, merge([*inherited[level], *relevant]))
    return cover


def main():
    if not __debug__ or sys.argv[1:]:
        raise SystemExit("Use python3 -IS verify_star_joint_0715.pyz")

    with ZipFile(sys.argv[0]) as archive, ThreadPoolExecutor(max_workers=1) as executor:
        prior = archive.read("prior.pyz")
        assert hashlib.sha256(prior).hexdigest() == PRIOR_SHA256
        archived = executor.submit(replay_inherited, prior)
        candidates = verified_bands(archive)
        inherited = inherited_coverage(archived.result())
    target_candidates = [row for row in candidates if row[0] == TARGET]
    target_cover = universal_cover(TARGET, inherited, target_candidates)
    assert target_cover == [(0, 1)] or all(v != STRETCH for v, *_ in candidates), (
        "The stretch replay requires gap-free coverage at 143/200")
    highest = BASE
    for level in LEVELS:
        cover = universal_cover(level, inherited, candidates)
        print("Verified unrestricted trace coverage at", level, display(cover), flush=True)
        assert cover[0][0] == 0 and cover[-1][1] == 1
        gaps = [(left[1], right[0]) for left, right in zip(cover, cover[1:])]
        print("Open trace gaps at", level, display(gaps), flush=True)
        if cover == [(0, 1)]:
            highest = level
    print("Gap-free unrestricted qutrit bound verified at", highest, flush=True)


if __name__ == "__main__":
    main()
