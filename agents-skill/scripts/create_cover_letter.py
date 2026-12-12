#!/usr/bin/env python3
"""Create an A4 cover-letter PDF from structured JSON.

Requires: reportlab (install with: pip install -r requirements.txt)
"""
import argparse
import json
import re
from datetime import date
from pathlib import Path

from reportlab.lib import colors
from reportlab.lib.enums import TA_CENTER, TA_LEFT
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import ParagraphStyle, getSampleStyleSheet
from reportlab.lib.units import mm
from reportlab.platypus import (
    SimpleDocTemplate, Paragraph, Spacer, HRFlowable, KeepTogether
)
from xml.sax.saxutils import escape


def safe_text(value):
    return escape(str(value or "")).replace("\n", "<br/>")


def build_pdf(data, output_path):
    candidate = data.get("candidate") or {}
    company = data.get("company") or {}
    name = str(candidate.get("name") or "").strip()
    company_name = str(company.get("name") or "").strip()
    job_title = str(company.get("job_title") or "").strip()
    
    body = str(data.get("body") or "").strip()

    # Remove a closing and signature if already included in the body.
    closing_pattern = (
        r"\s*(?:Yours sincerely|Sincerely|Best regards|Kind regards|Regards)"
        r"\s*,?\s*(?:\n\s*" + re.escape(name) + r")?\s*$"
    )
    body = re.sub(closing_pattern, "", body, flags=re.IGNORECASE).rstrip()

    missing = [label for label, value in (
        ("candidate.name", name),
        ("company.name", company_name),
        ("company.job_title", job_title),
        ("body", body),
    ) if not value]
    if missing:
        raise ValueError("Missing required field(s): " + ", ".join(missing))

    template = str(data.get("template") or "modern").lower()
    if template not in {"classic", "modern", "minimal"}:
        raise ValueError("template must be classic, modern, or minimal")

    contact = "  |  ".join(
        str(candidate.get(k)).strip()
        for k in ("email", "phone", "location")
        if candidate.get(k)
    )
    today = date.today()
    default_date = f"{today.day} {today.strftime('%B %Y')}"
    date_text = str(data.get("date") or default_date)
    hiring = str(company.get("hiring_manager") or "Hiring Manager").strip()

    output_path = Path(output_path)
    output_path.parent.mkdir(parents=True, exist_ok=True)
    doc = SimpleDocTemplate(
        str(output_path), pagesize=A4,
        rightMargin=22*mm, leftMargin=22*mm,
        topMargin=23*mm, bottomMargin=22*mm,
        title=f"Cover Letter - {name} - {company_name}",
        author=name,
    )
    styles = getSampleStyleSheet()
    if template == "classic":
        heading = ParagraphStyle(
            "Name", parent=styles["Title"], fontName="Times-Bold",
            fontSize=19, leading=23, alignment=TA_CENTER,
            textColor=colors.HexColor("#202020"), spaceAfter=4
        )
        contact_style = ParagraphStyle(
            "Contact", parent=styles["Normal"], fontName="Times-Roman",
            fontSize=9, leading=12, alignment=TA_CENTER,
            textColor=colors.HexColor("#555555")
        )
        body_style = ParagraphStyle(
            "LetterBody", parent=styles["BodyText"], fontName="Times-Roman",
            fontSize=11, leading=16, alignment=TA_LEFT, spaceAfter=10
        )
    elif template == "minimal":
        heading = ParagraphStyle(
            "Name", parent=styles["Title"], fontName="Helvetica-Bold",
            fontSize=16, leading=20, alignment=TA_LEFT,
            textColor=colors.HexColor("#222222"), spaceAfter=4
        )
        contact_style = ParagraphStyle(
            "Contact", parent=styles["Normal"], fontName="Helvetica",
            fontSize=8.5, leading=12, alignment=TA_LEFT,
            textColor=colors.HexColor("#667085")
        )
        body_style = ParagraphStyle(
            "LetterBody", parent=styles["BodyText"], fontName="Helvetica",
            fontSize=10.5, leading=15.5, alignment=TA_LEFT, spaceAfter=9
        )
    else:
        heading = ParagraphStyle(
            "Name", parent=styles["Title"], fontName="Helvetica-Bold",
            fontSize=19, leading=23, alignment=TA_LEFT,
            textColor=colors.white, spaceAfter=4
        )
        contact_style = ParagraphStyle(
            "Contact", parent=styles["Normal"], fontName="Helvetica",
            fontSize=9, leading=12, alignment=TA_LEFT,
            textColor=colors.HexColor("#EAF0F6")
        )
        body_style = ParagraphStyle(
            "LetterBody", parent=styles["BodyText"], fontName="Helvetica",
            fontSize=10.5, leading=15.5, alignment=TA_LEFT, spaceAfter=9
        )

    meta_style = ParagraphStyle(
        "Meta", parent=styles["Normal"], fontName="Helvetica",
        fontSize=10, leading=14, textColor=colors.HexColor("#333333"),
        spaceAfter=5
    )
    subject_style = ParagraphStyle(
        "Subject", parent=meta_style, fontName="Helvetica-Bold",
        spaceBefore=5, spaceAfter=12
    )

    story = []
    if template == "modern":
        from reportlab.platypus import Table, TableStyle
        header_data = [[
            Paragraph(safe_text(name), heading),
        ], [
            Paragraph(safe_text(contact), contact_style)
        ]] if contact else [[Paragraph(safe_text(name), heading)]]
        header = Table(header_data, colWidths=[166*mm])
        header.setStyle(TableStyle([
            ("BACKGROUND", (0, 0), (-1, -1), colors.HexColor("#1F4E79")),
            ("LEFTPADDING", (0, 0), (-1, -1), 8*mm),
            ("RIGHTPADDING", (0, 0), (-1, -1), 8*mm),
            ("TOPPADDING", (0, 0), (-1, 0), 7*mm),
            ("BOTTOMPADDING", (0, -1), (-1, -1), 7*mm),
        ]))
        story.extend([header, Spacer(1, 13*mm)])
    else:
        display_name = name.upper() if template == "minimal" else name
        story.append(Paragraph(safe_text(display_name), heading))
        if contact:
            story.append(Paragraph(safe_text(contact), contact_style))
        story.append(Spacer(1, 4*mm))
        if template == "classic":
            story.append(HRFlowable(width="100%", thickness=0.7,
                                    color=colors.HexColor("#777777")))
            story.append(Spacer(1, 7*mm))
        else:
            story.append(Spacer(1, 5*mm))

    story.append(Paragraph(safe_text(date_text), meta_style))
    story.append(Paragraph(
        safe_text(hiring) + "<br/>" + safe_text(company_name), meta_style
    ))
    story.append(Paragraph(
        "Application for " + safe_text(job_title), subject_style
    ))

        for paragraph in re.split(r"\n\s*\n", body):
        paragraph = paragraph.strip()
        if paragraph:
            story.append(Paragraph(safe_text(paragraph), body_style))

    story.append(KeepTogether([
        Spacer(1, 3*mm),
        Paragraph("Yours sincerely,", body_style),
        Spacer(1, 7*mm),
        Paragraph("<b>" + safe_text(name) + "</b>", meta_style),
    ]))
    doc.build(story)

def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("input_json", help="Path to JSON input")
    parser.add_argument("--output", default="cover-letter.pdf",
                        help="Output PDF path (default: cover-letter.pdf)")
    args = parser.parse_args()
    try:
        data = json.loads(Path(args.input_json).read_text(encoding="utf-8"))
        if not isinstance(data, dict):
            raise ValueError("The input JSON must contain an object at its root.")
        build_pdf(data, args.output)
    except (OSError, json.JSONDecodeError, ValueError) as exc:
        parser.error(str(exc))
    output = Path(args.output)
    if not output.is_file() or output.stat().st_size == 0:
        parser.error("PDF generation did not produce a non-empty output file.")
    print(f"Created {output}")


if __name__ == "__main__":
    main()
