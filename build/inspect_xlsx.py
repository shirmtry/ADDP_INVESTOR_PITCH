import sys
sys.stdout.reconfigure(encoding="utf-8")
import openpyxl

p = r"C:\Users\dinht\Desktop\ADDP_INVESTOR_PITCH\ADDP_FINANCIAL_ASSUMPTIONS.xlsx"
wb = openpyxl.load_workbook(p, data_only=False)
for name in wb.sheetnames:
    ws = wb[name]
    print("\n===", name, ws.max_row, ws.max_column, "===")
    for r in range(1, min(ws.max_row, 50) + 1):
        vals = [ws.cell(r, c).value for c in range(1, ws.max_column + 1)]
        if any(v is not None for v in vals):
            print(r, vals)
