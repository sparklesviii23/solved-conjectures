#!/usr/bin/env python3
"""Deliberate corruption tests for the qutrit 141/200 verifier archive.

Standard library only.  Usage:

    python3 -ISB qutrit141_corrupt.py /abs/path/verify_conditional_pair.pyz WORKDIR

For each mutation the script writes a modified copy of the archive into
WORKDIR, runs it as `python3 -ISB <copy>` from an empty subdirectory, and
records the exit code, the wall time and the last line of standard error.
Every mutation must make the verifier exit with a nonzero code; the script
asserts this.  The unmodified archive is run first and must exit with 0.
"""
import json
import subprocess
import sys
import time
from pathlib import Path
from zipfile import ZipFile, ZIP_DEFLATED

if not __debug__:
    raise RuntimeError("Enable assertions.")

ARCH = Path(sys.argv[1])
WORK = Path(sys.argv[2])
WORK.mkdir(parents=True, exist_ok=True)


def edit_json(member, fn):
    def go(data):
        d = json.loads(data)
        fn(d)
        return json.dumps(d).encode()
    return member, go


def bump_middle(d):
    # one rational: node (3,2) potential A of the first middle band, +1/100
    k = d["nodes"].index([3, 2])
    d["values"][k][0] += 10 ** 8


def bump_upper(d):
    # one rational: the potential A of node (3,1) in the 11/20-3/5 band, +1/100
    k = d["nodes"].index([3, 1])
    d["coefs"][4 * k] += 10 ** 8


def star_param(data):
    s = data.decode()
    old = "STAR = [-39484007,"
    assert s.count(old) == 1
    return s.replace(old, "STAR = [-38484007,").encode()


def star_L(data):
    # STAR coefficient L lowered by 10^-3 (times 4999/5000); STAR positivity
    # remains certifiable, so a profile check must reject the change.
    s = data.decode()
    old = "1844476,15505843"
    assert s.count(old) == 1
    return s.replace(old, "1744476,15505843").encode()


def drop_star_check(data):
    # remove the call of star_base.check (which also replays the separate
    # 2703/4000 bound) so that only the 141/200 tail and profile checks run
    s = data.decode()
    old = "check(parameters(STAR),F(2703,4000),True)\n"
    assert s.count(old) == 1
    return s.replace(old, "").encode()


def tail_end(data):
    s = data.decode()
    old = "end=F(7,20)"
    assert s.count(old) == 1
    return s.replace(old, "end=F(9,25)").encode()


def mu_sign(d):
    d["multipliers"][0] = d["multipliers"][0].lstrip("-")


MUTATIONS = [
    ("baseline (no change)", None, None),
    ("middle profile: A at node (3,2) of 7/20-73/200 raised by 1/100",
     *edit_json("middle/141-200_7-20_73-200.json", bump_middle)),
    ("middle profile: multiplier mu of 93/200-11/20 made positive",
     *edit_json("middle/141-200_93-200_11-20.json", mu_sign)),
    ("upper profile: A at node (3,1) of 11/20-3/5 raised by 1/100",
     *edit_json("upper/141_200-min-11_20-3_5.json", bump_upper)),
    ("STAR parameter a: numerator -39484007 -> -38484007", "star_base.py", star_param),
    ("STAR parameter L: numerator 1844476 -> 1744476 (positivity still holds)", "star_base.py", star_L),
    ("STAR parameter L lowered as above and the star_base.check call removed from __main__.py",
     ("star_base.py", "__main__.py"), (star_L, drop_star_check)),
    ("tail endpoint 7/20 -> 9/25 in __main__.py", "__main__.py", tail_end),
    ("band removed: middle/141-200_19-50_399-1000.json deleted", "middle/141-200_19-50_399-1000.json", "delete"),
]

results = []
for k, (label, member, fn) in enumerate(MUTATIONS):
    target = WORK / ("case%d.pyz" % k)
    members = member if isinstance(member, tuple) else (member,)
    fns = fn if isinstance(fn, tuple) else (fn,)
    with ZipFile(ARCH) as src, ZipFile(target, "w", ZIP_DEFLATED) as out:
        names = src.namelist()
        if member is not None:
            assert all(mm in names for mm in members), member
        for name in names:
            data = src.read(name)
            if member is not None and name in members:
                f = fns[members.index(name)]
                if f == "delete":
                    continue
                data = f(data)
            out.writestr(name, data)
    run = WORK / ("run%d" % k)
    run.mkdir(exist_ok=True)
    assert not any(run.iterdir())
    t0 = time.time()
    proc = subprocess.run([sys.executable, "-ISB", str(target.resolve())], cwd=run,
                          capture_output=True, text=True)
    dt = time.time() - t0
    err = [x for x in proc.stderr.strip().splitlines() if x.strip()]
    last = " | ".join(x.strip() for x in err[-4:]) if err else ""
    outl = [x for x in proc.stdout.strip().splitlines() if x.strip()]
    results.append((label, proc.returncode, dt, last, outl[-1] if outl else ""))
    print("case %d: %s\n  exit %d  wall %.1f s\n  last stdout: %s\n  last stderr: %s" % (
        k, label, proc.returncode, dt, outl[-1] if outl else "", last), flush=True)
    if member is None:
        assert proc.returncode == 0
    else:
        assert proc.returncode != 0, label
print("all %d corruption cases exited nonzero; baseline exited 0" % (len(MUTATIONS) - 1))
