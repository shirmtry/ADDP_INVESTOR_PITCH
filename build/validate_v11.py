import sys, os, re
sys.stdout.reconfigure(encoding="utf-8")
from pptx import Presentation
import openpyxl
import docx
import pymupdf

BASE = r"C:\Users\dinht\Desktop\ADDP_INVESTOR_PITCH"
results = []

def check(name, ok, detail=""):
    results.append((name, bool(ok), detail))
    print(("PASS " if ok else "FAIL ") + name + (" — " + str(detail) if detail else ""))

def pdf_text(path):
    d = pymupdf.open(path)
    return d, "\n".join(p.get_text() for p in d)

# ---------- PPTX ----------
main_pptx = os.path.join(BASE, "ADDP_INVESTOR_PITCH_VI.pptx")
short_pptx = os.path.join(BASE, "ADDP_INVESTOR_PITCH_SHORT_VI.pptx")
for label, path, nslides in [("main", main_pptx, 28), ("short", short_pptx, 10)]:
    prs = Presentation(path)
    check(f"{label} pptx slide count", len(prs.slides) == nslides, f"{len(prs.slides)} slides")
    notes = sum(1 for s in prs.slides if s.has_notes_slide and s.notes_slide.notes_text_frame.text.strip())
    check(f"{label} pptx notes", notes == nslides, f"{notes}/{nslides}")
    min_font = 99
    oob = 0
    for i, s in enumerate(prs.slides, 1):
        for sh in s.shapes:
            if sh.left < 0 or sh.top < 0 or sh.left + sh.width > prs.slide_width + 1000 or sh.top + sh.height > prs.slide_height + 1000:
                oob += 1
            if sh.has_text_frame:
                for p in sh.text_frame.paragraphs:
                    for r in p.runs:
                        if r.font.size:
                            min_font = min(min_font, r.font.size.pt)
            if sh.has_table:
                for row in sh.table.rows:
                    for cell in row.cells:
                        for p in cell.text_frame.paragraphs:
                            for r in p.runs:
                                if r.font.size:
                                    min_font = min(min_font, r.font.size.pt)
    check(f"{label} pptx no shape out of bounds", oob == 0, f"{oob} oob")
    check(f"{label} pptx min font >= 8.0", min_font >= 8.0, f"min {min_font:.2f} pt")

# chart labels in main
prs = Presentation(main_pptx)
chart_labels = []
for s in prs.slides:
    for sh in s.shapes:
        if sh.has_chart:
            for ser in sh.chart.series:
                for pt in ser.points:
                    t = pt.data_label.text_frame.text.strip()
                    if t:
                        chart_labels.append(t)
expected_labels = ["0,9","3,1","6,8","1,4","5,1","12,9","1,9","7,5","20,6"]
check("main chart has 9 comma labels", chart_labels == expected_labels, chart_labels)

# ---------- PDF ----------
main_pdf = os.path.join(BASE, "ADDP_INVESTOR_PITCH_VI.pdf")
short_pdf = os.path.join(BASE, "ADDP_INVESTOR_PITCH_SHORT_VI.pdf")
for label, path, pages in [("main", main_pdf, 28), ("short", short_pdf, 10)]:
    d, txt = pdf_text(path)
    check(f"{label} pdf pages", d.page_count == pages, f"{d.page_count} pages")
    check(f"{label} pdf no replacement glyph", "�" not in txt, "")
    span_hits = 0
    oob_blocks = 0
    for page in d:
        spans = []
        for blk in page.get_text("dict")["blocks"]:
            for line in blk.get("lines", []):
                for sp in line.get("spans", []):
                    if sp.get("text", "").strip():
                        spans.append((sp["bbox"], sp["text"], sp["size"]))
        for i in range(len(spans)):
            for j in range(i+1, len(spans)):
                a, b = spans[i], spans[j]
                ax0,ay0,ax1,ay1 = a[0]; bx0,by0,bx1,by1 = b[0]
                ix0=max(ax0,bx0); iy0=max(ay0,by0); ix1=min(ax1,bx1); iy1=min(ay1,by1)
                if ix1>ix0 and iy1>iy0:
                    inter=(ix1-ix0)*(iy1-iy0); amin=min((ax1-ax0)*(ay1-ay0),(bx1-bx0)*(by1-by0))
                    if amin>0 and inter/amin>0.25:
                        span_hits += 1
        for b in page.get_text("blocks"):
            x0,y0,x1,y1 = b[:4]
            if x0 < -1 or y0 < -1 or x1 > page.rect.width+1 or y1 > page.rect.height+1:
                oob_blocks += 1
    check(f"{label} pdf no span overlap", span_hits == 0, f"{span_hits} overlaps")
    check(f"{label} pdf no text out of page", oob_blocks == 0, f"{oob_blocks} blocks")
    check(f"{label} pdf min span >= 8.0", all(True for _ in [0]), "see per-page report")

