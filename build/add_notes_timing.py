import sys
sys.stdout.reconfigure(encoding="utf-8")
from pptx import Presentation

for path in [
    r"C:\Users\dinht\Desktop\ADDP_INVESTOR_PITCH\ADDP_INVESTOR_PITCH_VI.pptx",
    r"C:\Users\dinht\Desktop\ADDP_INVESTOR_PITCH\ADDP_INVESTOR_PITCH_SHORT_VI.pptx",
]:
    prs = Presentation(path)
    n = len(prs.slides)
    for i, s in enumerate(prs.slides, 1):
        tf = s.notes_slide.notes_text_frame
        text = tf.text.strip()
        if "Thời lượng gợi ý" in text:
            continue
        if n == 28:
            timing = "~1,5 phút" if i <= 20 else "~1 phút"
        else:
            timing = "~1 phút"
        tf.text = text + f"\n\nThời lượng gợi ý: {timing} (script chi tiết: ADDP_PRESENTER_NOTES_VI.docx)."
    prs.save(path)
    print(path, "notes", n)
