import sys
sys.stdout.reconfigure(encoding="utf-8")
import os
import re
from pptx import Presentation
from pptx.util import Emu
import pymupdf
import openpyxl
import docx

BASE = r"C:\Users\dinht\Desktop\ADDP_INVESTOR_PITCH"

def check_pptx(path):
    prs = Presentation(path)
    print("\nPPTX", os.path.basename(path))
    print("slides", len(prs.slides), "size_in", round(prs.slide_width / 914400, 3), round(prs.slide_height / 914400, 3))
    notes_ok = 0
    out_of_bounds = 0
    min_font = 99
    min_font_loc = None
    charts = 0
    images = 0
    pagenums = []
    texts = []
    for i, s in enumerate(prs.slides, 1):
        if s.has_notes_slide and s.notes_slide.notes_text_frame.text.strip():
            notes_ok += 1
        for sh in s.shapes:
            if sh.left < 0 or sh.top < 0 or sh.left + sh.width > prs.slide_width + 1000 or sh.top + sh.height > prs.slide_height + 1000:
                out_of_bounds += 1
                print("  OOB slide", i, sh.name, sh.left, sh.top, sh.width, sh.height)
            if sh.has_chart:
                charts += 1
            if sh.shape_type == 13:
                images += 1
            if sh.has_text_frame:
                t = sh.text_frame.text.strip()
                if t:
                    texts.append(t)
                    if re.match(r"^\d{1,2}\s*/\s*\d{1,2}$", t):
                        pagenums.append((i, t))
                for p in sh.text_frame.paragraphs:
                    for r in p.runs:
                        if r.font.size:
                            sz = r.font.size.pt
                            if sz < min_font:
                                min_font = sz
                                min_font_loc = (i, r.text[:60])
    print("notes_ok", notes_ok, "/", len(prs.slides))
    print("charts", charts, "images", images)
    print("out_of_bounds", out_of_bounds)
    print("min_font", min_font, "at", min_font_loc)
    print("pagenums first/last", pagenums[:2], pagenums[-2:])
    bad = [c for c in "�" if c in "".join(texts)]
    print("missing_glyph_marker", bool(bad))
    print("text_chars", sum(len(t) for t in texts))
    return prs

def check_pdf(path):
    d = pymupdf.open(path)
    txt = "".join(d[i].get_text() for i in range(d.page_count))
    print("\nPDF", os.path.basename(path), "pages", d.page_count, "chars", len(txt), "replacement_glyph", "�" in txt)

def check_xlsx(path):
    wb = openpyxl.load_workbook(path, data_only=False)
    wbv = openpyxl.load_workbook(path, data_only=True)
    print("\nXLSX sheets", wb.sheetnames)
    formulas = 0
    for ws in wb.worksheets:
        for row in ws.iter_rows():
            for cell in row:
                if isinstance(cell.value, str) and cell.value.startswith("="):
                    formulas += 1
    print("formula_cells", formulas)
    ws = wbv["Mo_hinh_3_nam"]
    for label, row in [("base", 8), ("conservative", 18), ("upside", 28)]:
        print(label, "sites", ws.cell(row, 4).value, "revenue", ws.cell(row, 6).value, "ebit", ws.cell(row, 11).value)
    dv = wbv["Dung_von"]
    print("use_of_funds_total", dv.cell(11, 3).value)

def check_docx(path):
    d = docx.Document(path)
    text = "\n".join(p.text for p in d.paragraphs)
    print("\nDOCX", os.path.basename(path), "paras", len(d.paragraphs), "chars", len(text))
    for needle in ["KỊCH BẢN THUYẾT TRÌNH 25–30 PHÚT", "KỊCH BẢN 10 PHÚT", "Q&A 25 CÂU", "CHECKLIST"]:
        print(needle, needle in text)

print("=== MAIN ===")
check_pptx(os.path.join(BASE, "ADDP_INVESTOR_PITCH_VI.pptx"))
check_pdf(os.path.join(BASE, "ADDP_INVESTOR_PITCH_VI.pdf"))
print("=== SHORT ===")
check_pptx(os.path.join(BASE, "ADDP_INVESTOR_PITCH_SHORT_VI.pptx"))
check_pdf(os.path.join(BASE, "ADDP_INVESTOR_PITCH_SHORT_VI.pdf"))
print("=== EXEC ===")
check_pdf(os.path.join(BASE, "ADDP_INVESTOR_EXECUTIVE_SUMMARY_VI.pdf"))
print("=== XLSX ===")
check_xlsx(os.path.join(BASE, "ADDP_FINANCIAL_ASSUMPTIONS.xlsx"))
print("=== DOCX ===")
check_docx(os.path.join(BASE, "ADDP_PRESENTER_NOTES_VI.docx"))
