from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, HRFlowable
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.pagesizes import A4
from reportlab.lib.units import cm
from reportlab.lib.enums import TA_CENTER
from datetime import datetime
from xml.sax.saxutils import escape
import os


# -----------------------------
# Header / Footer
# -----------------------------
def add_page_numbers(canvas, doc):

    canvas.saveState()

    footer_text = f"AI Research Agent | Page {doc.page}"
    canvas.setFont("Helvetica", 9)

    canvas.drawRightString(
        A4[0] - 2 * cm,
        1.5 * cm,
        footer_text
    )

    canvas.restoreState()


# -----------------------------
# PDF Generator
# -----------------------------
def generate_pdf_report(topic, content, sources):

    folder = "delivery"

    if not os.path.exists(folder):
        os.makedirs(folder)

    filename = topic.replace(" ", "_") + ".pdf"
    path = os.path.join(folder, filename)

    styles = getSampleStyleSheet()

    # ---------- Custom Styles ----------

    title_style = ParagraphStyle(
        "ReportTitle",
        parent=styles["Title"],
        alignment=TA_CENTER,
        spaceAfter=25
    )

    meta_style = ParagraphStyle(
        "Meta",
        parent=styles["Normal"],
        alignment=TA_CENTER,
        textColor="grey",
        spaceAfter=5
    )

    heading_style = ParagraphStyle(
        "SectionHeading",
        parent=styles["Heading2"],
        spaceBefore=20,
        spaceAfter=10
    )

    body_style = ParagraphStyle(
        "BodyTextCustom",
        parent=styles["BodyText"],
        leading=16,
        spaceAfter=12
    )

    elements = []

    # -----------------------------
    # Title Section
    # -----------------------------

    elements.append(Paragraph("AI Research Report", title_style))

    elements.append(
        Paragraph(f"<b>Topic:</b> {escape(topic)}", meta_style)
    )

    elements.append(
    Paragraph(f"<b>Sources Used:</b> {len(sources)}", meta_style)
)

    elements.append(
        Paragraph(
            f"<b>Generated:</b> {datetime.now().strftime('%Y-%m-%d')}",
            meta_style
        )
    )

    elements.append(Spacer(1, 15))

    elements.append(
        HRFlowable(width="100%", thickness=1)
    )

    elements.append(Spacer(1, 25))

    # -----------------------------
    # Content
    # -----------------------------

    paragraphs = content.split("\n")

    for p in paragraphs:

        p = escape(p.strip())

        if not p:
            continue

        # Detect headings (simple heuristic)
        if p.isupper() or (len(p.split()) <= 5 and not p.endswith(".")):
            elements.append(Paragraph(p, heading_style))
        else:
            elements.append(Paragraph(p, body_style))

    # -----------------------------
    # Sources Section
    # -----------------------------

    if sources:

        elements.append(Spacer(1, 30))
        elements.append(HRFlowable(width="100%", thickness=1))
        elements.append(Spacer(1, 20))

        elements.append(Paragraph("References", heading_style))
        elements.append(Spacer(1, 10))

        for i, url in enumerate(sources, 1):

            safe_url = escape(url)

            elements.append(
                Paragraph(
                    f"{i}. <link href='{safe_url}' color='blue'>{safe_url}</link>",
                    body_style
                )
            )

    # -----------------------------
    # Build PDF
    # -----------------------------

    pdf = SimpleDocTemplate(
        path,
        pagesize=A4,
        rightMargin=2 * cm,
        leftMargin=2 * cm,
        topMargin=2 * cm,
        bottomMargin=2 * cm
    )

    pdf.build(
        elements,
        onFirstPage=add_page_numbers,
        onLaterPages=add_page_numbers
    )

    return path