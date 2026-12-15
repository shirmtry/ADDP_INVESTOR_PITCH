import sys
sys.stdout.reconfigure(encoding="utf-8")
import pymupdf

for path in [
    r"C:\Users\dinht\Desktop\ADDP_INVESTOR_PITCH\ADDP_INVESTOR_PITCH_VI.pdf",
    r"C:\Users\dinht\Desktop\ADDP_INVESTOR_PITCH\ADDP_INVESTOR_PITCH_SHORT_VI.pdf",
    r"C:\Users\dinht\Desktop\ADDP_INVESTOR_PITCH\ADDP_INVESTOR_EXECUTIVE_SUMMARY_VI.pdf",
]:
    d = pymupdf.open(path)
    print("\n", path, "pages", d.page_count)
    bad = 0
    for i, page in enumerate(d):
        r = page.rect
        for b in page.get_text("blocks"):
            x0, y0, x1, y1 = b[:4]
            if x0 < -2 or y0 < -2 or x1 > r.width + 2 or y1 > r.height + 2:
                bad += 1
                print("  OOB page", i + 1, (round(x0, 1), round(y0, 1), round(x1, 1), round(y1, 1)), b[4][:80].replace("\n", " "))
    print("out_of_bounds_text_blocks", bad)
