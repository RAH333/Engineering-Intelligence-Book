import os
from docx import Document
from fpdf import FPDF


MD_PATH = "manuscript/Engineering_Intelligence_Book_Rahul_Saini.md"
DOCX_OUT = "editions/Engineering_Intelligence_Book_Rahul_Saini.docx"
PDF_OUT = "editions/Engineering_Intelligence_KDP_Edition_Rahul_Saini.pdf"


def build_docx(lines):
    doc = Document()
    for raw in lines:
        line = raw.strip()
        if not line or line == "---":
            continue
        if line.startswith("# "):
            doc.add_heading(line[2:], level=0)
        elif line.startswith("## "):
            doc.add_heading(line[3:], level=1)
        elif line.startswith("### "):
            doc.add_heading(line[4:], level=2)
        elif line.startswith("* "):
            doc.add_paragraph(line[2:], style="List Bullet")
        else:
            doc.add_paragraph(line.replace("**", "").replace("`", ""))
    doc.save(DOCX_OUT)
    print(f"Generated -> {DOCX_OUT}")


def build_pdf(lines):
    pdf = FPDF(format=(152.4, 228.6))  # 6" x 9" KDP trim size
    pdf.set_margins(18, 18, 18)
    pdf.set_auto_page_break(auto=True, margin=18)
    pdf.add_page()
    pdf.set_font("Helvetica", size=10)

    for raw in lines:
        line = raw.strip()
        if not line or line == "---":
            pdf.ln(3)
            continue
        clean = line.replace("**", "").replace("`", "").encode("latin-1", "replace").decode("latin-1")
        if clean.startswith("# "):
            pdf.set_font("Helvetica", "B", 16)
            pdf.multi_cell(0, 8, clean[2:])
            pdf.ln(3)
            pdf.set_font("Helvetica", size=10)
        elif clean.startswith("## "):
            pdf.ln(3)
            pdf.set_font("Helvetica", "B", 13)
            pdf.multi_cell(0, 7, clean[3:])
            pdf.ln(2)
            pdf.set_font("Helvetica", size=10)
        elif clean.startswith("### "):
            pdf.ln(2)
            pdf.set_font("Helvetica", "B", 11)
            pdf.multi_cell(0, 6, clean[4:])
            pdf.set_font("Helvetica", size=10)
        else:
            pdf.multi_cell(0, 5.5, clean)
    pdf.output(PDF_OUT)
    print(f"Generated -> {PDF_OUT}")


if __name__ == "__main__":
    os.makedirs("editions", exist_ok=True)
    with open(MD_PATH, "r", encoding="utf-8") as f:
        content_lines = f.readlines()
    build_docx(content_lines)
    build_pdf(content_lines)
  
