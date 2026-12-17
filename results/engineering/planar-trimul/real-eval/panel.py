"""© 2026 Vlad-Andrei Pomirleanu."""
import json
from pathlib import Path
from src.nucleo_planar_wrapper import predict
panel={}
for name,tag in zip('10ZT 9YN7 9K9G 11EH 9G4Q 9G4R'.split(),'mol9 9yn7 9k9g mol13 9g4qmono 9g4r'.split()):
    file=Path('../nucleo-crack/results/five_model/inputs',tag+'.json')
    seq=json.loads(file.read_text())[0]['sequences'][0]['rnaSequence']['sequence']
    panel[name]=dict(predict(seq),source=str(file),tag=tag)
for entry in Path('results/4V9D.fasta').read_text().split('>'):
    if '16S rRNA' in entry or '23S rRNA' in entry:
        n=512 if '16S' in entry else 1024
        key=entry.split('|')[0]
        seq=''.join(entry.splitlines()[1:])[:n]
        assert len(seq)==n and set(seq)<=set('ACGU')
        panel[key]=dict(predict(seq),source=entry.splitlines()[0],interval=[1,n])
Path('results/panel.json').write_text(json.dumps(panel))
print([(k,len(v['sequence']),len(v['pairs'])) for k,v in panel.items()])
