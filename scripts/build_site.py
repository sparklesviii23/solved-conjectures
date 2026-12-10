#!/usr/bin/env python3
"""Build the catalog pages, banner, paper cards and figures for Solved Conjectures.

Runs offline. Needs Python 3.9+, Pillow, and Poppler's `pdftoppm`.
Every result lives in results/<field>/<slug>/ with a meta.json beside its paper.
"""
import hashlib
import html
import json
import re
import subprocess
import tempfile
from pathlib import Path

from PIL import Image, ImageDraw, ImageFilter, ImageOps

ROOT = Path(__file__).resolve().parents[1]
OWNER = "sparklesviii23"
REQUIRED_FILES = ("Proof.lean", "verify.py", "paper.tex", "paper.pdf", "verify.sh", "verification.txt", "meta.json")
REQUIRED_KEYS = ("slug", "field", "title", "short_title", "status", "result_type", "proof_mode",
                 "source", "summary", "statement_markdown", "lean_version", "lean_scope",
                 "lean_modules", "axioms", "verified_date", "check_summary", "review_status")
PERMITTED_AXIOMS = {"propext", "Classical.choice", "Quot.sound"}

# Two themes, one structure. Forest green and amber instead of slate and blue.
THEME = {
    "light": dict(bg="#f6f8f4", ink="#14281f", soft="#4c6358", line="#cfdcd2",
                  accent="#1f7a5a", warm="#c47f17", card="#e7eee8"),
    "dark": dict(bg="#0f1915", ink="#e5efe8", soft="#9db3a6", line="#2b3d34",
                 accent="#4cc597", warm="#e8a93a", card="#16241d"),
}
TIER_COLORS = {
    "light": ["#0f5c43", "#3f9b74", "#9fd0b3", "#c47f17", "#7b5ea7"],
    "dark": ["#9ae6c6", "#45b98d", "#25785a", "#e8a93a", "#a58bd0"],
}


def entries():
    found = []
    for meta_path in sorted(ROOT.glob("results/*/*/meta.json")):
        folder = meta_path.parent
        meta = json.loads(meta_path.read_text(encoding="utf-8"))
        missing = [k for k in REQUIRED_KEYS if not meta.get(k)]
        if missing:
            raise SystemExit(f"{folder}: meta.json lacks {missing}")
        if meta["slug"] != folder.name:
            raise SystemExit(f"{folder}: slug differs from folder name")
        for name in REQUIRED_FILES:
            if not (folder / name).is_file() or (folder / name).stat().st_size == 0:
                raise SystemExit(f"{folder}: missing {name}")
        if set(meta["axioms"]) - PERMITTED_AXIOMS:
            raise SystemExit(f"{folder}: non-standard axioms {meta['axioms']}")
        audit = (folder / "verification.txt").read_text(encoding="utf-8")
        for module in meta["lean_modules"]:
            text = (folder / module).read_text(encoding="utf-8")
            if re.search(r"\b(sorry|admit|sorryAx)\b", text):
                raise SystemExit(f"{folder}/{module}: unfinished proof")
            if "#print axioms" not in text:
                raise SystemExit(f"{folder}/{module}: no axiom report")
        for path in sorted(p for p in folder.rglob("*") if p.is_file()):
            rel = path.relative_to(folder).as_posix()
            if rel in ("verification.txt", "README.md") or rel.startswith("figure"):
                continue
            if rel.endswith((".lean", ".py", ".sh", ".zip", ".tex")):
                digest = hashlib.sha256(path.read_bytes()).hexdigest()
                if not re.search(rf"^{re.escape(rel)} SHA256 {digest}\s*$", audit, re.M):
                    raise SystemExit(f"{folder}: verification.txt does not attest to current {rel}")
        meta["_dir"] = folder
        meta["_rel"] = folder.relative_to(ROOT).as_posix()
        found.append(meta)
    if not found:
        raise SystemExit("no results found")
    return sorted(found, key=lambda m: (m["verified_date"], m["slug"]), reverse=True)


# ---------- banner ----------

