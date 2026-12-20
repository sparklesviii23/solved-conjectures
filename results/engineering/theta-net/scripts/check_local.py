# (c) 2026 Vlad-Andrei Pomirleanu
"""Run selected development fixtures under the local guard."""

from pilots import begin
import sys
import pytest

if __name__ == "__main__":
    begin()
    sys.exit(pytest.main(["-q", "--tb=short", "-p", "no:cacheprovider", *sys.argv[1:]]))
