# Full standard-library replay of the pure-anchor certificate

**Exact computer-assisted result.** The alternative integer implementation completed the [pure-anchor proof](../qutrit-pure-anchor-polynomials/Result.md) at visibility .79313 for any number of labels provided a rank-one cost is available. The [complete log](standalone.log) records all four regions. No new unrestricted bound follows.

| Region | Boxes | Matrix controls |
|---|---:|---:|
| Outer | 42,784 | 55,448,064 |
| Low | 187 | 242,352 |
| Mixed | 497 | 644,112 |
| High | 1,282 | 1,661,472 |
| Total | 44,750 | 57,996,000 |

This implementation uses Python arbitrary-precision integers and shares the polynomial definitions and tree parser with the fast checker. The isolated run began before the publication whitespace cleanup. [File comparison](comparison.log) found 27 identical files and 19 Python files differing only by trailing whitespace with identical parsed syntax. Two unused discovery scripts were absent from the published archive. The [manifest](sha256.txt) gives SHA-256 digests of the 46 corresponding published files. The certificate data are identical. Use the three adjacent proof directories in the checkout.

~~~sh
shasum -a 256 -c sha256.txt
cd ../qutrit-pure-anchor-polynomials
python3 -IS algebra.py
python3 -IS obstruction.py
CHECK_WORKERS=6 python3 -IS standalone.py
~~~

## Separate interrupted search

An older exhaustive subdivision experiment for the [uniform-volume inequality](../qutrit-uniform-volume-certificate/Result.md) was stopped at the requested pause after its last progress report of 26,050,000 visits. Its [partial log](bulk-partial.log) supplies no proof. The completed uniform-volume certificate has its own independent replay. The archived exploratory program can be rebuilt in this directory with C++20 and assertions enabled.

~~~sh
c++ -O3 -std=c++20 bulk.cpp -o bulk
./bulk
~~~
