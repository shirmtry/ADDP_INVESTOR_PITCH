import sys
sys.stdout.reconfigure(encoding="utf-8")
import docx
from docx.shared import Pt

PATH = r"C:\Users\dinht\Desktop\ADDP_INVESTOR_PITCH\ADDP_PRESENTER_NOTES_VI.docx"
doc = docx.Document(PATH)


def h1(text):
    p = doc.add_heading(text, level=1)
    return p


def h2(text):
    p = doc.add_heading(text, level=2)
    return p


def para(label, text):
    p = doc.add_paragraph()
    r = p.add_run(label)
    r.bold = True
    p.add_run(text)
    p.paragraph_format.space_after = Pt(4)
    return p


def bullet(text):
    p = doc.add_paragraph(text, style="List Bullet")
    p.paragraph_format.space_after = Pt(2)


doc.add_page_break()
h1("7. KỊCH BẢN THUYẾT TRÌNH 25–30 PHÚT (20 SLIDE CHÍNH)")
doc.add_paragraph(
    "Mục tiêu: dẫn nhà đầu tư qua một câu chuyện duy nhất — vấn đề kinh tế, "
    "lớp phần mềm điều phối, thị trường đầu tiên có kiểm soát, bằng chứng kỹ thuật, "
    "con đường pháp lý, mô hình doanh thu và khoản vốn cần thiết. Không đọc slide; "
    "mỗi slide chỉ nói một ý. Tổng thời lượng 29–30 phút, chưa gồm Q&A."
)

