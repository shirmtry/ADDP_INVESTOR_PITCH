# ADDP — SỔ BẰNG CHỨNG TUYÊN BỐ (CLAIM–EVIDENCE REGISTER)

**Tài liệu:** `ADDP_CLAIM_EVIDENCE_REGISTER.md` · Ngày 15/12/2026 · Tài liệu mật
**Mục đích:** Ánh xạ mọi tuyên bố quan trọng trên slide (hoặc trong tóm tắt/báo cáo) tới bằng chứng, giả định hoặc việc cần xác nhận.

**Nhãn:** `VERIFIED DATA` = dữ liệu ngoài có nguồn · `CODE` = hiện thực trong mã nguồn repo · `TEST` = kiểm chứng bằng test tự động · `ASSUMPTION` = giả định kế hoạch · `NOT VERIFIED` = chưa có bằng chứng · `FOUNDER INPUT` = cần nhà sáng lập xác nhận · `DATA GAP` = thiếu dữ liệu.

> Không có tuyên bố nào về khách hàng, doanh thu, LOI, hợp đồng, giờ bay, chứng nhận hàng không hay đối tác đã ký cho ADDP vì chưa có bằng chứng. Các ô (cột "Bằng chứng / giá trị") không được hiểu là kết quả kinh doanh thực tế.

> **V1.1 — sửa ngày 15/12/2026:** (1) bỏ tuyên bố “81% dùng AI hằng ngày” vì không tìm thấy trong e-Conomy SEA 2025; thay bằng 83% đã học về AI (trang 6). (2) Sửa ngày FaIA từ 03/11/2026 về 30/09/2026 và bỏ chi tiết “153 KCN đang xây” không kiểm chứng được. (3) Commonwealth Fund đổi sang “hồ sơ quốc gia 2026; truy cập 15/12/2026”. (4) Làm rõ SOM là ARR cuối kỳ, không phải doanh thu ghi nhận; thêm dải 13/25/40 điểm và cầu nối 20,6 tỷ > 14,6 tỷ nhưng < 23,4 tỷ. (5) Làm rõ 12 tỷ VND là khung sử dụng vốn đề xuất, không phải ask đã được phê duyệt. (6) Hạ mức xác minh Thông tư 146/2025/TT-BQP xuống “nguồn thứ cấp” vì chưa trích xuất toàn văn.

---

## A. SẢN PHẨM & CÔNG NGHỆ

