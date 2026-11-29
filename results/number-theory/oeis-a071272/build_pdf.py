"""Render paper.md to PDF (ReportLab and DejaVu Serif)."""
from html import escape
from pathlib import Path
import re
from reportlab.lib import colors
from reportlab.lib.enums import TA_CENTER
from reportlab.lib.pagesizes import letter
from reportlab.lib.styles import ParagraphStyle
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.platypus import Paragraph, SimpleDocTemplate, Spacer, KeepTogether

root = Path(__file__).resolve().parent
fonts = Path("/usr/share/fonts/truetype/dejavu")
for key, file in [("Paper", "DejaVuSerif.ttf"), ("PaperBold", "DejaVuSerif-Bold.ttf")]:
    pdfmetrics.registerFont(TTFont(key, str(fonts / file)))
styles = {
    "title": ParagraphStyle("T", fontName="PaperBold", fontSize=17, leading=20, alignment=TA_CENTER, spaceAfter=7),
    "sub": ParagraphStyle("S", fontName="Paper", fontSize=12, leading=16, alignment=TA_CENTER, spaceAfter=10),
    "author": ParagraphStyle("A", fontName="Paper", fontSize=10, leading=14, alignment=TA_CENTER, spaceAfter=12, textColor=colors.HexColor("#4b5563")),
    "head": ParagraphStyle("H", fontName="PaperBold", fontSize=12, leading=16, spaceBefore=7, spaceAfter=4, keepWithNext=1),
    "body": ParagraphStyle("B", fontName="Paper", fontSize=10.1, leading=12.7, spaceAfter=5, splitLongWords=True)
}
def markup(s):
    a = escape(s)
    return re.sub(r'https://[^\s<>]+', lambda m: '<link href="'+m.group()+'" color="#22548a">'+m.group()+'</link>', a)
parts = (root / "paper.md").read_text().strip().split("\n\n")
story = []
for i, p in enumerate(parts):
    if i == 0: level, line = "title", p.removeprefix("# ")
    elif i == 1: level, line = "sub", p.removeprefix("### ")
    elif i == 2: level, line = "author", p
    elif p.startswith("## "): level, line = "head", p.removeprefix("## ")
    else: level, line = "body", p.replace("\n", " ")
    story.append(Paragraph(markup(line), styles[level]))
pdf = SimpleDocTemplate(str(root/"paper.pdf"), pagesize=letter, topMargin=43, bottomMargin=37,
    leftMargin=61, rightMargin=61, author="Pomirleanu Vlad-Andrei",
    title="When multiplication by 11 preserves a palindrome")
def footer(c, d):
    c.setFont("Paper", 9); c.setFillColor(colors.HexColor("#4b5563"))
    c.drawCentredString(letter[0]/2, 27, str(d.page))
pdf.build(story, onFirstPage=footer, onLaterPages=footer)