def banner(theme):
    c = THEME[theme]
    out = [f'<svg xmlns="http://www.w3.org/2000/svg" width="1200" height="300" viewBox="0 0 1200 300" role="img" aria-labelledby="t d">',
           '<title id="t">Solved Conjectures</title>',
           '<desc id="d">Certified mathematics from the life sciences</desc>',
           f'<rect width="1200" height="300" fill="{c["bg"]}"/>']
    # A rooted cladogram drawn with right-angled branches, grown deterministically.
    leaves = 14
    x0, x1, ytop, ybot = 760, 1130, 40, 260
    ys = [ytop + i * (ybot - ytop) / (leaves - 1) for i in range(leaves)]
    pattern = [(0, 1), (2, 3), (0, 2), (4, 5), (6, 7), (4, 6), (8, 9), (10, 11), (12, 13),
               (10, 12), (8, 10), (0, 4), (0, 8)]
    groups = {i: (ys[i], x1, [i]) for i in range(leaves)}
    depth_x = [1090, 1050, 1010, 960, 900, 840, 790]
    level = {i: 0 for i in range(leaves)}
    highlight = {2, 3, 6, 7}
    paths = []
    for a, b in pattern:
        ya, xa, ma = groups[a]
        yb, xb, mb = groups[b]
        lv = max(level[a], level[b]) + 1
        x = depth_x[min(lv, len(depth_x) - 1)]
        hot = set(ma + mb) <= highlight
        col, w = (c["accent"], 2.2) if hot else (c["line"], 1.4)
        paths.append(f'<path d="M{xa},{ya:.1f} H{x} V{yb:.1f} H{xb}" fill="none" stroke="{col}" stroke-width="{w}"/>')
        groups[a] = ((ya + yb) / 2, x, ma + mb)
        level[a] = lv
    yroot, xroot, _ = groups[0]
    paths.append(f'<path d="M{x0},{yroot:.1f} H{xroot}" fill="none" stroke="{c["line"]}" stroke-width="1.4"/>')
    out += paths
    for i, y in enumerate(ys):
        fill = c["accent"] if i in highlight else c["soft"]
        out.append(f'<circle cx="{x1}" cy="{y:.1f}" r="3.4" fill="{fill}"/>')
    out.append(f'<rect x="56" y="70" width="10" height="10" fill="{c["warm"]}"/>')
    out.append(f'<text x="76" y="80" font-family="Menlo, DejaVu Sans Mono, monospace" font-size="13" letter-spacing="2" fill="{c["soft"]}">PROOFS · CERTIFICATES · LEAN 4</text>')
    out.append(f'<text x="54" y="158" font-family="Georgia, Liberation Serif, serif" font-size="68" fill="{c["ink"]}" letter-spacing="-1">Solved Conjectures</text>')
    out.append(f'<text x="57" y="204" font-family="Helvetica, Arial, Liberation Sans, sans-serif" font-size="19" fill="{c["soft"]}">Open problems from the life sciences, settled with written proof, exact computation and Lean.</text>')
    out.append(f'<path d="M57,232 H297" stroke="{c["accent"]}" stroke-width="2"/>')
    out.append("</svg>")
    return "\n".join(out) + "\n"


# ---------- coverage figure ----------

def coverage_svg(meta, theme):
    c = THEME[theme]
    cols = TIER_COLORS[theme]
    tiers = meta["coverage"]["tiers"]
    rows = meta["coverage"]["rows"]
    W, left, right, top, bar, gap = 900, 70, 110, 70, 22, 8
    H = top + len(rows) * (bar + gap) + 40
    span = W - left - right
    out = [f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}" role="img">',
           f'<rect width="{W}" height="{H}" fill="{c["bg"]}"/>']
    x = left
    for i, name in enumerate(tiers):
        out.append(f'<rect x="{x}" y="22" width="12" height="12" rx="2" fill="{cols[i]}"/>')
        out.append(f'<text x="{x + 18}" y="33" font-family="Helvetica, Arial, sans-serif" font-size="13" fill="{c["soft"]}">{html.escape(name)}</text>')
        x += 30 + 7.4 * len(name)
    for r, row in enumerate(rows):
        n, counts = row[0], row[1:]
        total = sum(counts)
        y = top + r * (bar + gap)
        out.append(f'<text x="{left - 12}" y="{y + 16}" text-anchor="end" font-family="Helvetica, Arial, sans-serif" font-size="13" fill="{c["ink"]}">n = {n}</text>')
        x = left
        for i, v in enumerate(counts):
            if not v:
                continue
            w = span * v / total
            out.append(f'<rect x="{x:.2f}" y="{y}" width="{max(w, 1.5):.2f}" height="{bar}" fill="{cols[i]}"/>')
            x += w
        out.append(f'<text x="{W - right + 12}" y="{y + 16}" font-family="Menlo, DejaVu Sans Mono, monospace" font-size="13" fill="{c["soft"]}">{total:,}</text>')
    out.append(f'<text x="{left}" y="{H - 12}" font-family="Helvetica, Arial, sans-serif" font-size="12" fill="{c["soft"]}">Share of unlabelled reference shapes certified by each tier</text>')
    out.append("</svg>")
    return "\n".join(out) + "\n"