| # | Tuyên bố trên slide | Slide | Bằng chứng / giá trị | Nhãn | Nguồn / người xác thực |
|---|---|---|---|---|---|
| 1 | ADDP là nền tảng phần mềm điều phối giao nhận drone tự hành, không sản xuất drone | 1, 2, 5, 12, 20 | Không có mã nguồn sản xuất drone; repo gồm 9 dịch vụ phần mềm, gateway, SDK | CODE | `docs/ARCHITECTURE.md` |
| 2 | Mô hình asset-light: drone & vận hành bay do đối tác có giấy phép | 2, 5, 6, 15 | Định vị chiến lược; chưa có hợp đồng đối tác nào | ASSUMPTION / FOUNDER INPUT | Định hướng sản phẩm; cần founder xác nhận |
| 3 | Kiến trúc gồm 9 dịch vụ backend sau Kong API Gateway (DB-less) | 5, 6, 7, 21, 22 | 9 service FastAPI; Kong DB-less với key auth, ACL, quota; 31 đường dẫn / 35 thao tác HTTP trong OpenAPI hợp nhất | CODE | `docs/ARCHITECTURE.md`; `docs/openapi.json`; repo `services/`, `api-gateway/` |
| 4 | Danh sách dịch vụ: Order, Restaurant, Dispatch, Drone Fleet, Verification, HITL, Agent, Simulation Adapter, Inference (ONNX tùy chọn) | 7, 21, 22 | Thư mục `services/` có 9 dịch vụ + notification-service rỗng; Inference profile tùy chọn | CODE | repo `services/`; `docker-compose.yml` |
| 5 | Dữ liệu: PostgreSQL (orders, restaurants), Redis 7 DB, Kafka transactional outbox; Prometheus/Grafana | 7, 21 | `docs/ARCHITECTURE.md` bảng state & failure boundaries; topic order.events, drone.alerts, dispatch.assigned | CODE | `docs/ARCHITECTURE.md`; `docker-compose.yml`; `infrastructure/observability/prometheus.yml` |
| 6 | Quy trình 9 bước từ nhận đơn đến hoàn tất & ngoại lệ; 8 bước phần mềm, bước bay thực tế ngoài phạm vi | 6, 22 | 9 bước ánh xạ Order, Restaurant, Dispatch, Fleet, Verification, HITL; bước bay là vật lý/đối tác | CODE / ASSUMPTION (phần phân loại) | `docs/FEATURE_MATRIX.md`; slide 6 |
| 7 | QR ký theo đơn + token giao hàng dùng một lần; chống replay, sai nhiệm vụ | 6, 13, 15, 22 | Restaurant lưu chữ ký QR mã hóa & xoay khóa; Verification kiểm tra QR/đơn/nhiệm vụ; token một lần; test replay/sai nhiệm vụ | CODE / TEST | `docs/ARCHITECTURE.md`; `tests/integration/test_verification.py`; `test_e2e_release_and_reuse_after_terminal_event` |
| 8 | Giải phóng drone sau hoàn tất; từ chối biên nhận trùng/sai nhiệm vụ | 6, 13, 22 | Test terminal event release & reuse; competing receipts single winner; lost-response retry | TEST | `docs/NATIVE_REGRESSION_REPORT.md` (mục "What the suite establishes") |
| 9 | HITL theo rủi ro: medium 30 giây, high chờ người | 6, 13, 15, 22 | `Reviews.update` yêu cầu hành động người vận hành với rủi ro cao; medium hết hạn 30 giây | CODE / TEST | `docs/ARCHITECTURE.md`; `docs/FEATURE_MATRIX.md` (H1); `docs/adr/0004-hitl-risk-classification.md` |
| 10 | Agent hỗ trợ 4 công cụ; Simulation adapter nội bộ/bên ngoài; Inference ONNX có fallback | 7, 22 | Mô tả trong kiến trúc và test tương ứng | CODE / TEST | `docs/ARCHITECTURE.md`; `docs/FEATURE_MATRIX.md` (A1, S1, I1) |
| 11 | Chưa có frontend ứng dụng (U1) và notification worker (N1) | 7 | FEATURE_MATRIX: U1 MISSING, N1 MISSING | CODE (khoảng trống) | `docs/FEATURE_MATRIX.md` |
| 12 | Chưa có cụm production; Docker Compose đơn nút cho phát triển | 7, 21, 23 | Không có topology production được xác minh; Docker acceptance `NOT_AVAILABLE` | NOT VERIFIED | `docs/ARCHITECTURE.md`; `docs/DOCKER_ACCEPTANCE_GATE.md` |

## B. BẰNG CHỨNG KIỂM THỬ

