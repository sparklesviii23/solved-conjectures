#!/usr/bin/env python3
"""Inline \\input{...} and \\inputif{...} recursively so that Pandoc sees one file.

Usage: python3 -I flatten_tex.py main.tex > flat.tex   (run inside paper/)
"""
import os
import re
import sys

PAT = re.compile(r"\\input(?:if)?\{([^}]+)\}")


def expand(path, depth=0):
    assert depth < 10, "input nesting too deep"
    text = open(path, encoding="utf-8").read()
    # Drop the definition of \inputif itself.
    text = re.sub(r"\\newcommand\{\\inputif\}.*\n", "", text)

    def repl(m):
        name = m.group(1)
        cand = name if name.endswith(".tex") else name + ".tex"
        if not os.path.exists(cand):
            return m.group(0) if name.endswith(".tex") is False else ""
        return expand(cand, depth + 1)

    return PAT.sub(repl, text)


if __name__ == "__main__":
    sys.stdout.write(expand(sys.argv[1]))
