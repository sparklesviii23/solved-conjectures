"""Replay the archived theorem and the new exact trace ranges from archive bytes."""
import json
import subprocess
import sys
from fractions import Fraction
from pathlib import Path
from tempfile import TemporaryDirectory
from zipfile import ZipFile


F = Fraction
LEVELS = tuple(map(F, ("3/4", "147/200", "29/40", "143/200", "177/250")))
ARCHIVED_HIGH = (
    "refit/143-200_3-4_17-20.json",
    "refit/18-25_17-20_1.json",
)


def merge(intervals, level):
    merged = []
    for left, right in sorted((lo, hi) for v, lo, hi in intervals if v >= level):
        assert 0 <= left <= right <= 1
        if merged and left <= merged[-1][1]:
            merged[-1] = merged[-1][0], max(right, merged[-1][1])
        else:
            merged.append((left, right))
    return merged


def gaps(intervals):
    out = []
    endpoint = F(0)
    for left, right in intervals:
        if left > endpoint:
            out.append((endpoint, left))
        endpoint = right
    if endpoint < 1:
        out.append((endpoint, F(1)))
    return out


def verified_ranges(archive_bytes, collision_data, new_profiles, run_archived=True):
    """Return verified intervals and print their exact, visibility-specific unions."""
    from collision import verify as verify_collision

    assert __debug__
    intervals = verify_collision(collision_data)
    with TemporaryDirectory() as directory:
        work = Path(directory) / "empty"
        work.mkdir()
        archive = Path(directory) / "verify_qutrit_075.pyz"
        archive.write_bytes(archive_bytes)
        if run_archived:
            subprocess.run([sys.executable, "-IS", archive], cwd=work, check=True)
            intervals.append((F(177, 250), F(0), F(1)))
        sys.path.insert(0, str(archive))
        try:
            from conditional import verify as verify_conditional
            from slope import verify as verify_slope

            with ZipFile(archive) as baseline:
                for name in ARCHIVED_HIGH:
                    intervals.append(verify_conditional(json.loads(baseline.read(name))))
            for data in new_profiles:
                verify = {"conditional": verify_conditional, "slope": verify_slope}[data.get("checker", "conditional")]
                intervals.append(verify(data))
        finally:
            sys.path.remove(str(archive))
    for level in LEVELS:
        if level == F(177, 250) and not run_archived:
            continue
        covered = merge(intervals, level)
        print("At", level, "covered closed intervals", [(str(lo), str(hi)) for lo, hi in covered], flush=True)
        # When there is no high range, 1 is part of the missing interval.
        missing = [
            ("(" if any(hi == left for _, hi in covered) else "[") +
            str(left) + ", " + str(right) +
            (")" if any(lo == right for lo, _ in covered) else "]")
            for left, right in gaps(covered)
        ]
        print("At", level, "remaining intervals in trace-only sweep", missing, flush=True)
    return intervals


if __name__ == "__main__":
    here = Path(__file__).resolve().parent
    sys.path.insert(0, str(here))
    archive = here.parents[1] / "qutrit-075" / "verify_qutrit_075.pyz"
    verified_ranges(
        archive.read_bytes(),
        json.loads((here / "collision.json").read_text()),
        [json.loads(path.read_text()) for path in sorted(here.glob("high_*.json"))],
        run_archived="--skip-archived" not in sys.argv,
    )
