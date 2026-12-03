"""Cache deterministic, JSON-valued exact computations within one job."""

import hashlib
import inspect
import json
import os
import sys
from pathlib import Path
from tempfile import NamedTemporaryFile


def cached_exact(compute, params, *, inputs=()):
    """Call compute(params), with all imported code and data declared in inputs."""
    source = inspect.getsourcefile(compute)
    if source is None:
        raise ValueError("The computation must be defined in a Python source file.")
    files = {Path(path).resolve() for path in (*inputs, source, __file__)}
    fingerprint = {
        "function": compute.__qualname__,
        "python": sys.version,
        "params": params,
        "inputs": [(str(path), hashlib.sha256(path.read_bytes()).hexdigest())
                   for path in sorted(files)],
    }
    key = hashlib.sha256(json.dumps(fingerprint, sort_keys=True, allow_nan=False).encode()).hexdigest()
    cache = Path(__file__).resolve().parent / ".exact-cache"
    cache.mkdir(exist_ok=True)
    target = cache / f"{key}.json"
    try:
        return json.loads(target.read_text(encoding="utf-8"))
    except (FileNotFoundError, ValueError):
        pass

    result = json.dumps(compute(params), allow_nan=False)
    with NamedTemporaryFile(mode="w", encoding="utf-8", dir=cache, delete=False) as temp:
        temporary = Path(temp.name)
        try:
            temp.write(result)
            temp.close()
            os.replace(temporary, target)
        finally:
            temporary.unlink(missing_ok=True)
    return json.loads(result)
