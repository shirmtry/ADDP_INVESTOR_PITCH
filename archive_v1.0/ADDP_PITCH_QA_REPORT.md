# ADDP — BÁO CÁO QA BỘ PITCH NHÀ ĐẦU TƯ

**Ngày QA:** 15/12/2026 · **Tài liệu mật**
**Phạm vi:** toàn bộ đầu ra trong `C:\Users\dinht\Desktop\ADDP_INVESTOR_PITCH\`
**Nguyên tắc:** chỉ báo cáo những gì đã kiểm tra được; không tuyên bố “đã xem thủ công từng trang” nếu không có bằng chứng.

---

## 1. WORKSPACE CHECKPOINT

| Hạng mục | Giá trị |
|---|---|
| Git root | `C:/Users/dinht/Desktop/drone` |
| Branch / HEAD | `feat/core-release-audit` / `12d8412b728fb95d064df4df92a10499bc75c902` |
| Raw Git status | 44 tracked modified + 267 untracked = **311**; 0 staged |
| Release candidate | **361** tệp (197 tracked + 164 untracked ứng viên) theo `docs/RELEASE_CANDIDATE_MANIFEST.md` |
| Repo bị sửa bởi phiên này | **Không** |
| D1.1.4–D1.2 evidence | Không chạm |
| Docker candidate / Git history | Không chạm |
| Commit/push/deploy | Không |

“311 files changed” là raw Git status; “361” là tập release candidate. Hai con số khác định nghĩa, không mâu thuẫn.

---

## 2. DANH MỤC ĐẦU RA & TRẠNG THÁI

| # | Tệp | Trạng thái | Kiểm tra |
|---:|---|---|---|
| 1 | `ADDP_INVESTOR_PITCH_VI.pptx` | Có | 28 slide, 16:9, 28/28 notes, mở được |
| 2 | `ADDP_INVESTOR_PITCH_VI.pdf` | Có | 28 trang, không ký tự lỗi, không text ngoài trang |
| 3 | `ADDP_INVESTOR_PITCH_SHORT_VI.pptx` | Có | 10 slide, 16:9, 10/10 notes, mở được |
| 4 | `ADDP_PRESENTER_NOTES_VI.docx` | Có | 529 đoạn; có script 25–30 phút, 10 phút, Q&A, checklist |
| 5 | `ADDP_INVESTOR_EXECUTIVE_SUMMARY_VI.pdf` | Có | 1 trang A4, không text ngoài trang |
| 6 | `ADDP_MARKET_RESEARCH_AND_SOURCES.md` | Có | 15 nguồn chính + nguồn phụ; có URL/ngày |
| 7 | `ADDP_FINANCIAL_ASSUMPTIONS.xlsx` | Có | 7 sheet, 156 ô công thức, đã recalc |
| 8 | `ADDP_INVESTOR_QA_VI.md` | Có | 25 câu hỏi |
| 9 | `ADDP_CLAIM_EVIDENCE_REGISTER.md` | Có | 66 tuyên bố + mapping bản rút gọn |
| 10 | `ADDP_CLAIM_AUDIT.md` | Có | 17 tuyên bố trọng tâm + workspace checkpoint |
| 11 | `ADDP_PITCH_QA_REPORT.md` | Có | Tệp này |
| 12 | `ADDP_PITCH_CHANGELOG.md` | Có | 20 thay đổi lớn + 10 tuyên bố sửa |
| 13 | `ADDP_VIETNAM_MARKET_RESEARCH.md` | Có | Bản chuyên sâu thị trường |
| 14 | `ADDP_REGULATORY_RESEARCH.md` | Có | Bản chuyên sâu pháp lý |
| 15 | `ADDP_MARKET_SIZING_MODEL.md` | Có | Công thức TAM/SAM/SOM + độ nhạy |
| 16 | `ADDP_INVESTOR_PITCH_VI_CORRECTED.md` | Có | Bản working copy đã hiệu chỉnh |
| 17 | `ADDP_INVESTOR_PITCH_SHORT_VI.pdf` | Có (phụ) | 10 trang, dùng QA nội bộ |

---

## 3. QA MAIN DECK (28 SLIDE)

| Kiểm tra | Kết quả |
|---|---|
| Kích thước | 13,333 × 7,5 inch — 16:9 |
| Số slide | 28 = 20 chính + 8 phụ lục |
| Speaker notes | 28/28 slide có notes |
| Số trang | `02 / 28` … `28 / 28`; cover không đánh số |
| Hình ảnh | 2 ảnh minh họa AI, đã dán nhãn “không phải hệ thống thật” |
| Chart | 1 chart gốc (dự báo tài chính); các sơ đồ khác là shape |
| Shape ngoài biên | 0 |
| Font nhỏ nhất | 7,2 pt (dòng nguồn); body ≥10 pt; tiêu đề 24–34 pt |
| Ký tự lỗi | Không phát hiện `�` |
| Text ngoài trang PDF | 0 block |
| PDF | 28 trang, mở được, text trích xuất được |
| Nội dung nhạy cảm | Không có khách hàng/doanh thu/giờ bay/chứng nhận/giấy phép bị khẳng định |

**Ghi chú:** QA hình ảnh dựa trên render PDF + kiểm tra tọa độ/khung + trích xuất text; khuyến nghị một lần kiểm tra mắt người trước khi gửi, đặc biệt các slide 6, 9, 18, 19, 21.

---

## 4. QA SHORT DECK (10 SLIDE)

| Kiểm tra | Kết quả |
|---|---|
| Kích thước | 13,333 × 7,5 inch — 16:9 |
| Số slide | 10 |
| Speaker notes | 10/10 |
| Số trang | `02 / 10` … `10 / 10` |
| Hình ảnh | 1 ảnh cover AI, đã dán nhãn |
| Chart | 1 chart tài chính |
| Shape ngoài biên | 0 |
| Font nhỏ nhất | 7,2 pt (dòng nguồn) |
| PDF | 10 trang, mở được |
| Tính nhất quán | Dùng lại đúng 10 slide gốc; không tạo tuyên bố mới |

**Lưu ý:** short deck bỏ slide mô hình doanh thu/unit economics chi tiết; các số tài chính vẫn có ở slide 9 (dự báo) và slide 10 (gọi vốn).

---

## 5. QA PDF & EXECUTIVE SUMMARY

| Tệp | Số trang | Ký tự lỗi | Text ngoài trang | Ghi chú |
|---|---:|---|---|---|
| Main PDF | 28 | Không | 0 | Render từ PPTX sau khi sửa HITL/font |
| Short PDF | 10 | Không | 0 | Render từ short PPTX |
| Exec summary | 1 | Không | 0 | A4, 1 trang, có disclaimer |

Exec summary đã sửa “7 bước” thành **9 bước phần mềm** và nêu rõ “270 test ≠ 270 chuyến giao”.

---

## 6. QA FINANCIAL WORKBOOK

| Kiểm tra | Kết quả |
|---|---|
| Sheet | README, Gia_dinh, Thi_truong, Unit_Economics, Mo_hinh_3_nam, Dung_von, Nguon |
| Ô công thức | 156 |
| Recalc | Đã recalc bằng LibreOffice; có giá trị cache |
| Base 2029 | 25 điểm; doanh thu 12.937.500.000 VND; EBIT −277.500.000 VND |
| Conservative 2029 | 13 điểm; 6.817.500.000 VND; EBIT −4.493.500.000 VND |
| Upside 2029 | 40 điểm; 20.587.500.000 VND; EBIT +4.992.500.000 VND |
| Use of funds | Tổng 12.000.000.000 VND; tỷ trọng 100% |
| Input metadata | Có nhãn, nguồn/lý do, độ tin cậy, người xác thực |
| Placeholder | Số vốn/loại vòng/định giá vẫn là FOUNDER INPUT |

**Công thức sống:** các ô doanh thu/COGS/EBIT tham chiếu `Gia_dinh`; sửa input sẽ cập nhật model. Đã kiểm tra chéo 3 kịch bản khớp deck.

---

## 7. QA PRESENTER NOTES & Q&A

| Kiểm tra | Kết quả |
|---|---|
| DOCX mở được | Có |
| Số đoạn | 529 |
| Script 25–30 phút | Có, 20 slide, timing 0:00–30:00 |
| Script 10 phút | Có, 10 slide |
| Notes theo slide | Có (28 slide, từ bản gốc + phần mở rộng) |
| Q&A | 25 câu (20 gốc + 5 mới) |
| Checklist trước khi gửi | Có |
| Nhất quán với deck | Có; dùng cùng số liệu/nhãn |

---

## 8. QA NGUỒN & TUYÊN BỐ

| Kiểm tra | Kết quả |
|---|---|
| Nguồn thị trường | e-Conomy SEA 2025; Cục Đầu tư nước ngoài; Cục Du lịch; Commonwealth Fund; VIR; World Bank |
| Nguồn pháp lý | Nghị định 288/2025/NĐ-CP; Thông tư 146/2025/TT-BQP; Thông tư 78/2026/TT-BCA; MST 15/02/2026 |
| URL/ngày | Có trong `ADDP_MARKET_RESEARCH_AND_SOURCES.md` và `ADDP_VIETNAM_MARKET_RESEARCH.md` |
| Kiểm tra chéo | 21,2 triệu khách; 478 KCN; 25 tỷ TMĐT; 5 tỷ vận tải/giao đồ ăn; 39 tỷ kinh tế số; Nghị định 288/2025; Vietnam Post 805/TC-QC |
| Tuyên bố quá mức | Đã sửa: 15–25 phút = mục tiêu; 2–5 kg/15–25 km = thiết kế tham chiếu; P99 = benchmark local; 270 test ≠ 270 chuyến; chưa có phép toàn quốc |
| Dữ liệu không có nguồn | Đã dán nhãn ASSUMPTION/DATA GAP/FOUNDER INPUT |

**Lưu ý:** không thể xác minh độc lập toàn bộ dữ liệu gốc của bên thứ ba; các số liệu ngoài được dùng đúng như nguồn công bố, không suy diễn thêm.

---

## 9. KIỂM TRA “KHÔNG BỊA ĐẶT”

| Hạng mục | Kết quả |
|---|---|
| Khách hàng | 0; không có tên khách hàng nào bị bịa |
| Doanh thu/LOI/hợp đồng | 0; không có con số thực tế |
| Giờ bay/chứng nhận/giấy phép | 0; chỉ có tiền lệ Vietnam Post (ghi rõ không phải ADDP) |
| Định giá/gọi vốn | Placeholder founder; khung 12 tỷ VND là ngân sách, không phải định giá |
| Ảnh drone | 2 ảnh AI, đã dán nhãn; không trình bày là phần cứng ADDP |
| UI sản phẩm | Không có ảnh UI giả; không trình bày dashboard chưa tồn tại |

---

## 10. HẠN CHẾ & VIỆC CẦN LÀM

1. **Founder inputs còn thiếu:** tên pháp nhân, đội ngũ, cố vấn, cơ cấu sở hữu, số vốn, loại vòng, định giá, địa điểm/đối tác pilot.
2. **Giá/ACV/CAC/tần suất** là giả định; cần ≥10 phỏng vấn khách hàng và 1 pilot trả phí.
3. **Pháp lý:** cần tư vấn về bảo hiểm UAV, dữ liệu cá nhân, tần số, thời gian cấp phép từng điểm.
4. **Kỹ thuật:** Docker acceptance, staging, đánh giá bảo mật độc lập, bay vật lý vẫn chưa có.
5. **Hình ảnh:** nên kiểm tra mắt người 28 trang trước khi gửi; QA tự động không phát hiện tràn khung nhưng không thay thế thẩm mỹ thị giác.
6. **Nguồn:** e-Conomy PDF là tài liệu nhị phân; đã xác nhận sự tồn tại/title, nhưng không trích xuất toàn văn trong phiên này. Các số liệu được dùng theo báo cáo và nguồn thứ cấp.

---

## 11. KẾT LUẬN

- Bộ hồ sơ **đầy đủ 12 tệp bắt buộc** + 5 tệp hỗ trợ.
- Không phát hiện tuyên bố khách hàng/doanh thu/giờ bay/chứng nhận/giấy phép bị bịa.
- Các tuyên bố kỹ thuật đã được hạ nhãn đúng: mục tiêu, thiết kế tham chiếu, benchmark local, test phần mềm.
- **Trạng thái:** `READY_FOR_INVESTOR_REVIEW` **có điều kiện** — nhà sáng lập phải điền placeholder và xác nhận giá/đối tác/pilot; nếu chưa, dùng `READY_FOR_INTERNAL_REVIEW`.

**Không tuyên bố “hoàn tất” nếu còn placeholder founder chưa điền.**

---

## 12. KIỂM TOÁN ĐỘC LẬP TỪ GÓC NHÌN NHÀ ĐẦU TƯ (PHASE 12)

| # | Câu hỏi | Đánh giá | Bằng chứng / điểm yếu |
|---:|---|---|---|
| 1 | Vấn đề có quan trọng về kinh tế? | **Có, nhưng cần định lượng địa phương** | Logistics ~16% GDP; TMĐT 25 tỷ USD; 34.000 doanh nghiệp logistics. Chưa có dữ liệu chi phí last-mile riêng của KCN. |
| 2 | Khách hàng đầu tiên có cụ thể? | **Có** | KCN: ban quản lý/chủ đầu tư hạ tầng; 478 KCN, 324 đang vận hành. Nhưng chưa có tên/MOU. |
| 3 | Khách hàng có ngân sách? | **Chưa chứng minh** | ACV 585 triệu VND/điểm/năm là ASSUMPTION; chưa phỏng vấn willingness-to-pay. |
| 4 | Giải pháp có dễ hiểu? | **Có** | 4 lớp, 9 bước, một API; deck giải thích trong 2 slide. |
| 5 | Công nghệ có khác biệt? | **Có, nhưng không độc quyền** | Lớp điều phối trung lập + QR/token + HITL; AI/PPO không phải moat duy nhất. |
| 6 | Quy mô thị trường có bảo vệ được? | **Trung bình** | TAM phần mềm 58 triệu USD/năm; nhỏ với VC tổng quát, cần câu chuyện mở rộng đô thị/Đông Nam Á. |
| 7 | Mô hình doanh thu có hợp lý? | **Có, nhưng phụ thuộc đối tác** | Phí nền tảng + phí chuyến + triển khai; ADDP không sở hữu drone/phi công. |
| 8 | Unit economics có minh bạch? | **Có** | ACV 585 triệu; chi phí phục vụ 178 triệu; biên 69,6%; mọi input có nhãn/độ tin cậy. |
| 9 | Lộ trình pháp lý có đáng tin? | **Trung bình-cao** | Nghị định 288/2025; tiền lệ Vietnam Post; nhưng ADDP chưa có phép/đối tác. |
| 10 | Pilot đầu tiên có khả thi? | **Có điều kiện** | KCN/resort đóng + đối tác có phép; chưa có MOU/địa điểm. |
| 11 | Các tuyên bố hiệu năng có được hỗ trợ? | **Phần lớn** | 270/270 test, 94,10%, 9/9; P99 7,23 ms local; không có bay thật/SLA production. |
| 12 | Nhu cầu vốn có chính đáng? | **Có, nhưng chưa chốt** | Khung 12 tỷ VND/18 tháng bottom-up; số vốn/định giá là placeholder founder. |
| 13 | Milestone có đo được? | **Có** | Docker/staging/bảo mật; hồ sơ phép/đối tác; pilot ≥100 chuyến; 10–60 điểm. |
| 14 | Chịu được technical due diligence? | **Phần mềm: có; phần cứng: chưa** | Repo/test/kiến trúc tốt; chưa có Docker acceptance, staging, bay vật lý, bảo mật độc lập. |
| 15 | Chịu được financial due diligence? | **Chưa hoàn chỉnh** | Không có doanh thu lịch sử; toàn bộ projection là giả định; cần pilot và khảo sát giá. |

### 12.1 Luận điểm yếu nhất (phải nói thẳng)

1. **Chưa có khách hàng/LOI/MOU** — mọi luận điểm willingness-to-pay mới là giả thuyết.
2. **Chưa có giấy phép/đối tác bay** — tiền lệ Vietnam Post là của người khác, không phải ADDP.
3. **Chưa có bay thật** — 270 test phần mềm không chứng minh an toàn bay.
4. **TAM 58 triệu USD** — đủ cho một công ty phần mềm tầm trung, nhưng có thể không đủ cho quỹ VC tổng quát; cần mở rộng đô thị/Đông Nam Á.
5. **Thiếu thông tin đội ngũ/founder** — đây là gap lớn nhất trước khi gửi.
6. **Giá/ACV/CAC** — chưa khảo sát; mô hình có thể sai 30–50%.
7. **Phụ thuộc đối tác vận hành** — nếu đối tác không có/không đủ năng lực, mô hình dừng.
8. **Cạnh tranh** — nhà sản xuất tích hợp dọc và nền tảng giao hàng có thể tự làm lớp này.

### 12.2 Khuyến nghị trước khi gửi

- Điền đầy đủ placeholder founder (tên, đội ngũ, vốn, định giá, đối tác, địa điểm).
- Chạy 10 phỏng vấn khách hàng và ghi lại bằng chứng; cập nhật ACV/CAC.
- Ký ít nhất 1 MOU đối tác vận hành có giấy phép; ghi rõ chưa phải hợp đồng.
- Hoàn tất Docker acceptance/staging/bảo mật độc lập trước khi nói “production-ready”.
- Chuẩn bị câu trả lời cho 25 câu Q&A; không né các gap.
- Kiểm tra mắt người toàn bộ 28 slide trước khi gửi.

**Kết luận Phase 12:** bộ hồ sơ có thể đưa vào **investor review** với tư cách một **pre-commercial, technology-validation** venture; không nên trình bày như một công ty đã có traction thương mại.
