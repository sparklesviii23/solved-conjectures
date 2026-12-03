#!/usr/bin/env python3
"""Replay the verifiers listed in verifier_manifest.json.

Standard library only.  Run from any directory:

    python3 -IS paper/verify_all.py                 # replay the standard-library suite
    python3 -IS paper/verify_all.py --list          # show the manifest entries
    python3 -IS paper/verify_all.py --only ID       # replay one entry (repeatable)
    python3 -IS paper/verify_all.py --report FILE   # also write the full log
    python3 -IS paper/verify_all.py --jobs 4        # at most this many at once
    python3 -IS paper/verify_all.py --include-nonstdlib
                                                    # also attempt entries that
                                                    # need third-party packages

Default run.  Only the entries that need nothing beyond the Python standard
library are replayed (the "zero-dependency suite").  The exit status is 0 only
if every one of them passed.  Entries whose manifest record carries a
non-empty "requires" list (or "stdlib_only": false) are NOT replayed; the last
line of the output names each of them and the package it needs, so that a
passing default run is never mistaken for a replay of the whole manifest.

--include-nonstdlib attempts every entry.  The third-party entries are then
run with -I -B (site-packages visible) and count as FAIL if they cannot run,
for example because the package is not installed.  --only ID runs exactly the
named entries, whatever they require.  --stdlib-only is accepted for
compatibility and is the default behaviour.

For each replayed entry the script
  1. recomputes the SHA-256 of the verifier file and of every listed support
     file and compares them with the manifest,
  2. creates a fresh empty temporary directory,
  3. runs  <this python> -IS -B <verifier> [args]  with that directory as the
     working directory, capturing stdout and stderr, under a per-entry timeout,
  4. requires exit code 0 and, when the manifest records one, the presence of
     the expected key output line in stdout.

A verifier is never retried and never modified.
"""
import argparse
import concurrent.futures
import datetime
import hashlib
import json
import os
import platform
import subprocess
import sys
import tempfile
import time

HERE = os.path.dirname(os.path.abspath(__file__))
MANIFEST = os.path.join(HERE, "verifier_manifest.json")


def sha256(path):
    digest = hashlib.sha256()
    with open(path, "rb") as handle:
        for block in iter(lambda: handle.read(1 << 20), b""):
            digest.update(block)
    return digest.hexdigest()


def requirements(entry):
    """Third-party packages an entry needs; empty for the standard-library suite."""
    needed = list(entry.get("requires", []))
    if not needed and not entry.get("stdlib_only", True):
        needed = ["third-party packages"]
    return needed


def command_for(entry):
    """Return the argv for one manifest entry."""
    # "run_path" names a thin wrapper that executes the unmodified verifier.
    path = os.path.join(HERE, entry.get("run_path", entry["path"]))
    folder = os.path.dirname(os.path.join(HERE, entry["path"]))
    flags = ["-I", "-B"] if requirements(entry) else ["-IS", "-B"]
    args = [a.replace("{dir}", folder) for a in entry.get("args", [])]
    return [sys.executable] + flags + [path] + args


def tail(text, count=12):
    lines = text.rstrip().splitlines()
    return "\n".join(lines[-count:])


def run_entry(entry):
    result = {"id": entry["id"], "sha256": entry["sha256"], "status": "FAIL",
              "seconds": 0.0, "reason": "", "key": "", "stdout": "", "stderr": "",
              "returncode": None}
    path = os.path.join(HERE, entry["path"])
    problems = []
    if not os.path.isfile(path):
        result["reason"] = "verifier file missing: " + entry["path"]
        return result
    actual = sha256(path)
    if actual != entry["sha256"]:
        problems.append("SHA-256 mismatch for %s (found %s)" % (entry["path"], actual))
    for item in entry.get("support_files", []):
        support = os.path.join(HERE, item["path"])
        if not os.path.isfile(support):
            problems.append("support file missing: " + item["path"])
        elif sha256(support) != item["sha256"]:
            problems.append("SHA-256 mismatch for support file " + item["path"])
    argv = command_for(entry)
    start = time.time()
    with tempfile.TemporaryDirectory(prefix="verify_all_") as scratch:
        try:
            done = subprocess.run(argv, cwd=scratch, stdin=subprocess.DEVNULL,
                                  stdout=subprocess.PIPE, stderr=subprocess.PIPE,
                                  timeout=entry.get("timeout_s", 3600))
            result["returncode"] = done.returncode
            result["stdout"] = done.stdout.decode("utf-8", "replace")
            result["stderr"] = done.stderr.decode("utf-8", "replace")
            if done.returncode != 0:
                problems.append("exit code %d" % done.returncode)
        except subprocess.TimeoutExpired as expired:
            result["stdout"] = (expired.stdout or b"").decode("utf-8", "replace")
            result["stderr"] = (expired.stderr or b"").decode("utf-8", "replace")
            problems.append("timeout after %d s" % entry.get("timeout_s", 3600))
        except OSError as error:
            problems.append("could not start: %s" % error)
    result["seconds"] = time.time() - start
    expected = entry.get("key_output", "")
    if expected:
        if expected in result["stdout"]:
            result["key"] = expected
        else:
            problems.append("expected key output line not found in stdout")
    if not result["key"]:
        lines = result["stdout"].strip().splitlines()
        result["key"] = lines[-1] if lines else ""
    if problems:
        error_lines = result["stderr"].strip().splitlines()
        if error_lines and result["returncode"] not in (0, None):
            problems.append(error_lines[-1])
        result["reason"] = "; ".join(problems)
    else:
        result["status"] = "PASS"
    return result