# ---------- paper cards ----------

def first_page(pdf):
    with tempfile.TemporaryDirectory() as tmp:
        subprocess.run(["pdftoppm", "-r", "110", "-png", "-f", "1", "-l", "1", "-singlefile",
                        str(pdf), f"{tmp}/page"], check=True)
        return Image.open(f"{tmp}/page.png").convert("RGB")


def card(page, theme):
    c = THEME[theme]
    W, H = 1000, 640
    canvas = Image.new("RGBA", (W, H), c["card"])
    draw = ImageDraw.Draw(canvas)
    draw.rectangle((0, 0, W, 8), fill=c["accent"])
    top = page.crop((0, 0, page.width, int(page.width * 0.78)))
    top = ImageOps.contain(top, (W - 160, H - 90), Image.Resampling.LANCZOS)
    x, y = (W - top.width) // 2, 52
    shade = Image.new("RGBA", canvas.size)
    ImageDraw.Draw(shade).rounded_rectangle((x, y + 10, x + top.width, y + top.height + 10), 10, fill=(0, 0, 0, 90))
    canvas.alpha_composite(shade.filter(ImageFilter.GaussianBlur(14)))
    mask = Image.new("L", top.size, 0)
    ImageDraw.Draw(mask).rounded_rectangle((0, 0, top.width - 1, top.height - 1), 10, fill=255)
    canvas.paste(top, (x, y), mask)
    fade = Image.new("RGBA", (W, 120))
    fd = ImageDraw.Draw(fade)
    rgb = tuple(int(c["card"][i:i + 2], 16) for i in (1, 3, 5))
    for i in range(120):
        fd.line((0, i, W, i), fill=rgb + (int(255 * i / 119),))
    canvas.alpha_composite(fade, (0, H - 120))
    return canvas.convert("RGB")


# ---------- markdown ----------

def picture(stem, alt, ext="svg", width="100%"):
    """Theme-aware image: stem is the path without the -light/-dark suffix."""
    return (f'<picture><source media="(prefers-color-scheme: dark)" srcset="{stem}-dark.{ext}">'
            f'<source media="(prefers-color-scheme: light)" srcset="{stem}-light.{ext}">'
            f'<img src="{stem}-light.{ext}" alt="{html.escape(alt)}" width="{width}"></picture>')


def source_link(src):
    return f'[{src["title"]}](https://doi.org/{src["doi"]})' if src.get("doi") else src["title"]


