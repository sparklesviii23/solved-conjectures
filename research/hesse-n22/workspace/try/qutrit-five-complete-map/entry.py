"""Entry point of the portable proof archive."""
import pathlib
import subprocess
import sys
import tempfile
import zipfile
if not __debug__:
    raise RuntimeError("Enable Python assertions")
MUTATIONS=['missing-cell','open-cell','missing-angle','slot','threshold','repair','radius','dual']
PROOFS=[
 'proofs/verify_five_global.pyz','proofs/qutrit-unrestricted-lift/verify_lift.pyz',
 'proofs/qutrit-five-equal-cover/verify_equal_five.pyz','proofs/qutrit-five-band-585/verify_band_585.pyz',
 'proofs/qutrit-five-two-pair-580/verify_two_pair_family.pyz','proofs/qutrit-five-global-075/region.py',
 'proofs/qutrit-five-global-075/verify.py','proofs/qutrit-five-global-075/verify_fibre.py',
 'proofs/qutrit-five-interpolation/verify.py','proofs/qutrit-five-joint-deletions-580/verify_joint_cell.pyz',
 'proofs/qutrit-five-joint-deletions-580/verify_obstruction_direct.pyz','four/check.py','audit.py']
def main():
    args=sys.argv[1:]
    if args and args!=['--mutations'] and args[0] not in MUTATIONS:
        raise SystemExit('Use --mutations to run every fault injection.')
    with tempfile.TemporaryDirectory(dir='/tmp') as tmp:
        with zipfile.ZipFile(sys.argv[0]) as z:
            z.extractall(tmp)
        local=pathlib.Path(tmp)
        if args==['--mutations']:
            for m in MUTATIONS:
                proc=subprocess.run([sys.executable,'-IS',str(local/'audit.py'),m],cwd=tmp,capture_output=True,text=True)
                if proc.returncode==0 or 'AssertionError' not in proc.stderr:
                    raise RuntimeError((m,proc.stdout,proc.stderr))
                print('REJECTED',m,flush=True)
        else:
            for name in (['audit.py'] if args else PROOFS):
                subprocess.run([sys.executable,'-IS',str(local/name),*args],cwd=tmp,check=True)
if __name__=='__main__':main()
