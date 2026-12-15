# ADDP — 25 CÂU HỎI THƯỜNG GẶP CỦA NHÀ ĐẦU TƯ & CÂU TRẢ LỜI DỰA TRÊN BẰNG CHỨNG

**Tài liệu:** `ADDP_INVESTOR_QA_VI.md` · Ngày 15/12/2026 · Tài liệu mật · **V1.1**
**Nguyên tắc trả lời:** chỉ khẳng định điều có bằng chứng; nói rõ nhãn **VERIFIED DATA** (dữ liệu ngoài có nguồn), **ASSUMPTION** (giả định kế hoạch), **FOUNDER INPUT REQUIRED** (cần nhà sáng lập xác nhận), **CHƯA XÁC MINH**. Không suy diễn quá bằng chứng.

> **V1.1:** đã sửa SOM/ARR (Q10), tách 12 tỷ khỏi ask (Q18), làm rõ biên gộp định kỳ vs gồm triển khai (Q12), bỏ 81% và thay bằng 83% đã học về AI (slide 4; Q10). Trạng thái: `READY_FOR_INTERNAL_REVIEW`.

---

### 1. ADDP là gì? Có phải công ty drone không?
**Trả lời:** ADDP là nền tảng phần mềm điều phối giao nhận bằng drone tự hành: kết nối đơn hàng, điểm gửi, điều phối, đội bay, xác minh QR, giám sát con người (HITL) và vận hành. ADDP **không sản xuất drone** và **không sở hữu đội bay**; mô hình asset-light, drone và vận hành bay do đối tác có giấy phép đảm nhiệm.
**Bằng chứng:** `docs/ARCHITECTURE.md` — 9 dịch vụ backend (Order, Restaurant, Dispatch, Drone Fleet, Verification, HITL, Agent, Simulation Adapter, Inference tùy chọn). Không có mã nguồn sản xuất drone trong repo.

### 2. ADDP đã có khách hàng, doanh thu, hợp đồng hay pilot chưa?
**Trả lời:** Chưa. Hiện có **0 khách hàng trả phí, 0 doanh thu, 0 LOI, 0 hợp đồng, 0 giờ bay thương mại** và chưa ký đối tác vận hành nào. Đây là doanh nghiệp giai đoạn kiểm chứng công nghệ, tiền thương mại (technology-validation / pre-commercial).
**Bằng chứng:** `docs/MASTER_AUDIT.md`, `docs/RELEASE_ACCEPTANCE.md`; không có tài liệu thương mại nào trong repo. Trạng thái phát hành: **BLOCKED**.

### 3. Vì sao cần một nền tảng riêng thay vì để nhà cung cấp drone tự làm phần mềm?
**Trả lời:** Nhà cung cấp drone thường khóa khách vào thiết bị của họ. ADDP trung lập (hardware-agnostic), tập trung vào quy trình đơn hàng → điều phối → xác minh → hoàn tất → giám sát, phù hợp khi một doanh nghiệp hoặc khu công nghiệp dùng nhiều loại drone/đối tác bay. Đây là luận điểm định vị, **chưa được khách hàng xác nhận qua phỏng vấn** (ASSUMPTION).
**Bằng chứng:** kiến trúc tách biệt dịch vụ, API gateway Kong, SDK Python/TypeScript, OpenAPI/Postman — cho phép tích hợp đa hệ thống.

### 4. ADDP đã kiểm chứng được gì thực sự?
**Trả lời:** Kiểm chứng **mức phần mềm**: 270/270 test đạt (206 tích hợp, 64 đơn vị, 0 lỗi, 0 bỏ qua), coverage 94,10% (2.202/2.340 câu lệnh), 9/9 cổng dịch vụ ≥90%, runtime import provenance verified, chạy ngày 14/12/2026 trong 117,09 giây.
**Chưa xác minh:** Docker receiving-host acceptance, staging, đánh giá bảo mật độc lập, bay vật lý (ROS 2/PX4/SITL), hiệu năng target-scale.
**Bằng chứng:** `docs/NATIVE_REGRESSION_REPORT.md`; `docs/RELEASE_ACCEPTANCE.md`.

### 5. 270 test có đủ để nói sản phẩm sẵn sàng sản xuất không?
**Trả lời:** Không. Chúng tôi không nói vậy. Báo cáo ghi rõ: Docker acceptance `NOT VERIFIED`, staging chưa xác minh, đánh giá bảo mật độc lập còn thiếu, branch coverage tắt, Redis Cluster mới kiểm thử một nút. Trạng thái phát hành là **BLOCKED** — đúng như `docs/RELEASE_ACCEPTANCE.md` ngày 14/12/2026.
**Bằng chứng:** `docs/DOCKER_ACCEPTANCE_GATE.md` (Docker CLI `NOT_AVAILABLE`), `docs/SECURITY_AUDIT.md`.

