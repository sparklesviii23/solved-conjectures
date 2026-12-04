#!/usr/bin/env python3
"""Run rnadesign on every K_3 target found in fixtures/*.txt (copied from the
prior project's results/).  Writes runs/fixtures_results.jsonl and a summary.
Replay: python3 run_fixtures.py [--c-limit 1500] [--py-limit 300]"""
import glob
import json
import os
import re
import sys
import time

import rnadesign as R

c_limit = int(sys.argv[sys.argv.index('--c-limit') + 1]) if '--c-limit' in sys.argv else 1500
py_limit = int(sys.argv[sys.argv.index('--py-limit') + 1]) if '--py-limit' in sys.argv else 300
os.makedirs('runs', exist_ok=True)
seen = set()
summary = {}
with open('runs/fixtures_results.jsonl', 'w') as out:
    for path in sorted(glob.glob('fixtures/*.txt')):
        for line in open(path):
            for db in re.findall(r'[().]{4,}', line):
                if db in seen:
                    continue
                seen.add(db)
                try:
                    t = R.Target(db)
                except R.InputError:
                    continue
                if not t.classify(3)['in_class']:
                    summary.setdefault('skipped_outside_K3', 0)
                    summary['skipped_outside_K3'] += 1
                    continue
                t0 = time.time()
                r = R.design(db, py_limit=py_limit, c_limit=c_limit, node_limit=10 ** 6)
                rec = {'file': os.path.basename(path), 'n': t.n, 'pairs': len(t.pairs),
                       'depth': t.D, 'status': r['status'], 'method': r['search']['method'],
                       'bb_nodes': r['search']['bb_nodes'], 'dp_calls': r['search']['dp_calls'],
                       'seconds': round(time.time() - t0, 3),
                       'counted': r.get('verification', {}).get('verified'),
                       'target_sha_prefix': __import__('hashlib').sha256(db.encode()).hexdigest()[:12]}
                if t.n <= 1000:
                    rec['target'] = db
                    rec['sequence'] = r.get('sequence')
                out.write(json.dumps(rec) + '\n')
                out.flush()
                key = rec['status']
                summary[key] = summary.get(key, 0) + 1
                m = rec['method'].split(' (')[0]
                summary['method:' + m] = summary.get('method:' + m, 0) + 1
                if rec['counted'] is True:
                    summary['exactly_counted'] = summary.get('exactly_counted', 0) + 1
                summary['max_n'] = max(summary.get('max_n', 0), t.n)
                summary['max_bb_nodes'] = max(summary.get('max_bb_nodes', 0), rec['bb_nodes'])
                if rec['status'] != 'designed':
                    print('NOT DESIGNED', rec, flush=True)
print(json.dumps(summary, indent=1, sort_keys=True))
json.dump(summary, open('runs/fixtures_summary.json', 'w'), indent=1, sort_keys=True)