def main():
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("--list", action="store_true", help="list manifest entries and exit")
    parser.add_argument("--only", action="append", default=[], metavar="ID",
                        help="replay only this id (may be repeated)")
    parser.add_argument("--report", metavar="FILE", help="write the full log to FILE")
    parser.add_argument("--jobs", type=int, default=1, help="parallel replays (default 1)")
    parser.add_argument("--include-nonstdlib", action="store_true",
                        help="also attempt entries that need third-party packages "
                             "(default: they are named but not replayed)")
    parser.add_argument("--stdlib-only", action="store_true",
                        help="accepted for compatibility; this is the default")
    options = parser.parse_args()

    with open(MANIFEST, encoding="utf-8") as handle:
        manifest = json.load(handle)
    entries = manifest["verifiers"]

    if options.list:
        for entry in entries:
            argv = command_for(entry)
            shown = "python3 " + " ".join(argv[1:3]) + " " + entry.get("run_path", entry["path"])
            if entry.get("args"):
                shown += " " + " ".join(entry["args"])
            if requirements(entry):
                shown += "   [requires: %s; not in the default run]" % ", ".join(requirements(entry))
            print("%-62s %s" % (entry["id"], shown))
        outside = sum(1 for entry in entries if requirements(entry))
        print("%d entries: %d standard library only (default run), %d requiring "
              "third-party packages (only with --include-nonstdlib)"
              % (len(entries), len(entries) - outside, outside))
        return 0

    if options.only:
        known = {entry["id"] for entry in entries}
        unknown = [name for name in options.only if name not in known]
        if unknown:
            print("unknown id(s): " + ", ".join(unknown), file=sys.stderr)
            return 2
        entries = [entry for entry in entries if entry["id"] in options.only]

    # Default: the standard-library suite only.  An entry named with --only, or
    # any entry under --include-nonstdlib, is attempted whatever it requires.
    left_out = []
    if not options.only and not options.include_nonstdlib:
        left_out = [entry for entry in entries if requirements(entry)]
        entries = [entry for entry in entries if not requirements(entry)]
    if options.include_nonstdlib and options.stdlib_only:
        print("--include-nonstdlib and --stdlib-only exclude each other", file=sys.stderr)
        return 2

    started = datetime.datetime.now().astimezone()
    wall = time.time()
    results = []
    with concurrent.futures.ThreadPoolExecutor(max(1, options.jobs)) as pool:
        for result in pool.map(run_entry, entries):
            results.append(result)
            line = "%s  %8.2fs  %s" % (result["status"], result["seconds"], result["id"])
            if result["status"] != "PASS":
                line += "  -- " + result["reason"]
            print(line, flush=True)
    wall = time.time() - wall
    passed = sum(r["status"] == "PASS" for r in results)
    failed = len(results) - passed
    summed = sum(r["seconds"] for r in results)
    summary = ("%d verifiers replayed: %d PASS, %d FAIL; summed verifier time %.1f s, wall time %.1f s"
               % (len(results), passed, failed, summed, wall))
    print(summary)
    if left_out:
        not_replayed = ("NOT REPLAYED: %d verifier%s (outside the standard-library suite): %s. "
                        "Use --include-nonstdlib to attempt."
                        % (len(left_out), "" if len(left_out) == 1 else "s",
                           "; ".join("%s (requires %s)" % (entry["id"], ", ".join(requirements(entry)))
                                     for entry in left_out)))
    else:
        not_replayed = "NOT REPLAYED: none of the selected entries was left out."

    if options.report:
        out = []
        out.append("VERIFICATION REPORT")
        out.append("Date: " + started.strftime("%Y-%m-%d %H:%M:%S %z"))
        out.append("Python: " + sys.version.replace("\n", " "))
        out.append("Executable: " + sys.executable)
        out.append("Platform: " + platform.platform())
        out.append("Command per verifier: python3 -IS -B <verifier> [args], run in a fresh "
                   "empty temporary directory (entries with a \"requires\" list use -I -B "
                   "and are attempted only with --include-nonstdlib or --only)")
        out.append("Parallel jobs: %d" % max(1, options.jobs))
        out.append("Manifest: verifier_manifest.json (%d entries, %d replayed, %d not replayed)"
                   % (len(manifest["verifiers"]), len(results), len(left_out)))
        out.append("")
        out.append("TOTALS: " + summary)
        out.append(not_replayed)
        if failed:
            out.append("FAILED: " + ", ".join(r["id"] for r in results if r["status"] != "PASS"))
        else:
            out.append("FAILED: none")
        out.append("")
        out.append("SUMMARY (status, seconds, id, SHA-256 of verifier file, key output line)")
        for r in results:
            out.append("%s  %8.2f  %s" % (r["status"], r["seconds"], r["id"]))
            out.append("      sha256 " + r["sha256"])
            out.append("      key    " + r["key"])
            if r["status"] != "PASS":
                out.append("      ERROR  " + r["reason"])
        out.append("")
        out.append("FULL LOG")
        for r, entry in zip(results, entries):
            out.append("=" * 78)
            out.append("%s  %s  (%.2f s, exit code %s)" % (r["status"], r["id"], r["seconds"], r["returncode"]))
            out.append("file: " + entry["path"])
            if entry.get("run_path"):
                out.append("run through wrapper: " + entry["run_path"])
            out.append("command: " + entry["command"])
            if r["reason"]:
                out.append("error: " + r["reason"])
            out.append("--- stdout ---")
            out.append(r["stdout"].rstrip())
            out.append("--- stderr ---")
            out.append(r["stderr"].rstrip())
        with open(options.report, "w", encoding="utf-8") as handle:
            handle.write("\n".join(out) + "\n")
        print("report written to " + options.report)
    # Always the last line of the output, so a passing default run cannot be
    # read as a replay of the entries that were left out.
    print(not_replayed)
    return 0 if failed == 0 else 1


if __name__ == "__main__":
    sys.exit(main())
