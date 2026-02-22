from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle
from reportlab.lib.pagesizes import A4
from reportlab.lib import colors
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont

import arabic_reshaper
from bidi.algorithm import get_display


def ar(text: str) -> str:
    """Arabic shaping + RTL display for PDF."""
    return get_display(arabic_reshaper.reshape(text))


def generate_report_pdf(output_path: str, labels: dict, metrics: dict):
    # Register Arabic font from your project folder
    pdfmetrics.registerFont(TTFont("Amiri", "assets/fonts/Amiri-Regular.ttf"))

    styles = getSampleStyleSheet()
    title_style = styles["Heading1"]
    en_style = styles["Normal"]

    ar_style = ParagraphStyle(
        "Arabic",
        parent=styles["Normal"],
        fontName="Amiri",
        fontSize=12,
        leading=16,
    )

    doc = SimpleDocTemplate(output_path, pagesize=A4)
    elements = []

    # Title (EN)
    elements.append(Paragraph("Lamsety Skin Analysis Report", title_style))
    elements.append(Spacer(1, 12))

    # Summary (AR + EN)
    elements.append(Paragraph(ar("الملخص:"), ar_style))
    elements.append(Paragraph(ar(labels["summary_ar"]), ar_style))
    elements.append(Spacer(1, 8))

    elements.append(Paragraph("Summary:", en_style))
    elements.append(
        Paragraph(
            f"{labels['pigmentation_level']} pigmentation with {labels['tone_evenness_level']} tone.",
            en_style,
        )
    )
    elements.append(Spacer(1, 16))

    # Table (AR/EN)
    spot_pct = int(metrics["spot_ratio"] * 100)
    data = [
        [ar("المؤشر"), ar("القيمة"), "Metric", "Value"],
        [ar("مستوى التصبغ"), ar(labels["pigmentation_label_ar"]), "Pigmentation Level", labels["pigmentation_level"]],
        [ar("تجانس اللون"), ar(labels["tone_evenness_label_ar"]), "Tone Evenness", labels["tone_evenness_level"]],
        [ar("نسبة البقع"), f"{spot_pct}%", "Spot Ratio", f"{metrics['spot_ratio']:.2f}"],
    ]

    table = Table(data, colWidths=[110, 110, 150, 100])
    table.setStyle(
        TableStyle(
            [
                ("BACKGROUND", (0, 0), (-1, 0), colors.lightgrey),
                ("GRID", (0, 0), (-1, -1), 0.5, colors.grey),
                ("FONTNAME", (0, 0), (1, -1), "Amiri"),
                ("ALIGN", (0, 0), (-1, -1), "CENTER"),
                ("VALIGN", (0, 0), (-1, -1), "MIDDLE"),
                ("FONTSIZE", (0, 0), (-1, -1), 10),
            ]
        )
    )
    elements.append(table)
    elements.append(Spacer(1, 16))

    # Recommendations (AR + EN)
    elements.append(Paragraph(ar("توصيات:"), ar_style))
    elements.append(Paragraph(ar("• استخدم واقي شمس يوميًا."), ar_style))
    elements.append(Paragraph(ar("• جرّب Niacinamide لتحسين تفاوت اللون."), ar_style))
    elements.append(Paragraph(ar("• قلّل التعرض للشمس وقت الذروة."), ar_style))
    elements.append(Spacer(1, 10))

    elements.append(Paragraph("Recommendations:", en_style))
    elements.append(Paragraph("• Use sunscreen daily.", en_style))
    elements.append(Paragraph("• Consider Niacinamide for tone unevenness.", en_style))
    elements.append(Paragraph("• Avoid peak sun exposure.", en_style))
    elements.append(Spacer(1, 16))

    elements.append(Paragraph(ar("تنبيه: هذا التقرير تجميلي ولا يُعد تشخيصًا طبيًا."), ar_style))
    elements.append(Paragraph("Disclaimer: This is a cosmetic report and not a medical diagnosis.", en_style))

    doc.build(elements)
