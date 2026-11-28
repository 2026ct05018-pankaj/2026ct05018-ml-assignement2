#!/usr/bin/env python3
"""Build the assignment PDF from the README, notebook source, and screenshots.

Run from the repository root: python3 create_submission_pdf.py
Output: screenshots/2026CT05018_assignment_submission.pdf
"""
from pathlib import Path
import json
import textwrap

from reportlab.lib import colors
from reportlab.lib.enums import TA_CENTER, TA_LEFT
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.units import mm
from reportlab.platypus import (
    SimpleDocTemplate, Paragraph, Spacer, PageBreak, Preformatted, Image,
    KeepTogether,
)
from reportlab.lib.utils import ImageReader

ROOT = Path(__file__).resolve().parent
SCREENSHOTS = ROOT / "screenshots"
NOTEBOOK = ROOT / "model" / "2026CT05018_classification.ipynb"
README = ROOT / "README.md"
OUTPUT = SCREENSHOTS / "2026CT05018_assignment_submission.pdf"
REPO_URL = "https://github.com/2026ct05018-pankaj/2026ct05018-ml-assignement2"

styles = getSampleStyleSheet()
styles.add(ParagraphStyle(name="DocTitle", parent=styles["Title"], alignment=TA_CENTER, fontSize=19, leading=24, spaceAfter=12))
styles.add(ParagraphStyle(name="SectionHeading", parent=styles["Heading1"], textColor=colors.HexColor("#17365D"), spaceBefore=10, spaceAfter=8))
styles.add(ParagraphStyle(name="SmallBody", parent=styles["BodyText"], fontSize=9, leading=12, spaceAfter=5))
styles.add(ParagraphStyle(name="CodeHeading", parent=styles["Heading3"], fontSize=10, leading=12, textColor=colors.HexColor("#333333"), spaceBefore=8, spaceAfter=4))
styles.add(ParagraphStyle(name="RepoLink", parent=styles["BodyText"], alignment=TA_CENTER, textColor=colors.HexColor("#1155CC"), fontSize=10, leading=14))


def footer(canvas, doc):
    canvas.saveState()
    canvas.setFont("Helvetica", 8)
    canvas.setFillColor(colors.grey)
    canvas.drawString(18 * mm, 12 * mm, "BITS ID: 2026CT05018")
    canvas.drawRightString(A4[0] - 18 * mm, 12 * mm, f"Page {doc.page}")
    canvas.restoreState()


def split_long_lines(source, width=96):
    result = []
    for line in source.splitlines():
        if len(line) <= width:
            result.append(line)
            continue
        indent = len(line) - len(line.lstrip())
        continuation = " " * min(indent + 4, 20)
        result.extend(textwrap.wrap(line, width=width, subsequent_indent=continuation,
                                    break_long_words=True, break_on_hyphens=False) or [""])
    return "\n".join(result) or " "


if not NOTEBOOK.exists():
    raise SystemExit(f"Notebook not found: {NOTEBOOK}")
if not README.exists():
    raise SystemExit(f"README not found: {README}")
SCREENSHOTS.mkdir(parents=True, exist_ok=True)

with NOTEBOOK.open(encoding="utf-8") as handle:
    notebook = json.load(handle)

image_files = sorted(
    (p for p in SCREENSHOTS.iterdir() if p.suffix.lower() in {".png", ".jpg", ".jpeg"}),
    key=lambda p: p.name.lower(),
)
if not image_files:
    raise SystemExit(f"No PNG/JPG screenshots found in {SCREENSHOTS}")

story = [
    Spacer(1, 25 * mm),
    Paragraph("Machine Learning Classification Assignment", styles["DocTitle"]),
    Paragraph("Work Integrated Learning Programmes Division — M.Tech (AIML/DSE)", styles["SmallBody"]),
    Paragraph("BITS ID: 2026CT05018", styles["SmallBody"]),
    Spacer(1, 5 * mm),
    Paragraph(f'<link href="{REPO_URL}">{REPO_URL}</link>', styles["RepoLink"]),
    Spacer(1, 12 * mm),
    Paragraph("Submission document", styles["SectionHeading"]),
    Paragraph("This document contains the repository README, notebook source code, and the supplied execution screenshots, in that order.", styles["SmallBody"]),
    PageBreak(),
    Paragraph("README", styles["SectionHeading"]),
    Preformatted(split_long_lines(README.read_text(encoding="utf-8"), 105),
                 ParagraphStyle("ReadmeText", fontName="Courier", fontSize=7.1, leading=9, leftIndent=0, rightIndent=0),
                 maxLineLength=105),
    PageBreak(),
    Paragraph("Source Code", styles["SectionHeading"]),
    Paragraph("Notebook: model/2026CT05018_classification.ipynb", styles["SmallBody"]),
]

cell_no = 0
for cell in notebook.get("cells", []):
    if cell.get("cell_type") != "code":
        continue
    source = cell.get("source", "")
    if isinstance(source, list):
        source = "".join(source)
    if not source.strip():
        continue
    cell_no += 1
    code = split_long_lines(source, 98)
    story.append(KeepTogether([
        Paragraph(f"Notebook code cell {cell_no}", styles["CodeHeading"]),
        Preformatted(code, ParagraphStyle(f"Code{cell_no}", fontName="Courier", fontSize=6.2,
                                         leading=7.5, leftIndent=3, rightIndent=3),
                     maxLineLength=98),
        Spacer(1, 3 * mm),
    ]))

story.extend([PageBreak(), Paragraph("Execution Screenshots", styles["SectionHeading"]),
              Paragraph("Screenshots are included in filename order.", styles["SmallBody"])])
for index, image_path in enumerate(image_files, start=1):
    if index > 1:
        story.append(PageBreak())
    story.append(Paragraph(f"Screenshot {index}: {image_path.name}", styles["CodeHeading"]))
    reader = ImageReader(str(image_path))
    image_width, image_height = reader.getSize()
    max_width = A4[0] - 36 * mm
    max_height = A4[1] - 55 * mm
    scale = min(max_width / image_width, max_height / image_height)
    story.append(Image(str(image_path), width=image_width * scale, height=image_height * scale))

pdf = SimpleDocTemplate(str(OUTPUT), pagesize=A4, rightMargin=18 * mm, leftMargin=18 * mm,
                        topMargin=17 * mm, bottomMargin=20 * mm, title="2026CT05018 Machine Learning Assignment")
pdf.build(story, onFirstPage=footer, onLaterPages=footer)
print(f"Created PDF: {OUTPUT}")
print(f"Included {cell_no} non-empty notebook code cells and {len(image_files)} screenshots.")
