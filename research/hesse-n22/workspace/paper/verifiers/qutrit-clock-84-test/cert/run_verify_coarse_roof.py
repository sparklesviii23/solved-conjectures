"""Thin wrapper added for the publication package (not part of the archive).

verify_coarse_roof.py imports its sibling module verify_primal.  Under
`python3 -IS` (isolated mode) the script directory is not put on sys.path, so
the unmodified script cannot find that sibling.  This wrapper only adds the
directory to sys.path and then executes the unmodified verify_coarse_roof.py
as __main__.  It changes nothing in the verifier.
"""
import os
import runpy
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
runpy.run_path(os.path.join(HERE, "verify_coarse_roof.py"), run_name="__main__")
