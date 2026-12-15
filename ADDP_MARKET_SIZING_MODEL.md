# ADDP — MÔ HÌNH ĐỊNH LƯỢNG THỊ TRƯỜNG (TAM / SAM / SOM)

**Ngày:** 15/12/2026 · **Tài liệu mật** · **Đơn vị:** VND; USD quy đổi theo tỷ giá kế hoạch 26.000 VND/USD (**ASSUMPTION**)
**Mục đích:** giải thích cách tính TAM/SAM/SOM để nhà đầu tư kiểm tra, không che giấu giả định.
**Cảnh báo:** đây là **mô hình phần mềm điều phối**, không phải quy mô thị trường drone toàn cầu và không phải doanh thu thực tế của ADDP.

---

## 1. ĐỊNH NGHĨA

| Khái niệm | Định nghĩa trong mô hình |
|---|---|
| **ACV** | Doanh thu phần mềm/nền tảng mỗi điểm triển khai mỗi năm |
| **TAM** | Tổng doanh thu phần mềm tiềm năng nếu mọi điểm ưu tiên trên toàn Việt Nam dùng ADDP |
| **SAM** | TAM của các điểm ADDP có thể tiếp cận trong 3 năm (KCN đủ điều kiện, resort trọng điểm, campus/y tế ưu tiên) |
| **SOM** | ARR phần mềm cuối năm 3 của ADDP trong kịch bản cơ sở (25 điểm); dải tham chiếu 13/25/40 điểm = 7,6/14,6/23,4 tỷ ARR. SOM không phải trần thị trường và không phải doanh thu ghi nhận trong năm. |

**Không dùng** GMV hàng hóa, giá trị drone, hay thị trường UAV toàn cầu làm TAM. Chỉ tính **doanh thu phần mềm/điểm**.

---

## 2. CÔNG THỨC ACV

```
SUB_Y = 35.000.000 VND/tháng × 12 = 420.000.000 VND/năm
USE_Y = 20.000 VND/chuyến × 25 chuyến/ngày × 330 ngày = 165.000.000 VND/năm
ACV   = SUB_Y + USE_Y = 585.000.000 VND/điểm/năm
ACV USD ≈ 585.000.000 / 26.000 ≈ 22.500 USD/điểm/năm
```

| Thành phần | Giá trị | Đơn vị | Nhãn | Ghi chú |
|---|---:|---|---|---|
| Phí nền tảng | 35.000.000 | VND/tháng/điểm | ASSUMPTION | Giá đề xuất; chưa khảo sát |
| Số tháng | 12 | tháng | VERIFIED | Quy ước |
| Phí mỗi chuyến | 20.000 | VND/chuyến | ASSUMPTION | Giá đề xuất |
| Số chuyến/ngày | 25 | chuyến/ngày/điểm | ASSUMPTION | Mức sử dụng giả định |
| Số ngày hoạt động | 330 | ngày/năm | ASSUMPTION | Trừ lễ/bảo trì/thời tiết |
| **ACV** | **585.000.000** | **VND/điểm/năm** | **ASSUMPTION** | **~22.500 USD** |

---

## 3. TAM / SAM / SOM

### 3.1 Số điểm

| Phân khúc | Điểm TAM | Điểm SAM 3 năm | Cơ sở |
|---|---:|---:|---|
| Khu công nghiệp & cụm công nghiệp | 277 | 167 | 478 KCN × 35% = 167; ~1.100 cụm CN × 10% = 110 |
| Khu nghỉ dưỡng & tổ hợp du lịch | 300 | 150 | 21,2 triệu lượt khách quốc tế 2025; số cơ sở là giả định |
| Campus tư nhân & y tế | 500 | 183 | ~400 bệnh viện tư + campus lớn; giả định |
| Trung tâm giao nhận đô thị | 1.500 | 0 | Giai đoạn sau; chưa vào SAM 3 năm do rào cản pháp lý |
| **Tổng** | **2.577** | **500** | |

### 3.2 Giá trị