### 6. Có bằng chứng nào về bay thật hoặc drone vật lý không?
**Trả lời:** Không. Có adapter ROS 2/PX4/Gazebo và kịch bản SITL trong `edge/`, nhưng chưa có bằng chứng lab, giờ bay, log telemetry hay ảnh/video bay thật. Đây là mục chưa xác minh (E1).
**Bằng chứng:** `docs/FEATURE_MATRIX.md` — E1 `NOT_VERIFIABLE`, "No ROS/SITL lab evidence"; `docs/NATIVE_REGRESSION_REPORT.md`.

### 7. Pháp lý Việt Nam có cho phép giao hàng bằng drone không?
**Trả lời:** Có khuôn khổ, nhưng **có điều kiện**: Nghị định 288/2025/NĐ-CP hiệu lực 05/11/2025 yêu cầu đăng ký phương tiện, tiêu chuẩn kỹ thuật do Bộ Quốc phòng ban hành/công nhận, người lái ≥18 tuổi và **giấy phép bay cho từng hoạt động**. Thông tư 146/2025/TT-BQP hướng dẫn; Thông tư 78/2026/TT-BCA cấp mã định danh UAV từ 20/7/2026. ADDP **chưa có giấy phép nào** và không tuyên bố được phép giao hàng toàn quốc.
**Bằng chứng:** Công báo Nghị định 288/2025/NĐ-CP; Thông tư 78/2026/TT-BCA; CAAV 14/08/2026; tiền lệ Vietnam Post (giấy phép 805/TC-QC, 19/01/2026).

### 8. Vậy BVLOS trong đô thị thì sao?
**Trả lời:** Chưa có bằng chứng pháp lý cho phép giao hàng BVLOS đô thị thường xuyên quy mô lớn. Vì vậy chiến lược của ADDP là **không bắt đầu ở đô thị**: chỉ triển khai tại khu vực đóng/được cấp phép (khu công nghiệp, resort, campus) cùng đối tác vận hành có giấy phép, xin phép theo từng địa điểm và từng hoạt động. Đây là **DATA GAP** cần theo dõi.
**Bằng chứng:** Nghị định 288/2025/NĐ-CP (điều kiện với BVLOS/tuyến lập trình); các nguồn pháp lý hiện có không nêu cơ chế cấp phép đô thị thường xuyên.

### 9. Vì sao chọn khu công nghiệp làm thị trường đầu tiên?
**Trả lời:** Việt Nam có 478 KCN đã thành lập, 324 đang vận hành, 4,15 triệu lao động trực tiếp (cuối 2025 — VERIFIED). KCN có môi trường có kiểm soát, một chủ thể ký hợp đồng (ban quản lý/chủ đầu tư hạ tầng), nhu cầu giao nhận nội khu ngắn và lặp lại. Tuy nhiên nhu cầu cụ thể và mức sẵn sàng chi trả là **ASSUMPTION** — chúng tôi sẽ phỏng vấn 10 khách hàng trong 0–6 tháng.
**Bằng chứng:** FaIA/Bộ Tài chính 2025; ma trận ưu tiên phân khúc (slide 8) là đánh giá định tính nội bộ.

### 10. TAM/SAM/SOM có bị phóng đại không?
**Trả lời:** Chúng tôi xây bottom-up và ghi rõ mọi giả định: TAM 1.507 tỷ VND/năm (~58 triệu USD) = 2.577 điểm × ACV 585 triệu VND; SAM 292,5 tỷ (~11,2 triệu USD) = 500 điểm; SOM cơ sở 14,6 tỷ ARR = 25 điểm cuối 2029 (~5% SAM). Dải 13/25/40 điểm tương ứng 7,6/14,6/23,4 tỷ ARR. **SOM là ARR cuối kỳ, không phải doanh thu ghi nhận 2029**: doanh thu ghi nhận cơ sở là 12,9 tỷ (17,5 điểm trung bình × 585 + 15 điểm mới × 180). Vì vậy doanh thu upside 20,6 tỷ có thể cao hơn SOM cơ sở 14,6 tỷ — SOM cơ sở là kịch bản 25 điểm, không phải trần — nhưng vẫn thấp hơn ARR cuối kỳ của kịch bản upside 23,4 tỷ. Kiểm tra top-down: TAM ≈ 0,19% GMV logistics số 30 tỷ USD năm 2025 — mức hợp lý. Số điểm, tỷ lệ đủ điều kiện 35% và ACV là **ASSUMPTION**, không phải dữ liệu đo.
**Bằng chứng:** e-Conomy SEA 2025; FaIA 478 KCN; Cục Du lịch 21,2 triệu khách (cần xác nhận thủ công); Commonwealth Fund ~400 bệnh viện tư; `ADDP_FINANCIAL_ASSUMPTIONS.xlsx` trang `Thi_truong`, `Cau_noi_SOM`, `Kiem_tra`.

