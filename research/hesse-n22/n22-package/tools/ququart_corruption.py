"""Corruption tests for the #89 ququart 3/5 verifier and the ququart spare verifier.

Standard library only.  Usage:

    python3 -I ququart_corruption.py TRY WORKDIR

TRY is research/hesse-n22/workspace/try at commit a8257b9.  WORKDIR is an
empty scratch directory.  Each test copies an archive into WORKDIR, changes
exactly one item (one rational, one nested band, or one deleted member),
runs the copy with ``python3 -ISB`` (assertions enabled) from an empty
directory, and records the exit code and the last line of standard error.
A test passes when the exit code is nonzero.  The unmodified archives are
never written.
"""
import io
import json
import subprocess
import sys
import time
import zipfile
from pathlib import Path


def rebuild(src_bytes, replace=None, delete=()):
    """Return a new zip (bytes) with members replaced or deleted."""
    replace = replace or {}
    out = io.BytesIO()
    with zipfile.ZipFile(io.BytesIO(src_bytes)) as zin, \
            zipfile.ZipFile(out, "w", zipfile.ZIP_DEFLATED) as zout:
        for info in zin.infolist():
            if info.filename in delete:
                continue
            data = replace.get(info.filename, zin.read(info.filename))
            zout.writestr(info.filename, data)
    return out.getvalue()


def change_json(src_bytes, member, edit):
    with zipfile.ZipFile(io.BytesIO(src_bytes)) as z:
        data = json.loads(z.read(member))
    note = edit(data)
    return json.dumps(data, separators=(",", ":")).encode(), note


def run(archive, workdir, label, flags="-ISB"):
    empty = workdir / ("empty-" + label)
    empty.mkdir()
    t0 = time.time()
    proc = subprocess.run([sys.executable, flags, str(archive)], cwd=empty,
                          capture_output=True, text=True)
    dt = time.time() - t0
    err = [s for s in proc.stderr.strip().splitlines() if s.strip()]
    first = next((s for s in err if "Error" in s), "")
    return (proc.returncode, dt, (err[-1] if err else ""),
            proc.stdout.strip().splitlines()[-1:], first)


