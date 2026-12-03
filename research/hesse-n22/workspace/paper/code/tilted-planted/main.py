import sys,zipfile,json,gzip,tempfile,subprocess
from fractions import Fraction as F
from pathlib import Path
from contacts import certify
from check_tilt import frame_check,planes,tuple_frames
from universal import verify_cover
def main():
    if not __debug__:raise ValueError('assertions required')
    with zipfile.ZipFile(sys.argv[0]) as z:
        from identities import check
        check()
        planes(z)
        verify_cover(json.loads(z.read('dispersion.json')))
        from master_ladder import check_tetra
        from verify_dual_polar import benchmarks,certify_weights
        check_tetra();benchmarks()
        for d,u,a,b in ((3,'.757','.715','-.056'),(4,'.723','.765','-.021')):
            certify_weights(d,F(u),F(a),F(b))
        fresh_primal=json.loads(gzip.decompress(z.read('fresh_primal.gz')))
        assert len(fresh_primal)==216
        for d in (3,4):
            for file,count,floor in [(f'cert{d}.json.gz',{3:96,4:108}[d],{3:'.924532',4:'.898694'}[d]),('fresh.gz',{3:72,4:144}[d],{3:'.930751',4:'.912977'}[d])]:
                rows=[r for r in json.loads(gzip.decompress(z.read(file))) if r.get('d',d)==d]
                assert len(rows)==count
                if file=='fresh.gz':assert all(sum(r['n']==n for r in rows)==12 for n in range(d+1,d*d+1))
                assert min(certify(r,d,file=='fresh.gz') for r in rows)>F(floor)
                certs=(fresh_primal[:72] if d==3 else fresh_primal[72:]) if file=='fresh.gz' else json.loads(gzip.decompress(z.read(f'primal{d}.gz')))
                tuple_frames(rows,certs)
                print(file,d,count,'contact above',floor,'and all corresponding frames above dimensional target',flush=True)
        names=json.loads(z.read('names.json'));assert len(set(names))==len(names)==52
        for key in names:
            if key in ('tet','axial-3-500','double','hesse','flaghesse','sicsic'):continue
            rec=json.loads(gzip.decompress(z.read(key+'.gz')))
            assert rec['name']==key
            d=len(rec['frame'][0][0])
            bound=frame_check(rec)
            limit=F('.793129' if d==3 else '.782331')
            if key=='walk-3-9':limit=F('.79518')
            if key=='axial-3-200':limit=F('.79346')
            assert bound>limit,(key,float(bound))
        print('52 frame cases complete; qutrit floor equals t3.')
        with tempfile.TemporaryDirectory() as tmp:
            inp=Path(tmp)/'input.pyz';inp.write_bytes(z.read('input.pyz'))
            subprocess.run([sys.executable,'-IS',str(inp)],check=True,cwd=tmp,stdout=subprocess.PIPE)
        print('External recursion input replayed.')
main()
