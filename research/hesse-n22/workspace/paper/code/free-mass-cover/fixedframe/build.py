"""Package the exact replay and the data it consumes."""
from pathlib import Path
from zipfile import ZipFile,ZIP_DEFLATED
from textwrap import dedent

root=Path(__file__).resolve().parent
with ZipFile(root/'verify_fixed_frame.pyz','w',ZIP_DEFLATED) as archive:
    archive.write(root/'verify.py','verify.py')
    archive.write(root/'comparison.json','comparison.json')
    archive.write(root/'near_tie_dual.json','near_tie_dual.json')
    for fixture in ['deleted_tuple.json','reweighted_tuple.json']:
        archive.write(root/'gram'/fixture,'sources/'+fixture)
    for path in sorted((root/'data').glob('*.json')):
        archive.write(path,'data/'+path.name)
    archive.writestr('__main__.py',dedent("""\
        import json,sys,zipfile
        from verify import calibrate,check_data,compare,reject_near_tie
        if not __debug__:
            raise RuntimeError('Enable assertions.')
        with zipfile.ZipFile(sys.argv[0]) as archive:
            def read(path):
                return json.loads(archive.read(path))
            calibrate()
            files=sorted(f for f in archive.namelist() if f.startswith('data/') and f.endswith('.json'))
            assert len(files)==18
            for f in files:
                data=read(f)
                rays=read('sources/'+data['physical_reference']['file'])['rays'] if 'physical_reference' in data else None
                check_data(data,rays)
            compare(read('comparison.json'),read('data/physical_wh_4_5.json'),read('data/wh_4_5.json'))
            reject_near_tie(read('near_tie_dual.json'))
        print('All fixed-frame integer and interval checks passed.')
    """))