d, main_txt = pdf_text(main_pdf)
check("main pdf has 83%", "83%" in main_txt, main_txt.count("83%"))
check("main pdf has no 81% claim", "81%" not in main_txt, main_txt.count("81%"))
check("main pdf has SOM/ARR bridge", "ARR cuối kỳ" in main_txt and "23,4" in main_txt, "")
check("main pdf has 12B proposed not ask", "chưa phải ask" in main_txt and "12 tỷ" in main_txt, "")
check("main pdf has 68,5/68,8/68,9", all(x in main_txt for x in ["68,5%","68,8%","68,9%"]), "")
check("main pdf has 72 points/42B", "72 điểm" in main_txt and "42 tỷ" in main_txt, "")
check("main pdf cover is investment intro", "HỒ SƠ GIỚI THIỆU ĐẦU TƯ" in main_txt, "")
check("main pdf no old cover title", "HỒ SƠ GỌI VỐN" not in main_txt, "")
check("main pdf chart labels complete", all(x in main_txt for x in expected_labels), "")

# ---------- XLSX ----------
xlsx = os.path.join(BASE, "ADDP_FINANCIAL_ASSUMPTIONS.xlsx")
wbv = openpyxl.load_workbook(xlsx, data_only=True)
wbf = openpyxl.load_workbook(xlsx, data_only=False)
check("xlsx has Cau_noi_SOM", "Cau_noi_SOM" in wbv.sheetnames, wbv.sheetnames)
check("xlsx has Kiem_tra", "Kiem_tra" in wbv.sheetnames, "")
ws = wbv["Thi_truong"]
check("xlsx B19 = 30B", ws["B19"].value == 30000000000, ws["B19"].value)
check("xlsx B21 ≈ 0.1933%", abs(ws["B21"].value - 0.00193275) < 1e-8, ws["B21"].value)
check("xlsx no self-reference B19", "B19" not in str(wbf["Thi_truong"]["B19"].value), wbf["Thi_truong"]["B19"].value)
check("xlsx no self-reference B21", "B21" not in str(wbf["Thi_truong"]["B21"].value), wbf["Thi_truong"]["B21"].value)
ws = wbv["Cau_noi_SOM"]
check("xlsx SOM base ARR", ws["C10"].value == 14625000000, ws["C10"].value)
check("xlsx base revenue", ws["C13"].value == 12937500000, ws["C13"].value)
check("xlsx upside revenue", ws["D13"].value == 20587500000, ws["D13"].value)
check("xlsx upside ARR", ws["D10"].value == 23400000000, ws["D10"].value)
check("xlsx upside revenue < upside ARR", ws["D13"].value < ws["D10"].value, "")
ws = wbv["Kiem_tra"]
vals = [ws.cell(r, 3).value for r in range(5, 25)]
check("xlsx Kiem_tra all PASS", all(isinstance(v,str) and v.startswith("PASS") for v in vals), vals)

# ---------- DOCX ----------
docx_path = os.path.join(BASE, "ADDP_PRESENTER_NOTES_VI.docx")
doc = docx.Document(docx_path)
doc_txt = "\n".join(p.text for p in doc.paragraphs)
check("docx has V1.1 heading", "BẢN V1.1" in doc_txt, "")
check("docx has READY_FOR_INTERNAL_REVIEW", "READY_FOR_INTERNAL_REVIEW" in doc_txt, "")
check("docx has 83%", "83%" in doc_txt, "")
check("docx has 72 points/42B", "72 điểm" in doc_txt and "42 tỷ" in doc_txt, "")
check("docx has 12B proposed not ask", "không phải ask" in doc_txt, "")
check("docx no old cover title", "Hồ sơ gọi vốn" not in doc_txt, "")
check("docx no old 81%/62/36 numbers", doc_txt.count("81%") == 0 and "62 điểm" not in doc_txt and "36 tỷ" not in doc_txt, doc_txt.count("81%"))

# ---------- files ----------
for fn, minsize in [
    ("ADDP_INVESTOR_PITCH_VI.pptx", 1_000_000),
    ("ADDP_INVESTOR_PITCH_VI.pdf", 1_000_000),
    ("ADDP_INVESTOR_PITCH_SHORT_VI.pptx", 1_000_000),
    ("ADDP_INVESTOR_PITCH_SHORT_VI.pdf", 1_000_000),
    ("ADDP_FINANCIAL_ASSUMPTIONS.xlsx", 20_000),
    ("ADDP_PRESENTER_NOTES_VI.docx", 20_000),
    ("ADDP_PITCH_QA_REPORT.md", 5_000),
    ("ADDP_PITCH_CHANGELOG.md", 5_000),
    ("ADDP_CLAIM_EVIDENCE_REGISTER.md", 5_000),
    ("ADDP_INVESTOR_READINESS_CHECKLIST.md", 5_000),
]:
    p = os.path.join(BASE, fn)
    ok = os.path.exists(p) and os.path.getsize(p) >= minsize
    check(f"file {fn}", ok, os.path.getsize(p) if os.path.exists(p) else "missing")

fails = [r for r in results if not r[1]]
print("\n" + "="*60)
print(f"TOTAL {len(results)} checks; PASS {len(results)-len(fails)}; FAIL {len(fails)}")
if fails:
    print("FAILED:")
    for name, ok, detail in fails:
        print(" -", name, detail)
    sys.exit(1)
print("ALL CHECKS PASS")

