import sys
sys.stdout.reconfigure(encoding="utf-8")
from reportlab.lib.pagesizes import A4
from reportlab.pdfgen import canvas
from reportlab.lib.colors import HexColor, white
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.lib.utils import simpleSplit

OUT = r"C:\Users\dinht\Desktop\ADDP_INVESTOR_PITCH\ADDP_INVESTOR_EXECUTIVE_SUMMARY_VI.pdf"

pdfmetrics.registerFont(TTFont("SegoeUI", r"C:\Windows\Fonts\segoeui.ttf"))
pdfmetrics.registerFont(TTFont("SegoeUI-Bold", r"C:\Windows\Fonts\segoeuib.ttf"))

NAVY = HexColor("#0B1F33")
NAVY2 = HexColor("#122B45")
TEAL = HexColor("#0FA3A3")
EMERALD = HexColor("#1FA97A")
GOLD = HexColor("#C9A227")
MIST = HexColor("#F2F6F8")
GRAY = HexColor("#5B6B7C")
LIGHT = HexColor("#D9E2E8")
RED = HexColor("#C0392B")

W, H = A4
M = 32
c = canvas.Canvas(OUT, pagesize=A4)
c.setTitle("ADDP — Tóm tắt nhà đầu tư 1 trang")

# Header
c.setFillColor(NAVY)
c.rect(0, H - 112, W, 112, fill=1, stroke=0)
c.setFillColor(TEAL)
c.rect(0, H - 116, W, 4, fill=1, stroke=0)
c.setFillColor(GOLD)
c.rect(M, H - 88, 54, 3, fill=1, stroke=0)
c.setFillColor(white)
c.setFont("SegoeUI-Bold", 27)
c.drawString(M, H - 52, "ADDP")
c.setFont("SegoeUI", 11)
c.setFillColor(HexColor("#DCE7EE"))
c.drawString(M, H - 72, "AUTONOMOUS DELIVERY PLATFORM · LỚP PHẦN MỀM ĐIỀU PHỐI GIAO NHẬN DRONE TỰ HÀNH")
c.setFont("SegoeUI-Bold", 9)
c.setFillColor(GOLD)
c.drawString(M, H - 96, "TÓM TẮT NHÀ ĐẦU TƯ · 1 TRANG · 15/12/2026 · BẢN V1.1 · TÀI LIỆU MẬT")
c.setFont("SegoeUI", 8)
c.setFillColor(HexColor("#B9C9D6"))
c.drawRightString(W - M, H - 96, "Kèm PPTX/PDF 28 slide · XLSX 3 kịch bản · Q&A 25 câu")

# helpers
def section_title(x, y, text, width):
    c.setFillColor(GOLD)
    c.setFont("SegoeUI-Bold", 8.5)
    c.drawString(x, y, text.upper())
    c.setStrokeColor(LIGHT)
    c.setLineWidth(0.6)
    c.line(x, y - 3, x + width, y - 3)
    return y - 12


def para(x, y, text, width, size=8.2, leading=9.6, color=HexColor("#243447"), font="SegoeUI"):
    c.setFillColor(color)
    c.setFont(font, size)
    lines = simpleSplit(text, font, size, width)
    for line in lines:
        c.drawString(x, y, line)
        y -= leading
    return y


def bold_line(x, y, label, text, width, size=8.2, leading=9.6):
    c.setFont("SegoeUI-Bold", size)
    c.setFillColor(NAVY)
    c.drawString(x, y, label)
    # crude inline continuation on same line if fits, else wrap
    c.setFont("SegoeUI", size)
    c.setFillColor(HexColor("#243447"))
    lines = simpleSplit(label + text, "SegoeUI", size, width)
    # draw full wrapped text; first line already drawn label only, so redraw cleanly
    c.setFillColor(HexColor("#243447"))
    y2 = y
    for line in lines:
        c.drawString(x, y2, line)
        y2 -= leading
    return y2


def bullet(x, y, text, width, size=8.2, leading=9.6):
    c.setFillColor(TEAL)
    c.circle(x + 1.8, y + 2.6, 1.6, fill=1, stroke=0)
    return para(x + 7, y, text, width - 7, size, leading)


