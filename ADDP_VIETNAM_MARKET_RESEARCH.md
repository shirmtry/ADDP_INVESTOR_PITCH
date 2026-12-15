# ADDP — NGHIÊN CỨU THỊ TRƯỜNG VIỆT NAM

**Ngày cắt dữ liệu:** 15/12/2026 · **Ngày truy cập nguồn:** 15/12/2026 · **Tài liệu mật**
**Mục đích:** xác định vấn đề kinh tế, phân khúc khách hàng, thị trường đầu tiên (beachhead) và các giả định thị trường cho hồ sơ gọi vốn ADDP.
**Nguyên tắc:** số liệu ngoài có nguồn và ngày; số liệu nội bộ là **ASSUMPTION**, không phải kết quả đo. Không dùng quy mô thị trường drone toàn cầu làm TAM Việt Nam.

---

## 1. BỐI CẢNH VĨ MÔ

| Chỉ tiêu | Giá trị | Kỳ | Nguồn |
|---|---:|---|---|
| GDP Việt Nam | ~514,7 tỷ USD | 2025 | World Bank (GDP current US$, truy cập 15/12/2026) |
| Tăng trưởng GDP | 8,0% | 2025 | World Bank Vietnam Overview (2026) |
| GDP/người | ~5.066 USD | 2025 | World Bank Vietnam Overview (2026) |
| Kinh tế số (GMV) | 39 tỷ USD, +17% | 2025 | e-Conomy SEA 2025 (Google/Temasek/Bain, 25/11/2025) |
| TMĐT (GMV) | 25 tỷ USD, +17% | 2025 | e-Conomy SEA 2025 |
| Vận tải & giao đồ ăn (GMV) | 5 tỷ USD, +20% | 2025 | e-Conomy SEA 2025 |
| Chi phí logistics / GDP | ~16% | 2026 | Vietnam Investment Review (28/08/2026) |
| Số doanh nghiệp logistics | ~34.000 | 2026 | Vietnam Investment Review (28/08/2026) |
| Khu công nghiệp đã thành lập | 478 (146.000 ha; 324 đang vận hành; 4,15 triệu lao động) | cuối 2025 | Cục Đầu tư nước ngoài – Bộ Tài chính (via.gov.vn, 30/09/2026) |
| Khách quốc tế | ~21,2 triệu lượt, +20,4% | 2025 | Cục Du lịch Quốc gia / Tổng cục Thống kê (08/12/2026) |
| Bệnh viện tư | ~400 | 2025 | Commonwealth Fund (hồ sơ quốc gia 2026; truy cập 15/12/2026) |

**Đọc nhanh:** Việt Nam có quy mô kinh tế và tầng lớp trung lưu đủ lớn; thương mại điện tử và giao đồ ăn đã ở quy mô hàng chục tỷ USD; logistics vẫn chiếm ~16% GDP — cao hơn nhiều nền kinh tế phát triển. Đây là điều kiện để một lớp phần mềm tối ưu last-mile có chỗ đứng, nhưng **không** đồng nghĩa giao hàng drone đã được phép đại trà.

---

## 2. VẤN ĐỀ KINH TẾ CỦA LAST-MILE

### 2.1 Nỗi đau theo phân khúc

| Phân khúc | Nỗi đau chính | Ai trả tiền | Mức độ lặp lại |
|---|---|---|---|
| **Khu công nghiệp** | Chứng từ, linh kiện khẩn, mẫu kiểm nghiệm, hàng nội khu; thời gian chờ xe/tắc nghẽn; nhiều nhà máy, ít tuyến dùng chung | Ban quản lý KCN, chủ đầu tư hạ tầng, doanh nghiệp nội khu | Cao, theo ca sản xuất |
| **Khu nghỉ dưỡng** | Giao đồ ăn/đồ uống, vật tư, hành lý, thuốc men trong khuôn viên rộng; trải nghiệm khách cao cấp | Chủ resort, ban quản lý | Trung bình, theo mùa |
| **Campus & y tế** | Mẫu xét nghiệm, thuốc, chứng từ giữa các tòa nhà; cần thời gian ngắn, truy vết | Bệnh viện, trường, chủ campus | Trung bình-cao |
| **F&B đô thị** | Giao nóng, thời gian 30–45 phút, chi phí tài xế, kẹt xe | Nền tảng/merchant | Rất cao nhưng pháp lý khó |

