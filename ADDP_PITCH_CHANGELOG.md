# ADDP — CHANGELOG: TỪ BẢN NHÁP MARKDOWN ĐẾN BỘ PITCH NHÀ ĐẦU TƯ

**Ngày:** 15/12/2026 · **Tài liệu mật**
**Bản gốc:** `C:\Users\dinht\Desktop\drone\docs\INVESTOR_PITCH_VI.md` — **giữ nguyên, không sửa**
**Bộ đầu ra:** `C:\Users\dinht\Desktop\ADDP_INVESTOR_PITCH\`

---

## 1. NGUYÊN TẮC THAY ĐỔI

1. **Không sửa repo ADDP**, không commit/push/reset/clean, không chạm D1.1.4–D1.2 evidence.
2. **Không biến mục tiêu thành kết quả**, không biến thiết kế tham chiếu thành máy bay ADDP, không biến test phần mềm thành chứng nhận bay.
3. **Không bịa** khách hàng, doanh thu, LOI, hợp đồng, giờ bay, chứng nhận, giấy phép, định giá.
4. Mọi số liệu ngoài có nguồn/ngày; mọi giả định có nhãn; mọi ô thiếu có placeholder founder.

---

## 2. THAY ĐỔI LỚN SO VỚI BẢN NHÁP

| # | Hạng mục | Bản nháp Markdown | Bộ pitch mới |
|---:|---|---|---|
| 1 | Định dạng | Tài liệu Markdown 1 file | PowerPoint 16:9, 20 slide chính + 8 phụ lục; bản rút gọn 10 slide; PDF; DOCX; XLSX |
| 2 | Định vị | “Nền tảng giao hàng bằng drone” | “Lớp phần mềm điều phối” — không sản xuất drone, asset-light |
| 3 | Vấn đề | Nỗi đau chung | Nỗi đau theo phân khúc + ai trả tiền + vì sao last-mile bị chia cắt |
| 4 | Thị trường | TAM/SAM/SOM minh họa | Bottom-up theo số điểm × ACV; top-down sanity check; nhãn ASSUMPTION |
| 5 | Beachhead | Resort/closed campus | **KCN là primary** (478 KCN, 324 vận hành, 4,15 triệu lao động); resort & campus/y tế là secondary |
| 6 | Pháp lý | “Cần tuân thủ” | Nghị định 288/2025/NĐ-CP; Thông tư 146/2025/TT-BQP; 78/2026/TT-BCA; tiền lệ Vietnam Post; lộ trình 4 giai đoạn |
| 7 | Tài chính | 3 kịch bản sơ lược | XLSX 7 trang, công thức sống, input + độ tin cậy + người xác thực; 3 kịch bản 13/25/40 điểm |
| 8 | Gọi vốn | Placeholder | **Khung sử dụng vốn đề xuất** 12 tỷ VND/18 tháng; 6 nhóm sử dụng vốn; giải ngân 30/35/35%; số vốn/loại vòng/định giá vẫn là placeholder — **12 tỷ không phải ask đã chốt** |
| 9 | Cạnh tranh | Danh sách | Ma trận theo năng lực; phân biệt nhà sản xuất, nền tảng giao hàng, UTM, in-house |
| 10 | Khác biệt | 6 điểm | 6 lớp phòng thủ + điều kiện hình thành hào (không tuyên bố đã có) |
| 11 | Kiểm chứng | 270 test, P99 | 270/270, 94,10%, 9/9; P99 7,23 ms local; bảng “đã có / chưa có” |
| 12 | Rủi ro | Bảng ngắn | Sổ rủi ro 10 dòng + điều kiện go/no-go + kế hoạch B |
| 13 | Đội ngũ | Placeholder | Placeholder rõ; vị trí cần tuyển; không bịa CV |
| 14 | Ghi chú | Không có | 28 bộ notes; script 8–10 phút, 15 phút, **25–30 phút**, 10 phút bản rút gọn |
| 15 | Q&A | 0 | **25 câu** Q&A có bằng chứng/nhãn |
| 16 | Thiết kế | Không có | Navy/trắng/teal/emerald/gold; font Segoe UI; header/footer; chart gốc; sơ đồ shape |
| 17 | Hình ảnh | Không có | 2 ảnh minh họa AI, **đã dán nhãn**; không dùng ảnh drone như sản phẩm ADDP |
| 18 | Nguồn | Ít | 23 nguồn có URL/ngày; source register riêng |
| 19 | Kiểm toán | Không có | `ADDP_CLAIM_AUDIT.md`, `ADDP_CLAIM_EVIDENCE_REGISTER.md`, QA report |
| 20 | Bản rút gọn | Không có | `ADDP_INVESTOR_PITCH_SHORT_VI.pptx` — 10 slide, cùng nhận diện |

---

## 3. TUYÊN BỐ ĐÃ SỬA (QUAN TRỌNG)

| Tuyên bố cũ | Tuyên bố mới | Lý do |
|---|---|---|
| “Giao hàng 15–25 phút” | “**Mục tiêu** 15–25 phút; chưa đo” | Chưa có chuyến thật |
| “Cấp cứu y tế 10–20 phút” | “**Mục tiêu** cho tuyến y tế ưu tiên; chưa có khách/tuyến” | Chưa có khách y tế |
| “Tải 2–5 kg, tầm 15–25 km” | “**Thiết kế tham chiếu** cho drone tích hợp” | ADDP không sở hữu drone |
| “Pin thay nóng, RTK, dù, Remote ID” | “**Thiết kế tham chiếu/yêu cầu an toàn**; chưa kiểm chứng” | Chưa có phần cứng |
| “P99 7,23 ms” | “**Benchmark local tổng hợp**; không phải SLA production; raw artifact chưa lưu” | Chưa đo staging/edge |
| “270 test pass” | “270/270 **test phần mềm**; 0 chuyến bay thương mại” | Tránh hiểu nhầm |
| “Quy trình 10 bước” | “**9 bước phần mềm** + bước bay vật lý” | Khớp mã/kiến trúc |
| “Được phép giao hàng” | “Có khuôn khổ; **từng hoạt động cần đăng ký/giấy phép**” | Nghị định 288/2025 |
| “Đã có traction” | “**0 khách hàng, 0 doanh thu, 0 giờ bay**; pre-commercial” | Không có bằng chứng |
| “TAM thị trường drone” | “**TAM phần mềm điều phối** bottom-up; không dùng thị trường toàn cầu” | Tránh phóng đại |

---

## 4. CẤU TRÚC DECK MỚI

**20 slide chính:**
01 Cover · 02 Luận điểm đầu tư · 03 Vấn đề · 04 Vì sao bây giờ · 05 Giải pháp · 06 Cách vận hành · 07 Kiến trúc · 08 Beachhead · 09 TAM/SAM/SOM · 10 Mô hình doanh thu · 11 Unit economics · 12 Cạnh tranh · 13 Khác biệt & hào · 14 Kiểm chứng · 15 Pháp lý/an toàn/bảo mật · 16 Go-to-market · 17 Lộ trình 24 tháng · 18 Tài chính 3 năm · 19 Gọi vốn · 20 Đội ngũ & kết luận.

**8 phụ lục:** A1 Kiến trúc chi tiết · A2 9 dịch vụ · A3 Luồng & bằng chứng · A4 Kiểm thử/giới hạn · A5 Phương pháp TAM · A6 Giả định tài chính · A7 Sổ rủi ro · A8 Giải ngân theo milestone.

**Bản rút gọn 10 slide:** Cover · Luận điểm · Vấn đề · Giải pháp · Cách vận hành · Beachhead · TAM/SAM/SOM · Kiểm chứng · Tài chính · Gọi vốn.

---

## 5. NHỮNG GÌ KHÔNG THAY ĐỔI

- Bản nháp gốc `docs/INVESTOR_PITCH_VI.md` vẫn nguyên.
- Không có mã nguồn, Git history, Docker candidate hay evidence D1.1.4–D1.2 bị sửa.
- Không có khách hàng/doanh thu/LOI/giờ bay/chứng nhận/giấy phép nào được thêm vào như sự thật.
- Các placeholder `[AMOUNT TO RAISE — FOUNDER CONFIRMATION REQUIRED]`, `[ROUND TYPE — FOUNDER CONFIRMATION REQUIRED]`, `[VALUATION — NOT PROVIDED]` vẫn là placeholder.

---

## 6. DANH MỤC ĐẦU RA

1. `ADDP_INVESTOR_PITCH_VI.pptx` — 28 slide (20 + 8 phụ lục)
2. `ADDP_INVESTOR_PITCH_VI.pdf` — 28 trang
3. `ADDP_INVESTOR_PITCH_SHORT_VI.pptx` — 10 slide
4. `ADDP_PRESENTER_NOTES_VI.docx` — script + notes
5. `ADDP_INVESTOR_EXECUTIVE_SUMMARY_VI.pdf` — 1 trang
6. `ADDP_MARKET_RESEARCH_AND_SOURCES.md`
7. `ADDP_FINANCIAL_ASSUMPTIONS.xlsx`
8. `ADDP_INVESTOR_QA_VI.md` — 25 câu
9. `ADDP_CLAIM_EVIDENCE_REGISTER.md`
10. `ADDP_CLAIM_AUDIT.md`
11. `ADDP_PITCH_QA_REPORT.md`
12. `ADDP_PITCH_CHANGELOG.md` — tệp này
13. `ADDP_VIETNAM_MARKET_RESEARCH.md`
14. `ADDP_REGULATORY_RESEARCH.md`
15. `ADDP_MARKET_SIZING_MODEL.md`
16. `ADDP_INVESTOR_READINESS_CHECKLIST.md` — checklist cuối cùng (V1.1)

---

## 7. TRẠNG THÁI

**READY_FOR_INTERNAL_REVIEW** — chưa phải READY_FOR_INVESTOR_REVIEW, vì:
- Nhà sáng lập chưa điền tên pháp nhân/đội ngũ/đối tác/địa điểm pilot.
- Nhà sáng lập chưa xác nhận số vốn gọi, loại vòng, định giá.
- Giá bán/ACV/CAC chưa được khảo sát với ≥10 khách hàng.
- Cục Du lịch (21,2 triệu khách) cần xác nhận thủ công vì trang render động; Thông tư 146/2025/TT-BQP chưa trích xuất toàn văn.
- Các tuyên bố “mục tiêu/thiết kế/giả định” phải được giữ nguyên, không bị sửa thành “đã đạt”.

---

## 8. V1.1 — BẢN FINALIZATION NGÀY 15/12/2026

### 8.1 Tài chính & thị trường

| # | Vấn đề V1.0 | Sửa trong V1.1 | Bằng chứng |
|---:|---|---|---|
| 1 | `Thi_truong!B19 = B18+B19` và `B21 = B21/B20` là công thức tự tham chiếu, cho `#VALUE!` | Sửa thành `B19 = B17+B18` (30 tỷ USD) và `B21 = B20/B19` (0,1933%); thêm kiểm tra tự động | `Kiem_tra` rows 13–14 PASS |
| 2 | SOM 14,6 tỷ ARR bị đặt cạnh doanh thu 12,9 tỷ mà không giải thích | Thêm định nghĩa ARR cuối kỳ vs doanh thu ghi nhận; thêm trang `Cau_noi_SOM`; thêm cầu nối ở slide 25; sửa slide 9/18 | `Cau_noi_SOM`; slide 9, 18, 25 |
| 3 | Upside 20,6 tỷ > SOM 14,6 tỷ gây mâu thuẫn | Giải thích: SOM cơ sở là kịch bản 25 điểm, không phải trần; upside 20,6 tỷ < ARR cuối kỳ upside 23,4 tỷ; dải 13/25/40 điểm = 7,6/14,6/23,4 tỷ ARR | `Cau_noi_SOM`; `Kiem_tra` row 9; slide 25 |
| 4 | Biên gộp ghi 69% trong bảng 3 năm, dễ lẫn với 69,6% định kỳ | Bảng 3 năm ghi 68,5/68,8/68,9% (gồm phí triển khai); unit economics vẫn 69,6% định kỳ | slide 11, 18; workbook |
| 5 | Cơ cấu doanh thu 57/22/21 chưa kiểm tra từng phần | Thêm kiểm tra 56,8/22,3/20,9% và tổng 100% | `Kiem_tra` rows 17–20 PASS |
| 6 | 12 tỷ VND bị trình bày như thể là số vốn gọi | Đổi thành “khung sử dụng vốn đề xuất”; thêm cảnh báo trên slide 1, 19, 20, 28, bản rút gọn, notes, workbook | slide 1, 19, 20, 28; `Dung_von` A1/A2 |