def kpi(x, y, w, h, value, label, color=TEAL):
    c.setFillColor(HexColor("#F7FAFC"))
    c.roundRect(x, y - h, w, h, 3, fill=1, stroke=0)
    c.setFillColor(color)
    c.rect(x, y - h, 2.5, h, fill=1, stroke=0)
    c.setFillColor(NAVY)
    c.setFont("SegoeUI-Bold", 13)
    c.drawString(x + 7, y - 14, value)
    c.setFillColor(GRAY)
    c.setFont("SegoeUI", 7.2)
    lines = simpleSplit(label, "SegoeUI", 7.2, w - 10)
    yy = y - 23
    for line in lines[:2]:
        c.drawString(x + 7, yy, line)
        yy -= 8


# Body
left_x = M
right_x = W / 2 + 6
col_w = W / 2 - M - 8

y_left = H - 132
y_left = section_title(left_x, y_left, "Vấn đề", col_w)
y_left = para(left_x, y_left, "Một chuyến giao tự hành đi qua 9 bước phần mềm, nhưng đơn hàng, điều phối, đội bay, xác minh và giám sát thường nằm ở các hệ thống rời rạc. Hệ quả: chi phí tích hợp cao, trạng thái lệch, QR dễ bị quét lại, drone không được giải phóng, ngoại lệ không có người chịu trách nhiệm.", col_w)
y_left -= 3
y_left = para(left_x, y_left, "Đây là giả thuyết sản phẩm; chưa có phỏng vấn khách hàng.", col_w, 7.6, 9, RED, "SegoeUI-Bold")
y_left -= 6

y_left = section_title(left_x, y_left, "Giải pháp", col_w)
y_left = para(left_x, y_left, "ADDP là lớp phần mềm điều phối, không sản xuất drone. Bốn lớp: (1) đơn hàng & điểm gửi + QR ký; (2) điều phối & đội bay + HITL; (3) xác minh QR/token một lần & audit; (4) AI heuristic → PPO → ONNX, LLM agent, mô phỏng.", col_w)
y_left -= 6

y_left = section_title(left_x, y_left, "Beachhead", col_w)
y_left = para(left_x, y_left, "Khu công nghiệp: 478 KCN, 324 đang vận hành, 4,15 triệu lao động (2025). Một chủ thể ký hợp đồng, nhu cầu lặp lại, môi trường kiểm soát. Kế cận: resort (21,2 triệu khách quốc tế 2025) và campus/y tế (~400 bệnh viện tư). Nhu cầu & willingness-to-pay là ASSUMPTION.", col_w)
y_left -= 6

y_left = section_title(left_x, y_left, "Bằng chứng kỹ thuật (mức phần mềm)", col_w)
kpi(left_x, y_left, col_w / 2 - 4, 30, "270/270", "test đạt · 206 tích hợp + 64 đơn vị", TEAL)
kpi(left_x + col_w / 2 + 4, y_left, col_w / 2 - 4, 30, "94,10%", "coverage · 2.202/2.340 câu lệnh", EMERALD)
y_left -= 36
kpi(left_x, y_left, col_w / 2 - 4, 30, "9/9", "cổng dịch vụ ≥90% · 14/12/2026", TEAL)
kpi(left_x + col_w / 2 + 4, y_left, col_w / 2 - 4, 30, "7,23 ms", "P99 local · benchmark tổng hợp", GOLD)
y_left -= 38
y_left = para(left_x, y_left, "Chưa xác minh: Docker acceptance, staging, đánh giá bảo mật độc lập, bay vật lý (ROS 2/PX4 SITL), khách hàng, doanh thu, giờ bay. Trạng thái phát hành: BLOCKED. 270 test không phải 270 chuyến giao.", col_w, 7.8, 9.2, RED, "SegoeUI-Bold")

y_right = H - 132
y_right = section_title(right_x, y_right, "Thị trường (bottom-up)", col_w)
y_right = para(right_x, y_right, "TAM phần mềm 1.507,5 tỷ VND/năm (~58,0 triệu USD) = 2.577 điểm × ACV 585 triệu. SAM 292,5 tỷ (~11,2 triệu USD) = 500 điểm. SOM cơ sở cuối 2029: 14,6 tỷ ARR (~0,56 triệu USD) = 25 điểm; dải 13/25/40 điểm = 7,6/14,6/23,4 tỷ ARR. Doanh thu ghi nhận 2029 là 12,9 tỷ, không phải 14,6 tỷ ARR; upside 20,6 tỷ > SOM cơ sở nhưng < ARR cuối kỳ upside 23,4 tỷ. TAM ≈ 0,19% GMV logistics số 30 tỷ USD (2025). Số điểm/ACV là ASSUMPTION.", col_w)
y_right -= 5

