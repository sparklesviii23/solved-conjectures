#!/usr/bin/env bash
# Builds the single-file paper.tex and paper.pdf from paper_main.tex and the five proof files. Needs pandoc and tectonic.
set -euo pipefail
cd "$(dirname "$0")"
python3 - <<'P'
import re,subprocess
main=open('paper_main.tex').read()
names=[(r'`?(?:\.\./)?PROOF-THIRD\.md`?','Appendix E'),(r'`?(?:\.\./)?PROOF-GENERAL\.md`?','Appendix B'),(r'`?(?:\.\./)?PROOF\.md`?','Appendix A'),(r'`?(?:\.\./)?radius/RADIUS\.md`?','Appendix C'),(r'`?(?:\.\./)?nonlinear/NONLINEAR\.md`?','Appendix D')]
for k,f in (('A','PROOF.md'),('B','PROOF-GENERAL.md'),('C','radius/RADIUS.md'),('D','nonlinear/NONLINEAR.md'),('E','PROOF-THIRD.md')):
    s=open(f).read(); s=re.sub(r'(?s)```math\n(.*?)\n```',lambda m:'$$'+re.sub(r'\\qquad\\mathrm\{\((\w+)\)\}',r' \\tag{\1}',m.group(1))+'$$',s).replace('$`','$').replace('`$','$')      # GitHub form of the formulas
    s=re.sub(r'\[([^\]]*)\]\((?!http)[^)]*\)',r'\1',s)
    s=re.sub(r'\A# .*\n','',s); s=re.sub(r'(?ms)^## (?:\d+\. )?References\n.*?(?=^## |\Z)','',s); s=re.sub(r'(?m)^Status: not peer reviewed\. ?','',s)
    s=re.sub(r'(?m)^(#+) \d+(?:\.\d+)*\. ',r'\1 ',s)
    for a,b in names: s=re.sub(a,b,s)
    s=s.replace('This file','This appendix').replace('this file','this appendix').replace('That file','That appendix')
    t=subprocess.run(['pandoc','-f','markdown+lists_without_preceding_blankline-auto_identifiers','-t','latex','--wrap=none'],input=s,capture_output=True,text=True,check=True).stdout
    t=re.sub(r'\\label\{[^}]*\}','',t); assert main.count('\\input{app%s}'%k)==1; main=main.replace('\\input{app%s}'%k,t)
open('paper.tex','w').write(main)
P
tectonic paper.tex 2>&1 | grep -iE 'error|undefined|overfull|missing' | sort | uniq -c | sort -rn | head -40 || true