def main():
    try_dir = Path(sys.argv[1]).resolve()
    workdir = Path(sys.argv[2]).resolve()
    workdir.mkdir(parents=True, exist_ok=True)
    transfer = (try_dir / "free-mass-cover/ququart/transfer/verify_transfer.pyz").read_bytes()
    spare = (try_dir / "free-mass-cover/ququart/verify_spare.pyz").read_bytes()
    with zipfile.ZipFile(io.BytesIO(transfer)) as z:
        nested = z.read("qutrit.pyz")
    tests = []

    # T1: one rational in one ququart profile: the A-potential of the first
    # node of 3-5_43-100_51-100.json is raised by 2*10^9/10^10 = 1/5.
    def t1(d):
        old = d["values"][0][0]
        d["values"][0][0] = old + 2 * 10**9
        return f"values[0][0]: {old} -> {d['values'][0][0]} (scale 10^10)"
    member = "profiles/3-5_43-100_51-100.json"
    data, note = change_json(transfer, member, t1)
    tests.append(("T1-profile-rational", rebuild(transfer, {member: data}), member + " " + note, "-ISB"))

    # T2: one rational in one nested 7/10 band: first coefficient (A potential
    # of node 0) of 7_10-min-137_200-1.json raised by 2*10^9/10^10.
    def t2(d):
        old = d["coefs"][0]
        d["coefs"][0] = old + 2 * 10**9
        return f"coefs[0]: {old} -> {d['coefs'][0]} (scale 10^10)"
    nmember = "profiles/7_10-min-137_200-1.json"
    ndata, note = change_json(nested, nmember, t2)
    new_nested = rebuild(nested, {nmember: ndata})
    tests.append(("T2-nested-band-rational", rebuild(transfer, {"qutrit.pyz": new_nested}),
                  "qutrit.pyz:" + nmember + " " + note, "-ISB"))

    # T3: delete one ququart profile; this opens the gap (61/100, 17/25).
    dmember = "profiles/3-5_59-100_69-100.json"
    tests.append(("T3-delete-profile", rebuild(transfer, delete=(dmember,)),
                  "deleted " + dmember, "-ISB"))

    # T4: delete one nested 7/10 band; this opens the gap (107/200, ...).
    nd = "profiles/7_10-min-53_100-69_100.json"
    tests.append(("T4-delete-nested-band",
                  rebuild(transfer, {"qutrit.pyz": rebuild(nested, delete=(nd,))}),
                  "deleted qutrit.pyz:" + nd, "-ISB"))

    # T5: unmodified archive with assertions disabled (python -O).
    tests.append(("T5-assertions-off", transfer, "unmodified, run with -OISB", "-OISB"))

    # T6: one rational in spare_tangents.json of verify_spare.pyz: the
    # constant b0 of the N=10 collision policy raised by 10^8/10^9.
    def t6(d):
        old = d["10"]["policy"][1]
        d["10"]["policy"][1] = old + 10**8
        return f"['10']['policy'][1]: {old} -> {d['10']['policy'][1]} (scale 10^9)"
    sdata, note = change_json(spare, "spare_tangents.json", t6)
    tests.append(("T6-spare-rational", rebuild(spare, {"spare_tangents.json": sdata}),
                  "spare_tangents.json " + note, "-ISB"))

    # T7: one rational in the N=10 row cells of spare_tangents.json: the
    # multiplier T1 of the first n-interval multiplied by 100.
    def t7(d):
        old = d["10"]["cells"][0][1]
        d["10"]["cells"][0][1] = 100 * old
        return f"['10']['cells'][0][1]: {old} -> {100 * old} (scale 10^9)"
    sdata, note = change_json(spare, "spare_tangents.json", t7)
    tests.append(("T7-spare-row-rational", rebuild(spare, {"spare_tangents.json": sdata}),
                  "spare_tangents.json " + note, "-ISB"))

    # C1 (control, expected to be ACCEPTED): T1 of the first N=10 interval set
    # to zero.  T1 multiplies sum_i (p_i s_i - 1/N) = 0, so any value is
    # legitimate as long as every cubic stays positive.  Acceptance here is
    # correct behaviour, not a soundness failure.
    def c1(d):
        old = d["10"]["cells"][0][1]
        d["10"]["cells"][0][1] = 0
        return f"['10']['cells'][0][1]: {old} -> 0 (scale 10^9)"
    sdata, note = change_json(spare, "spare_tangents.json", c1)
    controls = [("C1-spare-free-multiplier", rebuild(spare, {"spare_tangents.json": sdata}),
                 "spare_tangents.json " + note, "-ISB")]

    ok = True
    for expect_reject, group in ((True, tests), (False, controls)):
        for label, blob, note, flags in group:
            path = workdir / (label + ".pyz")
            path.write_bytes(blob)
            code, dt, err, out, first = run(path, workdir, label, flags)
            good = (code != 0) if expect_reject else (code == 0)
            ok &= good
            want = "rejection" if expect_reject else "acceptance (control)"
            print(f"{label}: {note}")
            print(f"  command: cd {workdir}/empty-{label} && {sys.executable} {flags} {path}")
            print(f"  exit code {code}, wall {dt:.1f} s, expected {want}: {'OK' if good else 'UNEXPECTED'}")
            print(f"  last stdout line: {out}")
            print(f"  first error line: {first}")
            print(f"  last stderr line: {err}", flush=True)
    print("ALL CORRUPTIONS REJECTED; CONTROL ACCEPTED" if ok else "UNEXPECTED OUTCOME")
    sys.exit(0 if ok else 1)


if __name__ == "__main__":
    main()