### 2.2 Vì sao vấn đề không chỉ là "thiếu drone"

Một chuyến giao tự hành cần: đơn hàng → điểm gửi → điều phối → gán drone → xác minh lấy hàng → bay → xác minh giao → hoàn tất → giám sát/ngoại lệ. Các mảnh này thường nằm ở hệ thống khác nhau:

- Đơn hàng ở POS/ERP/thương mại điện tử.
- Điều phối ở spreadsheet hoặc phần mềm vận tải đường bộ.
- Đội bay ở nhà cung cấp drone, giao diện riêng.
- Xác minh giao hàng ở giấy tờ/ảnh/chữ ký, dễ tranh chấp.
- Ngoại lệ (thời tiết, pin, đổi tuyến, đơn lớn) không có người chịu trách nhiệm.

**Hệ quả:** chi phí tích hợp cao, khó mở rộng quá 1–2 điểm, không có dữ liệu để tối ưu, không đáp ứng được yêu cầu tuân thủ/audit.

---

## 3. LỰA CHỌN THỊ TRƯỜNG ĐẦU TIÊN (BEACHHEAD)

### 3.1 Ma trận ưu tiên (1–5; 5 = thuận lợi nhất)

| Phân khúc | Đau | Tần suất | Kiểm soát mặt bằng | Pháp lý | Sẵn sàng chi trả | Chu kỳ bán | Tích hợp | Khả thi pilot | Mở rộng | Tổng |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| **Khu công nghiệp** | 4 | 5 | 5 | 4 | 4 | 3 | 4 | 4 | 5 | **38** |
| Khu nghỉ dưỡng | 3 | 3 | 5 | 4 | 5 | 4 | 4 | 5 | 3 | **36** |
| Campus & y tế | 4 | 3 | 5 | 4 | 4 | 3 | 3 | 4 | 4 | **34** |
| Logistics | 4 | 4 | 3 | 3 | 3 | 2 | 2 | 2 | 5 | **30** |
| F&B đô thị | 5 | 5 | 2 | 1 | 2 | 3 | 2 | 1 | 5 | **26** |

*Đánh giá định tính nội bộ — **ASSUMPTION**, chưa phỏng vấn khách hàng.*

### 3.2 Chọn: Khu công nghiệp là thị trường đầu tiên

**Lý do có bằng chứng:**
- 478 KCN đã thành lập, 324 đang vận hành, 4,15 triệu lao động trực tiếp (cuối 2025 — **VERIFIED**).
- Một chủ thể ký hợp đồng (ban quản lý/chủ đầu tư hạ tầng) thay vì hàng trăm khách lẻ.
- Khuôn viên tương đối kiểm soát, có thể bố trí điểm cất/hạ cánh, giảm rủi ro dân sự.
- Nhu cầu nội khu ngắn, lặp lại, ít phụ thuộc thời tiết hơn giao đồ ăn đô thị.

**Điều chưa có bằng chứng:**
- Nhu cầu thực tế và willingness-to-pay của từng KCN (**ASSUMPTION**).
- Mức độ sẵn sàng cho drone bay trong khuôn viên (**ASSUMPTION**).
- Thời gian/chi phí xin phép cho từng KCN (**DATA GAP**).

### 3.3 Hai thị trường kế cận

| Thị trường | Vì sao | Điều kiện vào |
|---|---|---|
| **Khu nghỉ dưỡng & tổ hợp du lịch** | 21,2 triệu lượt khách quốc tế 2025; mặt bằng riêng; biên dịch vụ cao; trải nghiệm khác biệt | Một resort group; tuyến nội khu; phê duyệt bay |
| **Campus tư nhân & y tế** | ~400 bệnh viện tư; nhu cầu mẫu/thuốc/chứng từ; giá trị cao | Đối tác y tế; quy trình an toàn; phê duyệt |

### 3.4 Vì sao không bắt đầu bằng giao đồ ăn đô thị

