# ADDP — BẢN NHÁP ĐÃ HIỆU CHỈNH (WORKING COPY)

**Ngày:** 15/12/2026 · **Tài liệu mật**
**Bản gốc:** `C:\Users\dinht\Desktop\drone\docs\INVESTOR_PITCH_VI.md` (giữ nguyên, không sửa)
**Mục đích:** bản làm việc đã sửa các tuyên bố quá mức, bổ sung thị trường/pháp lý/tài chính, dùng để đối chiếu với deck.

---

## 1. MỘT CÂU

ADDP là **lớp phần mềm điều phối** kết nối đơn hàng, điểm gửi, đội drone, xác minh giao hàng và người giám sát — không sản xuất drone, không sở hữu đội bay.

---

## 2. VẤN ĐỀ

Một chuyến giao tự hành đi qua 9 bước phần mềm: tạo đơn → xác nhận → điều phối → duyệt rủi ro → gán drone → xác minh lấy hàng → bay → xác minh giao → hoàn tất/giải phóng. Các bước thường nằm ở hệ thống rời rạc:

- Đơn hàng ở POS/ERP/TMĐT.
- Điều phối ở spreadsheet/phần mềm vận tải đường bộ.
- Đội bay ở giao diện riêng của hãng drone.
- Xác minh bằng ảnh/chữ ký, dễ tranh chấp.
- Ngoại lệ không có người chịu trách nhiệm.

**Hệ quả:** chi phí tích hợp cao, khó scale quá 1–2 điểm, không có dữ liệu tối ưu, không đáp ứng audit/tuân thủ.

> Đây là **giả thuyết sản phẩm**; chưa có phỏng vấn khách hàng.

---

## 3. THỊ TRƯỜNG & BEACHHEAD

**Dữ liệu ngoài (có nguồn):**
- Kinh tế số VN 39 tỷ USD (2025); TMĐT 25 tỷ; vận tải & giao đồ ăn 5 tỷ (e-Conomy SEA 2025).
- 478 KCN, 324 đang vận hành, 4,15 triệu lao động (Cục Đầu tư nước ngoài, 2025).
- 21,2 triệu khách quốc tế (2025); ~400 bệnh viện tư (2025).
- Logistics ~16% GDP; ~34.000 doanh nghiệp logistics (VIR, 2026).

**Beachhead:** khu công nghiệp — một chủ thể ký hợp đồng, nhu cầu nội khu lặp lại, môi trường kiểm soát. **Kế cận:** resort và campus/y tế.

**TAM/SAM/SOM (phần mềm, bottom-up):**
- ACV = 35 triệu VND/tháng × 12 + 20.000 VND/chuyến × 25 chuyến/ngày × 330 ngày = **585 triệu VND/điểm/năm**.
- TAM = 2.577 điểm × 585 triệu = **1.507,5 tỷ VND/năm (~58 triệu USD)**.
- SAM = 500 điểm × 585 triệu = **292,5 tỷ (~11,2 triệu USD)**.
- SOM cơ sở cuối 2029 = 25 điểm × 585 triệu = **14,6 tỷ ARR (~0,56 triệu USD)**; dải 13/25/40 điểm = 7,6/14,6/23,4 tỷ ARR.
- Doanh thu ghi nhận 2029 = điểm trung bình × 585 + điểm mới × 180 = **6,8/12,9/20,6 tỷ**; do đó doanh thu ghi nhận thấp hơn ARR cuối kỳ. Upside 20,6 tỷ > SOM cơ sở 14,6 tỷ nhưng < ARR cuối kỳ upside 23,4 tỷ.
- Top-down: TAM ≈ 0,19% GMV logistics số 30 tỷ USD — thận trọng.
- **Mọi số điểm/ACV là ASSUMPTION**, chưa khảo sát.

---

## 4. GIẢI PHÁP

Bốn lớp:

1. **Đơn hàng & điểm gửi:** merchant, mã điểm giao, QR ký HMAC/Fernet.
2. **Điều phối & đội bay:** Redis GEO, chấm điểm, khóa 30 giây, HITL 3 mức.
3. **Tin cậy:** xác minh QR/đơn/mission, token một lần, chống replay, audit.
4. **Trí tuệ:** heuristic → PPO → ONNX; LLM agent; mô phỏng ROS 2/PX4 SITL.

**Khác biệt:** trung lập thiết bị, tích hợp nhiều hãng drone; lớp xác minh giao hàng; HITL; event-driven.

---

## 5. SẢN PHẨM & KIỂM CHỨNG

**Đã có trong mã:**
- 9 dịch vụ FastAPI: Order, Restaurant, Dispatch, Drone Fleet, Verification, HITL, Agent, Simulation Adapter, Inference.
- Kong DB-less, Kafka outbox, Redis 7, PostgreSQL, Prometheus/Grafana.
- 270/270 test đạt (206 tích hợp + 64 đơn vị); coverage 94,10%; 9/9 cổng ≥90% (14/12/2026).
- PPO: 506 so với 505 đơn giao, 0 so với 7 va chạm; P99 7,23 ms local.

**Chưa có / chưa xác minh:**
- Docker acceptance, staging, đánh giá bảo mật độc lập.
- Bay vật lý, giờ bay, telemetry thật.
- Khách hàng, doanh thu, LOI, hợp đồng, giấy phép, bảo hiểm.
- Trạng thái phát hành: **BLOCKED**.

> 270 test **không phải** 270 chuyến giao. ROS 2/PX4 SITL **không phải** bay thật.

