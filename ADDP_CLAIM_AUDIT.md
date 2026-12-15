# ADDP — KIỂM TOÁN TUYÊN BỐ KỸ THUẬT & THƯƠNG MẠI

**Ngày:** 15/12/2026 · **Tài liệu mật** · **Phạm vi:** `docs/INVESTOR_PITCH_VI.md` (bản nháp gốc) và bộ pitch thương mại trong `C:\Users\dinht\Desktop\ADDP_INVESTOR_PITCH\`
**Nguyên tắc:** không nâng mục tiêu kỹ thuật thành năng lực đã hoàn thành; không biến thông số thiết kế tham chiếu thành thông số máy bay do ADDP sở hữu; không biến test phần mềm thành chứng nhận an toàn bay.

---

## 0. WORKSPACE CHECKPOINT (PHASE 0)

| Hạng mục | Giá trị |
|---|---|
| Git root | `C:/Users/dinht/Desktop/drone` |
| Branch | `feat/core-release-audit` |
| HEAD | `12d8412b728fb95d064df4df92a10499bc75c902` |
| Raw `git status --short` | 85 dòng; 44 tệp tracked bị sửa; 267 tệp untracked; **311 tệp thay đổi theo raw Git** |
| Release candidate | **361 tệp khác biệt** = 197 tracked (gồm 44 sửa đổi) + 164 untracked ứng viên; nguồn: `docs/RELEASE_CANDIDATE_MANIFEST.md` |
| Staged changes | 0 |
| “311 files changed” nghĩa là gì? | Đây là **raw Git status** (44 modified + 267 untracked), không phải con số 361 của release candidate. 361 là tập ứng viên theo `scope.json`, gồm 197 tracked + 164 untracked; 311 và 361 không mâu thuẫn vì định nghĩa tập khác nhau. |
| D1.2 evidence | Được coi là **đóng băng**; không ghi, không sửa, không xóa |
| Thay đổi bất thường | Có sẵn 44 tệp tracked bị sửa và 267 untracked từ trạng thái bàn giao; **không có thay đổi nào do phiên này tạo ra trong repo** |
| Hành động của phiên này | Chỉ đọc repo; mọi đầu ra ghi vào `C:\Users\dinht\Desktop\ADDP_INVESTOR_PITCH\`; không commit, push, reset, clean, deploy |

**Kết luận Phase 0:** repo không bị sửa bởi phiên này; bộ pitch nằm ngoài repo; các tệp bằng chứng D1.1.4–D1.2 không bị chạm.

---

## 1. PHƯƠNG PHÁP

1. Đọc toàn bộ bản nháp `docs/INVESTOR_PITCH_VI.md` (không chỉ phần tóm tắt).
2. Đối chiếu từng tuyên bố với mã nguồn, tài liệu kiến trúc, báo cáo test native, Docker acceptance, release acceptance, feature matrix và mô hình tài chính.
3. Đối chiếu số liệu thị trường/pháp lý với nguồn ngoài có URL, ngày công bố và kỳ dữ liệu.
4. Gắn nhãn bằng chứng theo 8 mức yêu cầu.
5. Viết lại ngôn ngữ tuyên bố ở dạng có thể bảo vệ trước due diligence.

**Nhãn sử dụng:** `VERIFIED_IN_SOURCE` · `VERIFIED_BY_AUTOMATED_TEST` · `VERIFIED_BY_REPRODUCIBLE_BENCHMARK` · `DESIGN_REFERENCE` · `ENGINEERING_TARGET` · `PLANNING_ASSUMPTION` · `PHYSICAL_VALIDATION_PENDING` · `CUSTOMER_VALIDATION_PENDING` · `NOT_VERIFIABLE`.

---

## 2. KIỂM TOÁN 17 TUYÊN BỐ TRỌNG TÂM

| # | Tuyên bố trong bản nháp | Phân loại chính | Bằng chứng / phát hiện | Ngôn ngữ đã sửa | Còn phải xác minh |
|---:|---|---|---|---|---|
| 1 | 9 backend microservices | **VERIFIED_IN_SOURCE** | `services/` có 9 service có mã (Order, Restaurant, Dispatch, Drone Fleet, Verification, HITL, Agent, Simulation Adapter, Inference) + `notification-service` rỗng; `docs/ARCHITECTURE.md`; OpenAPI hợp nhất | “9 dịch vụ backend có mã; notification là placeholder” | — |
| 2 | Kong, Kafka, Redis, PostgreSQL | **VERIFIED_IN_SOURCE** | `docker-compose.yml`, `api-gateway/`, `docs/ARCHITECTURE.md`; Kong DB-less; Kafka outbox; Redis GEO/stream; PostgreSQL mỗi service | “Kong DB-less, Kafka transactional outbox, Redis 7, PostgreSQL” | Chưa có topology production/staging |
| 3 | AI heuristic → PPO → ONNX | **VERIFIED_IN_SOURCE** | `services/dispatch-service/dispatch_service/planning.py` (heuristic scoring); `ai/training/` (PPO, Ray RLlib/PyTorch); `ai/models/README.md`; `services/inference-service/` (ONNX Runtime, fallback); model artifact là DVC pointer | “Pipeline heuristic → PPO → ONNX có trong mã; artifact ONNX đầy đủ không nằm trong checkout” | Cần chạy lại training/inference với artifact thật |
| 4 | ONNX P99 7,23 ms | **VERIFIED_BY_REPRODUCIBLE_BENCHMARK** (có điều kiện) | `ai/serving/benchmark.py` tính P99 từ 200 lần gọi; `ai/models/README.md` báo P50 4,47 / P95 6,18 / P99 7,23 ms; **không tìm thấy `bench.json` thô trong checkout** | “P99 7,23 ms là benchmark local tổng hợp, không phải SLA production; raw artifact chưa lưu trong checkout” | Chạy lại benchmark, lưu raw JSON, đo trên staging/edge thật |
| 5 | Giao hàng 15–25 phút | **ENGINEERING_TARGET** | Không có dữ liệu vận hành; ETA trong mã là 120 s/km + heuristic; chưa có chuyến thật | “Mục tiêu 15–25 phút; chưa đo” | Pilot thật, đo P50/P95 thời gian |
| 6 | Cấp cứu y tế 10–20 phút | **ENGINEERING_TARGET / CUSTOMER_VALIDATION_PENDING** | Không có tuyến y tế của ADDP; chỉ có tiền lệ Vietnam Post vận chuyển thuốc/vật tư y tế | “Mục tiêu 10–20 phút cho tuyến y tế ưu tiên; chưa có khách hàng/ tuyến” | Đối tác y tế, phê duyệt, đo thực tế |
| 7 | Tải trọng 2–5 kg | **DESIGN_REFERENCE** | Là thông số thiết kế tham chiếu cho máy bay tích hợp; ADDP không sở hữu máy bay; tiền lệ Vietnam Post ưu tiên bưu phẩm <5 kg | “Thiết kế tham chiếu 2–5 kg; không phải máy bay ADDP đã bay” | Chọn drone đối tác, kiểm định tải thực |
| 8 | Tầm bay 15–25 km | **DESIGN_REFERENCE / ENGINEERING_TARGET** | Thông số tham chiếu; chưa có bay thật; phụ thuộc tải/gió/pin | “Mục tiêu thiết kế 15–25 km trong điều kiện xác định” | Bay thử, đo năng lượng |
| 9 | Pin thay nóng | **DESIGN_REFERENCE** | Thiết kế tham chiếu; không có phần cứng ADDP | “Thiết kế tham chiếu; chưa kiểm chứng” | Prototype/đối tác |
| 10 | Định vị RTK | **DESIGN_REFERENCE** | Thiết kế tham chiếu; không có phần cứng ADDP | “Thiết kế tham chiếu; chưa kiểm chứng” | Prototype/đối tác |
| 11 | Dù khẩn cấp | **DESIGN_REFERENCE** | Thiết kế tham chiếu/an toàn bắt buộc; chưa có thiết bị | “Yêu cầu an toàn trong thiết kế; chưa kiểm chứng” | Nhà cung cấp, thử nghiệm |
| 12 | Remote ID | **DESIGN_REFERENCE** | Yêu cầu định danh theo pháp lý; chưa có thiết bị | “Yêu cầu tuân thủ; chưa triển khai” | Đăng ký UAV, mã định danh |
| 13 | HITL 3 mức rủi ro | **VERIFIED_IN_SOURCE + VERIFIED_BY_AUTOMATED_TEST** | `packages/addp-runtime/addp_runtime/risk.py`: high nếu >2.000.000 VND, medical, reroute, weather xấu; medium nếu ≥500.000 VND, crowded, pin ≤50%; low còn lại; HITL medium timeout 30 s; high chờ người | Giữ nguyên, ghi rõ ngưỡng | — |
| 14 | QR một lần khi lấy/giao | **VERIFIED_IN_SOURCE + VERIFIED_BY_AUTOMATED_TEST** | Restaurant lưu QR ký mã hóa; Verification kiểm chữ ký/đơn/nhiệm vụ; token một lần; test replay/sai nhiệm vụ/đua nhận | Giữ nguyên | Kiểm thử trên thiết bị quét thật |
| 15 | Quy trình 10 bước | **DESIGN_REFERENCE** | Bản nháp mô tả 10 bước; mã/kiến trúc ánh xạ **9 bước phần mềm** + bước bay vật lý của đối tác; deck dùng 9 bước | “9 bước phần mềm + bước bay vật lý; không phải quy trình đã đo” | Pilot thật |
| 16 | Tối ưu tỷ lệ sử dụng đội bay | **VERIFIED_IN_SOURCE** | `planning.py` chấm điểm `1/(approach+0.1) + pin/100 + 1/(1+mission)`; lọc pin >30%, tầm bay; RL xếp hạng; `FleetStore.nearby` dùng Redis GEO | “Cơ chế tối ưu có trong mã; tác động chưa đo” | Đo utilization trong pilot |
| 17 | An toàn & độ tin cậy | **Một phần: VERIFIED_BY_AUTOMATED_TEST; phần vật lý PHYSICAL_VALIDATION_PENDING** | Idempotency, outbox, circuit breaker, HITL, QR/token, test 270/270; **không có** bay thật, chứng nhận, bảo hiểm, log telemetry thật | “Kiểm soát phần mềm đã test; an toàn bay vật lý chưa xác minh” | Bay thật, chứng nhận, bảo hiểm |

---

## 3. CÁC TUYÊN BỐ KHÔNG ĐƯỢC PHÉP CHUYỂN THÀNH “ĐÃ HOÀN THÀNH”

| Tuyên bố gốc | Cách hiểu sai | Cách viết đúng |
|---|---|---|
| “270 test pass” | “270 chuyến giao thành công” | “270/270 test phần mềm đạt; 0 chuyến bay thương mại” |
| “94,10% coverage” | “94% hệ thống đã được kiểm chứng an toàn” | “94,10% câu lệnh trong 9 service được test; không phải coverage an toàn bay” |
| “P99 7,23 ms” | “SLA production 7,23 ms” | “Benchmark local tổng hợp; chưa đo trên staging/edge” |
| “ROS 2/PX4 SITL” | “Drone đã bay thật” | “Mô phỏng SITL; chưa có giờ bay/telemetry thật” |
| “15–25 phút” | “Đã giao trong 15–25 phút” | “Mục tiêu; chưa đo” |
| “2–5 kg / 15–25 km” | “Máy bay ADDP đã đạt” | “Thiết kế tham chiếu cho drone tích hợp” |
| “Nghị định 288/2025” | “Được phép giao hàng toàn quốc” | “Có khuôn khổ; từng hoạt động cần đăng ký/giấy phép” |
| “Vietnam Post đã bay” | “ADDP đã bay” | “Tiền lệ thị trường; ADDP chưa có giấy phép/đối tác” |
| “Không có đối thủ” | “Độc quyền” | “Có đối thủ tích hợp dọc và nền tảng giao hàng; ADDP khác ở lớp trung lập” |

---

## 4. KIỂM TOÁN SỐ LIỆU THỊ TRƯỜNG & TÀI CHÍNH

| Tuyên bố | Nhãn | Ghi chú |
|---|---|---|
| Kinh tế số VN 39 tỷ USD (2025) | VERIFIED DATA | e-Conomy SEA 2025, 25/11/2025 |
| TMĐT 25 tỷ USD; vận tải & giao đồ ăn 5 tỷ USD | VERIFIED DATA | Cùng nguồn |
| 478 KCN thành lập, 324 đang vận hành, 4,15 triệu lao động | VERIFIED DATA | Cục Đầu tư nước ngoài – Bộ Tài chính, 2025 |
| 21,2 triệu lượt khách quốc tế 2025 | VERIFIED DATA | Cục Du lịch Quốc gia, 08/12/2026 |
| ~400 bệnh viện tư | VERIFIED DATA (báo cáo quốc gia) | Commonwealth Fund, 2025 |
| TAM 1.507,5 tỷ VND; SAM 292,5 tỷ; SOM cơ sở 14,6 tỷ ARR; dải 13/25/40 điểm = 7,6/14,6/23,4 tỷ ARR | PLANNING_ASSUMPTION | Bottom-up từ số điểm × ACV 585 triệu; SOM là ARR cuối kỳ, không phải doanh thu ghi nhận; chưa khảo sát khách hàng |
| Giá 35 triệu VND/tháng + 20.000 VND/chuyến | PLANNING_ASSUMPTION | Giá đề xuất; độ tin cậy thấp |
| 3 kịch bản 13/25/40 điểm | PLANNING_ASSUMPTION | Mô hình tài chính; không phải cam kết |
| 12 tỷ VND khung sử dụng vốn đề xuất 18 tháng | PLANNING_ASSUMPTION | Ngân sách bottom-up; **không phải ask đã chốt**; số vốn thực tế/loại vòng/định giá do founder xác nhận |

**Không có** doanh thu, khách hàng trả phí, LOI, hợp đồng, giờ bay, chứng nhận hay giấy phép nào của ADDP trong hồ sơ.

---

## 5. HIỆU CHỈNH ĐÃ ÁP DỤNG VÀO DECK

| Vấn đề phát hiện | Đã sửa |
|---|---|
| Slide 15 ghi “mức trung bình tự động theo 30 giây” — dễ hiểu là tự duyệt | Đã sửa thành “mức trung bình có 30 giây để xác nhận (hết hạn thì từ chối), mức cao chờ người phê duyệt” — khớp `risk.py`/HITL |
| Cơ cấu doanh thu 2029 dễ nhầm thứ tự | Đã thống nhất: **phí nền tảng 57%, phí chuyến 22%, triển khai 21%** trong deck, XLSX, exec summary và notes |
| Font nhỏ 6,8–7,0 pt ở nhãn phụ | **V1.0 tuyên bố đã nâng lên 7,5 pt nhưng kiểm tra thực tế cho thấy body còn 8,3–8,8 pt và footnote 7,2 pt.** V1.1 đã nâng footnote lên 8,5 pt, body chính lên 9,5–10,5 pt; bảng phụ lục dày 8,2–8,4 pt. |
| Exec summary ghi “7 bước” | Đã sửa thành **9 bước phần mềm** |

---

## 6. KẾT LUẬN KIỂM TOÁN

- **Đã kiểm chứng trong mã:** 9 service, Kong/Kafka/Redis/PostgreSQL, pipeline AI, cơ chế HITL, QR/token, tối ưu điều phối.
- **Đã kiểm chứng bằng test:** 270/270 test, 94,10% coverage, 9/9 cổng; các hành vi HITL/QR/replay/release.
- **Đã có benchmark tái lập được:** P99 7,23 ms (local, tổng hợp; raw artifact chưa lưu).
- **Thiết kế tham chiếu:** tải trọng, tầm bay, pin thay nóng, RTK, dù, Remote ID, quy trình 9 bước.
- **Mục tiêu kỹ thuật:** 15–25 phút, 10–20 phút y tế, tối ưu utilization.
- **Chưa xác minh:** bay vật lý, Docker acceptance, staging, đánh giá bảo mật độc lập, khách hàng, doanh thu, giấy phép, bảo hiểm, dữ liệu cá nhân.
- **Không thể kiểm chứng trong repo:** các thông số máy bay thương mại và hiệu năng bay thực tế.

**Trạng thái tài liệu V1.1:** `READY_FOR_INTERNAL_REVIEW`. Chưa thể `READY_FOR_INVESTOR_REVIEW` vì còn placeholder nhà sáng lập (pháp nhân, đội ngũ, số vốn gọi, loại vòng, định giá, địa điểm/đối tác pilot) và một số xác minh nguồn cần hoàn tất thủ công (Cục Du lịch; Thông tư 146/2025 toàn văn). Các tuyên bố đã sửa trong V1.1 phải được giữ nguyên khi gửi ra ngoài.
