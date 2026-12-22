#!/usr/bin/env -S python3 -SB
# (c) 2026 Vlad-Andrei Pomirleanu
"""Verify the frozen public file inventory, guards, figures and results."""
import os,sys
sys.dont_write_bytecode=True
import bootstrap
if __name__=='__main__':
    os.environ['SCHUR_METAL']='0'
    bootstrap.enter()
    from publication import verify
    verify()
