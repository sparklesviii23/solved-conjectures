#!/usr/bin/env -S python3 -SB
# (c) 2026 Vlad-Andrei Pomirleanu
"""Check the inventory, enrollment, execution matrix, resources and publication."""
import os,sys
sys.dont_write_bytecode=True
import bootstrap
if __name__=='__main__':
    os.environ['SCHUR_METAL']='1'
    bootstrap.enter()
    from publication import verify
    verify()
