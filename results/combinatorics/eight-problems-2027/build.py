"""Optional typesetting with pandoc and XeLaTeX."""
import re, subprocess, tempfile
from pathlib import Path
src=Path(__file__).resolve().parent
parts=[]
# Keep the three full proof drafts first, then the four groups of partial results.
topics=[
 ('2. Weisfeiler--Leman dimension','wl','PROOF order audit'),
 ('5. Tutte--Coxeter occupancy','occupancy','FULL'),
 ('7. Exact four-outcome visibility','qutrit',
  'four cyclic planar rays reduction angular equality direct_rays'),
 ('3. Six-outcome measurements','qutrit',
  'six heavy volume balanced-volume polar-six polar-weighted max-volume five-volume angular-triples angles6 contact-triples double stability circles tilted four-labels'),
 ('1. EFX with Pareto optimality','efx',
  'README two-extra general/three-extra general/contested two-exceptions general/singleton loads scores band private tickets abundant threshold general/two-growing decision small-pool general/replication'),
 ('4 and 8. Four types or five agents','efx',
  'general/README general/tail general/groups general/hierarchy general/picking general/pair-extension activation general/two-levels general/slot-sweep general/reserve-boundary general/ordinal-boundary general/secretive general/two-choices general/two-dissent'),
 ('6. Weighted binary matroids','matroid',
  'README short lifts flags finite-lifts local-spanning boundary glue split incidence fibers curvature constant rectangles scalar stationary rank6 rank6-imbalance rank7'),
]
paths=['README.md']
contents=[]
for j,(topic,folder,entries) in enumerate(topics):
    if j in (0,4,6):
        contents.append(r'\clearpage\section*{Contents}\phantomsection\label{index'+str(j)+'}')
    contents.append(r'\vspace{4pt}\subsection*{'+topic+r'}\vspace{-2pt}')
    for entry in entries.split():
        name=f'{folder}/{entry}.md'
        title=(src/name).read_text().splitlines()[0][2:]
        dest=f'chapter-{len(paths)}'
        contents.append(r'\noindent{\footnotesize\hyperref['+dest+']{'+title+r'}\enspace\dotfill\enspace\pageref{'+dest+r'}}\par')
        paths.append(name)
for i,path in enumerate(paths):
    part=(src/path).read_text()
    if path == 'README.md':
        part='\n'.join(line for line in part.split('\n') if not line.startswith('[Read the complete PDF]'))
    def link(m):
        label,name=m.groups()
        target=(src/path).parent/name.split('#')[0]
        if target.resolve().is_relative_to(src):
            section=str(target.resolve().relative_to(src))
            if section in paths:
                return f'[{label}](#chapter-{paths.index(section)})'
        return label
    part=re.sub(r'\[([^\]]+)\]\((?!http)([^)]+)\)',link,part)
    heading,body=part.split('\n',1)
    part=heading+' {#chapter-'+str(i)+'}\n'+body
    if i: parts.append(r'\clearpage')
    if i==0:
        part=part.replace('## Results and scope', '## Results and scope\n\nThe three-page contents list follows this overview. Select any chapter title to jump to its proof.').replace('\n5. **Tutte', '\n\n'+r'\clearpage'+'\n\n## Results and scope, continued\n\n5. **Tutte')
    if path=='efx/README.md':
        start=part.index('| Agents')
        end=part.index('In particular')
        part=part[:start]+r'''\begin{center}\small
\begin{tabular}{rrrllr}
\toprule Agents & Types & Goods & Guarantee & Stocks & Leaves\\\midrule
3 & 3 & 11 & EFX and PO, positive & 41 & 3,159,567\\
4 & 3 & 9 & EFX and PO, positive & 22 & 1,468,239\\
5 & 4 & 10 & EFX, nonnegative & 26 & 684,354\\\bottomrule
\end{tabular}
\end{center}

'''+part[end:]
    parts.append(part)
    if i==0: parts.append('~~~{=latex}\n'+r'\begingroup\setlength{\parskip}{0pt}'+'\n'+'\n'.join(contents)+'\n'+r'\endgroup'+'\n~~~')
header=r'''
\usepackage{fancyhdr,titlesec,booktabs}
\definecolor{blueink}{HTML}{103B55}
\definecolor{teal}{HTML}{006862}
\AtBeginDocument{\hypersetup{colorlinks=true,urlcolor=teal,linkcolor=teal,pdftitle={Eight questions in discrete mathematics and quantum information}}}
\pagestyle{fancy}\fancyhf{}
\fancyhead[L]{\small\sffamily\color{teal}RESEARCH NOTES}
\fancyhead[R]{\small\sffamily\color{blueink}2 JANUARY 2027}
\fancyfoot[L]{\small\sffamily\color{blueink}Draft for independent review}
\fancyfoot[R]{\sffamily\thepage}
\titleformat{\section}{\color{blueink}\sffamily\bfseries\LARGE\raggedright}{}{0pt}{}
\titleformat{\subsection}{\color{teal}\sffamily\bfseries\large}{}{0pt}{}
\titleformat{\subsubsection}{\color{blueink}\sffamily\bfseries\normalsize}{}{0pt}{}
\setlength{\headheight}{15pt}
\setlength{\emergencystretch}{3em}
\raggedbottom
\widowpenalty=10000\clubpenalty=10000
'''
with tempfile.TemporaryDirectory() as t:
    p=Path(t)
    (p/'header.tex').write_text(header)
    (p/'notes.md').write_text('\n\n'.join(parts))
    subprocess.run(['pandoc','-s','notes.md','--no-highlight','-V','geometry:margin=23mm','-V','papersize:a4','-H','header.tex','-o','notes.tex'],cwd=p,check=True)
    for _ in range(3):
        result=subprocess.run(['xelatex','-halt-on-error','-interaction=nonstopmode','notes.tex'],cwd=p,capture_output=True,text=True)
        if result.returncode:print(result.stdout[-1500:]);result.check_returncode()
    print('\n'.join(x for x in result.stdout.splitlines() if 'Overfull' in x or 'Missing character' in x or 'undefined' in x.lower()))
    (src/'notes.pdf').write_bytes((p/'notes.pdf').read_bytes())
