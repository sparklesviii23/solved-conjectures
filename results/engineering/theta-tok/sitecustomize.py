# (c) 2026 Vlad-Andrei Pomirleanu
"""Process-wide offline boundary. Install before importing numerical libraries."""
import os
import sys

sys.dont_write_bytecode = True
os.environ.update(PYTHONDONTWRITEBYTECODE="1", OMP_NUM_THREADS="1",
                  OPENBLAS_NUM_THREADS="1", MKL_NUM_THREADS="1", MPLBACKEND="Agg")
REJECTED = []

def deny_network(event, args):
    if event.startswith("socket.") and event not in {"socket.__new__", "socket.gethostname"}:
        REJECTED.append(event)
        raise PermissionError("Offline protocol")

sys.addaudithook(deny_network)
OFFLINE = True
ACTIVE = OFFLINE
ATTEMPTS = REJECTED
