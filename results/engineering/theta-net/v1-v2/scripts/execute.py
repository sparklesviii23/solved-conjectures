# (c) 2026 Vlad-Andrei Pomirleanu
"""Ordered local schedule. Read a completed job without repeating its test pass."""

from bootstrap import start, environment, PYTHON

if __name__ == "__main__":
    start()
from pathlib import Path
import sys, subprocess, fcntl
from inputs import AUTHOR, read, serialize
from protect import digest, check
from register import schedule, PREFIX
from seal import verify


def execute():
    from host import require_host

    require_host()
    root = verify()
    if read("results/start.json") != check():
        raise ValueError("Protected inputs changed")
    ledger = []
    for i, job in enumerate(schedule(), 1):
        output = PREFIX / job
        output.mkdir(parents=True, exist_ok=True)
        record = output / "result.json"
        log = output / "timing.log"
        if not record.exists():
            with log.open("x") as f:
                print("#", AUTHOR, file=f, flush=True)
                subprocess.run(
                    [str(PYTHON), "-B", "scripts/job.py", job],
                    env=environment(),
                    stdout=f,
                    stderr=subprocess.STDOUT,
                    check=True,
                )
        data = read(record)
        event = data["receipt"]
        if data["lock"] != root or event["job"] != job or event["charge_usd"] != 0:
            raise ValueError(job)
        if ledger and ledger[-1]["end_ns"] > event["start_ns"]:
            raise RuntimeError("Device overlap")
        ledger.append(dict(event, sha256=digest(record), log_sha256=digest(log)))
        temp = PREFIX / "progress.tmp"
        temp.write_text(serialize(dict(author=AUTHOR, inventory=root, jobs=ledger, charge_usd=0)))
        temp.replace(PREFIX / "progress.json")
        print(i, job, round((event["end_ns"] - event["start_ns"]) * 1.0e-9, 3), flush=True)
    if verify() != root:
        raise ValueError("Frozen sources changed")
    if not Path("results/end.json").exists():
        end = check()
        if end != read("results/start.json"):
            raise ValueError("Protected checksums changed")
        with open("results/end.json", "x") as f:
            f.write(serialize(end))


if __name__ == "__main__":
    if sys.argv[1:] != ["--all"]:
        raise ValueError("Use --all for the locked schedule")
    with open(".cache/schedule.lock", "a+") as guard:
        fcntl.flock(guard, fcntl.LOCK_EX | fcntl.LOCK_NB)
        execute()