| # | Tuyên bố | Slide | Bằng chứng / giá trị | Nhãn | Nguồn |
|---|---|---|---|---|---|
| 13 | 270/270 test đạt; 206 tích hợp, 64 đơn vị; 0 lỗi, 0 bỏ qua | 7, 14, 23 | Báo cáo native regression ngày 14/12/2026, 117,09 giây, pytest exit 0 | TEST | `docs/NATIVE_REGRESSION_REPORT.md` |
| 14 | Coverage 94,10% (2.202/2.340 câu lệnh); 9/9 dịch vụ ≥90% | 7, 14, 23 | Bảng theo dịch vụ trong báo cáo; JSON/XML/text khớp nhau | TEST | `docs/NATIVE_REGRESSION_REPORT.md` |
| 15 | Coverage từng dịch vụ: Order 97,20%, Restaurant 96,43%, Simulation 95,79%, Agent 95,67%, Inference 93,29%, Dispatch 92,98%, Verification 92,50%, Fleet 91,39%, HITL 90,75% | 23 | Bảng "Final service results" | TEST | `docs/NATIVE_REGRESSION_REPORT.md` |
| 16 | Runtime import provenance verified | 14, 23? (ghi chú) | Prompt gốc và báo cáo nêu native runtime import provenance; nội dung chi tiết nằm trong báo cáo/evidence | TEST | `docs/NATIVE_REGRESSION_REPORT.md` |
| 17 | Docker acceptance NOT VERIFIED; staging chưa xác minh | 2, 7, 14, 23, 27 | Gate record `NOT_AVAILABLE`; staging không có bằng chứng | NOT VERIFIED | `docs/DOCKER_ACCEPTANCE_GATE.md`; `docs/RELEASE_ACCEPTANCE.md` |
| 18 | Đánh giá bảo mật độc lập còn thiếu; release BLOCKED | 2, 14, 23, 27 | Quyết định 14/12/2026: BLOCKED | NOT VERIFIED | `docs/RELEASE_ACCEPTANCE.md`; `docs/SECURITY_AUDIT.md` |
| 19 | Chưa có kiểm chứng bay vật lý / ROS 2 / PX4 / SITL | 6, 14, 23 | E1 `NOT_VERIFIABLE`; "No ROS/SITL lab evidence" | NOT VERIFIED | `docs/FEATURE_MATRIX.md` |
| 20 | Redis Cluster mới kiểm thử một nút; branch coverage tắt | 23 | Ghi rõ trong báo cáo & reconciliation | TEST (giới hạn) | `docs/NATIVE_REGRESSION_REPORT.md` |
| 21 | 0 khách hàng, 0 doanh thu, 0 LOI, 0 hợp đồng, 0 giờ bay | 14, 20 | Không có bằng chứng thương mại trong repo | NOT VERIFIED (không có) | `docs/MASTER_AUDIT.md`; `docs/RELEASE_ACCEPTANCE.md` |

## C. THỊ TRƯỜNG & VĨ MÔ

