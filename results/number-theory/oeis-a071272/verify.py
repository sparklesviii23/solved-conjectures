#!/usr/bin/env python3
"""Generate and replay the A071272 classification, using the standard library."""
import argparse
from itertools import product

def digits(n, base):
    if n <= 0 or base < 2:
        raise ValueError("expected n > 0 and base >= 2")
    out = []
    while n:
        n, d = divmod(n, base)
        out.append(d)
    return out

def shift_rule(n, base=10, shift=1):
    if base < 3 or shift < 1:
        raise ValueError("expected base >= 3 and shift >= 1")
    if n <= 0:
        return False
    d = digits(n, base)
    return d == d[::-1] and all(d[i] + d[i-shift] < base for i in range(shift, len(d)))

def is_term(n):
    return n > 0 and len(str(n)) % 2 == 1 and shift_rule(n)

def direct(n):
    d, out = str(n), str(11*n)
    return n > 0 and d == d[::-1] and out == out[::-1] and len(out) % 2 == 0

def palindromes(max_digits):
    for length in range(1, max_digits + 1):
        k = (length + 1) // 2
        for seed in range(10**(k-1), 10**k):
            s = str(seed)
            yield int(s + s[:length//2][::-1])

def counts(k_max):
    v = [1] * 10
    for _ in range(k_max + 1):
        yield sum(v[1:])
        v = [sum(v[:10-i]) for i in range(10)]

def replay(max_digits):
    empirical = [0] * ((max_digits+1)//2)
    n_checked = 0
    for n in palindromes(max_digits):
        candidate = is_term(n)
        assert candidate == direct(n), n
        if candidate:
            empirical[len(str(n))//2] += 1
        n_checked += 1
    assert empirical == list(counts(len(empirical)-1))
    assert not is_term(19091) and 19091*11 == 210001
    shifted = 0
    for b in range(3,11):
        for length in range(1,7):
            for h in product(range(b), repeat=(length+1)//2):
                if h[0] == 0:
                    continue
                d = h + h[:length//2][::-1]
                n = sum(a*b**i for i,a in enumerate(d))
                for s in range(1,length+2):
                    out = digits((b**s+1)*n,b)
                    assert shift_rule(n,b,s) == (out == out[::-1]), (b,s,n)
                    shifted += 1
    print(f"Verified {n_checked:,} positive decimal palindromes through {max_digits} digits.")
    print(f"Verified {shifted:,} shifted cases in bases 3–10.")
    print("Odd-length input counts:", ", ".join(map(str,empirical)))

if __name__ == "__main__":
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("--max-digits", type=int, default=12)
    modes = p.add_mutually_exclusive_group()
    modes.add_argument("--test", type=int, help="classify one integer")
    modes.add_argument("--list", action="store_true", help="list qualifying numbers")
    args = p.parse_args()
    if args.max_digits < 1:
        p.error("max-digits must be at least one")
    if args.test is not None:
        print(is_term(args.test))
    elif args.list:
        for n in palindromes(args.max_digits):
            if is_term(n):
                print(n)
    else:
        replay(args.max_digits)
