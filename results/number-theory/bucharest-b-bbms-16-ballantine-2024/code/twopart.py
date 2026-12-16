# Replay: python3 -I code/twopart.py
# a_d(n) = number of two-part partitions (a,b), a>=b>=1, a+b=n, with pre_2((a,b)) = (ab) d-regular.
# Checks: a_d(n) equals the Conjecture 16 table for d=2,3,4 (1<=n<=5000);
#         for d=5 the printed column equals a_5(n-1), not a_5(n).
exec(open(__file__.replace('twopart.py', 'check16.py')).read().split('N = 32')[0])
def a(d, n): return sum(1 for b in range(1, n // 2 + 1) if (b * (n - b)) % d)
for d in (2, 3, 4):
    print(d, 'mismatches a_d(n) vs table, n<=5000:', sum(a(d, n) != table(n, d) for n in range(1, 5001)))
print(5, 'mismatches a_5(n) vs table:', sum(a(5, n) != table(n, 5) for n in range(1, 5001)),
      '| mismatches a_5(n-1) vs table:', sum(a(5, n - 1) != table(n, 5) for n in range(1, 5001)))
