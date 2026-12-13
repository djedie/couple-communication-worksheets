"""Build printable adaptations of existing worksheets without collecting answers."""
import json
import os
from io import BytesIO
from pathlib import Path
from xml.sax.saxutils import escape
from pypdf import PdfWriter
from reportlab.graphics import renderPDF
from reportlab.graphics.barcode.qr import QrCodeWidget
from reportlab.graphics.shapes import Drawing
from reportlab.lib.units import mm
from reportlab.pdfgen import canvas
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.lib.pagesizes import A4
from reportlab.lib.colors import HexColor
from reportlab.platypus import Paragraph
from reportlab.lib.styles import ParagraphStyle

ROOT = Path(__file__).resolve().parents[1]
WIDTH, HEIGHT = A4
MARGIN = 45
INK = HexColor("#2D1636")
MUTED = HexColor("#63556A")
ACCENT = HexColor("#9E315D")
LINE = HexColor("#D8CCD9")
WRITING_LINE_GAP = 24
QR_SIZE = 30 * mm  # Includes a four-module quiet zone on each side.
QR_BOTTOM = 52

def game_url(language, medium):
    return (f"https://www.yes-no-maybe.app/{language}?utm_source=conversation_kit"
            f"&utm_medium={medium}&utm_campaign=printable_kit")

def fonts():
    options = [
        (os.environ.get("PDF_FONT_REGULAR"), os.environ.get("PDF_FONT_BOLD")),
        ("/System/Library/Fonts/Supplemental/Arial.ttf", "/System/Library/Fonts/Supplemental/Arial Bold.ttf"),
        ("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf", "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"),
    ]
    for regular, bold in options:
        if regular and bold and Path(regular).is_file() and Path(bold).is_file():
            pdfmetrics.registerFont(TTFont("Kit", regular))
            pdfmetrics.registerFont(TTFont("KitBold", bold))
            return
    raise RuntimeError("Set PDF_FONT_REGULAR and PDF_FONT_BOLD to readable TTF fonts.")

def paragraph(pdf, text, x, top, size=10, color=INK, bold=False, leading=None, width=None):
    style = ParagraphStyle("kit", fontName="KitBold" if bold else "Kit",
                           fontSize=size, leading=leading or size * 1.35, textColor=color)
    block = Paragraph(escape(text), style)
    available_width = width or WIDTH - 2 * MARGIN
    _, height = block.wrap(available_width, HEIGHT)
    block.drawOn(pdf, x, top - height)
    return top - height

def footer(pdf, data, number):
    pdf.setStrokeColor(LINE)
    pdf.line(MARGIN, 45, WIDTH-MARGIN, 45)
    paragraph(pdf, data["footer"], MARGIN, 34, size=8, color=MUTED)
    pdf.setFont("Kit", 8)
    notice = "© 2026 Djedie · " + data["licenseLabel"]
    right = WIDTH - MARGIN - 25
    pdf.setFillColor(ACCENT)
    pdf.drawRightString(right, 25, notice)
    pdf.linkURL("https://github.com/djedie/couple-communication-worksheets/blob/main/distribution/README.md",
                (right-pdf.stringWidth(notice, "Kit", 8), 22, right, 35))
    pdf.setFillColor(MUTED)
    pdf.drawRightString(WIDTH-MARGIN, 25, str(number))

def build(data):
    target = ROOT / "distribution" / ("couples-conversation-kit-" + data["lang"] + ".pdf")
    pages = BytesIO()
    pdf = canvas.Canvas(pages, pagesize=A4, pageCompression=1, invariant=1)
    pdf.setTitle(data["title"])
    pdf.setAuthor("Yes · No · Maybe")
    for index, sheet in enumerate(data["sheets"], 1):
        top = paragraph(pdf, data["subtitle"].upper(), MARGIN, HEIGHT-40, 8, ACCENT, True)
        top = paragraph(pdf, sheet["title"], MARGIN, top-12, 23, INK, True)
        top = paragraph(pdf, sheet["purpose"], MARGIN, top-10, 10, MUTED)
        if index == 1:
            top = paragraph(pdf, data["intro"], MARGIN, top-9, 9, MUTED)
        top -= 17
        for number, (question, choices) in enumerate(sheet["questions"], 1):
            top = paragraph(pdf, str(number)+". "+question, MARGIN, top, 10, INK, True)
            if choices:
                top = paragraph(pdf, choices, MARGIN+13, top-4, 8.5, MUTED)
            pdf.setStrokeColor(LINE)
            for offset in (WRITING_LINE_GAP, 2 * WRITING_LINE_GAP):
                pdf.line(MARGIN+13, top-offset, WIDTH-MARGIN, top-offset)
            top -= 2 * WRITING_LINE_GAP + 17
        last_page = index == len(data["sheets"])
        text_width = WIDTH - 2 * MARGIN
        if last_page:
            assert top + 17 > QR_BOTTOM + QR_SIZE, "Writing lines overlap QR code"
            text_width -= QR_SIZE + 8
        top = paragraph(pdf, sheet["note"], MARGIN, top-3, 9, ACCENT, width=text_width)
        if last_page:
            qr = Drawing(QR_SIZE, QR_SIZE)
            qr.add(QrCodeWidget(game_url(data["lang"], "qr"), barLevel="M",
                                barWidth=QR_SIZE, barHeight=QR_SIZE, barBorder=4))
            renderPDF.draw(qr, pdf, WIDTH - MARGIN - QR_SIZE, QR_BOTTOM)
            start = top - 12
            link_width = pdf.stringWidth(data["cta"], "KitBold", 10)
            assert link_width <= text_width, "Link overlaps QR code"
            top = paragraph(pdf, data["cta"], MARGIN, start, 10, ACCENT, True, width=text_width)
            pdf.linkURL(game_url(data["lang"], "pdf"), (MARGIN, top-2, MARGIN+link_width, start+2))
            top = paragraph(pdf, data["privacy"], MARGIN, top-4, 8.5, MUTED, width=text_width)
        assert top > (55 if last_page else 65), "Worksheet text overlaps footer: "+sheet["title"]
        footer(pdf, data, index)
        pdf.showPage()
    pdf.save()
    pages.seek(0)
    writer = PdfWriter(clone_from=pages)
    writer.add_attachment("LICENSE.txt", (ROOT / "LICENSE").read_bytes())
    writer.write(str(target))
    print(target.name)

if __name__ == "__main__":
    fonts()
    for language in ("en", "fr", "es"):
        build(json.loads((ROOT/"distribution"/("kit."+language+".json")).read_text()))
