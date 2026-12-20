# (c) 2026 Vlad-Andrei Pomirleanu
"""Check peak storage and the full clock before enrollment."""

from pilots import begin, record
from local_scale import profile
from omega.runtime import setup
from omega import guards
import sys

if __name__ == "__main__":
    begin()
    data = profile(setup("metal"), int(sys.argv[2]), None, True)
    record(sys.argv[1], dict(timing=data, combined_peak=guards.high_water))