- Cần BVLOS đô thị thường xuyên, phối hợp không lưu phức tạp; chưa có bằng chứng được phép quy mô lớn (**DATA GAP**).
- Môi trường công cộng đông người, rủi ro an toàn và tranh chấp cao.
- Biên giao đồ ăn thấp, khách nhạy giá; cạnh tranh trực tiếp với nền tảng tài xế lớn.

---

## 4. HÀNH VI MUA & NGÂN SÁCH

| Câu hỏi | Trả lời hiện có | Trạng thái |
|---|---|---|
| Ai ký hợp đồng? | Ban quản lý KCN/chủ đầu tư hạ tầng; resort group; bệnh viện/campus | **ASSUMPTION**, cần xác nhận |
| Ngân sách từ đâu? | Chi phí vận hành/logistics nội khu; ngân sách trải nghiệm khách; ngân sách vận chuyển mẫu | **ASSUMPTION** |
| Giá trị một điểm/năm? | 585 triệu VND (~22.500 USD) theo mô hình: 35 triệu/tháng + 20.000 VND/chuyến × 25 chuyến/ngày × 330 ngày | **ASSUMPTION** — chưa khảo sát |
| Chu kỳ bán? | 6–9 tháng cho enterprise, gồm pilot và tích hợp | **ASSUMPTION** |
| Yếu tố quyết định? | An toàn, pháp lý, uptime, chi phí/chuyến, tích hợp, báo cáo | **ASSUMPTION** |

**Kết luận:** có một giả thuyết người mua rõ ràng, nhưng **chưa có bằng chứng willingness-to-pay**. Vòng vốn này phải trả cho việc phỏng vấn ≥10 khách hàng và chạy ≥1 pilot trả phí.

---

## 5. ĐỐI THỦ & SẢN PHẨM THAY THẾ

| Nhóm | Ví dụ | Điểm mạnh | Khoảng trống ADDP nhắm vào |
|---|---|---|---|
| Nhà sản xuất/vận hành tích hợp dọc | Zipline, Wing, Meituan Drone | Drone + phần mềm + giấy phép tại thị trường bản địa | Không trung lập; khó dùng nhiều hãng drone; chưa Việt hóa |
| Nền tảng giao hàng | Grab, ShopeeFood, Viettel Post, Vietnam Post | Nhu cầu, mạng lưới, thương hiệu | Chưa có lớp điều phối drone đa hãng |
| UTM/airspace software | AirMap/ANRA/Unifly (quốc tế) | Quản lý không lưu | Không tích hợp order → merchant → xác minh giao hàng |
| In-house/3PL | Tự làm hoặc thuê 3PL | Kiểm soát | Chi phí cao, khó mở rộng, thiếu chuẩn |

**Không kết luận đối thủ yếu hơn.** ADDP khác ở vị trí: lớp phần mềm trung lập, tích hợp nhiều drone, có xác minh giao hàng và HITL.

---

## 6. HÀM Ý CHO ADDP

1. **Bán phần mềm + triển khai**, không bán drone; giảm vốn và rủi ro phần cứng.
2. **Beachhead KCN** vì có chủ thể, mật độ, kiểm soát; resort/y tế là hai làn mở rộng.
3. **Pilot có phép** với đối tác vận hành; không tuyên bố toàn quốc.
4. **Đo 5 chỉ số** trong pilot: uptime, thời gian xử lý ngoại lệ, chi phí/chuyến, tỷ lệ giao đúng hẹn, NPS/ willingness-to-pay.
5. **TAM phần mềm** tính bottom-up từ số điểm × ACV; không dùng thị trường drone toàn cầu.

---

## 7. GIỚI HẠN & KHOẢNG TRỐNG DỮ LIỆU

| Nội dung | Trạng thái |
|---|---|
| Nhu cầu & willingness-to-pay của KCN/resort/campus | **DATA GAP** — chưa phỏng vấn |
| Số điểm đủ điều kiện (35% KCN; 300 resort; 500 campus/y tế) | **ASSUMPTION** |
| Giá bán, tần suất, CAC, chi phí hỗ trợ | **ASSUMPTION / FOUNDER INPUT** |
| Thời gian & hồ sơ cấp phép từng địa điểm | **DATA GAP** — cần tư vấn pháp lý |
| Bảo hiểm UAV, dữ liệu cá nhân, tần số | **DATA GAP** — chưa rà soát |
| Quy mô thị trường drone logistics VN từ báo cáo thương mại | Chỉ tham khảo; không dùng làm TAM chính |
| Khách hàng, doanh thu, LOI, giờ bay của ADDP | **KHÔNG CÓ** |

