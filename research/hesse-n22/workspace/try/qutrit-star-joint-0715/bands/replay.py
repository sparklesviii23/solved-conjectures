"""Replay only exact certificates embedded in the enclosing archive."""
import json

def verify(archive):
    from .band_checker import verify_profile
    results = []
    for name in sorted(archive.namelist()):
        if not name.startswith("bands/cert/") or not name.endswith(".json"):
            continue
        results.append(verify_profile(json.loads(archive.read(name))))
    return results