def root_readme(items, frontier):
    L = ['<p align="center">' + picture("assets/banner", "Solved Conjectures: open problems from the life sciences, settled with written proof, exact computation and Lean.") + "</p>", ""]
    L += ["Each result links to its written proof, manuscript, or counterexample. "
          "Code, data and replay instructions accompany the results where available. "
          "The ledger distinguishes written proofs, computation used in the argument, and checks by the Lean kernel.", ""]
    # Papers registered in the additional evidence ledger do not use a sibling ledger.md.
    markdown_papers = sorted(
        path for path in ROOT.glob("results/*/*/paper.md")
        if not (path.parent / "meta.json").exists() and path.with_name("ledger.md").is_file()
    )
    additions = ROOT / "results/evidence-ledger-additions.md"
    extra_rows = [
        row for row in additions.read_text(encoding="utf-8").splitlines()
        if re.match(r"^\| (?:\d+ \| )?\[", row)
    ] if additions.exists() else []
    n_results = len(items) + len(markdown_papers) + len(extra_rows)
    L += [f"**{n_results} numbered research results and scoped findings** · **{len(frontier)} frontier entries**", ""]
    if (ROOT / "challenge-proofs/autoprize/README.md").is_file():
        L += ["[AutoPrize challenge proofs](challenge-proofs/autoprize/README.md): "
              "Accepted Lean proofs of standalone challenge models, counted separately from the research ledger.", ""]

    L += ["Entries state the exact scope and evidence for each result. The newer written proofs and counterexamples have not been externally refereed; no priority is claimed.", "", '<a id="additional-checked-results"></a>', ""]
    L += ["## Evidence ledger", "",
          "| # | Problem and source | Result | Written | Computed | Lean 4 axioms | Artifacts |",
          "|---:|---|---|:---:|:---:|---|---|"]
    ledger_start = len(L)
    for m in items:
        kinds = " ".join(p["evidence"] for p in m.get("proof_parts", []))
        written = "●" if "Written" in kinds else "○"
        exact = "●" if "computation" in kinds.lower() else "○"
        ax = ", ".join(f"`{a}`" for a in m["axioms"])
        src = m["source"]
        cite = f'[{src["authors"][-1].split()[-1]} {src["venue"].split("(")[-1].rstrip(")")}](https://doi.org/{src["doi"]})' if src.get("doi") else src["title"]
        r = m["_rel"]
        arts = f"[PDF]({r}/paper.pdf) · [Lean]({r}/Proof.lean) · [Python]({r}/verify.py) · [Audit]({r}/verification.txt)"
        L.append(f'| [{m["short_title"]}]({r}/README.md) · {cite} | {m["status"]} | {written} | {exact} | {ax} ({m["lean_scope"].lower()}) | {arts} |')
    for paper in markdown_papers:
        L.append(paper.with_name("ledger.md").read_text(encoding="utf-8").strip())
    L.extend(extra_rows)
    next_number = 1
    reserved = set()
    for row in L[ledger_start:]:
        match = re.match(r"^\| (\d+) \|", row)
        if match:
            number = int(match[1])
            if number in reserved:
                raise ValueError(f"Duplicate reserved ledger number: {number}")
            reserved.add(number)
    for position in range(ledger_start, len(L)):
        row = L[position]
        match = re.match(r"^\| (\d+) \|", row)
        if match:
            next_number = max(next_number, int(match[1]) + 1)
        else:
            while next_number in reserved:
                next_number += 1
            L[position] = f"| {next_number} |" + row[1:]
            next_number += 1
    L += ["", "Written: written proof is part of the argument · Computed: exact computation is part of the argument · ● yes · ○ no", ""]

    L += ["## Featured papers", ""]
    for paper in markdown_papers:
        title = paper.read_text(encoding="utf-8").splitlines()[0].removeprefix("# ")
        folder = paper.parent.relative_to(ROOT).as_posix()
        L += [f"- [{title}]({folder}/paper.pdf) · [Proof and replay files]({folder}/)", ""]
    for m in items:
        rel = m["_rel"]
        src = m["source"]
        L += ['<table><tr>',
              f'<td width="46%" valign="top"><a href="{rel}/paper.pdf">' + picture(f"assets/cards/{m['slug']}", f"First page of {m['title']}", "png") + "</a></td>",
              f'<td valign="top"><sub>{html.escape(m["field"].upper())} · {html.escape(m["result_type"].upper())}</sub><br>'
              f'<h3>{html.escape(m["short_title"])}</h3>'
              f'{html.escape(m["summary"])}<br><br>'
              f'<b>Status</b> {html.escape(m["status"])} · {html.escape(m["review_status"])}<br>'
              f'<b>Evidence</b> {html.escape(m["proof_mode"])}<br>'
              f'<b>Question from</b> {html.escape(", ".join(src["authors"]))}, {html.escape(src["location"])}<br><br>'
              f'<a href="{rel}/paper.pdf">PDF</a> · <a href="{rel}/Proof.lean">Lean</a> · <a href="{rel}/verify.py">Python</a> · <a href="{rel}/verification.txt">Audit</a> · <a href="{rel}/README.md">Entry</a></td>',
              "</tr></table>", ""]

    figs = [m for m in items if (m["_dir"] / "figure-light.svg").exists()]
    if figs:
        L += ["## Figures", ""]
        for m in figs:
            L += [f'<a href="{m["_rel"]}/README.md">' + picture(f"assets/figures/{m['slug']}", m["figure_caption"]) + "</a>", "",
                  f'<sub>{html.escape(m["figure_caption"])}</sub>', ""]

    L += ["## Frontier", "", "Problems under active attack. Status changes only when a full entry lands in `results/`.", "",
          "| Problem | Field | Source | Status | Notes |", "|---|---|---|---|---|"]
    for f in frontier:
        L.append(f'| {f["problem"]} | {f["field"]} | [{f["source"]}]({f["url"]}) | {f["status"]} | {f["note"]} |')
    L += ["",
          "## How a result is certified", "",
          "Each entry passes these checks before it is listed. The ledger shows which ones a given proof relies on.", "",
          "1. **Statement.** The theorem is stated with every quantifier and convention, and compared with the cited source.",
          "2. **Written proof.** The paper gives the argument. Steps that depend on computation are marked as such.",
          "3. **Exact computation.** Certificates use integer arithmetic only. Critical counts are checked by a second, independent program.",
          "4. **Lean kernel.** Formalized parts compile with warnings as errors. `#print axioms` shows only `propext`, `Classical.choice` or `Quot.sound`.",
          "5. **Replay.** `verify.sh` reruns everything from the archived sources. `verification.txt` records the output and the SHA-256 of every checked file.", "",
          "## Reproduce", "",
          "```sh", "bash scripts/verify_all.sh", "```", "",
          "This runs every entry's `verify.sh`. It needs Python 3, a C++17 compiler and Lean via elan. "
          "To rebuild this page, the cards and the figures, run `python3 scripts/build_site.py` with Pillow and Poppler installed.", "",
          f"[Contributing](CONTRIBUTING.md) · Maintained by [{OWNER}](https://github.com/{OWNER})", ""]
    return "\n".join(L)


