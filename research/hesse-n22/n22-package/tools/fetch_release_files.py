#!/usr/bin/env python3
"""Fetch single files from the public 2026-12-02 research release without downloading whole ZIPs.

Reads each ZIP's central directory with HTTP range requests, extracts the requested
members, and checks every extracted file against the release manifest (SHA-256).
Standard library only. Usage:

    python3 -I fetch_release_files.py OUTDIR PATH [PATH ...]

PATH is a manifest path such as try/low-outcome/nodes3.json.gz.
Exit status is nonzero if a file is missing or a hash differs.
"""
import hashlib
import struct
import sys
import urllib.request
import zlib

REPO = "sparklesviii23/solved-conjectures"
TAG = "hesse-research-2026-12-02"
ASSETS = [f"hesse-0{i}.zip" for i in range(1, 7)]
BASE = f"https://github.com/{REPO}/releases/download/{TAG}/"


def get(url, start=None, end=None):
    req = urllib.request.Request(url, headers={"User-Agent": "n22-package-fetch"})
    if start is not None:
        req.add_header("Range", f"bytes={start}-{end}")
    with urllib.request.urlopen(req, timeout=120) as r:
        return r.read(), r.headers


def size_of(url):
    data, headers = get(url, 0, 0)
    return int(headers["Content-Range"].split("/")[1])


def central_directory(url):
    total = size_of(url)
    tail_len = min(total, 1 << 20)
    tail, _ = get(url, total - tail_len, total - 1)
    i = tail.rfind(b"PK\x05\x06")
    assert i >= 0, "no end of central directory"
    cd_size, cd_off = struct.unpack("<II", tail[i + 12:i + 20])
    if cd_off == 0xFFFFFFFF or cd_size == 0xFFFFFFFF:  # ZIP64
        j = tail.rfind(b"PK\x06\x06")
        assert j >= 0, "no zip64 end record"
        cd_size, cd_off = struct.unpack("<QQ", tail[j + 40:j + 56])
    cd, _ = get(url, cd_off, cd_off + cd_size - 1)
    entries, p = {}, 0
    while p < len(cd) and cd[p:p + 4] == b"PK\x01\x02":
        method, = struct.unpack("<H", cd[p + 10:p + 12])
        csize, usize = struct.unpack("<II", cd[p + 20:p + 28])
        nlen, elen, clen = struct.unpack("<HHH", cd[p + 28:p + 34])
        off, = struct.unpack("<I", cd[p + 42:p + 46])
        name = cd[p + 46:p + 46 + nlen].decode("utf-8")
        extra = cd[p + 46 + nlen:p + 46 + nlen + elen]
        q = 0
        while q + 4 <= len(extra):  # ZIP64 extra field
            tag, ln = struct.unpack("<HH", extra[q:q + 4])
            if tag == 1:
                vals = list(struct.unpack("<" + "Q" * (ln // 8), extra[q + 4:q + 4 + ln]))
                if usize == 0xFFFFFFFF: usize = vals.pop(0)
                if csize == 0xFFFFFFFF: csize = vals.pop(0)
                if off == 0xFFFFFFFF: off = vals.pop(0)
            q += 4 + ln
        entries[name] = (method, csize, usize, off)
        p += 46 + nlen + elen + clen
    return entries


def extract(url, entry):
    method, csize, usize, off = entry
    head, _ = get(url, off, off + 29)
    nlen, elen = struct.unpack("<HH", head[26:30])
    start = off + 30 + nlen + elen
    data, _ = get(url, start, start + csize - 1)
    if method == 0:
        return data
    assert method == 8, f"unsupported compression {method}"
    return zlib.decompress(data, -15)


def main():
    outdir, wanted = sys.argv[1], sys.argv[2:]
    manifest_raw, _ = get(BASE + "hesse-manifest.sha256")
    manifest = {}
    for line in manifest_raw.decode().splitlines():
        h, _, path = line.partition("  ")
        manifest[path] = h
    remaining = set(wanted)
    for asset in ASSETS:
        if not remaining:
            break
        url = BASE + asset
        entries = central_directory(url)
        for path in sorted(remaining):
            hits = [n for n in entries if n == path or n.endswith("/" + path)]
            if not hits:
                continue
            data = extract(url, entries[hits[0]])
            digest = hashlib.sha256(data).hexdigest()
            assert digest == manifest[path], f"hash mismatch for {path}"
            import os
            dest = os.path.join(outdir, path)
            os.makedirs(os.path.dirname(dest), exist_ok=True)
            with open(dest, "wb") as f:
                f.write(data)
            print(f"{digest}  {path}  (from {TAG}/{asset}: {hits[0]})", flush=True)
            remaining.discard(path)
    if remaining:
        print("MISSING:", " ".join(sorted(remaining)), file=sys.stderr)
        sys.exit(1)


if __name__ == "__main__":
    main()