y_right = section_title(right_x, y_right, "Mô hình doanh thu", col_w)
y_right = para(right_x, y_right, "Phí phần mềm 20.000 VND/chuyến + 35 triệu VND/tháng/điểm + triển khai 180 triệu/điểm + hỗ trợ. Năm 2029 cơ cấu: phí nền tảng 57%, phí chuyến 22%, triển khai 21%. ADDP không mua drone, không trả phi công.", col_w)
y_right -= 5

y_right = section_title(right_x, y_right, "Unit economics (giả định)", col_w)
y_right = para(right_x, y_right, "ACV 585 triệu/điểm/năm; chi phí phục vụ 178 triệu; lợi nhuận đóng góp 407 triệu; biên gộp định kỳ 69,6%; biên gộp gồm triển khai ~68,5–68,9%; CAC 380 triệu; hoàn vốn 11,2 tháng. Nếu giá −20%: biên 62%, hoàn vốn 15,7 tháng. Chưa có khách hàng xác nhận.", col_w)
y_right -= 5

y_right = section_title(right_x, y_right, "Pháp lý", col_w)
y_right = para(right_x, y_right, "Nghị định 288/2025/NĐ-CP (hiệu lực 05/11/2025): đăng ký UAV, người lái, giấy phép bay; Thông tư 146/2025/TT-BQP; Thông tư 78/2026/TT-BCA (mã định danh từ 20/7/2026). Vietnam Post đã có tuyến Cần Giờ–Vũng Tàu (phép 805/TC-QC, 19/01/2026). ADDP chưa có giấy phép; không tuyên bố giao hàng toàn quốc. Bắt đầu ở khu vực đóng, đối tác có phép.", col_w)
y_right -= 5

y_right = section_title(right_x, y_right, "Sử dụng vốn đề xuất (không phải ask)", col_w)
y_right = para(right_x, y_right, "Khung sử dụng vốn đề xuất 12 tỷ VND (~462 nghìn USD)/18 tháng — không phải số vốn gọi/loại vòng/định giá đã chốt: sản phẩm & kỹ thuật 45%; mô phỏng & kiểm thử 15%; bảo mật/pháp lý 10%; vận hành & pilot 10%; thương mại 10%; dự phòng 10%. Giải ngân 30/35/35% theo milestone. Số vốn, loại vòng, định giá: FOUNDER CONFIRMATION REQUIRED.", col_w)
y_right -= 5

y_right = section_title(right_x, y_right, "Kết luận", col_w)
y_right = para(right_x, y_right, "ADDP đã có phần mềm lõi chạy được và bằng chứng test; chưa có bay thật, khách hàng, doanh thu hay giấy phép. Vòng này biến nền tảng đã kiểm chứng thành pilot có phép và khách trả phí — với các tuyên bố được dán nhãn trung thực.", col_w)

# Footer
c.setStrokeColor(LIGHT)
c.setLineWidth(0.6)
c.line(M, 54, W - M, 54)
c.setFillColor(GRAY)
c.setFont("SegoeUI", 7)
c.drawString(M, 40, "Nguồn: e-Conomy 2025; FaIA 30/09/2026; Du lịch 08/12/2026 (cần xác nhận); Commonwealth 2026; NĐ 288/2025; MST 15/02/2026.")
c.drawString(M, 31, "Không có khách hàng, doanh thu, LOI, hợp đồng, giờ bay, chứng nhận hay giấy phép nào của ADDP được khẳng định. Số liệu tài chính/thị trường là giả định kế hoạch. Trạng thái: READY_FOR_INTERNAL_REVIEW.")
c.setFillColor(NAVY)
c.setFont("SegoeUI-Bold", 7)
c.drawRightString(W - M, 40, "ADDP · V1.1 · 15/12/2026")

c.showPage()
c.save()
print("saved", OUT)
