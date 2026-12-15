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
| 8 | Gọi vốn | Placeholder | Khung 12 tỷ VND/18 tháng; 6 nhóm sử dụng vốn; giải ngân 30/35/35%; số vốn/định giá vẫn là placeholder |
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

---

## 7. TRẠNG THÁI

**READY_FOR_INVESTOR_REVIEW**, với điều kiện:
- Nhà sáng lập điền tên pháp nhân/đội ngũ/đối tác/địa điểm pilot.
- Nhà sáng lập xác nhận số vốn, loại vòng, định giá.
- Giá bán/ACV/CAC được cập nhật sau khảo sát ≥10 khách hàng.
- Các tuyên bố “mục tiêu/thiết kế/giả định” được giữ nguyên, không bị sửa thành “đã đạt”.