| # | Tuyên bố | Slide | Giá trị / bằng chứng | Nhãn | Nguồn |
|---|---|---|---|---|---|
| 22 | Kinh tế số Việt Nam 39 tỷ USD năm 2025 (+17%) | 2, 4, 9 | 39 tỷ USD; 2024: 34 tỷ; dự báo 2030: 85–190 tỷ | VERIFIED DATA | e-Conomy SEA 2025 (Google/Temasek/Bain, 25/11/2025) |
| 23 | GMV TMĐT 25 tỷ USD (+17%); vận tải & giao đồ ăn 5 tỷ USD (+20%) | 3, 4, 9, 25 | Số liệu 2025 | VERIFIED DATA | e-Conomy SEA 2025 |
| 24 | 83% người dùng Việt Nam đã học về AI qua nhiều cách; Việt Nam dẫn đầu SEA về mức độ tương tác AI | 4 | e-Conomy SEA 2025, trang 6: “83% of users have learned about AI via various approaches”; trang đặt tiêu đề Việt Nam dẫn đầu SEA về tương tác AI | VERIFIED DATA | e-Conomy SEA 2025 (25/11/2025) |
| 25 | 478 KCN thành lập; 324 đang vận hành; 4,15 triệu lao động; 146.000 ha tự nhiên | 3, 8, 25 | Cuối 2025; 421 KCN ngoài KKT, 49 trong KKT ven biển, 8 trong KKT cửa khẩu | VERIFIED DATA | Cục Đầu tư nước ngoài – Bộ Tài chính (via.gov.vn, 30/09/2026; số liệu cuối 2025) |
| 26 | 21,2 triệu lượt khách quốc tế 2025 (+20,4%) | 25 | Cao nhất lịch sử, +17,8% so với 2019 | VERIFIED (link chính thức mở được; trang render động, chưa trích xuất tự động toàn văn — cần xác nhận thủ công) | Cục Du lịch Quốc gia (08/12/2026) |
| 27 | ~400 bệnh viện tư năm 2025 | 25 | Số liệu báo cáo quốc gia 2026 | VERIFIED DATA (hồ sơ quốc gia) | Commonwealth Fund (hồ sơ quốc gia 2026; truy cập 15/12/2026) |
| 28 | Thị trường UAV VN dự kiến 2–3 tỷ USD đến 2030; 10 tỷ USD & 1 triệu việc làm đến 2035 | 4 | Phát ngôn chuyên gia; không phải thống kê chính thức | VERIFIED DATA (ở mức dự báo chuyên gia) | Vietnam News/VNA (28/11/2025); VnExpress (31/10/2026) |
| 29 | 478 KCN × 35% đủ điều kiện = 167; ~1.100 cụm CN × 10% = 110 | 9, 25 | Số KCN là ngoài; tỷ lệ đủ điều kiện là giả định | VERIFIED DATA + ASSUMPTION | File xlsx `Gia_dinh`; người xác thực: Founder/Đối tác KCN |
| 30 | 300 resort & 150 trong SAM; 500 campus/y tế & 183 trong SAM; 1.500 hub đô thị | 9, 25 | Số điểm là giả định kế hoạch, chưa khảo sát hiện trường | ASSUMPTION | File xlsx `Gia_dinh`; người xác thực: Founder |
| 31 | TAM 1.507,5 tỷ VND (~58,0 triệu USD)/năm; SAM 292,5 tỷ (~11,2 triệu USD); SOM cơ sở 14,6 tỷ ARR (~0,56 triệu USD); dải 13/25/40 điểm = 7,6/14,6/23,4 tỷ ARR | 9, 11, 18, 25 | 2.577 × 585 triệu; 500 × 585 triệu; 25 × 585 triệu; tỷ giá 26.000. Doanh thu ghi nhận 2029 = 6,8/12,9/20,6 tỷ; ARR cuối kỳ ≠ doanh thu ghi nhận | ASSUMPTION (mô hình) | `Thi_truong`; `Cau_noi_SOM`; e-Conomy SEA 2025 |
| 32 | TAM ≈ 0,19% GMV logistics số 30 tỷ USD | 9, 25 | 58,0 triệu USD / 30 tỷ USD | ASSUMPTION (kiểm tra hợp lý) | `Thi_truong`; e-Conomy SEA 2025 |
| 33 | Ma trận ưu tiên phân khúc (KCN 38, Resort 36, Campus/y tế 34, Logistics 30, F&B đô thị 26) | 8 | Thang 1–5, đánh giá định tính nội bộ | ASSUMPTION | Nhóm lập hồ sơ; chưa có phỏng vấn khách hàng |
| 34 | Các vấn đề giao nhận (các bước rời rạc, trạng thái lệch, QR trùng, HITL...) | 3 | Phân tích kiến trúc & nghiên cứu; **chưa phỏng vấn khách hàng** | ASSUMPTION (giả thuyết sản phẩm) | `docs/ARCHITECTURE.md`; slide 3 ghi rõ |

## D. CẠNH TRANH

