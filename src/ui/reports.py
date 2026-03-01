"""
Reports page — displays a saved report and provides PDF export.
"""

import re
from io import BytesIO

import streamlit as st


def show():
    st.title("Reports")

    if st.session_state.get("selected_report"):
        report = st.session_state.selected_report

        col_back, col_export, _ = st.columns([1, 1.5, 5])
        with col_back:
            if st.button("Back"):
                st.session_state.selected_report = None
                st.rerun()
        with col_export:
            pdf_bytes = _generate_pdf(report["title"], report["content"])
            st.download_button(
                label="Export PDF",
                data=pdf_bytes,
                file_name=f"{report['title'][:50].replace(' ', '_')}.pdf",
                mime="application/pdf",
            )

        st.divider()
        st.markdown(report["content"])
    else:
        st.info("Select a report from the Dashboard to view it here.")


def _generate_pdf(title: str, content: str) -> bytes:
    """Convert a Markdown report to a clean PDF using reportlab."""
    from reportlab.lib.pagesizes import A4
    from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
    from reportlab.lib.units import inch
    from reportlab.lib import colors
    from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, HRFlowable

    buf = BytesIO()
    doc = SimpleDocTemplate(
        buf,
        pagesize=A4,
        leftMargin=inch,
        rightMargin=inch,
        topMargin=0.8 * inch,
        bottomMargin=0.8 * inch,
    )

    styles = getSampleStyleSheet()

    heading1 = ParagraphStyle(
        "H1",
        parent=styles["Heading1"],
        fontSize=16,
        spaceAfter=8,
        textColor=colors.HexColor("#1a1a2e"),
    )
    heading2 = ParagraphStyle(
        "H2",
        parent=styles["Heading2"],
        fontSize=13,
        spaceAfter=6,
        spaceBefore=12,
        textColor=colors.HexColor("#16213e"),
    )
    heading3 = ParagraphStyle(
        "H3",
        parent=styles["Heading3"],
        fontSize=11,
        spaceAfter=4,
        spaceBefore=8,
    )
    body = ParagraphStyle(
        "Body",
        parent=styles["Normal"],
        fontSize=10,
        leading=14,
        spaceAfter=4,
    )
    bullet_style = ParagraphStyle(
        "Bullet",
        parent=body,
        leftIndent=16,
        bulletIndent=6,
    )

    story = []

    def _strip_md(text: str) -> str:
        text = re.sub(r"\*\*(.*?)\*\*", r"<b>\1</b>", text)
        text = re.sub(r"\*(.*?)\*", r"<i>\1</i>", text)
        text = re.sub(r"`(.*?)`", r"<font name='Courier'>\1</font>", text)
        text = re.sub(r"&(?!amp;|lt;|gt;|quot;|#)", "&amp;", text)
        return text

    for line in content.split("\n"):
        stripped = line.strip()

        if not stripped:
            story.append(Spacer(1, 5))
            continue

        if stripped == "---":
            story.append(HRFlowable(width="100%", thickness=0.5, color=colors.grey))
            story.append(Spacer(1, 4))
            continue

        if stripped.startswith("# "):
            story.append(Paragraph(_strip_md(stripped[2:]), heading1))
        elif stripped.startswith("## "):
            story.append(Paragraph(_strip_md(stripped[3:]), heading2))
        elif stripped.startswith("### "):
            story.append(Paragraph(_strip_md(stripped[4:]), heading3))
        elif stripped.startswith(("- ", "* ", "• ")):
            story.append(Paragraph(_strip_md(stripped[2:]), bullet_style, bulletText="•"))
        elif re.match(r"^\d+\.\s", stripped):
            num, rest = stripped.split(". ", 1)
            story.append(Paragraph(_strip_md(rest), bullet_style, bulletText=f"{num}."))
        elif stripped.startswith("|"):
            story.append(
                Paragraph(
                    f"<font name='Courier' size='8'>{stripped}</font>",
                    body,
                )
            )
        else:
            story.append(Paragraph(_strip_md(stripped), body))

    doc.build(story)
    buf.seek(0)
    return buf.read()