slides = [
    ("Slide 01 — Cover (0:00–0:30)", [
        ("Thông điệp:", "ADDP không bán drone; ADDP bán lớp phần mềm điều phối để một đội drone vận hành được."),
        ("Lời thoại:", "“Chào anh/chị. ADDP là nền tảng phần mềm điều phối giao nhận bằng drone tự hành tại Việt Nam. Chúng tôi không sản xuất drone, không sở hữu đội bay. Chúng tôi xây lớp phần mềm kết nối đơn hàng, điểm gửi, đội drone, xác minh giao hàng và người giám sát thành một quy trình kiểm soát được. Hôm nay tôi xin trình bày trong 30 phút: vấn đề, thị trường, sản phẩm, bằng chứng, pháp lý, tài chính và khoản vốn đề xuất.”"),
        ("Bằng chứng:", "Định vị từ `docs/ARCHITECTURE.md`; repo có 9 dịch vụ phần mềm, không có mã sản xuất drone."),
        ("Chuyển ý:", "“Để bắt đầu, đây là luận điểm đầu tư trong một câu.”"),
    ]),
    ("Slide 02 — Luận điểm đầu tư (0:30–1:45)", [
        ("Thông điệp:", "Điểm nghẽn không phải cánh quạt; điểm nghẽn là lớp điều phối."),
        ("Lời thoại:", "“Luận điểm của chúng tôi rất đơn giản: drone đã đủ tốt cho nhiều bài toán, nhưng để vận hành thương mại, bạn cần một lớp phần mềm nối đơn hàng, điều phối, xác minh và giám sát. Thiếu lớp đó, mỗi điểm triển khai là một dự án tích hợp thủ công, không scale được. ADDP xây lớp đó theo hướng trung lập: chạy được với drone của nhiều hãng, bắt đầu ở môi trường có kiểm soát, và chỉ mở rộng khi có phép.”"),
        ("Bằng chứng:", "9 dịch vụ; Kong/Kafka/Redis/PostgreSQL; 270/270 test (mức phần mềm)."),
        ("Chuyển ý:", "“Vậy vấn đề kinh tế cụ thể là gì?”"),
    ]),
    ("Slide 03 — Vấn đề (1:45–3:45)", [
        ("Thông điệp:", "Last-mile bị chia cắt giữa đơn hàng, điều phối, đội bay và xác minh — dẫn tới chi phí cao, trạng thái lệch, khó scale."),
        ("Lời thoại:", "“Một chuyến giao tự hành đi qua nhiều bước: đặt hàng, điểm gửi, điều phối, gán drone, xác minh lấy hàng, bay, xác minh giao, hoàn tất, giám sát. Mỗi bước thường nằm ở một hệ thống khác nhau. Đơn hàng ở POS/ERP; điều phối ở spreadsheet; đội bay ở giao diện của hãng drone; xác minh bằng ảnh/chữ ký. Kết quả: chi phí tích hợp cao, trạng thái dễ lệch, QR dễ bị quét lại, drone không được giải phóng, ngoại lệ không có người chịu trách nhiệm. Đây là giả thuyết sản phẩm của chúng tôi, chưa phỏng vấn khách hàng; vòng này sẽ kiểm chứng.”"),
        ("Bằng chứng:", "Phân tích kiến trúc; e-Conomy SEA 2025; 478 KCN; 21,2 triệu khách quốc tế. Vấn đề khách hàng là ASSUMPTION."),
        ("Chuyển ý:", "“Vì sao bây giờ? Vì ba đường cong đang hội tụ.”"),
    ]),
    ("Slide 04 — Vì sao bây giờ? (3:45–5:45)", [
        ("Thông điệp:", "Nhu cầu, công nghệ và pháp lý vừa đủ chín để mở cửa sổ 24–36 tháng."),
        ("Lời thoại:", "“Thứ nhất, pháp lý: Nghị định 288/2025/NĐ-CP có hiệu lực từ 05/11/2025, lần đầu tạo khuôn khổ tương đối đầy đủ cho đăng ký, người lái và giấy phép bay. Thứ hai, tiền lệ: Vietnam Post đã mở tuyến UAV xuyên biển Cần Giờ – Vũng Tàu tháng 02/2026 với giấy phép 805/TC-QC. Thứ ba, nhu cầu: kinh tế số 39 tỷ USD, TMĐT 25 tỷ, vận tải/giao đồ ăn 5 tỷ. Thứ tư, công nghệ: 4G/5G, RTK, AI edge, pin. Cửa sổ này không phải để bay đại trà, mà để vận hành có kiểm soát và tích lũy dữ liệu trước khi thị trường mở rộng.”"),
        ("Bằng chứng:", "Nghị định 288/2025; Thông tư 146/2025/TT-BQP; MST 15/02/2026; e-Conomy SEA 2025."),
        ("Chuyển ý:", "“Vậy ADDP làm gì trong cửa sổ đó?”"),
    ]),
    ("Slide 05 — Giải pháp (5:45–7:45)", [
        ("Thông điệp:", "Bốn lớp: nhu cầu/đơn hàng, điều phối, tin cậy, trí tuệ — tất cả trong một nền tảng trung lập."),
        ("Lời thoại:", "“ADDP có bốn lớp. Lớp một: đơn hàng và điểm gửi, gồm merchant, mã điểm giao, QR ký. Lớp hai: điều phối và đội bay, gồm chọn drone, chấm điểm, khóa, HITL. Lớp ba: tin cậy, gồm xác minh QR, token một lần, chống replay, audit. Lớp bốn: trí tuệ, gồm heuristic, PPO/ONNX, LLM agent và mô phỏng. Điểm quan trọng: chúng tôi không khóa khách vào một hãng drone. Cùng một API, cùng một quy trình, nhiều loại drone.”"),
        ("Bằng chứng:", "9 service; Kong; Redis GEO; Kafka outbox; QR/token; HITL."),
        ("Chuyển ý:", "“Một chuyến đi qua hệ thống như thế nào?”"),
    ]),
    ("Slide 06 — Cách sản phẩm vận hành (7:45–9:45)", [
        ("Thông điệp:", "9 bước phần mềm + bước bay vật lý; xác thực hai đầu, giải phóng drone sau hoàn tất."),
        ("Lời thoại:", "“Đây là luồng 9 bước. Đơn được tạo với idempotency key; order lưu và phát event qua outbox. Dispatch lọc drone idle, pin trên 30%, đủ tầm, chấm điểm và xếp hạng; nếu rủi ro trung bình/cao, chuyển HITL. Drone được khóa 30 giây và gán mission. Tại điểm lấy, quét QR: verification kiểm chữ ký, đơn, mission. Bay tới điểm giao; quét QR lần hai; hệ thống cấp token một lần và tiêu thụ token; đơn chuyển delivered; drone được giải phóng. Bước bay vật lý do đối tác có giấy phép thực hiện, không phải phần mềm.”"),
        ("Bằng chứng:", "FSM 8 trạng thái; QR ký; token one-time; test replay/sai nhiệm vụ."),
        ("Chuyển ý:", "“Bên dưới là kiến trúc kỹ thuật.”"),
    ]),
    ("Slide 07 — Kiến trúc sản phẩm (9:45–11:30)", [
        ("Thông điệp:", "9 dịch vụ, event-driven, dữ liệu tách biệt, sẵn sàng scale ngang."),
        ("Lời thoại:", "“Kiến trúc gồm 9 dịch vụ FastAPI sau Kong DB-less. PostgreSQL cho giao dịch; Redis cho vị trí, khóa, stream; Kafka cho event và outbox; Prometheus/Grafana cho quan sát. Mỗi service có DB riêng, nên lỗi một phần không kéo cả hệ thống. Outbox bảo đảm không mất event; idempotency bảo đảm không tạo trùng; circuit breaker bảo vệ khi phụ thuộc lỗi. Đây là nền tảng production-grade về mặt thiết kế, nhưng chưa có staging/production được xác minh — tôi sẽ nói rõ ở slide kiểm chứng.”"),
        ("Bằng chứng:", "`docs/ARCHITECTURE.md`; docker-compose; OpenAPI 31 path/35 thao tác."),
        ("Chuyển ý:", "“Chúng tôi bán nền tảng này cho ai trước?”"),
    ]),
    ("Slide 08 — Beachhead KCN (11:30–13:30)", [
        ("Thông điệp:", "KCN là thị trường đầu tiên vì có chủ thể, mật độ, kiểm soát và tính lặp lại."),
        ("Lời thoại:", "“Chúng tôi không bắt đầu bằng giao đồ ăn trong phố. Chúng tôi bắt đầu bằng khu công nghiệp: 478 KCN đã thành lập, 324 đang vận hành, 4,15 triệu lao động. Một ban quản lý hoặc chủ đầu tư hạ tầng có thể ký một hợp đồng cho nhiều nhà máy. Nhu cầu nội khu là chứng từ, linh kiện khẩn, mẫu kiểm nghiệm — ngắn, lặp lại. Môi trường tương đối kiểm soát, dễ bố trí điểm cất/hạ cánh. Kế cận là resort và campus/y tế. Tôi nhấn mạnh: nhu cầu và willingness-to-pay hiện là giả định, chưa phỏng vấn; đây là việc của 6 tháng đầu.”"),
        ("Bằng chứng:", "478/324/4,15 triệu — Cục Đầu tư nước ngoài 2025; ma trận phân khúc là ASSUMPTION."),
        ("Chuyển ý:", "“Thị trường này lớn đến đâu?”"),
    ]),
    ("Slide 09 — TAM/SAM/SOM (13:30–15:15)", [
        ("Thông điệp:", "TAM phần mềm 58 triệu USD/năm; SAM 11,2 triệu; SOM cơ sở 0,56 triệu ARR — bottom-up, thận trọng."),
        ("Lời thoại:", "“Chúng tôi không lấy thị trường drone toàn cầu làm TAM. Chúng tôi tính bottom-up: mỗi điểm trả 585 triệu VND/năm, gồm 35 triệu/tháng nền tảng và 20.000 VND/chuyến × 25 chuyến/ngày × 330 ngày. Với 2.577 điểm ưu tiên, TAM là 1.507 tỷ VND, khoảng 58 triệu USD. SAM 3 năm là 500 điểm, 292 tỷ, khoảng 11,2 triệu USD. SOM cơ sở cuối 2029 là 25 điểm, 14,6 tỷ ARR, khoảng 0,56 triệu USD. Kiểm tra top-down: TAM chỉ bằng 0,19% GMV logistics số 30 tỷ USD — mức thận trọng. Mọi số điểm/ACV là giả định, không phải dữ liệu đo.”"),
        ("Bằng chứng:", "`ADDP_MARKET_SIZING_MODEL.md`; e-Conomy SEA 2025; 478 KCN; 21,2 triệu khách."),
        ("Chuyển ý:", "“Với thị trường đó, chúng tôi kiếm tiền thế nào?”"),
    ]),
    ("Slide 10 — Mô hình doanh thu (15:15–16:45)", [
        ("Thông điệp:", "Bốn dòng: phí chuyến, triển khai/tích hợp, subscription, hỗ trợ — bắt đầu từ phần mềm, không bán drone."),
        ("Lời thoại:", "“Mô hình doanh thu có bốn dòng. Phí phần mềm mỗi chuyến 20.000 VND; phí nền tảng 35 triệu/tháng/điểm; phí triển khai 180 triệu/điểm một lần; hỗ trợ vận hành. Năm 2029 cơ cấu dự kiến: phí nền tảng 57%, phí chuyến 22%, triển khai 21%. Ai trả? Ban quản lý KCN, chủ resort, bệnh viện/campus. ADDP không mua drone, không trả lương phi công; chi phí đó thuộc đối tác vận hành. Đây là lý do biên gộp phần mềm cao, nhưng cũng là lý do phụ thuộc đối tác — tôi sẽ nói ở phần rủi ro.”"),
        ("Bằng chứng:", "`Gia_dinh`, `Mo_hinh_3_nam`; giá là ASSUMPTION."),
        ("Chuyển ý:", "“Unit economics trông thế nào?”"),
    ]),
    ("Slide 11 — Unit economics (16:45–18:15)", [
        ("Thông điệp:", "Biên gộp ~70%, hoàn vốn CAC ~11 tháng — nhưng là giả định, không phải kết quả."),
        ("Lời thoại:", "“Mỗi điểm doanh thu 585 triệu/năm; chi phí phục vụ 178 triệu, gồm cloud 45, hỗ trợ 0,15 FTE 108, API 25. Lợi nhuận đóng góp 407 triệu, biên 69,6%. CAC giả định 380 triệu, hoàn vốn 11,2 tháng. Điểm hòa vốn khoảng 12 điểm theo opex 2027 và 23 điểm theo opex 2029. Nếu giá giảm 20%, biên còn 62%, hoàn vốn 15,7 tháng; nếu tần suất chỉ 15 chuyến/ngày, biên 65,7%, hoàn vốn 13,4 tháng. Đây là mô hình phần mềm thuần; chi phí drone/pin/bảo hiểm không nằm trong COGS của ADDP.”"),
        ("Bằng chứng:", "`Unit_Economics`; độ tin cậy thấp/trung bình; cần pilot."),
        ("Chuyển ý:", "“Vậy cạnh tranh thì sao?”"),
    ]),
    ("Slide 12 — Bức tranh cạnh tranh (18:15–19:30)", [
        ("Thông điệp:", "Không đối đầu hãng drone; cạnh tranh ở lớp điều phối trung lập."),
        ("Lời thoại:", "“Có bốn nhóm. Nhà sản xuất/vận hành tích hợp dọc như Zipline, Wing, Meituan: mạnh ở thị trường bản địa, nhưng khóa thiết bị. Nền tảng giao hàng như Grab, ShopeeFood, Viettel Post, Vietnam Post: có nhu cầu nhưng chưa có lớp điều phối drone đa hãng. UTM/airspace như AirMap, ANRA: quản lý không lưu, không tích hợp order → xác minh giao. In-house/3PL: kiểm soát nhưng chi phí cao, khó scale. ADDP đứng ở giữa: trung lập, tích hợp nhiều drone, có xác minh và HITL. Chúng tôi không kết luận đối thủ yếu hơn.”"),
        ("Bằng chứng:", "Nguồn công khai Autrik/Vertus; chưa khảo sát tính năng từng đối thủ."),
        ("Chuyển ý:", "“Vậy hào bảo vệ của ADDP là gì?”"),
    ]),
    ("Slide 13 — Khác biệt & hào bảo vệ (19:30–20:45)", [
        ("Thông điệp:", "6 lớp phòng thủ; hào chưa tồn tại — chỉ hình thành khi có khách, dữ liệu và chi phí chuyển đổi."),
        ("Lời thoại:", "“Sáu lớp: một, trung lập thiết bị; hai, lớp tin cậy QR/token; ba, HITL theo rủi ro; bốn, độ tin cậy event-driven; năm, vòng lặp dữ liệu AI; sáu, hồ sơ tuân thủ/audit. Nhưng tôi phải nói thẳng: hào chưa tồn tại. Nó chỉ hình thành khi có khách hàng đã triển khai, tích hợp sâu vào quy trình, dữ liệu vận hành thực tế và chi phí chuyển đổi. Đây là lý do vòng vốn này tập trung vào pilot, không phải mở rộng bằng mọi giá.”"),
        ("Bằng chứng:", "`docs/FEATURE_MATRIX.md`; kiến trúc; chưa có khách."),
        ("Chuyển ý:", "“Vậy bằng chứng kỹ thuật hiện có là gì?”"),
    ]),
    ("Slide 14 — Kiểm chứng & tiến độ (20:45–22:15)", [
        ("Thông điệp:", "Phần mềm đã được test; bay thật, staging, Docker, bảo mật độc lập và khách hàng vẫn chưa."),
        ("Lời thoại:", "“Về phần mềm: 270/270 test đạt, 206 tích hợp và 64 đơn vị, 0 lỗi, 0 bỏ qua; coverage 94,10%, 9/9 cổng dịch vụ trên 90%; chạy ngày 14/12/2026. AI: PPO so với heuristic cho 506 so với 505 đơn giao, 0 so với 7 va chạm; P99 7,23 ms trên benchmark local. Nhưng: Docker acceptance chưa xác minh, staging chưa, đánh giá bảo mật độc lập chưa, bay vật lý chưa, khách hàng/doanh thu/giờ bay chưa. Trạng thái phát hành là BLOCKED. 270 test không phải 270 chuyến giao.”"),
        ("Bằng chứng:", "`docs/NATIVE_REGRESSION_REPORT.md`; `docs/RELEASE_ACCEPTANCE.md`; `ai/models/README.md`."),
        ("Chuyển ý:", "“Vậy pháp lý cho phép làm gì?”"),
    ]),
    ("Slide 15 — An toàn, bảo mật & pháp lý (22:15–23:45)", [
        ("Thông điệp:", "Có khuôn khổ, không có phép đại trà; đi theo khu vực đóng, đối tác có giấy phép, từng phê duyệt."),
        ("Lời thoại:", "“Nghị định 288/2025/NĐ-CP yêu cầu đăng ký phương tiện, điều kiện người lái và giấy phép bay. Thông tư 146/2025/TT-BQP hướng dẫn; Thông tư 78/2026/TT-BCA cấp mã định danh từ 20/7/2026. Vietnam Post đã có tiền lệ tuyến Cần Giờ – Vũng Tàu với giấy phép 805/TC-QC. Nhưng ADDP chưa có giấy phép nào. Chúng tôi không tuyên bố giao hàng toàn quốc. Chiến lược: chỉ bay trong khu vực đóng/được cấp phép, cùng đối tác vận hành có phép, xin phép từng địa điểm; phần mềm có geofence, HITL, QR/token, log. Bảo hiểm và dữ liệu cá nhân là DATA GAP cần tư vấn.”"),
        ("Bằng chứng:", "Nghị định 288/2025; TT 146/2025; TT 78/2026; MST 15/02/2026."),
        ("Chuyển ý:", "“Vậy go-to-market cụ thể ra sao?”"),
    ]),
    ("Slide 16 — Lộ trình ra thị trường (23:45–25:15)", [
        ("Thông điệp:", "5 pha có điều kiện go/no-go: kiểm chứng → pilot có phép → pilot trả phí → nhân rộng → mở rộng."),
        ("Lời thoại:", "“Pha 1: hoàn tất software assurance, phỏng vấn 10 khách, chọn đối tác. Pha 2: pilot mô phỏng/lab, nộp hồ sơ phép, chọn một KCN. Pha 3: pilot có phép ≥100 chuyến, 1–2 khách trả phí. Pha 4: nhân rộng 5–10 điểm, chuẩn hóa triển khai 30 ngày. Pha 5: 25+ điểm qua đối tác, mở resort/campus. Mỗi pha có điều kiện dừng: không có phép thì không bay; không có unit economics thì không mở rộng. Đây là kế hoạch có điều kiện, không phải cam kết.”"),
        ("Bằng chứng:", "Lộ trình nội bộ; chưa có MOU/khách."),
        ("Chuyển ý:", "“24 tháng tới trông thế nào?”"),
    ]),
    ("Slide 17 — Lộ trình 24 tháng (25:15–26:30)", [
        ("Thông điệp:", "4 mốc 6 tháng: prototype/100 chuyến → 10 điểm → 30 điểm/medical pilot → 60 điểm/Series A."),
        ("Lời thoại:", "“Sáu tháng đầu: prototype, hồ sơ phép, 100 chuyến bay thử có kiểm soát, một pilot. Sáu tháng tiếp: 10 điểm, 5.000 chuyến/tháng, đo unit economics. Sáu tháng tiếp: 30 điểm, pilot KCN thứ hai, pilot y tế. Sáu tháng cuối: 60 điểm, 3 tỉnh, chuẩn bị Series A. Các mốc này gắn với vốn, pháp lý và đối tác; nếu một điều kiện không đạt, chúng tôi dừng hoặc điều chỉnh.”"),
        ("Bằng chứng:", "Kế hoạch; chưa thực hiện."),
        ("Chuyển ý:", "“Về tài chính, con số cụ thể là gì?”"),
    ]),
    ("Slide 18 — Dự báo tài chính 3 năm (26:30–27:45)", [
        ("Thông điệp:", "Base 2029: 12,9 tỷ VND doanh thu, EBIT gần hòa vốn; 3 kịch bản 13/25/40 điểm."),
        ("Lời thoại:", "“Mô hình 3 năm, 3 kịch bản. Cơ sở: 3 điểm mới 2027, 7 điểm 2028, 15 điểm 2029, tổng 25 điểm; doanh thu 12,9 tỷ VND năm 2029, EBIT −0,3 tỷ, gần hòa vốn. Thận trọng: 13 điểm, 6,8 tỷ, EBIT −4,5 tỷ. Tích cực: 40 điểm, 20,6 tỷ, EBIT +5,0 tỷ. Đây là kế hoạch, không phải kết quả; mọi ô giá/tần suất/opex có thể sửa trong file XLSX. Điểm hòa vốn phụ thuộc mạnh vào giá và tần suất.”"),
        ("Bằng chứng:", "`Mo_hinh_3_nam`; EBIT lũy kế −7,2 tỷ base."),
        ("Chuyển ý:", "“Vậy chúng tôi gọi bao nhiêu và dùng vào đâu?”"),
    ]),
    ("Slide 19 — Đề xuất gọi vốn (27:45–29:15)", [
        ("Thông điệp:", "Khung 12 tỷ VND/18 tháng; 6 nhóm; giải ngân 30/35/35% theo milestone; số vốn/định giá do founder xác nhận."),
        ("Lời thoại:", "“Khung ngân sách 18 tháng là 12 tỷ VND, khoảng 462 nghìn USD. Phân bổ: sản phẩm & kỹ thuật 45%, mô phỏng & kiểm thử 15%, bảo mật/pháp lý 10%, vận hành & pilot 10%, thương mại 10%, dự phòng 10%. Giải ngân 3 đợt 30/35/35%, gắn với milestone: Docker/staging/bảo mật; hồ sơ phép/đối tác/điểm pilot; pilot có phép/khách trả phí. Số vốn, loại vòng và định giá là quyết định của nhà sáng lập — hiện là placeholder, không phải con số đã chốt.”"),
        ("Bằng chứng:", "`Dung_von`; Phụ lục A8."),
        ("Chuyển ý:", "“Cuối cùng, đội ngũ và lời kêu gọi.”"),
    ]),
    ("Slide 20 — Đội ngũ & lời kêu gọi (29:15–30:00)", [
        ("Thông điệp:", "Đội ngũ tinh gọn, vị trí cần tuyển rõ; mục tiêu 24 tháng; mời nhà đầu tư cùng kiểm chứng."),
        ("Lời thoại:", "“Đội ngũ hiện tại và các vị trí còn thiếu được ghi rõ — chúng tôi không tự tạo CV. Cần bổ sung trưởng tuân thủ pháp lý/an toàn bay, enterprise sales, solutions engineer, trưởng vận hành pilot. Mục tiêu 24 tháng: 3 prototype, 100 giờ bay có kiểm soát, 1 pilot trả phí, 10–60 điểm, pilot y tế. Chúng tôi tìm nhà đầu tư không chỉ cho vốn, mà cho sự kiên nhẫn với một thị trường cần pháp lý và an toàn. Cảm ơn anh/chị.”"),
        ("Bằng chứng:", "Slide 20; placeholder founder."),
        ("Chuyển ý:", "“Tôi sẵn sàng Q&A.”"),
    ]),
]

