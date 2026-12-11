
from pathlib import Path
import re

from reportlab.lib import colors
from reportlab.lib.enums import TA_LEFT
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.units import mm
from reportlab.platypus import (
    SimpleDocTemplate,
    Paragraph,
    Spacer,
    PageBreak,
    Preformatted,
    ListFlowable,
    ListItem,
)
from xml.sax.saxutils import escape


# --------------------------------------------------
# Paths
# --------------------------------------------------

SCRIPT_DIR = Path(__file__).resolve().parent
RECORDS_DIR = SCRIPT_DIR / "prompts" / "records"
OUTPUT_FILE = SCRIPT_DIR / "prompts" / "prompt_records.pdf"


# --------------------------------------------------
# PDF styles
# --------------------------------------------------

styles = getSampleStyleSheet()

styles.add(ParagraphStyle(
    name="RecordTitle",
    parent=styles["Title"],
    fontSize=17,
    leading=22,
    spaceAfter=12,
    textColor=colors.HexColor("#243B53"),
))

styles.add(ParagraphStyle(
    name="MarkdownH1",
    parent=styles["Heading1"],
    fontSize=16,
    leading=20,
    spaceBefore=12,
    spaceAfter=8,
))

styles.add(ParagraphStyle(
    name="MarkdownH2",
    parent=styles["Heading2"],
    fontSize=13,
    leading=17,
    spaceBefore=10,
    spaceAfter=6,
))

styles.add(ParagraphStyle(
    name="MarkdownH3",
    parent=styles["Heading3"],
    fontSize=11,
    leading=15,
    spaceBefore=8,
    spaceAfter=5,
))

styles.add(ParagraphStyle(
    name="BodyCustom",
    parent=styles["BodyText"],
    fontSize=9.5,
    leading=14,
    alignment=TA_LEFT,
    spaceAfter=6,
))

styles.add(ParagraphStyle(
    name="CodeCustom",
    fontName="Courier",
    fontSize=7.5,
    leading=10,
    leftIndent=8,
    rightIndent=8,
    backColor=colors.HexColor("#F2F4F7"),
    borderPadding=6,
    spaceBefore=5,
    spaceAfter=8,
))


# --------------------------------------------------
# Markdown helpers
# --------------------------------------------------

def format_inline(text):
    """Convert basic Markdown inline formatting to ReportLab markup."""

    text = escape(text)

    # Inline code
    text = re.sub(
        r"`(.*?)`",
        r'<font name="Courier" backColor="#F2F4F7">\1</font>',
        text
    )

    # Bold
    text = re.sub(r"\*\*(.*?)\*\*", r"<b>\1</b>", text)
    text = re.sub(r"__(.*?)__", r"<b>\1</b>", text)

    # Italic
    text = re.sub(r"(?<!\*)\*([^*]+)\*(?!\*)", r"<i>\1</i>", text)
    text = re.sub(r"(?<!_)_([^_]+)_(?!_)", r"<i>\1</i>", text)

    return text