def entry_readme(m):
    src = m["source"]
    L = [f'# {m["title"]}', "",
         f'**{m["status"]}** · {m["result_type"]} · {m["field"]} · Verified {m["verified_date"]}', "",
         m["summary"], "",
         "[PDF](paper.pdf) · [Lean](Proof.lean) · [Python](verify.py) · [Audit](verification.txt) · [TeX](paper.tex) · [Replay](verify.sh) · [Notes](notes/) · [Code and data](replay/)", "",
         f'Question posed by {", ".join(src["authors"])} in {source_link(src)}, {src["venue"]}, {src["location"]}'
         + (f' ([arXiv:{src["arxiv"]}](https://arxiv.org/abs/{src["arxiv"]}))' if src.get("arxiv") else "") + ".", "",
         "## Statement", "", m["statement_markdown"], ""]
    if m.get("secondary_results"):
        L += ["Also proved in the paper:", ""] + [f"- {s}" for s in m["secondary_results"]] + [""]
    if m.get("proof_parts"):
        L += ["## What each part rests on", "", "| Part of the proof | Evidence |", "|---|---|"]
        L += [f'| {p["part"]} | {p["evidence"]} |' for p in m["proof_parts"]] + [""]
    if (m["_dir"] / "figure-light.svg").exists():
        L += [picture("figure", m["figure_caption"]), "", m["figure_caption"], ""]
    if m.get("lean_signature"):
        L += ["Lean declaration in `Fischer` (one of the formalized lemmas)", "", "```lean", m["lean_signature"], "```", ""]
    L += ["## Verification", "",
          f'Lean {m["lean_version"]} ({m.get("lean_dependencies", "")}) compiles every module with warnings as errors. Lean scope: {m["lean_scope"].lower()}.', "",
          "```text"]
    audit = (m["_dir"] / "verification.txt").read_text(encoding="utf-8")
    L += [line for line in audit.splitlines() if "depends on axioms" in line]
    L += ["```", "", m["check_summary"], "",
          f'Review status: {m["review_status"]}.', "",
          "## Reproduce", "", "From the repository root:", "", "```sh", f'bash {m["_rel"]}/verify.sh', "```", "",
          "[Back to the catalog](../../../README.md)", ""]
    return "\n".join(L)


def main():
    items = entries()
    frontier = json.loads((ROOT / "frontier.json").read_text(encoding="utf-8"))
    (ROOT / "assets/cards").mkdir(parents=True, exist_ok=True)
    (ROOT / "assets/figures").mkdir(parents=True, exist_ok=True)
    for theme in THEME:
        (ROOT / f"assets/banner-{theme}.svg").write_text(banner(theme), encoding="utf-8")
    for m in items:
        page = first_page(m["_dir"] / "paper.pdf")
        for theme in THEME:
            card(page, theme).save(ROOT / f"assets/cards/{m['slug']}-{theme}.png", optimize=True)
            if m.get("coverage"):
                svg = coverage_svg(m, theme)
                (m["_dir"] / f"figure-{theme}.svg").write_text(svg, encoding="utf-8")
                (ROOT / f"assets/figures/{m['slug']}-{theme}.svg").write_text(svg, encoding="utf-8")
        (m["_dir"] / "README.md").write_text(entry_readme(m), encoding="utf-8")
    (ROOT / "README.md").write_text(root_readme(items, frontier), encoding="utf-8")
    print(f"Built catalog with {len(items)} result(s).")


if __name__ == "__main__":
    main()