### 11. 585 triệu VND mỗi điểm mỗi năm lấy từ đâu? Khách có trả không?
**Trả lời:** Đây là **giá đề xuất**: phí nền tảng 35 triệu VND/tháng (420 triệu/năm) + phí phần mềm 20.000 VND/chuyến × 25 chuyến/ngày × 330 ngày (165 triệu/năm) = 585 triệu VND (~22.500 USD). **Chưa có khách hàng nào xác nhận**. Bước tiếp theo là khảo sát willingness-to-pay; nếu giá giảm 20%, biên gộp còn ~62% và hoàn vốn CAC ~15,7 tháng.
**Bằng chứng:** `ADDP_FINANCIAL_ASSUMPTIONS.xlsx` (Gia_dinh, Unit_Economics) — nhãn ASSUMPTION, độ tin cậy thấp.

### 12. Unit economics 69,6% biên gộp có tin được không?
**Trả lời:** Đó là biên gộp **định kỳ/điểm** của mô hình phần mềm thuần với chi phí phục vụ 178 triệu VND/điểm/năm (cloud 45 triệu, hỗ trợ 0,15 FTE 108 triệu, API 25 triệu): lợi nhuận đóng góp 407 triệu, biên 69,6%. Khi gồm phí triển khai một lần, biên gộp gộp ~68,5–68,9%. Nếu tần suất chỉ 15 chuyến/ngày, ACV còn 519 triệu, biên còn 65,7%. Chúng tôi không có dữ liệu thực tế; chi phí drone/pin/bảo hiểm/vận hành bay thuộc đối tác, không nằm trong COGS của ADDP.
**Bằng chứng:** `Unit_Economics`; giả định độ tin cậy thấp/trung bình.

### 13. CAC 380 triệu và hoàn vốn 11,2 tháng có hợp lý không?
**Trả lời:** Là **ASSUMPTION** cho bán hàng doanh nghiệp (chu kỳ 6–9 tháng, pilot, triển khai). Hoàn vốn = 380 / (407/12) ≈ 11,2 tháng. Biến nhạy nhất là giá bán và tần suất sử dụng; nếu giá −20% thì hoàn vốn 15,7 tháng; nếu tần suất −40% thì 13,4 tháng. Cần đo CAC thực tế trong pilot.
**Bằng chứng:** `Unit_Economics`, `Mo_hinh_3_nam`.

### 14. Nếu chi phí cố định cao hơn 20% thì sao?
**Trả lời:** Điểm hòa vốn tăng tương ứng: khoảng 12 điểm theo opex 2027 (4,8 tỷ) và 23 điểm theo opex 2029 (9,2 tỷ). Nếu opex cao hơn 20%, điểm hòa vốn 2029 khoảng 27 điểm — cao hơn mức 25 điểm của kịch bản cơ sở, nên sẽ cần điều chỉnh kế hoạch hoặc tăng doanh thu/điểm. Đây là lý do vốn được giải ngân theo milestone.
**Bằng chứng:** `Mo_hinh_3_nam`; công thức sống trong file xlsx.

### 15. Đối thủ của ADDP là ai? Zipline/Wing/Meituan có đáng lo không?
**Trả lời:** Họ là các nhà vận hành tích hợp dọc, mạnh ở thị trường bản địa có giấy phép. Sản phẩm thay thế là giao hàng truyền thống (Grab, ShopeeFood, Viettel Post, Vietnam Post) — vừa là đối thủ, vừa là khách hàng/đối tác tiềm năng. ADDP trung lập, không bán drone, tập trung quy trình tại Việt Nam. Chúng tôi chưa khảo sát tính năng từng đối thủ và không kết luận họ yếu hơn.
**Bằng chứng:** Autrik (17/11/2026), Vertus (11/11/2026), website Aerodyne; nguồn công khai.

