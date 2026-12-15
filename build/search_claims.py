import sys
sys.stdout.reconfigure(encoding="utf-8")
from pptx import Presentation

p = r"C:\Users\dinht\Desktop\ADDP_INVESTOR_PITCH\ADDP_INVESTOR_PITCH_VI.pptx"
prs = Presentation(p)
terms = ["15–25", "15-25", "10–20", "10-20", "2–5 kg", "2-5 kg", "15–25 km", "tự động", "đã được cấp phép", "đã có khách", "SLA", "P99", "7,23", "cam kết", "chắc chắn", "toàn quốc"]
for i, s in enumerate(prs.slides, 1):
    for sh in s.shapes:
        if not sh.has_text_frame:
            continue
        t = sh.text_frame.text
        hits = [x for x in terms if x in t]
        if hits:
            print("slide", i, hits, repr(t[:240]))
