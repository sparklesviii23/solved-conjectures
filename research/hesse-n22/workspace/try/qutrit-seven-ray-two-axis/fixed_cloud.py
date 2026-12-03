"""Fit exact anchored-rotation proof records on retrieved GPU hard geometries."""
from pathlib import Path
import json
from fixed_fit import fit,ROOT
def main():
    records=json.loads((ROOT/'fixed_records.json').read_text())
    known={r['name']:r for r in records}
    signatures={json.dumps(r['r'],separators=(',',':')):r['name'] for r in records if '-core' not in r['name']}
    provenance=[]
    for src in ('rotation-results.json','targeted-results.json'):
        file=ROOT/src
        if not file.exists():continue
        output=json.loads(file.read_text())
        rank={}
        for q in ('g1','weighted'):
            for j,h in enumerate(sorted(output['hard'],key=lambda t:t[q])):
                rank[h['name']]=h
        for n,h in rank.items():
            case=dict(h['geometry']);sig=json.dumps(case['r'],separators=(',',':'))
            if sig not in signatures:
                pref=('cloud-main-' if src.startswith('rotation') else 'cloud-targeted-')
                case['name']=pref+n
                got=fit(case)
                if got:
                    signatures[sig]=got['name']
                    known[got['name']]=got
            name=signatures.get(sig)
            provenance.append(dict(file=src,name=n,g1=h['g1'],weighted=h['weighted'],certificate=name))
    assert provenance
    (ROOT/'fixed_records.json').write_text(json.dumps(list(known.values()),separators=(',',':')))
    (ROOT/'fixed_cloud_index.json').write_text(json.dumps(provenance,indent=2))
if __name__=='__main__':main()
