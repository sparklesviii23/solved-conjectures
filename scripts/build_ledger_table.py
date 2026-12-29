#!/usr/bin/env python3
"""Write the short ledger table in README.md from the full ledger in LEDGER.md.

Add or change an entry in LEDGER.md, then run:  python3 scripts/build_ledger_table.py
With --check the script changes nothing and exits with 1 if README.md is out of date.
"""
import collections
import pathlib
import re
import sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
START, END = "<!-- LEDGER-START -->", "<!-- LEDGER-END -->"
LINK = r"\[((?:[^\[\]]|\[[^\[\]]*\])*)\]\(((?:[^()]|\([^()]*\))*)\)"
AREA = {"mathematical-physics": "Physics", "computational-complexity": "Complexity", "rna-structure": "RNA design", "rna-general-k": "RNA design", "software-verification": "Software"}
MARK = {"proved": "Proved or answered", "disproved": "Disproved", "partial": "Partial", "proposed": "Proposed, waiting for review"}
LEAD = re.compile(r"^(?:\*\*)?(?:(?:Partially )?(?:Proved|Disproved|Solved)|(?:Partial(?: result| proof)?|Partially proved)(?: under specified hypotheses)?|Proposed (?:proof|counterexample)|Criterion and reduction)(?:\*\*)?(?:[.:](?:\*\*)?|$)\s*", re.I)


def cells(line):
    return [c.strip() for c in re.split(r"(?<!\\)\|", line.strip())[1:-1]]


def ledger():
    """All rows of the evidence table. A gap or a missing cell is an error, because it breaks the table on GitHub."""
    lines = (ROOT / "LEDGER.md").read_text(encoding="utf-8").split("\n")
    top = next(i for i, l in enumerate(lines) if l.startswith("| Resolution | # |"))
    rows = []
    for l in lines[top + 2:]:
        if not l.startswith("|"):
            break
        c = cells(l)
        if len(c) != 8:
            sys.exit(f"LEDGER.md: entry {c[1]} has {len(c)} cells, not 8")
        rows.append(c)
    ids = [int(c[1]) for c in rows]
    if ids != list(range(1, len(ids) + 1)):
        sys.exit("LEDGER.md: the entry numbers are not 1, 2, 3, ... Look for a blank line inside the table.")
    return rows


def short(text, limit):
    """Cut at the end of a sentence if there is one, otherwise at a word; never inside a formula or code."""
    text = re.sub(LINK, r"\1", text).replace("**", "").strip()
    if len(text) <= limit:
        return text
    whole = lambda s: s.count("$") % 2 == 0 and s.count("`") % 2 == 0 and s.count("(") == s.count(")")
    ends = [m.end() for m in re.finditer(r"[.;](?=\s)", text) if 45 <= m.end() <= limit and whole(text[:m.end()]) and not re.search(r"(?:\b(?:vs|cf|al|resp|eq|no|e\.g|i\.e)|\b[A-Z])\.$", text[:m.end()], re.I)]
    if ends:
        return text[:ends[-1]].rstrip(";") + ("" if text[ends[-1] - 1] == "." else ".")
    cut = [m.start() for m in re.finditer(r"\s", text) if m.start() <= limit and whole(text[:m.start()])]
    return text[:cut[-1]].rstrip(" ,;:-–") + " …" if cut else text


def soft(text):
    """Open up long formulas in plain text with spaces, so that narrow windows show the whole table."""
    def split(m):
        s = re.sub(r"(\d\.\d{8})\d+(?:\.\.\.|…)?", r"\1…", m[0])
        s = re.sub(r"(?<=[)}])([=+])(?=\S)", r" \1 ", s)
        return re.sub(r",(?=[^\s,.;:)}])", ", ", s)
    parts = re.split(r"(\$[^$]*\$|`[^`]*`|<[^>]+>|\]\([^)]*\))", text)
    return "".join(x if i % 2 else re.sub(r"\S{15,}", split, x) for i, x in enumerate(parts))


def answer(row):
    if row[0] == "⬜":
        return "partial"
    if row[0] == "📝":
        return "proposed"
    said = re.sub(r"[*\s]+", " ", row[3]).strip()
    page = ROOT / re.search(LINK, row[2])[2]
    status = re.search(r"Status:\W*(\w+)", page.read_text(encoding="utf-8")) if page.is_file() else None
    first = re.match(r"(Proved|Disproved)", said, re.I)
    word = (first or status)[1].lower() if first or status else ""
    if not first and re.search(r"\b(?:conjecture|bound)\b[^.]{0,40}\bdisproved\b", said, re.I):
        word = "disproved"
    return "disproved" if word == "disproved" else "proved"


def entry(row):
    links = re.findall(LINK, row[2])
    title, url = links[0] if links else (row[2], "")
    title = re.sub(r"^Bucharest [\w-]+: ", "", title)
    asked = ""
    if " - " in title:
        asked, title = title.split(" - ", 1)
    elif len(links) > 1 and links[1][0] not in ("Problem", "Source"):
        asked = links[1][0]
    field = re.search(r"(?:results|research)/([^/)]+)", url)
    field = field[1] if field else ""
    mark = answer(row)
    said = row[3]
    while LEAD.match(said) and len(LEAD.sub("", said, count=1)) > 3:
        said = LEAD.sub("", said, count=1)
    said = re.sub(r"^\W*Result from the literature\W*\s", "Known result. ", said)
    said = re.sub(r" \((?:[A-Z0-9]+_)*[A-Z0-9]{4,}-\d+\w*\)", "", said)  # internal file codes
    said = said[:1].upper() + said[1:]
    problem = f"[{soft(short(title[:1].upper() + title[1:], 120))}]({url})" + (f"<br><sub>{short(asked, 90)}</sub>" if asked else "")
    return mark, f'| {row[1]} | <img src="assets/pixel/{mark}.png" width="18" alt="{MARK[mark]}"> | {problem} | {AREA.get(field, field.replace("-", " ").capitalize())} | {soft(short(said, 190))} |'


def table():
    done = [entry(r) for r in ledger()]
    n = collections.Counter(m for m, _ in done)
    head = f"**{len(done)} entries**: " + " &nbsp;·&nbsp; ".join(f'<img src="assets/pixel/{k}.png" width="18" alt=""> {n[k]} {t}' for k, t in (("proved", "proved or answered"), ("disproved", "disproved"), ("partial", "partial"), ("proposed", "proposed, waiting for review")))
    return "\n".join([head, "", "| # | " + "&nbsp;" * 5 + " | Problem | Area | Answer |", "|---:|:---:|---|---|---|"] + [l for _, l in done])


def main():
    readme = ROOT / "README.md"
    text = readme.read_text(encoding="utf-8")
    a, b = text.index(START) + len(START), text.index(END)
    new = text[:a] + "\n" + table() + "\n" + text[b:]
    if "--check" in sys.argv:
        sys.exit(0 if new == text else "README.md is out of date. Run python3 scripts/build_ledger_table.py")
    readme.write_text(new, encoding="utf-8")


if __name__ == "__main__":
    main()