### 8.2 Nguồn & tuyên bố

| # | Vấn đề V1.0 | Sửa trong V1.1 | Bằng chứng |
|---:|---|---|---|
| 7 | “81% người dùng Việt Nam dùng AI hằng ngày” không có trong e-Conomy SEA 2025 | Bỏ; thay bằng “83% đã học về AI qua nhiều cách” (trang 6) | PDF e-Conomy, trang 6 |
| 8 | FaIA ghi 03/11/2026 trong workbook | Sửa về 30/09/2026 (bài gốc); bỏ “153 KCN đang xây” không kiểm chứng | via.gov.vn, 30/09/2026 |
| 9 | Commonwealth Fund ghi 01/05/2026 | Đổi sang “hồ sơ quốc gia 2026; truy cập 15/12/2026”; giữ ~400 bệnh viện tư 2025 | Commonwealth Fund |
| 10 | Cục Du lịch 21,2 triệu khách được ghi VERIFIED DATA | Hạ xuống “link chính thức mở được; trang động, cần xác nhận thủ công” | vietnamtourism.gov.vn |
| 11 | Thông tư 146/2025/TT-BQP ghi VERIFIED DATA | Hạ xuống “nguồn thứ cấp; chưa trích xuất toàn văn” | MST; hồ sơ pháp lý |
| 12 | Notes ghi độ nhạy KCN +62 điểm/36 tỷ | Sửa thành +72 điểm/~42 tỷ | slide 25; notes |

