from reportlab.lib.pagesizes import A4
from reportlab.lib import colors
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle
from reportlab.lib.units import inch
import io, datetime

def generate_pdf(user_name: str, best: dict, weights: dict) -> bytes:
    buf    = io.BytesIO()
    doc    = SimpleDocTemplate(buf, pagesize=A4,
                               rightMargin=inch*0.75, leftMargin=inch*0.75,
                               topMargin=inch*0.75, bottomMargin=inch*0.75)
    styles = getSampleStyleSheet()
    elems  = []

    title_style = ParagraphStyle("title", parent=styles["Title"],
                                 fontSize=22, textColor=colors.HexColor("#1d4ed8"),
                                 spaceAfter=4)
    h2_style    = ParagraphStyle("h2", parent=styles["Heading2"],
                                 fontSize=13, textColor=colors.HexColor("#1e3a8a"),
                                 spaceBefore=14, spaceAfter=6)
    body_style  = styles["Normal"]

    elems.append(Paragraph("G · TRADE — Portfolio Optimization Report", title_style))
    elems.append(Paragraph(
        f"Prepared for: <b>{user_name}</b> &nbsp;|&nbsp; "
        f"Date: <b>{datetime.date.today().strftime('%d %B %Y')}</b>",
        body_style))
    elems.append(Spacer(1, 16))

    elems.append(Paragraph("Methodology", h2_style))
    elems.append(Paragraph(
        "This report uses the <b>Markowitz Mean-Variance Optimization</b> model "
        "solved via <b>CVXPY</b> (Convex Optimization). The efficient frontier is "
        "constructed by minimizing portfolio variance for a range of target returns. "
        "The recommended portfolio maximizes the <b>Sharpe Ratio</b> (risk-adjusted return).",
        body_style))
    elems.append(Spacer(1, 10))

    elems.append(Paragraph("Optimal Portfolio Metrics", h2_style))
    metrics = [
        ["Metric", "Value"],
        ["Expected Annual Return", f"{best['return']}%"],
        ["Annual Risk (Std Dev)",  f"{best['risk']}%"],
        ["Sharpe Ratio",           str(best['sharpe'])],
        ["Risk-Free Rate",         "6.5% (India 10Y bond)"],
    ]
    mt = Table(metrics, colWidths=[3*inch, 2*inch])
    mt.setStyle(TableStyle([
        ("BACKGROUND", (0,0), (-1,0), colors.HexColor("#1d4ed8")),
        ("TEXTCOLOR",  (0,0), (-1,0), colors.white),
        ("FONTNAME",   (0,0), (-1,0), "Helvetica-Bold"),
        ("GRID",       (0,0), (-1,-1), 0.5, colors.HexColor("#cbd5e1")),
        ("BACKGROUND", (0,1), (-1,-1), colors.HexColor("#f8fafc")),
        ("ROWBACKGROUNDS", (0,1), (-1,-1),
         [colors.HexColor("#f8fafc"), colors.HexColor("#eff6ff")]),
        ("FONTSIZE",   (0,0), (-1,-1), 11),
        ("PADDING",    (0,0), (-1,-1), 7),
    ]))
    elems.append(mt)
    elems.append(Spacer(1, 14))

    elems.append(Paragraph("Recommended Stock Allocation", h2_style))
    rows = [["Stock", "Weight (%)", "Allocation on ₹1L"]]
    for ticker, w in sorted(weights.items(), key=lambda x: -x[1]):
        if w >= 0.001:
            rows.append([
                ticker.replace(".NS",""),
                f"{w*100:.2f}%",
                f"₹{w*100000:,.0f}",
            ])
    wt = Table(rows, colWidths=[2.5*inch, 1.8*inch, 2*inch])
    wt.setStyle(TableStyle([
        ("BACKGROUND", (0,0), (-1,0), colors.HexColor("#1d4ed8")),
        ("TEXTCOLOR",  (0,0), (-1,0), colors.white),
        ("FONTNAME",   (0,0), (-1,0), "Helvetica-Bold"),
        ("GRID",       (0,0), (-1,-1), 0.5, colors.HexColor("#cbd5e1")),
        ("ROWBACKGROUNDS", (0,1), (-1,-1),
         [colors.HexColor("#f8fafc"), colors.HexColor("#eff6ff")]),
        ("FONTSIZE",   (0,0), (-1,-1), 10),
        ("PADDING",    (0,0), (-1,-1), 6),
    ]))
    elems.append(wt)
    elems.append(Spacer(1, 14))

    elems.append(Paragraph("Disclaimer", h2_style))
    elems.append(Paragraph(
        "This report is generated for academic purposes only. "
        "Past performance is not indicative of future results. "
        "Please consult a SEBI-registered advisor before making investment decisions.",
        body_style))

    doc.build(elems)
    return buf.getvalue()
