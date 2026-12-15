"""Optional Singular replay using graded reverse lexicographic order.

Use the unit and commutativity to reduce the number of systems.
The independent test at rank four is the divisor recurrence.
"""

import subprocess
from functools import lru_cache

import rule
import verify


def check():
    n = 4
    names = ["x" + str(i) for i in range((1 << n) + n * n)]
    checks = 0

    def polynomial(row):
        return "+".join(
            str(c)
            + "".join("*" + names[i] + "^" + str(x) for i, x in enumerate(u) if x)
            for u, c in row.items()
        )

    with subprocess.Popen(
        ["Singular", "-q"], stdin=subprocess.PIPE, stdout=subprocess.PIPE, text=True
    ) as proc:
        proc.stdin.write("ring R=0,(" + ",".join(names) + "),dp;ideal I,K;int a;\n")

        def excluded(generators):
            nonlocal checks
            checks += 1
            equations = ",".join(polynomial(row) for row in generators)
            proc.stdin.write(
                "I=" + equations + ";K=lead(std(I));"
                'for(a=1;a<=size(K);a++){print(string(leadexp(K[a])));};print("done");\n'
            )
            proc.stdin.flush()
            ans = []
            while True:
                line = proc.stdout.readline().strip()
                if line == "done":
                    return tuple(ans)
                if not line:
                    raise RuntimeError("Missing leading terms")
                exponents = tuple(map(int, line.split(",")))
                assert len(exponents) == len(names)
                ans.append(exponents)

        @lru_cache(None)
        def ordered(a, b, v):
            if a == 0:
                return {(0,) * n: 1} if b == v else {}
            return rule.coefficient(n, b, a, v)

        old_excluded = rule.excluded
        old_coefficient = verify.coefficient
        try:
            rule.excluded = excluded
            verify.coefficient = lambda n, a, b, v: ordered(min(a, b), max(a, b), v)
            verify.verify(n)
        finally:
            rule.excluded = old_excluded
            verify.coefficient = old_coefficient
            proc.stdin.write("quit;\n")
            proc.stdin.flush()
    assert checks == 430
    print(f"{checks} systems after the unit, symmetry, degree and diagram reductions.")


if __name__ == "__main__":
    check()
