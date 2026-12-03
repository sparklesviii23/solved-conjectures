"""Build and replay the exact rational normalized-minimum profiles."""
from pathlib import Path
from zipfile import ZipFile,ZIP_DEFLATED
from textwrap import dedent

p=Path(__file__).resolve().parent
with ZipFile(p/'verify_pair_cover.pyz','w',ZIP_DEFLATED) as z:
    z.write(p/'verify.py','verify.py')
    z.write(p/'Pair-cover.md','Pair-cover.md')
    z.write(p.parents[2]/'free-mass-cover/recovery/Polar-pairs.md','Polar-pairs.md')
    z.write(p.parents[2]/'joint-certificates/qutrit-moments/check.py','star_base.py')
    for cert in sorted((p/'profiles').glob('*.json')):
        z.write(cert,'profiles/'+cert.name)
    z.writestr('__main__.py',dedent("""\
        import json,sys,zipfile
        from fractions import Fraction as F
        from verify import verify,small_tail
        from star_base import check,parameters,STAR
        if not __debug__:raise RuntimeError("Enable assertions.")
        check(parameters(STAR),F(2703,4000),True)
        verified={}
        with zipfile.ZipFile(sys.argv[0]) as certs:
            for f in certs.namelist():
                if f.startswith('profiles/') and f.endswith('.json'):
                    v,ml,mh=verify(json.loads(certs.read(f)))
                    verified.setdefault(v,[]).append((ml,mh))
        assert verified
        for v,bands in verified.items():
            covered=[]
            for a,b in sorted(bands):
                if covered and covered[-1][1]>=a:
                    covered[-1][1]=max(b,covered[-1][1])
                else:
                    covered.append([a,b])
            print('Certified normalized-minimum intervals at',v,[(str(a),str(b)) for a,b in covered])
            assert len(covered)==1 and covered[0][0]<=small_tail(v) and covered[0][1]>=1
            print('Unrestricted qutrit projective simulability certified at',v)
    """))
