# Equality frequencies of hdepth(S/I_n)=hdepth(S/J_n) and hdepth(I_n)=hdepth(J_n) by blocks of n. Replay: python3 -I blocks.py hd2000.jsonl hd4000.jsonl
import json, sys
R = sorted((json.loads(l) for f in sys.argv[1:] for l in open(f)), key=lambda r: r['n'])
R = [r for i, r in enumerate(R) if i == 0 or r['n'] != R[i-1]['n']]
N = R[-1]['n']; print('n = 3..%d, %d values' % (N, len(R)))
for lo in range(1, N, 500):
    S = [r for r in R if lo <= r['n'] < lo+500]
    print('[%d,%d): quot eq %.4f  ideal eq %.4f' % (lo, lo+500, sum(r['hSI']==r['hSJ'] for r in S)/len(S), sum(r['hI']==r['hJ'] for r in S)/len(S)))
for lo in (3, 1000):
    S = [r for r in R if r['n'] >= lo]
    print('n>=%d overall: quot eq %.4f ideal eq %.4f' % (lo, sum(r['hSI']==r['hSJ'] for r in S)/len(S), sum(r['hI']==r['hJ'] for r in S)/len(S)))
print('outside {0,1}:', [r['n'] for r in R if r['hSI']-r['hSJ'] not in (0,1) or r['hI']-r['hJ'] not in (0,1)])
print('3.7 / 3.16(3) failures:', [r['n'] for r in R if r['hI'] < (2*r['n']+1)//3 or r['hJ'] < (2*r['n'])//3])
