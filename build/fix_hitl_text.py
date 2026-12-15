import sys
sys.stdout.reconfigure(encoding="utf-8")
from pptx import Presentation

p = r"C:\Users\dinht\Desktop\ADDP_INVESTOR_PITCH\ADDP_INVESTOR_PITCH_VI.pptx"
prs = Presentation(p)
old = "mức trung bình tự động theo 30 giây, mức cao chờ người phê duyệt"
new = "mức trung bình có 30 giây để xác nhận (hết hạn thì từ chối), mức cao chờ người phê duyệt"
changed = 0
for s in prs.slides:
    for sh in s.shapes:
        if not sh.has_text_frame:
            continue
        for para in sh.text_frame.paragraphs:
            for run in para.runs:
                if old in run.text:
                    run.text = run.text.replace(old, new)
                    changed += 1
prs.save(p)
print("changed", changed)
