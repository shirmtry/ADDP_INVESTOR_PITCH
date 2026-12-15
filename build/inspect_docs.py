import sys
sys.stdout.reconfigure(encoding="utf-8")
import docx
import openpyxl

p = r"C:\Users\dinht\Desktop\ADDP_INVESTOR_PITCH\ADDP_PRESENTER_NOTES_VI.docx"
d = docx.Document(p)
print("DOCX paragraphs", len(d.paragraphs))
for i, x in enumerate(d.paragraphs):
    t = x.text.strip()
    if x.style.name.startswith("Heading") or (t and (t[:1].isdigit() or t.upper() == t and len(t) < 90)):
        print(i, repr(x.style.name), t[:140])

print("\nXLSX Mo_hinh_3_nam")
p = r"C:\Users\dinht\Desktop\ADDP_INVESTOR_PITCH\ADDP_FINANCIAL_ASSUMPTIONS.xlsx"
wb = openpyxl.load_workbook(p, data_only=True)
ws = wb["Mo_hinh_3_nam"]
for r in range(1, ws.max_row + 1):
    vals = [ws.cell(r, c).value for c in range(1, ws.max_column + 1)]
    if any(v is not None for v in vals):
        print(r, vals)