| # | Tuyên bố | Slide | Bằng chứng | Nhãn | Nguồn |
|---|---|---|---|---|---|
| 35 | Zipline, Wing, Meituan Drone là nhà vận hành tích hợp dọc (sở hữu drone + phần mềm nội bộ) | 12 | Mô tả từ nguồn công khai; Zipline >2 triệu chuyến, Wing >1 triệu, Meituan 900.000+ đơn (2026) | VERIFIED DATA (nguồn thứ cấp) | Autrik (17/11/2026); Vertus (11/11/2026) |
| 36 | Aerodyne là ví dụ Drone-as-a-Service | 12 | Trang chủ mô tả DaaS | VERIFIED DATA (website công ty) | aerodyne.group |
| 37 | Grab, ShopeeFood, Viettel Post, Vietnam Post là giao hàng truyền thống, vừa là đối thủ vừa là khách/đối tác tiềm năng | 12 | Định tính; các đơn vị hoạt động tại Việt Nam | ASSUMPTION (định vị) + thực tế công khai | Kiến thức thị trường; không có khảo sát riêng |
| 38 | ADDP trung lập, hardware-agnostic | 5, 12, 13 | Kiến trúc tách dịch vụ, SDK/API; chưa ký đối tác phần cứng nào | CODE + ASSUMPTION | `docs/ARCHITECTURE.md` |

## E. MÔ HÌNH KINH DOANH & TÀI CHÍNH

| # | Tuyên bố | Slide | Giá trị / bằng chứng | Nhãn | Người xác thực |
|---|---|---|---|---|---|
| 39 | Phí nền tảng 35 triệu VND/tháng/điểm = 420 triệu VND/năm | 10, 11, 26 | Giá đề xuất | ASSUMPTION (độ tin cậy thấp) | Founder + Sales |
| 40 | Phí phần mềm 20.000 VND/chuyến; 25 chuyến/ngày; 330 ngày | 10, 11, 26 | Giá và tần suất đề xuất | ASSUMPTION (độ tin cậy thấp) | Founder + Sales/Ops |
| 41 | Phí triển khai 180 triệu VND/điểm (một lần) | 10, 26 | Giá đề xuất | ASSUMPTION | Founder + Sales |
| 42 | ACV 585 triệu VND/điểm/năm (~22.500 USD) | 9, 10, 11, 18, 26 | 420 + 165 triệu; tỷ giá 26.000 | ASSUMPTION | Finance |
| 43 | Chi phí phục vụ 178 triệu VND/điểm/năm (cloud 45, hỗ trợ 108, API 25) | 11, 26 | Giả định 0,15 FTE × 720 triệu | ASSUMPTION | CTO/COO |
| 44 | Lợi nhuận đóng góp 407 triệu VND; biên gộp định kỳ 69,6%; biên gộp gồm triển khai ~68,5–68,9% | 11, 26 | 585 − 178; công thức trong xlsx | ASSUMPTION | Finance |
| 45 | CAC 380 triệu VND; hoàn vốn 11,2 tháng | 11, 26 | 380 / (407/12) | ASSUMPTION | Founder + Sales |
| 46 | Điểm hòa vốn ~12 điểm (opex 2027) / ~23 điểm (opex 2029) | 11, 26 | Opex 4,8 / 9,2 tỷ VND ÷ 407 triệu | ASSUMPTION | Finance |
| 47 | Opex cố định 2027–2029: 4,8 → 6,6 → 9,2 tỷ VND | 18, 26 | Đội ~8 → 18–20 người + G&A | ASSUMPTION | Founder |
| 48 | Kịch bản 2027–2029: điểm mới 2/4/7 (thận trọng), 3/7/15 (cơ sở), 4/11/25 (tích cực) | 11, 18, 26 | Mô hình 3 kịch bản có công thức | ASSUMPTION | Founder/Finance |
| 49 | Doanh thu 2029: 6,8 / 12,9 / 20,6 tỷ VND; EBIT 2029: −4,5 / −0,3 / +5,0 tỷ | 11, 18 | Mô hình; cơ cấu 2029 cơ sở: nền tảng 57%, phí chuyến 22%, triển khai 21%. ARR cuối kỳ: 7,6/14,6/23,4 tỷ; upside 20,6 tỷ > SOM cơ sở 14,6 tỷ nhưng < ARR cuối kỳ upside 23,4 tỷ | ASSUMPTION | `Mo_hinh_3_nam`; `Cau_noi_SOM` |
| 50 | EBIT lũy kế 3 năm: −13,1 / −7,2 / +0,1 tỷ VND | 11, 18 | Cộng dồn EBIT hằng năm | ASSUMPTION | `Mo_hinh_3_nam` |
| 51 | Khung sử dụng vốn đề xuất 18 tháng: 12 tỷ VND (~462 nghìn USD); 45/15/10/10/10/10% — **không phải số vốn gọi/loại vòng/định giá đã được phê duyệt** | 18, 19, 28 | Ngân sách bottom-up để thảo luận | ASSUMPTION (khung đề xuất) + FOUNDER INPUT | `Dung_von`; Founder xác nhận |
| 52 | Giải ngân 3 đợt 30/35/35% (3,6 / 4,2 / 4,2 tỷ) gắn milestone | 28 | Đề xuất cơ chế | ASSUMPTION | `Dung_von`; thống nhất với nhà đầu tư |
| 53 | Số vốn gọi, loại vòng, định giá | 19, 28 | `[AMOUNT TO RAISE — FOUNDER CONFIRMATION REQUIRED]`; `[ROUND TYPE — FOUNDER CONFIRMATION REQUIRED]`; `[VALUATION — NOT PROVIDED]` | FOUNDER INPUT | Nhà sáng lập |
| 54 | Độ nhạy: giá −20% → biên 62%, hoàn vốn 15,7 tháng; tần suất 15 chuyến/ngày → ACV 519 triệu, biên 65,7%, hoàn vốn 13,4 tháng | 26 | Tính lại từ công thức trong xlsx | ASSUMPTION | `Unit_Economics` |