### 16. Hào bảo vệ của ADDP là gì?
**Trả lời:** Hiện có năng lực kỹ thuật khó sao chép nhanh (tích hợp 9 dịch vụ, điều phối, xác minh QR một lần, HITL, outbox/Kafka). Nhưng **hào chưa tồn tại**: nó chỉ hình thành khi có khách hàng đã triển khai, tích hợp sâu vào quy trình từng điểm, dữ liệu vận hành thực tế (thời tiết, ngoại lệ, chi phí), độ tin cậy được chứng minh và chi phí chuyển đổi.
**Bằng chứng:** `docs/FEATURE_MATRIX.md`; slide 13.

### 17. Vì sao nhà đầu tư nên tin đội ngũ này?
**Trả lời:** Thông tin pháp nhân, nhà sáng lập, kinh nghiệm, cơ cấu sở hữu **chưa được cung cấp** trong hồ sơ (NOT PROVIDED — REQUIRES FOUNDER CONFIRMATION). Chúng tôi không tự tạo thông tin. Các vị trí còn thiếu: CTO/Product, trưởng tuân thủ pháp lý & an toàn bay, Enterprise Sales, Solutions Engineer, trưởng vận hành pilot; cố vấn hàng không/UAV, logistics, khu công nghiệp, pháp lý.
**Bằng chứng:** slide 20; tài liệu này không có CV/nhân sự nào.

### 18. ADDP gọi bao nhiêu vốn, loại vòng nào, định giá bao nhiêu?
**Trả lời:** **Số vốn gọi, loại vòng và định giá do nhà sáng lập xác nhận** ([AMOUNT TO RAISE — FOUNDER CONFIRMATION REQUIRED], [ROUND TYPE — FOUNDER CONFIRMATION REQUIRED], [VALUATION — NOT PROVIDED]). Khung **sử dụng vốn đề xuất** 18 tháng là **12 tỷ VND (~462 nghìn USD)** — đây **không phải ask đã được phê duyệt**: sản phẩm & kỹ thuật 45% (5,4 tỷ), mô phỏng & kiểm thử 15% (1,8 tỷ), bảo mật/pháp lý 10% (1,2 tỷ), vận hành & pilot 10% (1,2 tỷ), thương mại 10% (1,2 tỷ), dự phòng 10% (1,2 tỷ). Giải ngân 3 đợt 30/35/35% gắn milestone.
**Bằng chứng:** `Dung_von`; Phụ lục A8.

### 19. 18 tháng tới ADDP phải chứng minh được điều gì?
**Trả lời:** (1) 0–6 tháng: Docker acceptance PASS, staging đạt SLO, báo cáo bảo mật độc lập, UI vận hành tối thiểu, 10 phỏng vấn khách hàng; (2) 6–12 tháng: hồ sơ giấy phép bay được nộp, chọn điểm KCN đầu tiên, MOU đối tác vận hành có giấy phép; (3) 12–18 tháng: pilot có phép ≥100 chuyến, 1–2 khách trả phí, báo cáo unit economics thực tế. Đây là mục tiêu có điều kiện, chưa phải cam kết.
**Bằng chứng:** Phụ lục A8; lộ trình 24 tháng (slide 17).

### 20. Rủi ro lớn nhất là gì và kế hoạch B nếu không xin được giấy phép?
**Trả lời:** Rủi ro lớn nhất: (1) pháp lý/giấy phép bay & BVLOS đô thị; (2) chưa có pilot/khách trả phí; (3) phát hành đang BLOCKED; (4) phụ thuộc đối tác vận hành bay. Nếu chậm giấy phép, ADDP vẫn có thể: hoàn tất kiểm chứng phần mềm/staging, chạy mô phỏng & lab, ký MOU với đối tác có giấy phép, hoặc chuyển sang khu vực được cấp phép (khu công nghiệp/resort) và mở rộng module cho đối tác bay hiện hữu. Điều kiện dừng/điều chỉnh được ghi trong sổ rủi ro (Phụ lục A7).
**Bằng chứng:** `docs/RELEASE_ACCEPTANCE.md`; Phụ lục A4, A7; `ADDP_CLAIM_EVIDENCE_REGISTER.md`.

### 21. TAM 58 triệu USD có quá nhỏ cho một quỹ VC không?
**Trả lời:** Con số 58 triệu USD là **TAM phần mềm điều phối** của 2.577 điểm ưu tiên (KCN, resort, campus/y tế, hub đô thị), không phải toàn bộ thị trường giao hàng Việt Nam. Đây là cách tính cố ý thận trọng: chỉ tính doanh thu phần mềm/điểm, không tính GMV hàng hóa hay phí giao hàng. Nếu mở rộng ra toàn bộ last-mile (hàng triệu đơn/ngày) và các tỉnh thành, TAM phần mềm lớn hơn nhiều; Đông Nam Á là upside dài hạn. Đổi lại, mô hình hiện tại cho thấy một đường doanh thu rõ ràng, không phụ thuộc vào việc thay thế toàn bộ giao hàng truyền thống.
**Bằng chứng:** `Thi_truong`; `ADDP_MARKET_SIZING_MODEL.md`; e-Conomy SEA 2025. Số điểm và ACV là **ASSUMPTION** — cần khảo sát.