| Chỉ tiêu | Công thức | VND/năm | USD/năm (26.000) |
|---|---|---:|---:|
| **TAM** | 2.577 × 585.000.000 | **1.507.545.000.000** | **~58,0 triệu USD** |
| **SAM** | 500 × 585.000.000 | **292.500.000.000** | **~11,2 triệu USD** |
| **SOM cuối 2029 (cơ sở)** | 25 × 585.000.000 | **14.625.000.000** | **~0,56 triệu USD ARR** |
| SOM / SAM | 25 / 500 | 5,0% | — |

**Lưu ý quan trọng — SOM là ARR cuối kỳ, không phải doanh thu ghi nhận:** SOM = số điểm cuối 2029 × ACV. Doanh thu ghi nhận trong năm = số điểm trung bình × ACV + số điểm mới × phí triển khai một lần (180 triệu VND/điểm). Vì điểm mới vào giữa năm, doanh thu ghi nhận luôn thấp hơn ARR cuối kỳ.

### 3.3 Cầu nối SOM → doanh thu ghi nhận 2029 (ba kịch bản)

| Chỉ tiêu | Thận trọng | Cơ sở | Tích cực |
|---|---:|---:|---:|
| Điểm cuối 2029 | 13 | 25 | 40 |
| Điểm trung bình 2029 | 9,5 | 17,5 | 27,5 |
| Điểm mới 2029 | 7 | 15 | 25 |
| **ARR cuối kỳ (SOM)** | **7,605 tỷ** | **14,625 tỷ** | **23,400 tỷ** |
| Doanh thu định kỳ 2029 | 5,558 tỷ | 10,238 tỷ | 16,088 tỷ |
| Doanh thu triển khai 2029 | 1,260 tỷ | 2,700 tỷ | 4,500 tỷ |
| **Tổng doanh thu ghi nhận 2029** | **6,818 tỷ** | **12,938 tỷ** | **20,588 tỷ** |
| Chênh lệch ARR cuối kỳ − doanh thu ghi nhận | 0,788 tỷ | 1,688 tỷ | 2,813 tỷ |
| SOM / SAM | 2,6% | 5,0% | 8,0% |

**Giải thích câu hỏi “vì sao doanh thu upside 20,6 tỷ lại cao hơn SOM 14,6 tỷ?”** Vì SOM 14,6 tỷ là **kịch bản cơ sở 25 điểm**, không phải trần thị trường. Kịch bản tích cực có 40 điểm cuối kỳ, ARR cuối kỳ 23,4 tỷ; doanh thu ghi nhận 20,6 tỷ. Doanh thu upside 20,6 tỷ > SOM cơ sở 14,6 tỷ nhưng vẫn < ARR cuối kỳ của chính kịch bản upside (23,4 tỷ). Mô hình nhất quán khi đọc đúng định nghĩa ARR và doanh thu ghi nhận.

Nguồn công thức: `ADDP_FINANCIAL_ASSUMPTIONS.xlsx`, trang `Cau_noi_SOM` và `Kiem_tra`.

---

## 4. KIỂM TRA TOP-DOWN

| Chỉ tiêu | Giá trị | Ghi chú |
|---|---:|---|
| GMV TMĐT Việt Nam 2025 | 25 tỷ USD | e-Conomy SEA 2025 |
| GMV vận tải & giao đồ ăn 2025 | 5 tỷ USD | e-Conomy SEA 2025 |
| Tổng GMV logistics số | 30 tỷ USD | Cộng |
| TAM phần mềm | 58,0 triệu USD | Mô hình bottom-up |
| TAM / GMV | **0,19%** | Hợp lý cho một lớp phần mềm điều phối |

Nếu TAM vượt ~1% GMV, cần xem lại giả định ACV/số điểm. 0,19% là mức thận trọng.

---

## 5. ĐỘ NHẠY

