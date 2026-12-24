#!/usr/bin/env bash
# Builds the single-file paper.tex and paper.pdf from paper_main.tex and PROOF.md. Needs pandoc and tectonic.
set -euo pipefail
cd "$(dirname "$0")"
python3 - <<'P'
import re,subprocess
main=open('paper_main.tex').read(); s=open('PROOF.md').read()
s=re.sub(r'(?s)```math\n(.*?)\n```',lambda m:'$$'+re.sub(r'\\qquad\\mathrm\{\((\w+)\)\}',r' \\tag{\1}',m.group(1))+'$$',s).replace('$`','$').replace('`$','$')      # GitHub form of the formulas
s=re.sub(r'\[([^\]\\$]*)\]\((?!http)[^)\\]*\)',r'\1',s); s=re.sub(r'\A# .*\n','',s)
t=subprocess.run(['pandoc','-f','markdown+lists_without_preceding_blankline-auto_identifiers-fancy_lists','-t','latex','--wrap=none','--shift-heading-level-by=0'],input=s,capture_output=True,text=True,check=True).stdout
t=re.sub(r'\\label\{[^}]*\}','',t); t=re.sub(r'\\subsection\{(\d+)\. ',lambda m:r'\subsection*{A.%s\quad '%m.group(1),t); t=t.replace(r'\subsubsection{',r'\subsubsection*{')
t=re.sub(r'\bsection (\d)\b',r'section A.\1',t); t=re.sub(r'\bSection (\d)\b',r'Section A.\1',t); t=re.sub(r'\bsections (\d) to (\d)\b',r'sections A.\1 to A.\2',t)
for x,y in (('∎','\\hfill$\\square$'),('₂','\\textsubscript{2}'),('−','\\textminus{}'),('µ','\\textmu{}'),('×','\\texttimes{}'),('°','\\textdegree{}')): t=t.replace(x,y)
assert main.count('\\input{appA}')==1; open('paper.tex','w').write(main.replace('\\input{appA}',t))
P
tectonic paper.tex 2>&1 | grep -iE 'error|undefined|overfull|missing' | sort | uniq -c | sort -rn | head -40 || true
