# (c) 2026 Vlad-Andrei Pomirleanu
"""Sequential Apple runs on one frozen source tree."""

import fcntl, json, os, subprocess, sys, time
from pathlib import Path
from release_gate import verify_local


def main(name):
    stamp = verify_local()
    plan = json.loads(Path("protocol", name + ".json").read_text())
    if plan["gpu"] != "M4" or name != plan["name"]:
        raise ValueError(name)
    root = Path("results") / name
    root.mkdir(exist_ok=True)
    env = dict(
        os.environ,
        PYTHONPATH="src:scripts:base/src:base/protocol:controls",
        PYTHONDONTWRITEBYTECODE="1",
    )
    for key, args, timeout in plan["commands"]:
        file = root / (key + ".json")
        if file.exists():
            old = json.loads(file.read_text())
            if old["stamp"] != stamp or old["args"] != args:
                raise ValueError(key)
            continue
        if verify_local() != stamp:
            raise ValueError("lock")
        print("Starting", key, flush=True)
        started = time.monotonic_ns()
        try:
            proc = subprocess.run(
                [sys.executable, "-B", "-m", *args],
                capture_output=True,
                env=env,
                text=True,
                timeout=timeout,
            )
            if proc.returncode:
                raise RuntimeError(proc.stderr[-1250:])
            row = dict(status="complete", payload=json.loads(proc.stdout))
        except Exception as exc:
            row = dict(
                status="error",
                error=str(exc).replace(str(Path.cwd()), ".").replace(str(Path.home()), "~"),
            )
        row.update(key=key, duration_ns=time.monotonic_ns() - started, args=args, stamp=stamp)
        tmp = file.with_suffix(".tmp")
        tmp.write_text(json.dumps(row, indent=2, allow_nan=False))
        tmp.replace(file)
        print(key, row["status"], round(row["duration_ns"] / 1e9, 2), flush=True)
    if verify_local() != stamp:
        raise ValueError("lock")


if __name__ == "__main__":
    with open(".cache/metal.lock", "w") as guard:
        fcntl.flock(guard, fcntl.LOCK_EX | fcntl.LOCK_NB)
        for tag in sys.argv[1:]:
            main(tag)