def markdown_to_flowables(markdown):
    """Convert a practical subset of Markdown into PDF flowables."""

    elements = []
    lines = markdown.splitlines()

    paragraph_buffer = []
    code_buffer = []
    in_code_block = False
    in_list = False
    list_items = []
    list_type = None

    def flush_paragraph():
        if paragraph_buffer:
            text = " ".join(line.strip() for line in paragraph_buffer)
            elements.append(
                Paragraph(format_inline(text), styles["BodyCustom"])
            )
            paragraph_buffer.clear()

    def flush_list():
        nonlocal in_list, list_items, list_type

        if in_list and list_items:
            bullet_type = "1" if list_type == "number" else "bullet"

            elements.append(ListFlowable(
                [
                    ListItem(
                        Paragraph(format_inline(item), styles["BodyCustom"])
                    )
                    for item in list_items
                ],
                bulletType=bullet_type,
                start="1",
                leftIndent=18,
            ))

        in_list = False
        list_items = []
        list_type = None

    def flush_code():
        if code_buffer:
            elements.append(
                Preformatted(
                    "\n".join(code_buffer),
                    styles["CodeCustom"],
                    maxLineLength=100,
                )
            )
            code_buffer.clear()

    for line in lines:

        # Fenced code blocks
        if line.strip().startswith("```"):
            flush_paragraph()
            flush_list()

            if in_code_block:
                flush_code()
                in_code_block = False
            else:
                in_code_block = True

            continue

        if in_code_block:
            code_buffer.append(line)
            continue

        # Blank line
        if not line.strip():
            flush_paragraph()
            flush_list()
            continue

        # Headings
        heading_match = re.match(r"^(#{1,3})\s+(.+)$", line)

        if heading_match:
            flush_paragraph()
            flush_list()

            level = len(heading_match.group(1))
            heading_text = format_inline(heading_match.group(2))

            heading_style = {
                1: styles["MarkdownH1"],
                2: styles["MarkdownH2"],
                3: styles["MarkdownH3"],
            }[level]

            elements.append(Paragraph(heading_text, heading_style))
            continue

        # Horizontal rule
        if re.match(r"^[-*_]{3,}\s*$", line):
            flush_paragraph()
            flush_list()
            elements.append(Spacer(1, 5))
            continue

        # Unordered list
        unordered_match = re.match(r"^\s*[-*+]\s+(.+)$", line)

        # Ordered list
        ordered_match = re.match(r"^\s*\d+[.)]\s+(.+)$", line)

        if unordered_match or ordered_match:
            flush_paragraph()

            current_type = "number" if ordered_match else "bullet"
            item_text = (
                ordered_match.group(1)
                if ordered_match
                else unordered_match.group(1)
            )

            if in_list and current_type != list_type:
                flush_list()

            if not in_list:
                in_list = True
                list_type = current_type

            list_items.append(item_text)
            continue

        # Ordinary paragraph
        flush_list()
        paragraph_buffer.append(line)

    flush_paragraph()
    flush_list()

    if in_code_block:
        flush_code()

    return elements


# --------------------------------------------------
# Page numbering
# --------------------------------------------------

def add_page_number(canvas, doc):
    canvas.saveState()
    canvas.setFont("Helvetica", 8)
    canvas.setFillColor(colors.grey)

    canvas.drawCentredString(
        A4[0] / 2,
        12 * mm,
        f"Page {doc.page}",
    )

    canvas.restoreState()


# --------------------------------------------------
# Main
# --------------------------------------------------

def main():

    if not RECORDS_DIR.exists():
        raise FileNotFoundError(
            f"Records directory not found: {RECORDS_DIR}"
        )

    records = sorted(RECORDS_DIR.glob("*.md"))

    if not records:
        raise FileNotFoundError(
            f"No Markdown records found in: {RECORDS_DIR}"
        )

    document = SimpleDocTemplate(
        str(OUTPUT_FILE),
        pagesize=A4,
        rightMargin=20 * mm,
        leftMargin=20 * mm,
        topMargin=20 * mm,
        bottomMargin=22 * mm,
        title="Prompt Records",
        author="System Analysis and Design Project",
    )

    story = []

    for index, record in enumerate(records):

        content = record.read_text(encoding="utf-8")

        # Record title
        story.append(Paragraph(
            f"Prompt Record {record.stem}",
            styles["RecordTitle"],
        ))

        story.append(Spacer(1, 5))

        # Record content
        story.extend(markdown_to_flowables(content))

        # Start each new record on a new page
        if index < len(records) - 1:
            story.append(PageBreak())

    document.build(
        story,
        onFirstPage=add_page_number,
        onLaterPages=add_page_number,
    )

    print(f"Successfully combined {len(records)} records.")
    print(f"Output: {OUTPUT_FILE}")


if __name__ == "__main__":
    main()