---

## 8. DANH MỤC NGUỒN CHÍNH

1. World Bank — Vietnam Overview (GDP growth 8%, GDP/người 5.066 USD, 2025). https://www.worldbank.org/en/country/vietnam/overview
2. World Bank Data — GDP current US$ (Vietnam). https://data.worldbank.org/indicator/NY.GDP.MKTP.CD?locations=VN
3. Google, Temasek, Bain — e-Conomy SEA 2025, Vietnam report (25/11/2025). https://services.google.com/fh/files/misc/vietnam_e_conomy_sea_2025_report.pdf
4. Vietnam Investment Review — “Vietnam logistics costs account for 16 per cent of GDP” (28/08/2026). https://vir.com.vn/vietnam-logistics-costs-account-for-16-per-cent-of-gdp-159581.html
5. Cục Đầu tư nước ngoài – Bộ Tài chính — “Xu hướng phát triển các khu công nghiệp trong giai đoạn mới” (30/09/2026; số liệu cuối 2025). https://via.gov.vn/tin-tuc/t24832/xu-huong-phat-trien-cac-khu-cong-nghiep-trong-giai-doan-moi
6. Cục Du lịch Quốc gia — “Vietnam’s tourism sets a new record” (08/12/2026; số liệu 2025). https://vietnamtourism.gov.vn/en/post/21493
7. Báo Chính phủ — “Foreign arrivals soar to record high in 2025” (06/01/2026). https://en.baochinhphu.vn/foreign-arrivals-soar-to-record-high-in-2025-111260106100233228.htm
8. Commonwealth Fund — Vietnam country profile (hồ sơ 2026; truy cập 15/12/2026; ~400 bệnh viện tư). https://www.commonwealthfund.org/international-health-policy-center/countries/vietnam
9. Bộ Khoa học và Công nghệ — “Vietnam’s first cross-sea UAV delivery route inaugurated” (15/02/2026). https://english.mst.gov.vn/vietnams-first-cross-sea-uav-delivery-route-inaugurated-197260219195609345.htm
10. Nghị định 288/2025/NĐ-CP (Công báo 18/11/2025; hiệu lực 05/11/2025). https://congbaocdn.chinhphu.vn/CongBaoCP/VanBan/2025/11/46557/59692-1-20251589-1590288-2025-nd-cp.pdf
11. Vietnam Law Magazine — “Management of unmanned aircraft and other flying vehicles to be tightened” (21/11/2025). https://vietnamlawmagazine.vn/management-of-unmanned-aircraft-and-other-flying-vehicles-to-be-tightened-75932.html
12. Thông tư 78/2026/TT-BCA (qua Thư viện Pháp luật, 23/06/2026). https://thuvienphapluat.vn/chinh-sach-phap-luat-moi/vn/ho-tro-phap-luat/chinh-sach-moi/115551/drone-flycam-tren-toan-quoc-phai-gan-ma-dinh-danh-tuong-tu-bien-so-xe-va-thiet-bi-quan-ly-bay-tu-20-7-2026
13. Vietnam News (VNA) — “Việt Nam positioned to tap hundreds-billion-dollar UAV industry” (28/11/2025). https://vietnamnews.vn/economy/1730600/viet-nam-positioned-to-tap-hundreds-billion-dollar-uav-industry.html
14. VnExpress International — “Vietnam’s drone economy could reach $10B by 2035: experts” (31/10/2026). https://e.vnexpress.net/news/tech/vietnam-s-drone-economy-could-reach-10b-by-2035-experts-5139060.html
15. ADDP repo — `docs/NATIVE_REGRESSION_REPORT.md`, `docs/RELEASE_ACCEPTANCE.md`, `docs/ARCHITECTURE.md` (14/12/2026).

*Mọi URL truy cập ngày 15/12/2026. Số liệu ngoài chưa được kiểm toán độc lập lại từ dữ liệu gốc của bên thứ ba.*
