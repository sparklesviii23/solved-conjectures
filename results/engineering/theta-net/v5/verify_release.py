#!/usr/bin/env -S python3 -SB
# (c) 2026 Vlad-Andrei Pomirleanu
"""Run the qualification, locked evaluation, or prediction replay."""
import os,sys
sys.dont_write_bytecode=True
import bootstrap
if __name__=='__main__':
    os.environ['SCHUR_METAL']='1'
    bootstrap.enter()
    from driver import main
    main(sys.argv[1:])