## F. PHÁP LÝ, AN TOÀN, LỘ TRÌNH & ĐỘI NGŨ

| # | Tuyên bố | Slide | Bằng chứng / giá trị | Nhãn | Nguồn |
|---|---|---|---|---|---|
| 55 | Nghị định 288/2025/NĐ-CP hiệu lực 05/11/2025: đăng ký phương tiện, tiêu chuẩn kỹ thuật, người lái ≥18 tuổi, giấy phép bay | 4, 15, 24 | 8 chương, 35 điều; khoản 1 & 3 Điều 19 hiệu lực 01/7/2026 | VERIFIED DATA | Công báo số 1589+1590 ngày 18/11/2025 |
| 56 | Thông tư 78/2026/TT-BCA: đăng ký & mã định danh UAV từ 20/7/2026 | 4, 15, 24 | Cấu trúc mã AB-X-N1N2N3N4-CD; cơ sở dữ liệu quản lý phương tiện bay | VERIFIED DATA | thuvienphapluat.vn (23/06/2026) |
| 57 | Thông tư 146/2025/TT-BQP hướng dẫn quản lý, cấp phép bay UAV | 15, 24 | Được nêu trong nguồn MST/công báo; chưa trích xuất toàn văn trong phiên này | VERIFIED (nguồn thứ cấp) | MST (15/02/2026); hồ sơ pháp lý |
| 58 | Vietnam Post khai trương tuyến UAV xuyên biển Cần Giờ – Vũng Tàu ngày 12/02/2026; giấy phép 805/TC-QC ngày 19/01/2026 | 4, 24 | Tuyến UAV xuyên biển đầu tiên; Vietnam Post là đơn vị cung cấp dịch vụ | VERIFIED DATA | Bộ Khoa học và Công nghệ (15/02/2026) |
| 59 | Chưa có bằng chứng cho phép BVLOS đô thị thường xuyên quy mô lớn | 15, 24 | Không tìm thấy văn bản/tiền lệ; ghi DATA GAP | NOT VERIFIED / DATA GAP | Nghiên cứu pháp lý trong phạm vi hồ sơ |
| 60 | Bảo hiểm bắt buộc & bảo vệ dữ liệu cá nhân UAV cần rà soát riêng | 15, 24 | Chưa rà soát trong hồ sơ này | DATA GAP | Cần tư vấn pháp lý |
| 61 | ADDP chưa có giấy phép bay, chứng nhận hàng không, bảo hiểm hay kiểm chứng an toàn bay vật lý | 15 | Không có tài liệu nào trong repo | NOT VERIFIED (không có) | `docs/RELEASE_ACCEPTANCE.md` |
| 62 | Lộ trình 5 pha & 24 tháng; KPI, thời gian, chi phí | 16, 17, 28 | Kế hoạch nội bộ có điều kiện; chưa có cam kết/MOU | ASSUMPTION | Lộ trình nội bộ; Founder |
| 63 | Khung pháp nhân, founder, đội ngũ, sở hữu: NOT PROVIDED | 20 | Không có dữ liệu trong repo | FOUNDER INPUT | Nhà sáng lập |
| 64 | Vị trí cần tuyển & cố vấn cần bổ sung | 20 | Đề xuất nội bộ dựa trên khoảng trống kỹ năng | ASSUMPTION | Founder |
| 65 | Hình ảnh cover & phụ lục A1 là ảnh minh họa do AI tạo | 1, 21 | Đã ghi nhãn trên slide | VERIFIED DATA (minh họa) | `generate_image`; nhãn trên slide |
| 66 | Tài liệu ngày 15/12/2026; dữ liệu cắt tại ngày này | 1, 4, 15, 24 | Ngày lập hồ sơ | VERIFIED DATA | Hồ sơ |