for title, items in slides:
    h2(title)
    for label, text in items:
        para(label, text)

doc.add_page_break()
h1("8. KỊCH BẢN 10 PHÚT (BẢN RÚT GỌN 10 SLIDE)")
doc.add_paragraph(
    "Dùng cho meeting nhanh, demo day hoặc giới thiệu trước. Mỗi slide ~60 giây; "
    "tổng 9–10 phút, chưa gồm Q&A. Giữ nguyên thứ tự và nhãn bằng chứng."
)

short = [
    ("Slide 1 — Cover (0:00–0:30)", "“ADDP là lớp phần mềm điều phối giao nhận bằng drone tự hành tại Việt Nam. Chúng tôi không bán drone; chúng tôi bán hệ điều hành cho đội drone.”"),
    ("Slide 2 — Luận điểm đầu tư (0:30–1:30)", "“Điểm nghẽn không phải cánh quạt mà là lớp điều phối. ADDP nối đơn hàng, đội bay, xác minh và giám sát; trung lập thiết bị; bắt đầu ở môi trường có kiểm soát.”"),
    ("Slide 3 — Vấn đề (1:30–2:30)", "“Last-mile bị chia cắt: đơn ở POS, điều phối ở spreadsheet, drone ở giao diện hãng, xác minh bằng ảnh/chữ ký. Hệ quả: chi phí tích hợp cao, trạng thái lệch, khó scale. Đây là giả thuyết sản phẩm cần kiểm chứng.”"),
    ("Slide 4 — Giải pháp (2:30–3:30)", "“Bốn lớp: đơn hàng/điểm gửi; điều phối/đội bay; tin cậy QR/token; trí tuệ heuristic/PPO/LLM. Một API, nhiều hãng drone.”"),
    ("Slide 5 — Cách vận hành (3:30–4:30)", "“9 bước phần mềm: tạo đơn, xác nhận, dispatch, HITL, gán drone, QR lấy, bay, QR giao, token/hoàn tất, giải phóng. Bước bay do đối tác có phép thực hiện.”"),
    ("Slide 6 — Beachhead KCN (4:30–5:30)", "“Bắt đầu ở KCN: 478 KCN, 324 đang vận hành, 4,15 triệu lao động. Một chủ thể ký hợp đồng, nhu cầu lặp lại, môi trường kiểm soát. Resort và campus/y tế là hai làn kế cận.”"),
    ("Slide 7 — TAM/SAM/SOM (5:30–6:30)", "“TAM phần mềm 58 triệu USD/năm, SAM 11,2 triệu, SOM cơ sở 0,56 triệu ARR. Bottom-up từ 2.577 điểm × 585 triệu VND/năm; mọi số điểm/ACV là giả định.”"),
    ("Slide 8 — Kiểm chứng (6:30–7:30)", "“Phần mềm: 270/270 test, 94,10% coverage, 9/9 cổng; P99 7,23 ms local. Chưa có: Docker acceptance, staging, bảo mật độc lập, bay thật, khách hàng, doanh thu. 270 test không phải 270 chuyến giao.”"),
    ("Slide 9 — Tài chính (7:30–8:30)", "“Base 2029: 25 điểm, 12,9 tỷ VND doanh thu, EBIT gần hòa vốn. Thận trọng 13 điểm/6,8 tỷ; tích cực 40 điểm/20,6 tỷ. Là kế hoạch, không phải kết quả.”"),
    ("Slide 10 — Gọi vốn (8:30–9:30)", "“Khung 12 tỷ VND/18 tháng, giải ngân 30/35/35% theo milestone. Số vốn/định giá do founder xác nhận. Mục tiêu: pilot có phép, khách trả phí, 10–60 điểm, tiến tới Series A.”"),
]

