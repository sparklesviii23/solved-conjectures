"""One worker in a separate implementation tree and one cumulative ledger."""

import os
import shutil
import subprocess
import sys
from pathlib import Path

from collect import read, require

LEDGER = Path("results/modal_ledger.json")


def synchronize(work, label):
    original = read(LEDGER)
    updated = read(work / LEDGER)
    ids = [j["app_id"] for j in original["jobs"]]
    require(ids == [j["app_id"] for j in updated["jobs"][: len(ids)]], "ledger prefix")
    extra = updated["jobs"][len(ids) :]
    require(
        len(extra) <= 1 and all(j["phase"] == label for j in extra),
        "single supplemental application",
    )
    for a, b in zip(original["jobs"], updated["jobs"][: len(ids)], strict=True):
        if a["billed_usd"] is not None:
            require(a["billed_usd"] == b["billed_usd"], "posted charge consistency")
    tmp = LEDGER.with_suffix(".tmp")
    shutil.copyfile(work / LEDGER, tmp)
    tmp.replace(LEDGER)


def launch(work, label):
    destination = Path("results") / label
    require(
        not destination.exists() and not (work / LEDGER).exists(), "fresh application directory"
    )
    shutil.copyfile(LEDGER, work / LEDGER)
    env = dict(os.environ, PYTHONPATH="src:protocol", PYTHONDONTWRITEBYTECODE="1")
    try:
        # Use the frozen driver unchanged. Keep all earlier costs and reservations.
        subprocess.run(
            [sys.executable, "-B", "-u", "scripts/cloud.py", f"protocol/{label}.json"],
            cwd=work,
            env=env,
            check=True,
        )
    finally:
        synchronize(work, label)
        if (work / destination).is_dir():
            shutil.copytree(work / destination, destination)
    require(read(LEDGER)["running_containers"] == 0, "shutdown")