---

## TỔNG HỢP THEO NHÃN

| Nhãn | Số tuyên bố (xấp xỉ) | Ghi chú |
|---|---:|---|
| VERIFIED DATA (ngoài) | 14 | Có URL, ngày công bố trong `ADDP_MARKET_RESEARCH_AND_SOURCES.md` |
| CODE / TEST | 16 | Từ repo và báo cáo 14/12/2026 |
| ASSUMPTION | 24 | Giá, chi phí, số điểm, TAM/SAM/SOM, kịch bản, ma trận phân khúc |
| NOT VERIFIED / DATA GAP | 9 | Docker, staging, bảo mật độc lập, bay vật lý, khách hàng, BVLOS đô thị, bảo hiểm, dữ liệu cá nhân |
| FOUNDER INPUT | 3+ | Pháp nhân, đội ngũ, số vốn/loại vòng/định giá, đối tác & địa điểm pilot |

---

## G. BẢN RÚT GỌN 10 SLIDE

Bản rút gọn dùng lại đúng 10 slide gốc, không tạo tuyên bố mới:

| Slide rút gọn | Slide gốc | Nội dung |
|---:|---:|---|
| 1 | 01 | Cover |
| 2 | 02 | Luận điểm đầu tư |
| 3 | 03 | Vấn đề |
| 4 | 05 | Giải pháp |
| 5 | 06 | Cách sản phẩm vận hành (9 bước) |
| 6 | 08 | Beachhead KCN |
| 7 | 09 | TAM–SAM–SOM |
| 8 | 14 | Kiểm chứng & tiến độ |
| 9 | 18 | Dự báo tài chính 3 năm |
| 10 | 19 | Đề xuất gọi vốn |

Mọi tuyên bố trong bản rút gọn kế thừa nhãn bằng chứng tại các dòng tương ứng ở trên.

---

## H. LIÊN KẾT KIỂM TOÁN

- `ADDP_CLAIM_AUDIT.md` — kiểm toán 17 tuyên bố trọng tâm và workspace checkpoint.
- `ADDP_PITCH_QA_REPORT.md` — QA slide, PDF, XLSX, notes, deliverable.
- `ADDP_MARKET_RESEARCH_AND_SOURCES.md` — nguồn thị trường/pháp lý.
- `ADDP_VIETNAM_MARKET_RESEARCH.md`, `ADDP_REGULATORY_RESEARCH.md`, `ADDP_MARKET_SIZING_MODEL.md` — bản tách chuyên sâu.
