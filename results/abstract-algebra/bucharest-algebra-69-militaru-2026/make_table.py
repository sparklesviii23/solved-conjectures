"""Write the results table into constructions.md (between the TABLE markers)."""
import sys, os, json
from collections import Counter
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from groups import load_library

here = os.path.dirname(os.path.abspath(__file__))
lib = load_library(32)
recs = [json.loads(l) for l in open(os.path.join(here, 'search_results.jsonl'))]
cert = {(c['order'], c['idx']): c['cert'] for c in json.load(open(os.path.join(here, 'verify_results.json')))}
lines = ["| group | name | Z | G' | element orders | status | quandle found (orbit sizes) | Theorem C certificate |",
         "|---|---|---|---|---|---|---|---|"]
summ = Counter()
for r in recs:
    G = lib[r['order']][r['idx'] - 1]
    if r['abelian']:
        summ['abelian'] += 1
        continue
    o = Counter(G.orders())
    prof = " ".join("%d:%d" % (k, o[k]) for k in sorted(o) if k > 1)
    st = r['status']
    sol = r.get('solution')
    c = cert.get((r['order'], r['idx'])) or {}
    if sol:
        orb = "+".join(str(d['size']) for d in sol['data'])
        q = "%d = %s" % (sol['npts'], orb)
        tc = []
        for key in ('solution', 'solution_thmC'):
            if key in c:
                tc.append("%s pts: %s" % (c[key]['pts'], 'Stab=Inn' if c[key]['thmC'] else ('n/a' if c[key]['thmC'] is None else 'NO')))
        tcs = "; ".join(tc)
        summ['realized'] += 1
        st = 'realized'
    else:
        q, tcs = '-', '-'
        summ['excluded' if st.startswith('EXCLUDED') else 'undecided'] += 1
        st = st.replace('EXCLUDED', 'excluded')
    lines.append("| %d#%d | %s | %d | %d | %s | %s | %s | %s |" % (r['order'], r['idx'], r['name'], len(G.center()),
                 len(G.derived()), prof, st, q, tcs))
head = ("Nonabelian groups of order <= 32 (abelian ones: %d, all realized by Corollary 3.2 of the source). "
        "Totals over all orders <= 32: realized %d (incl. abelian), excluded %d, undecided %d. "
        "`n#k` is the k-th group of order n in `smallgroups_le32.json` (local numbering, not the GAP library). "
        "'element orders' lists order:count. 'Theorem C certificate' = Stab(S) = Inn(G) checked in Aut(G); "
        "'n/a' = the d-values do not generate G (certificate is then the exact count only)."
        % (summ['abelian'], summ['realized'] + summ['abelian'], summ['excluded'], summ['undecided']))
table = head + "\n\n" + "\n".join(lines) + "\n"
p = os.path.join(here, 'constructions.md')
s = open(p).read()
a, b = "<!-- TABLE START -->", "<!-- TABLE END -->"
if a in s:
    pre = s.split(a)[0]
    post = s.split(b)[1]
    s = pre + a + "\n" + table + b + post
else:
    s = s.replace("RESULTS_TABLE_PLACEHOLDER", "## 6. Table\n\n" + a + "\n" + table + b + "\n")
open(p, 'w').write(s)
print(head)