for title, text in short:
    h2(title)
    doc.add_paragraph(text)

doc.add_page_break()
h1("9. Q&A 25 CÂU — DÙNG KHI NHÀ ĐẦU TƯ HỎI SÂU")
doc.add_paragraph(
    "Bản đầy đủ trong `ADDP_INVESTOR_QA_VI.md`. Dưới đây là 5 câu mới cần chuẩn bị kỹ, "
    "ngoài 20 câu đã có trong tài liệu gốc."
)
qa_new = [
    ("21. TAM 58 triệu USD có quá nhỏ?", "“Đó là TAM phần mềm của 2.577 điểm ưu tiên, không phải toàn bộ thị trường giao hàng. Nếu mở rộng ra toàn last-mile và Đông Nam Á, TAM lớn hơn nhiều; mô hình hiện tại cố ý thận trọng. Đổi lại, đường doanh thu rõ ràng, không phụ thuộc thay thế toàn bộ giao hàng truyền thống.”"),
    ("22. Exit strategy?", "“Ba đường: bán chiến lược cho nền tảng logistics/giao hàng hoặc hãng drone muốn có lớp phần mềm Việt Nam; VC/PE mua lại khi có ARR/biên gộp; IPO chỉ ở quy mô lớn hơn. Chưa có thảo luận M&A nào.”"),
    ("23. Mở rộng bao nhiêu điểm/quốc gia?", "“Base 25 điểm 2029, upside 40, conservative 13. Mở rộng phụ thuộc giấy phép từng điểm, đối tác vận hành và đội triển khai 30 ngày. Chưa có bằng chứng ngoài Việt Nam; Đông Nam Á là giả thuyết dài hạn.”"),
    ("24. Nếu đối tác drone/phá sản?", "“Thiết kế hardware-agnostic, ký 2 đối tác, giữ dữ liệu/quy trình; có thể chuyển đối tác mà không mất lịch sử. Chưa có MOU — việc phải làm trong 6–12 tháng.”"),
    ("25. Vì sao bây giờ, điều gì khiến thất bại?", "“Vì pháp lý vừa hoàn thiện, có tiền lệ Vietnam Post, nhu cầu tăng, phần mềm đã có test. Thất bại nếu không có phép/đối tác, không có khách trả phí trong 12–18 tháng, hoặc chi phí cao hơn mô hình. Vì vậy vốn giải ngân theo milestone.”"),
]
for q, a in qa_new:
    h2(q)
    doc.add_paragraph(a)

doc.add_page_break()
h1("10. CHECKLIST TRƯỚC KHI GỬI HỒ SƠ")
for text in [
    "Điền tên pháp nhân, nhà sáng lập, đội ngũ, cố vấn, cơ cấu sở hữu.",
    "Điền số vốn gọi, loại vòng, định giá, tỷ lệ phân bổ vốn; thay placeholder ở slide 19, 28, PDF tóm tắt và DOCX.",
    "Xác nhận địa điểm/đối tác pilot đầu tiên; không ghi như đã ký nếu chưa có MOU.",
    "Khảo sát ≥10 khách hàng tiềm năng; cập nhật ACV, tần suất, CAC trong XLSX và deck.",
    "Rà soát bảo hiểm UAV, bảo vệ dữ liệu cá nhân, tần số với tư vấn pháp lý.",
    "Giữ nguyên nhãn: mục tiêu/thiết kế/giả định; không sửa thành “đã đạt”.",
    "Kiểm tra lại PDF/PPTX sau khi sửa; không gửi bản có placeholder chưa điền cho nhà đầu tư.",
]:
    bullet(text)

doc.save(PATH)
print("saved", PATH)
print("paragraphs", len(doc.paragraphs))