### 8.3 Trình bày & QA

| # | Vấn đề V1.0 | Sửa trong V1.1 | Bằng chứng |
|---:|---|---|---|
| 13 | Footnote 7,2 pt; body 8,3–8,8 pt; bảng 7,0–8,0 pt | Footnote 8,5 pt; body chính 9,5–10,5 pt; bảng chính 9,0–9,2 pt; phụ lục dày 8,2–8,4 pt | PDF span check |
| 14 | Chart chỉ có nhãn cho series cơ sở, số 2 chữ số thập phân, dấu chấm | Thêm nhãn cho cả 3 series; làm tròn 1 chữ số; dùng dấu phẩy Việt Nam (0,9 / 3,1 / 6,8…) | slide 18 PDF |
| 15 | Header tag chồng lên tiêu đề dài; footer/page number bị dịch nhầm do trùng tên shape | Reposition header tag; nhận diện footer theo text + vị trí, không theo tên shape | PDF span overlap = 0 |
| 16 | Bảng ma trận 11 cột bị wrap header; bảng rủi ro 7,3 pt | Mở rộng bảng ma trận và bảng rủi ro; tăng font bảng rủi ro lên 8,3 pt | slide 8, 27 PDF |
| 17 | Bản rút gọn chưa có cảnh báo 12 tỷ | Đã thêm cảnh báo trên slide 1, 7, 9, 10 và notes | short deck |
| 18 | QA V1.0 tuyên bố body ≥10 pt nhưng thực tế không đúng | QA V1.1 ghi số đo thật và các điểm còn dưới 10 pt | `ADDP_PITCH_QA_REPORT.md` |

### 8.4 Trạng thái

**READY_FOR_INTERNAL_REVIEW.** Không tuyên bố READY_FOR_INVESTOR_REVIEW khi còn placeholder nhà sáng lập và xác minh nguồn chưa hoàn tất. Xem `ADDP_INVESTOR_READINESS_CHECKLIST.md`.