| Kịch bản | Thay đổi | TAM | SOM ARR 2029 | Biên gộp | Hoàn vốn CAC |
|---|---|---:|---:|---:|---:|
| Cơ sở | — | 1.507,5 tỷ | 14,6 tỷ | 69,6% định kỳ; 68,5–68,9% gồm triển khai | 11,2 tháng |
| KCN đủ điều kiện 35% → 50% | +72 điểm TAM | +42 tỷ | — (không đổi; phụ thuộc phân bổ điểm) | ~69,6% | ~11,2 tháng |
| ACV giảm 20% | 468 triệu/điểm | ~1.206 tỷ | ~11,7 tỷ | ~62% | ~15,7 tháng |
| Tần suất −40% | 15 chuyến/ngày; ACV 519 triệu | ~1.337 tỷ | ~13,0 tỷ | ~65,7% | ~13,4 tháng |
| SOM 40 điểm (upside) | 40 × 585 triệu | 1.507,5 tỷ | 23,4 tỷ ARR; doanh thu ghi nhận 20,6 tỷ | ~69,6% | ~11,2 tháng |

*Các con số độ nhạy được tính lại từ công thức; xem `ADDP_FINANCIAL_ASSUMPTIONS.xlsx` trang `Unit_Economics`, `Thi_truong`, `Cau_noi_SOM` và `Kiem_tra`. Lưu ý: 23,4 tỷ là ARR cuối kỳ của kịch bản 40 điểm; doanh thu ghi nhận 2029 là 20,6 tỷ vì điểm mới vào giữa năm.*

---

## 6. KỊCH BẢN MỞ RỘNG (KHÔNG NẰM TRONG BASE)

Nếu sau 2029 các hub đô thị được phép một phần và ADDP mở rộng:

| Kịch bản | Điểm thêm | TAM thêm | TAM mở rộng |
|---|---:|---:|---:|
| Hub đô thị được phép 10% | 150 | 87,75 tỷ | 1.595,3 tỷ (~61,4 triệu USD) |
| Hub đô thị được phép 30% | 450 | 263,25 tỷ | 1.770,8 tỷ (~68,1 triệu USD) |
| Toàn bộ 1.500 hub | 1.500 | 877,5 tỷ | 2.385,0 tỷ (~91,7 triệu USD) |

**Không dùng kịch bản mở rộng này trong định giá/base case.** Đây là upside cần điều kiện pháp lý và vận hành.

---

## 7. ĐỘ TIN CẬY & NGƯỜI XÁC THỰC

| Nhóm dữ liệu | Độ tin cậy | Người xác thực | Cách nâng |
|---|---|---|---|
| GMV, số KCN, khách du lịch, bệnh viện tư | Cao | Nguồn ngoài | Kiểm toán lại nguồn gốc |
| Số điểm TAM/SAM (35%, 300, 500) | Thấp | Founder / đối tác KCN | Khảo sát hiện trường |
| ACV 585 triệu, 25 chuyến/ngày | Thấp | Founder + Sales/Ops | Phỏng vấn ≥10 khách; pilot |
| Giá 35 triệu/tháng + 20.000/chuyến | Thấp | Founder + Sales | Thử nghiệm báo giá |
| CAC 380 triệu, hoàn vốn 11,2 tháng | Thấp | Founder + Sales | Đo trong pilot |
| Opex 4,8/6,6/9,2 tỷ | Trung bình | Founder/Finance | Dựng đội thực tế |

---

## 8. KẾT LUẬN

- TAM phần mềm **~58 triệu USD/năm** là con số **thận trọng**, chỉ tính 2.577 điểm ưu tiên.
- SAM **~11,2 triệu USD/năm** trong 3 năm; SOM cơ sở **~0,56 triệu USD ARR** (25 điểm).
- Mô hình có thể mở rộng lên **~92 triệu USD TAM** nếu hub đô thị được phép, nhưng **không tính vào base**.
- Đây là mô hình để **kiểm tra logic**, không phải cam kết thị trường. Mọi thay đổi giá/tần suất/số điểm phải cập nhật đồng bộ deck và XLSX.

*Nguồn ngoài: e-Conomy SEA 2025; Cục Đầu tư nước ngoài – Bộ Tài chính (478 KCN, 2025); Cục Du lịch Quốc gia (21,2 triệu khách, 2025); Commonwealth Fund (~400 bệnh viện tư, 2025).*