---

## 6. MÔ HÌNH DOANH THU & UNIT ECONOMICS

| Dòng | Giá trị | Nhãn |
|---|---:|---|
| Phí nền tảng | 35 triệu VND/tháng/điểm | ASSUMPTION |
| Phí mỗi chuyến | 20.000 VND/chuyến | ASSUMPTION |
| Triển khai | 180 triệu VND/điểm (một lần) | ASSUMPTION |
| Hỗ trợ | 2 triệu VND/tháng/điểm | ASSUMPTION |
| ACV | 585 triệu VND/điểm/năm | ASSUMPTION |
| Chi phí phục vụ | 178 triệu VND/điểm/năm | ASSUMPTION |
| Lợi nhuận đóng góp | 407 triệu; biên gộp định kỳ 69,6%; gồm triển khai ~68,5–68,9% | ASSUMPTION |
| CAC | 380 triệu; hoàn vốn 11,2 tháng | ASSUMPTION |

**Không có khách hàng nào xác nhận giá.** Cần khảo sát ≥10 khách và pilot trả phí.

---

## 7. CẠNH TRANH & HÀO

- **Nhà sản xuất/vận hành tích hợp dọc:** Zipline, Wing, Meituan — mạnh ở thị trường bản địa, khóa thiết bị.
- **Nền tảng giao hàng:** Grab, ShopeeFood, Viettel Post, Vietnam Post — có nhu cầu, chưa có lớp điều phối drone đa hãng.
- **UTM/airspace:** AirMap, ANRA, Unifly — quản lý không lưu, không tích hợp order → xác minh giao.
- **In-house/3PL:** kiểm soát nhưng chi phí cao, khó scale.

**Hào chưa tồn tại.** Nó chỉ hình thành khi có khách đã triển khai, dữ liệu vận hành, chi phí chuyển đổi và hồ sơ tuân thủ.

---

## 8. PHÁP LÝ & AN TOÀN

- **Nghị định 288/2025/NĐ-CP** (hiệu lực 05/11/2025): đăng ký phương tiện, tiêu chuẩn kỹ thuật, người lái ≥18, giấy phép bay; BVLOS/tuyến lập trình có điều kiện.
- **Thông tư 146/2025/TT-BQP** hướng dẫn; **Thông tư 78/2026/TT-BCA** cấp mã định danh từ 20/7/2026.
- **Tiền lệ:** Vietnam Post, tuyến Cần Giờ–Vũng Tàu, giấy phép 805/TC-QC (19/01/2026), độ cao 200 m, hành lang 300 m, bán kính 500 m, ưu tiên <5 kg.
- **ADDP chưa có giấy phép.** Không tuyên bố giao hàng toàn quốc. Bắt đầu ở khu vực đóng, đối tác có phép, xin phép từng điểm.
- **An toàn:** geofence, HITL, QR/token, log; thiết kế dù/RTH/Remote ID; bảo hiểm và dữ liệu cá nhân là DATA GAP.

---

## 9. LỘ TRÌNH & TÀI CHÍNH

**24 tháng:** prototype/100 chuyến → 10 điểm → 30 điểm/medical pilot → 60 điểm/Series A.

**3 kịch bản (2027–2029):**

| Kịch bản | Điểm 2029 | Doanh thu 2029 | EBIT 2029 |
|---|---:|---:|---:|
| Thận trọng | 13 | 6,8 tỷ VND | −4,5 tỷ |
| Cơ sở | 25 | 12,9 tỷ VND | −0,3 tỷ |
| Tích cực | 40 | 20,6 tỷ VND | +5,0 tỷ |

**Khung sử dụng vốn đề xuất:** 12 tỷ VND (~462 nghìn USD)/18 tháng — **không phải số vốn gọi/định giá đã chốt**; 45% sản phẩm & kỹ thuật, 15% mô phỏng & kiểm thử, 10% bảo mật/pháp lý, 10% vận hành & pilot, 10% thương mại, 10% dự phòng; giải ngân 30/35/35%.

> Số vốn, loại vòng, định giá: **FOUNDER CONFIRMATION REQUIRED / NOT PROVIDED**. Đây là mô hình, không phải kết quả.

---

## 10. RỦI RO CHÍNH

| Rủi ro | Giảm thiểu |
|---|---|
| Không có giấy phép/đối tác bay | Chọn khu vực đóng; ký 2 đối tác có phép; hồ sơ sớm |
| Không có khách trả phí | 10 phỏng vấn + pilot trả phí trong 12–18 tháng |
| Chi phí cao hơn mô hình | Giải ngân theo milestone; đo unit economics từng tháng |
| Tai nạn bay | Dù/RTH/geofence/HITL; bảo hiểm; dừng bay khi rủi ro |
| Phụ thuộc thiết bị | Hardware-agnostic; giữ dữ liệu/quy trình |
| Không qua Docker/staging/bảo mật | Hoàn tất assurance trước pilot |

---

## 11. KẾT LUẬN

ADDP đã có phần mềm lõi chạy được và bằng chứng test; **chưa có bay thật, khách hàng, doanh thu hay giấy phép**. Vòng này biến nền tảng đã kiểm chứng thành pilot có phép và khách trả phí — với các tuyên bố được dán nhãn trung thực.

*Xem `ADDP_CLAIM_AUDIT.md`, `ADDP_CLAIM_EVIDENCE_REGISTER.md`, `ADDP_INVESTOR_QA_VI.md`.*
