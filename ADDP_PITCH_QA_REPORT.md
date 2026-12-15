# ADDP — BÁO CÁO QA BỘ PITCH NHÀ ĐẦU TƯ V1.1

**Ngày:** 15/12/2026 · **Tài liệu mật** · **Bản gốc:** V1.0 (15/12/2026)
**Bộ đầu ra:** `C:\Users\dinht\Desktop\ADDP_INVESTOR_PITCH\`
**Trạng thái cuối:** `READY_FOR_INTERNAL_REVIEW`

> V1.1 không tạo lại presentation từ đầu. Toàn bộ slide, shape, chart và speaker notes được sửa trực tiếp trên file V1.0; V1.0 được lưu trong `archive_v1.0/`. Không sửa repo ADDP, không chạm evidence D1.1.4–D1.2.

---

## 1. KẾT LUẬN ĐIỀU HÀNH

V1.1 sửa các lỗi vật chất của V1.0:

1. **Công thức workbook tự tham chiếu** (`Thi_truong!B19`, `B21`) — đã sửa và thêm kiểm tra tự động.
2. **SOM 14,6 tỷ ARR bị đặt cạnh doanh thu 12,9 tỷ mà không giải thích** — đã thêm định nghĩa, cầu nối và dải 3 kịch bản.
3. **Tuyên bố “81% dùng AI hằng ngày” không có trong e-Conomy SEA 2025** — đã bỏ, thay bằng 83% đã học về AI (trang 6).
4. **12 tỷ VND bị trình bày như số vốn gọi** — đã đổi thành “khung sử dụng vốn đề xuất”, tách khỏi ask/định giá.
5. **Footnote 7,2 pt và body 8,3–8,8 pt** — đã tăng; chart labels và header/footer được sửa.

**Chưa thể tuyên bố `READY_FOR_INVESTOR_REVIEW`** vì còn placeholder nhà sáng lập và hai xác minh nguồn cần làm thủ công. Xem §8.

---

## 2. ĐỐI CHIẾU TAM – SAM – SOM VÀ BA KỊCH BẢN

### 2.1 Giá trị gốc

| Chỉ tiêu | Công thức | Kết quả |
|---|---|---:|
| ACV/điểm/năm | 35 triệu × 12 + 20.000 × 25 × 330 | **585 triệu VND** |
| TAM | 2.577 điểm × 585 triệu | **1.507,5 tỷ VND (~58,0 triệu USD)** |
| SAM | 500 điểm × 585 triệu | **292,5 tỷ VND (~11,2 triệu USD)** |
| SOM cơ sở (ARR cuối kỳ) | 25 điểm × 585 triệu | **14,625 tỷ VND (~0,56 triệu USD)** |
| SOM / SAM | 25 / 500 | **5,0%** |

### 2.2 Cầu nối SOM → doanh thu ghi nhận 2029

| Chỉ tiêu | Thận trọng | Cơ sở | Tích cực |
|---|---:|---:|---:|
| Điểm cuối 2029 | 13 | 25 | 40 |
| Điểm trung bình 2029 | 9,5 | 17,5 | 27,5 |
| Điểm mới 2029 | 7 | 15 | 25 |
| **ARR cuối kỳ (SOM)** | **7,605 tỷ** | **14,625 tỷ** | **23,400 tỷ** |
| Doanh thu định kỳ 2029 | 5,558 tỷ | 10,238 tỷ | 16,088 tỷ |
| Doanh thu triển khai 2029 | 1,260 tỷ | 2,700 tỷ | 4,500 tỷ |
| **Tổng doanh thu ghi nhận 2029** | **6,818 tỷ** | **12,938 tỷ** | **20,588 tỷ** |
| Chênh lệch ARR − doanh thu | 0,788 tỷ | 1,688 tỷ | 2,813 tỷ |
| SOM / SAM | 2,6% | 5,0% | 8,0% |

**Trả lời câu hỏi “vì sao doanh thu upside 20,6 tỷ > SOM 14,6 tỷ?”** Vì SOM 14,6 tỷ là **ARR cuối kỳ của kịch bản cơ sở 25 điểm**, không phải trần thị trường. Kịch bản tích cực có 40 điểm cuối kỳ, ARR cuối kỳ 23,4 tỷ; doanh thu ghi nhận 20,6 tỷ. Doanh thu upside 20,6 tỷ > SOM cơ sở 14,6 tỷ nhưng vẫn < ARR cuối kỳ của chính kịch bản upside (23,4 tỷ). Mô hình nhất quán khi đọc đúng hai khái niệm.

### 2.3 Kiểm tra công thức

| # | Kiểm tra | Kết quả |
|---:|---|---|
| 1 | `Thi_truong!B19 = B17+B18` = 30 tỷ USD | PASS |
| 2 | `Thi_truong!B21 = B20/B19` = 0,1933% | PASS |
| 3 | TAM = 2.577 × 585 triệu | PASS |
| 4 | SAM = 500 × 585 triệu | PASS |
| 5 | SOM cơ sở = 25 × 585 triệu | PASS |
| 6 | Doanh thu cơ sở 2029 = 12.937.500.000 | PASS |
| 7 | Doanh thu thận trọng 2029 = 6.817.500.000 | PASS |
| 8 | Doanh thu tích cực 2029 = 20.587.500.000 | PASS |
| 9 | ARR cuối kỳ tích cực = 23.400.000.000 | PASS |
| 10 | Doanh thu tích cực < ARR cuối kỳ tích cực | PASS |
| 11 | Doanh thu tích cực > SOM cơ sở (có giải thích) | PASS |
| 12 | Cơ cấu doanh thu cơ sở: 56,8% + 22,3% + 20,9% = 100% | PASS |
| 13 | Tổng sử dụng vốn = 12.000.000.000; tỷ trọng = 100% | PASS |
| 14 | `Cau_noi_SOM` khớp `Mo_hinh_3_nam` | PASS |

Nguồn: `ADDP_FINANCIAL_ASSUMPTIONS.xlsx` → `Kiem_tra`, `Cau_noi_SOM`.

---

## 3. CƠ CẤU DOANH THU VÀ BIÊN GỘP

**Cơ cấu doanh thu cơ sở 2029 (12,9375 tỷ):**

| Thành phần | Giá trị | Tỷ trọng | Công thức |
|---|---:|---:|---|
| Phí nền tảng | 7,350 tỷ | 56,8% (deck ghi 57%) | 17,5 điểm × 420 triệu |
| Phí chuyến | 2,888 tỷ | 22,3% (deck ghi 22%) | 17,5 điểm × 165 triệu |
| Phí triển khai | 2,700 tỷ | 20,9% (deck ghi 21%) | 15 điểm mới × 180 triệu |
| **Tổng** | **12,938 tỷ** | **100%** | |

**Biên gộp:** 69,6% là biên gộp **định kỳ/điểm** (585 − 178). Bảng 3 năm ghi 68,5% / 68,8% / 68,9% vì gồm phí triển khai một lần (giá 180 triệu, chi phí 60 triệu). V1.1 đã tách hai khái niệm này trên slide 11, 18 và trong notes.

---

## 4. 12 TỶ VND — KHUNG SỬ DỤNG VỐN ĐỀ XUẤT, KHÔNG PHẢI ASK

V1.0 có tiêu đề “Khung vốn 18 tháng: 12 tỷ VND” và các ô “SỐ VỐN GỌI” để trống, dễ khiến nhà đầu tư hiểu 12 tỷ là số vốn gọi đã chốt. V1.1 sửa:

- Slide 1: “HỒ SƠ GIỚI THIỆU ĐẦU TƯ”, thêm “bản đề xuất nội bộ — chưa phải cam kết gọi vốn hay định giá”.
- Slide 19: tiêu đề “Khung sử dụng vốn đề xuất 18 tháng: 12 tỷ VND — chưa phải ask đã chốt”; nhãn “SỐ VỐN GỌI (CHƯA CHỐT)”, “LOẠI VÒNG (CHƯA CHỐT)”, “ĐỊNH GIÁ (CHƯA CÓ)”; bảng ghi “KHÔNG PHẢI ASK ĐÃ ĐƯỢC PHÊ DUYỆT”.
- Slide 28 và bản rút gọn: nhắc lại 12 tỷ là khung ngân sách đề xuất.
- Workbook `Dung_von`: A1/A2 ghi rõ “PROPOSED USE-OF-FUNDS FRAMEWORK — KHÔNG PHẢI ASK ĐÃ ĐƯỢC PHÊ DUYỆT”.
- Notes/Q&A: câu trả lời riêng, không ghép 12 tỷ với số vốn gọi.

**Các ô vẫn là placeholder:** `[AMOUNT TO RAISE — FOUNDER CONFIRMATION REQUIRED]`, `[ROUND TYPE — FOUNDER CONFIRMATION REQUIRED]`, `[VALUATION — NOT PROVIDED]`.

---

## 5. XÁC MINH NGUỒN VÀ NGÀY

| # | Tuyên bố | Nguồn / ngày | Mức xác minh V1.1 | Ghi chú |
|---:|---|---|---|---|
| 1 | 39 tỷ USD kinh tế số; TMĐT 25 tỷ; vận tải & giao đồ ăn 5 tỷ; +17%/+20% | e-Conomy SEA 2025, 25/11/2025 | **VERIFIED — PDF, trang 3** | Đã tải PDF và trích xuất trực tiếp |
| 2 | 83% người dùng đã học về AI qua nhiều cách; Việt Nam dẫn đầu SEA về tương tác AI | e-Conomy SEA 2025, trang 6 | **VERIFIED — PDF, trang 6** | Thay cho 81% không tìm thấy |
| 3 | 478 KCN; 324 vận hành; 4,15 triệu lao động; 146.000 ha | via.gov.vn, 30/09/2026 | **VERIFIED — bài gốc** | Số liệu cuối 2025; bỏ “153 đang xây” |
| 4 | 21,2 triệu khách quốc tế 2025 | Cục Du lịch, 08/12/2026 | **LINK MỞ ĐƯỢC — trang động, cần xác nhận thủ công** | Không tuyên bố VERIFIED DATA đầy đủ |
| 5 | ~400 bệnh viện tư 2025 | Commonwealth Fund, hồ sơ 2026 | **VERIFIED — hồ sơ quốc gia** | Ngày 01/05/2026 không hiển thị trên trang |
| 6 | Nghị định 288/2025 hiệu lực 05/11/2025; khoản 1&3 Điều 19 từ 01/7/2026 | Công báo 18/11/2025 | **VERIFIED — PDF Công báo** | Đã trích Điều 34 và Điều 19 |
| 7 | Thông tư 78/2026/TT-BCA hiệu lực 20/7/2026 | thuvienphapluat, 23/06/2026 | **VERIFIED — bài gốc** | Đã đối chiếu |
| 8 | Vietnam Post khai trương 12/02/2026; giấy phép 805/TC-QC ngày 19/01/2026 | MST, 15/02/2026 | **VERIFIED — bài gốc** | Đã đối chiếu |
| 9 | Thông tư 146/2025/TT-BQP | MST; hồ sơ pháp lý | **NGUỒN THỨ CẤP — chưa trích xuất toàn văn** | Hạ mức xác minh |
| 10 | 2–3 tỷ USD UAV đến 2030; 10 tỷ USD & 1 triệu việc làm đến 2035 | VNA 28/11/2025; VnExpress 31/10/2026 | **VERIFIED — bài gốc** | VNA xác nhận 2–3B/10B/1M jobs; VnExpress xác nhận kinh tế tầm thấp 10B (không phải quy mô UAV) |
| 11 | 600 KCN/2.000 cụm đến 2030; 478 KCN/146.000 ha cuối 2025 | VietnamPlus 13/12/2025 | **VERIFIED — bài gốc** | Mục tiêu 600 KCN/181.000 ha; 2.000 cụm; số 478/146.000 ha cuối 2025 |
| 12 | Logistics ~16% GDP; ~34.000 doanh nghiệp; IMARC 7,48→175,71 triệu USD | VIR 28/08/2026; IMARC 23/03/2026 | **NGUỒN THỨ CẤP/THƯƠNG MẠI — chỉ tham khảo** | Không dùng làm TAM/SAM/SOM; đã ghi rõ trong market research |

**Link/ngày đã sửa:** FaIA 03/11/2026 → 30/09/2026; Commonwealth 01/05/2026 → hồ sơ 2026; notes “62 điểm/36 tỷ” → “72 điểm/42 tỷ”.

---

## 6. PHÂN BIỆT KIỂM CHỨNG PHẦN MỀM — MỤC TIÊU KỸ THUẬT — MÔ PHỎNG — BAY VẬT LÝ

| Lớp | Được phép nói | Không được nói | Nơi ghi |
|---|---|---|---|
| **Đã kiểm chứng phần mềm** | 270/270 test; 94,10% coverage; 9/9 cổng; QR/token; HITL; outbox; release/reuse | “Đã giao hàng thật”; “đã bay” | slide 7, 14, 23 |
| **Mục tiêu kỹ thuật** | 15–25 phút; 10–20 phút y tế; 2–5 kg/15–25 km là thiết kế tham chiếu | “Đã đạt 15–25 phút”; “drone ADDP đã bay” | slide 6, 13, 14 |
| **Mô phỏng** | ROS 2/PX4 SITL; benchmark local; P99 7,23 ms local | “SLA production 7,23 ms” | slide 6, 7, 14, 23 |
| **Bay vật lý** | Chưa có giờ bay/telemetry; do đối tác có giấy phép thực hiện | “ADDP đã kiểm chứng bay”; “đã có giấy phép” | slide 6, 14, 15, 23 |

V1.1 giữ nguyên các nhãn này; không có slide nào thêm tuyên bố bay vật lý.

---

## 7. QA TRÌNH BÀY, FONT, CHART VÀ PDF

### 7.1 Font — số đo thực tế

| Hạng mục | V1.0 | V1.1 |
|---|---:|---:|
| Footnote / source | 7,2 pt | **8,5 pt** |
| Body chính | 8,3–8,8 pt | **9,5–10,5 pt** |
| Bảng chính | 7,0–8,8 pt | **9,0–9,2 pt** |
| Bảng phụ lục dày | 7,3–8,0 pt | **8,2–8,4 pt** |
| Chart labels | 8 pt, chỉ 1 series, 2 chữ số thập phân, dấu chấm | **9,5 pt, cả 3 series, 1 chữ số, dấu phẩy Việt Nam** |

**Lưu ý trung thực:** bảng phụ lục A7 (sổ rủi ro) và một số bảng dày vẫn ở 8,2–8,4 pt để giữ toàn bộ nội dung trong 1 slide. Đây là mức đọc được ở presentation size nhưng chưa đạt 10 pt; nếu nhà đầu tư cần, có thể tách A7 thành 2 slide.

### 7.2 Visual / chart

- Sửa header tag bị chồng lên tiêu đề dài (dời lên y=0,21").
- Sửa footer/page number bị dịch nhầm do trùng tên shape `TextBox 7/8`; nhận diện theo text + vị trí.
- Sửa bảng ma trận 11 cột: mở rộng 6,80", header 8,5 pt, hết wrap “Pháp lý”.
- Sửa bảng rủi ro A7: mở rộng 11,90", font 8,3 pt.
- Chart slide 18: nhãn 0,9 / 3,1 / 6,8; 1,4 / 5,1 / 12,9; 1,9 / 7,5 / 20,6; thêm axis “tỷ VND”.
- Không còn span-level overlap (kiểm tra bằng PyMuPDF; xem §9).

### 7.3 PDF / PPTX

| Kiểm tra | Kết quả |
|---|---|
| Main PPTX mở được, 28 slide, 16:9 | PASS |
| Short PPTX mở được, 10 slide, 16:9 | PASS |
| Main PDF 28 trang | PASS |
| Short PDF 10 trang | PASS |
| Speaker notes 28/28 slide | PASS |
| Không có replacement glyph `�` | PASS |
| Không có text block ngoài trang | PASS |
| Không có span-level overlap >25% | PASS (0) |
| Chart labels đủ 3 series | PASS |
| Tiếng Việt có dấu trong PPTX/PDF/notes | PASS |

---

## 8. NHỮNG GÌ CÒN THIẾU — LÝ DO CHƯA READY_FOR_INVESTOR_REVIEW

| # | Thiếu / chưa xác minh | Ảnh hưởng | Cách xử lý |
|---:|---|---|---|
| 1 | Tên pháp nhân, nhà sáng lập, vai trò, kinh nghiệm, cơ cấu sở hữu | Slide 20 và phần “đội ngũ” không thể hoàn thiện | Founder điền; không tự tạo |
| 2 | Số vốn gọi, loại vòng, định giá | Không thể gọi vốn chính thức | Founder xác nhận |
| 3 | Địa điểm/đối tác pilot đầu tiên | Ảnh hưởng lộ trình và pháp lý | Founder/đối tác xác nhận |
| 4 | Khảo sát willingness-to-pay ≥10 khách | ACV/CAC là ASSUMPTION | Pilot 0–6 tháng |
| 5 | Cục Du lịch 21,2 triệu khách | Claim thị trường chưa xác minh tự động | Mở trang, chụp nguồn, xác nhận thủ công |
| 6 | Thông tư 146/2025/TT-BQP toàn văn | Claim pháp lý ở mức thứ cấp | Tải toàn văn, đối chiếu điều khoản |
| 7 | Docker acceptance, staging, bảo mật độc lập | Release vẫn BLOCKED | Hoàn tất gate |
| 8 | Bay vật lý / giờ bay / telemetry | Không được tuyên bố đã kiểm chứng | Pilot với đối tác có phép |

**Trạng thái cuối: `READY_FOR_INTERNAL_REVIEW`.** Chỉ chuyển sang `READY_FOR_INVESTOR_REVIEW` khi §8 items 1–6 hoàn tất và items 7–8 được giữ đúng nhãn.

---

## 9. BẰNG CHỨNG KIỂM TRA ĐẦU RA

- `ADDP_INVESTOR_PITCH_VI.pptx`: 28 slide; 28/28 notes; min font 8,19 pt (footer A1); body chính ≥9,5 pt.
- `ADDP_INVESTOR_PITCH_SHORT_VI.pptx`: 10 slide; 10/10 notes; min font 8,0–8,3 pt ở bảng ma trận.
- `ADDP_INVESTOR_PITCH_VI.pdf`: 28 trang; 38.066 ký tự; không replacement glyph; không span overlap.
- `ADDP_INVESTOR_PITCH_SHORT_VI.pdf`: 10 trang; 12.028 ký tự.
- `ADDP_FINANCIAL_ASSUMPTIONS.xlsx`: 9 sheet; 216+ công thức; `Kiem_tra` 20/20 PASS; `Cau_noi_SOM` khớp mô hình 3 năm.
- `ADDP_PRESENTER_NOTES_VI.docx`: 529 đoạn; đã cập nhật 16 cụm từ + thêm mục V1.1; không còn “Hồ sơ gọi vốn”; không còn “81%”, “62 điểm” hay “36 tỷ” trong notes (các số cũ chỉ còn trong changelog/QA như hồ sơ kiểm toán).
- **Script kiểm tra tự động:** `build/validate_v11.py` → **57/57 PASS** (PPTX/PDF/XLSX/DOCX, font, overlap, chart, công thức, cross-document claims).

---

## 10. RÀ SOÁT 28 SLIDE Ở KÍCH THƯỚC TRÌNH CHIẾU

Mỗi slide được render 13,333 × 7,5 in (16:9), kiểm tra text bounds, font, footer/page number, chart và notes. Cột “Font nhỏ nhất” là footnote/bảng; body chính cao hơn.

| # | Tiêu đề / nội dung chính | Font nhỏ nhất (pt) | Kết quả |
|---:|---|---:|---|
| 01 | Cover — Hồ sơ giới thiệu đầu tư | 9,0 | OK |
| 02 | Luận điểm đầu tư | 8,5 | OK |
| 03 | Vấn đề — giao nhận bị chia cắt | 8,5 | OK |
| 04 | Vì sao bây giờ — 83% đã học về AI | 8,5 | OK — claim 81% đã bỏ |
| 05 | Giải pháp — lớp điều phối | 8,5 | OK |
| 06 | 9 bước — phần mềm vs bay thực tế | 8,5 | OK — tách bạch |
| 07 | Kiến trúc 9 dịch vụ | 8,5 | OK |
| 08 | Beachhead KCN | 8,5 | OK — bảng ma trận mở rộng |
| 09 | TAM/SAM/SOM | 8,5 | OK — thêm ARR cuối kỳ/dải |
| 10 | Mô hình doanh thu | 8,5 | OK |
| 11 | Unit economics | 8,5 | OK — 68,5/68,8/68,9% |
| 12 | Cạnh tranh | 8,5 | OK |
| 13 | Khác biệt & hào | 8,5 | OK |
| 14 | Kiểm chứng & tiến độ | 8,5 | OK — chưa thương mại |
| 15 | An toàn, bảo mật, pháp lý | 8,5 | OK — không tuyên bố đã cấp phép |
| 16 | Go-to-market 5 pha | 8,5 | OK |
| 17 | Lộ trình 24 tháng | 8,5 | OK |
| 18 | Tài chính 3 năm | 8,5 | OK — chart 3 series, nhãn phẩy |
| 19 | Sử dụng vốn đề xuất 12 tỷ | 8,5 | OK — “chưa phải ask” |
| 20 | Đội ngũ & kết luận | 9,0 | OK — placeholder founder |
| 21 | Phụ lục A1 — kiến trúc | 8,2 | OK — bảng dày |
| 22 | Phụ lục A2 — luồng dịch vụ | 8,2 | OK — bảng dày |
| 23 | Phụ lục A3 — kiểm thử native | 8,2 | OK — giới hạn rõ |
| 24 | Phụ lục A4 — pháp lý UAV | 8,2 | OK — DATA GAP |
| 25 | Phụ lục A5 — TAM/SAM/SOM & cầu nối | 8,2 | OK — +72 điểm/42 tỷ |
| 26 | Phụ lục A6 — giả định & độ nhạy | 8,2 | OK |
| 27 | Phụ lục A7 — sổ rủi ro | 8,2 | OK — bảng 8,3 pt |
| 28 | Phụ lục A8 — giải ngân | 8,2 | OK — 12 tỷ là khung |

**Kết luận rà soát:** không có slide trắng, không có text ngoài trang, không có span overlap; các bảng dày A1–A8 chấp nhận 8,2–8,4 pt để giữ trọn nội dung. Nếu in khổ nhỏ hoặc trình chiếu màn hình thấp, nên tách A7 thành 2 slide.

---

## 11. DANH MỤC ĐẦU RA V1.1

1. `ADDP_INVESTOR_PITCH_VI.pptx` — 28 slide (20 chính + 8 phụ lục)
2. `ADDP_INVESTOR_PITCH_VI.pdf` — 28 trang
3. `ADDP_INVESTOR_PITCH_SHORT_VI.pptx` — 10 slide
4. `ADDP_INVESTOR_PITCH_SHORT_VI.pdf` — 10 trang
5. `ADDP_PRESENTER_NOTES_VI.docx` — notes + script + mục V1.1
6. `ADDP_FINANCIAL_ASSUMPTIONS.xlsx` — 9 sheet, có `Cau_noi_SOM`, `Kiem_tra`
7. `ADDP_CLAIM_EVIDENCE_REGISTER.md`
8. `ADDP_PITCH_QA_REPORT.md` — tệp này
9. `ADDP_PITCH_CHANGELOG.md`
10. `ADDP_INVESTOR_READINESS_CHECKLIST.md`
11. `ADDP_MARKET_SIZING_MODEL.md`
12. `ADDP_MARKET_RESEARCH_AND_SOURCES.md`
13. `ADDP_VIETNAM_MARKET_RESEARCH.md`
14. `ADDP_REGULATORY_RESEARCH.md`
15. `ADDP_INVESTOR_QA_VI.md`
16. `ADDP_CLAIM_AUDIT.md`
17. `ADDP_INVESTOR_PITCH_VI_CORRECTED.md`
18. `archive_v1.0/` — bản V1.0 gốc để đối chiếu
19. `ADDP_V1.1_MANIFEST.md` — kích thước/SHA256 của bộ đầu ra
20. `ADDP_INVESTOR_EXECUTIVE_SUMMARY_VI.pdf` — bản 1 trang đã cập nhật V1.1

---

## 12. CHỮ KÝ KIỂM TRA

- **Người lập:** QA/financial finalization pass, 15/12/2026.
- **Phạm vi:** tài liệu pitch và workbook; không sửa repo ADDP/evidence.
- **Kết luận:** nội dung tài chính đã nhất quán; các tuyên bố thị trường/pháp lý đã được hạ mức xác minh ở nơi chưa đủ bằng chứng; presentation đã tăng readability và sửa chart/visual; **trạng thái READY_FOR_INTERNAL_REVIEW**.
