"""Standalone exact archive replay for the equal-weight polar majorant."""
from fractions import Fraction as F
from zipfile import ZipFile
import json
import sys

import audit
import contract
import control
import envelope
import joint
import parseval
import phase
import verify_construction
import verify_obstruction


def main():
    if not __debug__:
        raise RuntimeError("Replay requires assertions to be enabled.")
    if len(sys.argv)>1 and sys.argv[1:]!=['--new-only']:
        raise SystemExit('Usage: python3 -IS verify_polar_majorant.pyz [--new-only]')
    with ZipFile(sys.argv[0]) as archive:
        baseline=archive.read('baseline.pyz')
        collision=json.loads(archive.read('collision.json'))
        high=[json.loads(archive.read(name)) for name in sorted(archive.namelist()) if name.startswith('high_')]
    verify_obstruction.main()
    verify_construction.main()
    parseval.verify()
    assert envelope.replay()==(F(179,2250),F(1463,18000))
    contract.verify_rows()
    phase.verify()
    joint.replay_joint()
    control.replay()
    full=len(sys.argv)==1
    rows=audit.verified_ranges(baseline,collision,high,run_archived=full)
    expected={
        F(3,4):[(0,F(19539,100000))],
        F(147,200):[(0,F(23859,100000))],
        F(29,40):[(0,F(27301,100000)),(F(189,200),1)],
        F(143,200):[(0,F(3887,12500)),(F(69,100),1)],
    }
    for level,covered in expected.items():
        assert audit.merge(rows,level)==covered
    if full:
        assert audit.merge(rows,F(177,250))==[(0,1)]
        print('Unrestricted qutrit floor certified at 177/250. No gap-free improvement on the four trial levels.')
    else:
        print('New bounds verified; the archived unrestricted theorem was skipped.')


if __name__=='__main__':
    main()
