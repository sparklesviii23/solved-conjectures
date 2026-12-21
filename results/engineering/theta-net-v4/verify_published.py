#!/usr/bin/env -S python3 -SB
# (c) 2026 Vlad-Andrei Pomirleanu
"""Verify byte custody, release completeness, checks and measured summaries."""
import sys
sys.dont_write_bytecode=True
import bootstrap
if __name__=='__main__':
    bootstrap.enter()
    from release import verify_release
    verify_release()
