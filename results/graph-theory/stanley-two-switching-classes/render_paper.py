#!/usr/bin/env python3
"""Render paper.pdf from PAPER.md using ReportLab and DejaVu system fonts."""
import html
import re
from pathlib import Path
from reportlab.lib import colors
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import ParagraphStyle
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, Preformatted

root = Path(__file__).resolve().parent
font_dir = Path('/usr/share/fonts/truetype/dejavu')
for alias, filename in [('Body', 'DejaVuSerif'), ('Bold', 'DejaVuSerif-Bold'),
                        ('Mono', 'DejaVuSansMono')]:
    pdfmetrics.registerFont(TTFont(alias, str(font_dir / (filename+'.ttf'))))

ink = colors.HexColor('#172c48')
title = ParagraphStyle('Title', fontName='Bold', fontSize=22, leading=27,
                       textColor=ink, spaceAfter=12, keepWithNext=True)
heading = ParagraphStyle('Heading', fontName='Bold', fontSize=14, leading=18,
                         textColor=ink, spaceBefore=12, spaceAfter=6,
                         keepWithNext=True)
para = ParagraphStyle('Body', fontName='Body', fontSize=10, leading=15,
                      spaceAfter=7, allowWidows=0, allowOrphans=0)
mono = ParagraphStyle('Mono', fontName='Mono', fontSize=8, leading=12,
                      leftIndent=12, spaceBefore=4, spaceAfter=8)
story = []
paragraph = []
block = []


def inline(text):
    text = html.escape(text)
    text = re.sub(r'`([^`]+)`',r'<font name="Mono" size="9">\1</font>',text)
    return re.sub(r'\*\*([^*]+)\*\*',r'<font name="Bold">\1</font>',text)


def flush():
    if paragraph:
        story.append(Paragraph(inline(' '.join(paragraph)), para))
        paragraph.clear()


incode = False
for line in (root/'PAPER.md').read_text(encoding='utf8').splitlines():
    if line.startswith('```'):
        if incode:
            story.append(Preformatted('\n'.join(block), mono, maxLineLength=84))
            block.clear()
        else:
            flush()
        incode = not incode
    elif incode:
        block.append(line)
    elif not line:
        flush()
    elif line.startswith('# '):
        flush()
        story.append(Paragraph(inline(line[2:]), title))
    elif line.startswith('## '):
        flush()
        story.append(Paragraph(inline(line[3:]), heading))
    else:
        paragraph.append(line)
flush()

def footer(canvas, doc):
    canvas.setFillColor(ink)
    canvas.setFont('Body', 8)
    canvas.drawString(53, 34, 'Switching-deck reconstruction  •  Pomirleanu Vlad-Andrei')
    canvas.drawRightString(A4[0]-53, 34, str(doc.page))
    canvas.setTitle('Exact switching-deck reconstruction for two sixteen-vertex switching classes')
    canvas.setAuthor('Pomirleanu Vlad-Andrei')

doc = SimpleDocTemplate(str(root/'paper.pdf'), pagesize=A4, leftMargin=48,
                        rightMargin=48, topMargin=48, bottomMargin=54)
doc.build(story, onFirstPage=footer, onLaterPages=footer)
