#!/usr/bin/env -S python3 -SB
# (c) 2026 Vlad-Andrei Pomirleanu
"""Qualification, enrollment, execution and read-only prediction replay."""
import os,sys
sys.dont_write_bytecode=True
import bootstrap
if __name__=='__main__':
    os.environ['SCHUR_METAL']='1' if sys.argv[1:2]==['--stage'] else '0'
    bootstrap.enter()
    from driver import main
    main(sys.argv[1:])
