"""Cross-check (3) by independently enumerating viable prefix states."""
def check(n, end):
    states = {(n, 0)}
    finite, patterns = set(), set()
    for i in range(n+1, end + end.bit_length() + 1):
        next_states = set()
        for r,last_zero in states:
            for digit in (0,1):
                y = 2*r - i*digit
                if y==0 and i<=end:
                    finite.add(i)
                if not 0<y<i+2:
                    continue
                j=last_zero if digit else i
                next_states.add((y,j))
                m=i-j
                if 0<j<=end and j%2==0 and m>=1 and (1<<(m+1))<=i+1<(1<<(m+2)):
                    patterns.add(j)
        states = next_states
    assert finite == patterns, (n, finite ^ patterns)
    return len(finite)


if __name__ == '__main__':
    total = sum(check(n,4096) for n in range(2,257))
    print("PASS all candidate endpoints through 4096 for starts 2..256.", total, "distinct start/end pairs.")
