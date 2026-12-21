#!/usr/bin/env -S python3 -SB
# (c) 2026 Vlad-Andrei Pomirleanu
"""Qualification, enrollment, execution and read-only prediction replay."""
import sys
sys.dont_write_bytecode=True
import bootstrap
if __name__=='__main__':bootstrap.enter()
def main(argv):
    from release import campaign,verify_release,write_release,stage
    from seal import LOCK,QUAL,read,enroll,data_check
    from checks import rulebook,qualify,ensure
    if argv==['--precheck']:
        if LOCK.exists():
            from seal import require_test
            require_test();data_check();rulebook();qualify(read(QUAL))
            print('Enrolled qualification verified')
        else:
            from tests.phase1 import execute
            execute()
    elif argv==['--freeze']:
        rulebook();qualify(read(QUAL))
        print('Enrollment',enroll())
    elif argv==['--run']:campaign(False)
    elif argv==['--replay']:campaign(True)
    elif argv==['--publish']:write_release()
    elif argv==['--verify']:verify_release()
    elif len(argv)==3 and argv[0]=='--stage':stage(*argv[1:])
    else:raise SystemExit('Use --precheck, --freeze, --run, --publish, --verify or --replay')
if __name__=='__main__':main(sys.argv[1:])
