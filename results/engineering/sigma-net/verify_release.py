# (c) 2026 Vlad-Andrei Pomirleanu
"""Read-only publication check. The original source and score inventory is a prerequisite."""

from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT / "scripts"))
from bootstrap import start

if __name__ == "__main__":
    start()

import fcntl
import json
import sitecustomize
from artifacts import AUDIT, FINAL, figures, inspect_media, release_files, scan
from evidence import require
from inputs import AUTHOR, read, serialize
from protect import digest
from seal import sha, table, verify
from verify_sigma import final

ORIGINAL = "724c365f8acf6016f3c6db5fa6d6874d4d7595c58a18fc9d5eb35e5703432d0f"
FROZEN = "781baf45d6b327fad73a78d25534c46d1fab96af139f7a73b61a1ebfc354dcd2"
HISTORY = Path("results/publication_record.json")
NOTE_HASH = "02234a6ab2d0e6917c62539a131542ff172f46994d73e00e286abe5fb9e03552"


def source_inventory(paths):
    require(digest(HISTORY) == NOTE_HASH, "Publication history")
    h = read(HISTORY)
    require(h["author"] == AUTHOR and h["pre_run"] == FROZEN and verify() == FROZEN, "Code lock")
    additions = {str(HISTORY), "verify_release.py"}
    require(set(h["additions"]) == additions <= {str(p) for p in paths}, "Publication files")
    old = h["prior_text"]
    require(set(old) == {"README.md", "research.md", str(AUDIT)}, "Archived documentation")
    lines = []
    for p in sorted(paths):
        name = str(p)
        if name in additions:
            continue
        key = sha(old[name]) if name in old else digest(p)
        lines.append(f"{key}  {name}\n")
    require(len(lines) == h["first_size"] == 356, "Original file count")
    require(sha("".join(lines)) == ORIGINAL == h["first_inventory"], "Original inventory")
    return json.loads(old[str(AUDIT)])


def publication(paths, original):
    require(table(paths) == FINAL.read_text(), "Release hashes")
    # Include every unchanged input manifest in both complete scans.
    counts = scan([p for p in paths if p != AUDIT])
    expected = dict(original, counts_before_inventory=counts)
    require(AUDIT.read_text() == serialize(expected), "Publication audit")
    full = scan(paths + [FINAL])
    require(full == dict(counts, text=counts["text"] + 2), "Complete file coverage")
    media = figures()
    require(expected["media"] == media and inspect_media(media) == expected["inspected"] == 12)
    summary = read("results/sigma_measurements.json")
    require(expected["inventory"] == summary["lock"]["sha256"] == FROZEN)
    require(expected["cases"] == summary["negative"] and len(expected["cases"]) >= 25)
    require(expected["protected"] == summary["protected"]["counts"] == [663, 487, 158])
    require(expected["restore"] == summary["restore"] and summary["restore"]["changed"] == 0)
    require(expected["external_charge_usd"] == summary["execution"]["charge_usd"] == 0)
    require(expected["verdicts"] == summary["verdicts"] and expected["prohibited_matches"] == 0)
    return full


def main(restore):
    import replay

    paths = release_files()
    original = source_inventory(paths)
    counts = publication(paths, original)
    pin = digest(FINAL)
    if restore:
        require(replay.replay(FROZEN) == original["restore"], "Independent restoration")
    # A complete, pinned inventory is present. The enrolled build path compares
    # every existing result with its reconstruction and cannot create any row.
    final("--build")
    require(release_files() == paths and pin == digest(FINAL), "File set changed")
    require(publication(paths, source_inventory(paths)) == counts, "Final publication scan")
    require(sitecustomize.ACTIVE and not sitecustomize.ATTEMPTS, "Local boundary")
    print("PASS", len(paths), "release entries, 356 original entries and 190 enrolled entries")
    print("Complete scan", counts, "and one native library. Prohibited terms 0.")
    print("Release SHA-256", pin)


if __name__ == "__main__":
    if sys.argv[1:] not in ([], ["--replay"]):
        raise SystemExit("Use verify_release.py with optional --replay")
    with open(".cache/schedule.lock", "a+") as guard:
        fcntl.flock(guard, fcntl.LOCK_EX | fcntl.LOCK_NB)
        main(sys.argv[1:] == ["--replay"])