### 22. Exit strategy của ADDP là gì?
**Trả lời:** Có ba đường exit logic: (1) **chiến lược** — được mua bởi nền tảng logistics/giao hàng (Vietnam Post, Viettel Post, Grab, Shopee) hoặc nhà sản xuất drone/vận hành UAV muốn có lớp phần mềm tại Việt Nam; (2) **tài chính** — VC/PE mua lại khi doanh nghiệp có ARR ổn định và biên gộp cao; (3) **IPO** chỉ khả thi ở quy mô lớn hơn, không phải giả định của vòng này. Chúng tôi chưa có bất kỳ thảo luận M&A nào; đây là phân tích định tính, không phải cam kết.
**Bằng chứng:** không có MOU/term sheet; định vị "lớp phần mềm trung lập" là lý do chiến lược để các bên logistics/drone mua lại.

### 23. ADDP mở rộng được bao nhiêu điểm và bao nhiêu quốc gia?
**Trả lời:** Mô hình cơ sở 2029 là 25 điểm; kịch bản tích cực 40 điểm; kịch bản thận trọng 13 điểm. Một điểm chuẩn có 25 chuyến/ngày. Việc mở rộng phụ thuộc 3 điều kiện: (1) giấy phép bay theo địa điểm; (2) đối tác vận hành có drone/phi công; (3) đội triển khai chuẩn hóa trong 30 ngày. ADDP chưa có bằng chứng mở rộng ngoài Việt Nam; Đông Nam Á là giả thuyết dài hạn, cần đối tác địa phương và pháp lý từng nước.
**Bằng chứng:** `Mo_hinh_3_nam`; Phụ lục A8; chưa có pilot/mở rộng thực tế.

### 24. Nếu đối tác drone/phi công không có hoặc phá sản thì sao?
**Trả lời:** Đây là rủi ro phụ thuộc đối tác đã được ghi trong sổ rủi ro. Giảm thiểu: (1) thiết kế hardware-agnostic, tích hợp nhiều hãng drone qua API/SDK; (2) ký MOU với ít nhất 2 đối tác vận hành có giấy phép trước pilot; (3) ADDP sở hữu lớp dữ liệu/quy trình, không sở hữu tài sản bay; (4) nếu đối tác dừng, có thể chuyển sang đối tác khác mà không mất dữ liệu lịch sử. Chưa có đối tác nào được ký — đây là việc phải làm trong 6–12 tháng.
**Bằng chứng:** `docs/ARCHITECTURE.md`; Phụ lục A7; chưa có MOU.

### 25. Vì sao nhà đầu tư nên vào bây giờ, và điều gì sẽ khiến ADDP thất bại?
**Trả lời:** **Nên vào bây giờ** vì: (1) khung pháp lý UAV vừa hoàn thiện (Nghị định 288/2025, hiệu lực 05/11/2025); (2) đã có tiền lệ bay thương mại có phép (Vietnam Post, 02/2026); (3) nhu cầu TMĐT/giao đồ ăn và logistics tăng; (4) phần mềm lõi đã có bằng chứng test, trong khi nhiều đối thủ vẫn ở giai đoạn ý tưởng. **Thất bại nếu:** không xin được giấy phép/đối tác bay, không có khách trả phí trong 12–18 tháng, hoặc chi phí vận hành/thiết bị cao hơn mô hình. Vì vậy vốn được giải ngân theo milestone và có điều kiện dừng.
**Bằng chứng:** Nghị định 288/2025; MST 15/02/2026; `docs/NATIVE_REGRESSION_REPORT.md`; Phụ lục A7/A8.

---

## GHI CHÚ KHI TRẢ LỜI

- Luôn nói **"đây là giả định"** khi nêu giá bán, ACV, CAC, tần suất, TAM/SAM/SOM.
- Luôn nói **"chưa có bằng chứng"** về bay thật, Docker acceptance, staging, khách hàng, doanh thu, giấy phép.
- Không hứa thời điểm chắc chắn cho cấp phép; chỉ nói hồ sơ dự kiến và phụ thuộc cơ quan có thẩm quyền.
- Với câu hỏi về đội ngũ/pháp nhân/vốn: ghi nhận và hẹn xác nhận với nhà sáng lập — không tự điền.
