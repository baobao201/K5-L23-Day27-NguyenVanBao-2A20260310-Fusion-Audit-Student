# Báo cáo cá nhân · Hồ Trung Kiên · 2A202603090

## 1. Thông tin thành viên

- **Họ tên:** Hồ Trung Kiên
- **MSSV:** `2A202603090`
- **Email:** `hotrungkien30092005@gmail.com`
- **GitHub:** `@TrungKien0905`
- **Lớp / Nhóm:** `K5-L23` · Nhóm `N04` (`SEED = 004`) · Nhánh `A`
- **Bí danh & vai trò trong nhóm:** `P4` (ID `104`) — **Điều phối Báo cáo & Trình bày (`group_report.md`, `present.pdf`) · Hỗ trợ Hold-out `sequence_05` · Chủ trì điểm cộng Xưởng tính năng CVAT (`cvat_features.md`, `ket-qua/tinh-nang/`)**.

## 2. Phần việc phụ trách và đóng góp cụ thể

- **Ngưỡng đã đối chiếu và con số làm căn cứ (trên 41 track của `track_health_01..04.csv`):**
  - `calib_deg: 0.5` giữ nguyên tiêu chí lô (~`8,73 px` ở tâm ảnh `fx = 1000 px`); `calib_min_frames: 3` (tránh nhiễu 1–2 frame lẻ trên chuỗi 20 frame).
  - `moving_speed_ms: 1.0` tách sạch **25 xe đỗ** (`0,00–0,75 m/s`) khỏi **16 xe chạy** (`6,77–13,36 m/s`).
  - `moving_px: 6.0` đặt phía trên vùng nhiễu thường ngày (trung vị xe đỗ `2,4 px` vs xe chạy `3,0 px`; chênh thử nghiệm ở `seq02/cam01` chỉ `1,36 px`) nhưng bắt gọn lỗi đồng bộ `9,7 px` ở `seq03/cam05`.
  - `size_cv: 0.05` tách đuôi phân bố khi `38/41` track có `size_cv = 0,0`, `2` track ở `0,0208–0,0210` (`seq03` track 4, 6), và `1` track ngoại lai `0,1111` (`seq01` track 3).
  - `yaw_jump_deg: 120` tách `40/41` track (`0°`) khỏi `seq03` track 2 (`180,0°`).
  - `v_max_car_ms: 50` và `no_support_frames: 3` tách bước nhảy `84 m/s` (`seq03` track 4 & 6) và đoạn mất điểm LiDAR 8 frame của `seq04` track 90 (`0` điểm sau lọc nền).

- **Cờ đã đối chiếu trên số liệu và nhật ký CVAT:**
  - Đối chiếu cờ `size_plausible` (`sequence_04`, `track 5`, frame `0–19`, `l = 9,50 m` vượt chuẩn `Car` `3,0–6,0 m` tới `3,50 m`) và cờ `no_support` (`sequence_04`, `track 90`, frame `4–11`, `0` điểm sau lọc nền, tâm detection gần nhất cách `148,89–157,93 px` vượt ngưỡng ghép `120 px`) cùng với 2 cờ `sequence_01` (`calib_step` cam03 frame `8–19` góc `1,10°`; `size_drift` track 3 frame `10–19` tăng `+25%`). Cả 4 cờ đã đánh dấu trong `flags_01.csv` và `flags_04.csv` đều là **cờ đúng**.
  - Kiểm tra `sequence_03` (`flags_03.csv` gồm 4 cờ: `moving_only` cam05 frame `0–9`, `yaw_flip` track 2 frame `6–9`, `implied_speed` track 4 và 6 ở frame `11 → 12`) để lập lộ trình mở ảnh tối ưu `5` lượt trên `3` frame (`[0, 6, 12]`) trong công cụ `cvat_audit_cockpit.py`.

- **Một lần đổi ý khi thấy số liệu mới:**
  Ban đầu khi nhìn bảng `flags_03.csv` thấy cờ `moving_only` trên `sequence_03/cam05` chỉ kéo dài từ frame `0` đến `9`, tôi nghĩ lỗi lệch đồng bộ thời gian đã tự hết từ frame `10`. Tuy nhiên khi xem bảng đối chứng dịch nhãn `f, f+1, f+2` trong `check_report.md` (trên `20` cặp của đoạn `10–17`, độ lệch trung vị giảm từ `4,98 px` xuống `3,03 px` rồi còn `1,48 px` ở `f+2`, tổng cộng `52/53` cặp chọn `f+2` tốt nhất), tôi đổi ý: lệch đồng bộ `~0,2 s` vẫn tiếp diễn sau frame `9`, chỉ giảm biên độ xuống dưới ngưỡng `6,0 px` nên không nên kết luận cam05 sạch từ frame `10` nếu chưa kiểm tra timestamp gốc.

- **Dấu hiệu tin nhất để phân biệt calibration và đồng bộ:**
  So sánh **độ lệch trung vị của xe đỗ với xe chạy trên cùng một camera và cùng đoạn frame**:
  - Lỗi **calibration (`SNS`)** làm cả xe đỗ lẫn xe chạy lệch xấp xỉ nhau (ví dụ `seq01/cam03` frame `8–19`: xe đỗ `18,78 px` vs xe chạy `20,41 px`, tương ứng xoay ngoại tham số `~0,90° > 0,5°`).
  - Lỗi **đồng bộ thời gian (`SNS` hoặc `PRC`)** giữ xe đỗ gần khớp trong khi xe chạy lệch mạnh theo vận tốc (ví dụ `seq03/cam05` frame `0–9`: xe đỗ `2,06 px` vs xe chạy `12,62 px`, chênh `9,67 px`).

## 3. Bằng chứng

- [ket-qua/cvat_features.md](../../ket-qua/cvat_features.md) và [ket-qua/tinh-nang/cvat_audit_cockpit.py](../../ket-qua/tinh-nang/cvat_audit_cockpit.py) + [cockpit_report.html](../../ket-qua/tinh-nang/cockpit_report.html): Hoàn thiện phần điểm cộng **Xưởng tính năng CVAT** gồm nhật ký 4 chỗ đau, 4 thẻ tính năng gắn số liệu thật của nhóm, và công cụ chạy 1 dòng lệnh giúp giảm số frame phải duyệt trên `sequence_01..04` từ `80/80` xuống `11/80` frame (giảm `86,25%`), lập kế hoạch `14/30` lượt mở ảnh tối ưu (khớp chặt tổng `14/30` lượt thực tế trong `audit_log.csv`).
- [report/team/group_report.md](group_report.md) và [ket-qua/present.pdf](../../ket-qua/present.pdf): Hoàn thiện báo cáo tổng hợp nhóm và bộ 6 slide trình bày (5 slide chính + Slide 6 demo điểm cộng 2 phút; không dùng ảnh dữ liệu/ảnh chụp CVAT), tổng hợp đầy đủ 6/6 precision trên `6/8` cờ đã chốt, `3` cờ hold-out `sequence_05` sau tag `lock-d27` (`b2254d3`), `15` dòng `qc6.csv` (`8 Rework`, `7 Hold`, `0 Release`) và `11` đơn vị nhỏ nhất trong `decision.md`.
- **Dùng AI?** Có: sử dụng AI trên số liệu CSV/JSON và mã nguồn Python (không đưa ảnh camera vào AI); mọi kết quả đều được kiểm chứng lại bằng cách chạy `python ket-qua/tinh-nang/cvat_audit_cockpit.py`, kiểm tra trên dữ liệu giả lập chuẩn schema `fusion_checks_l2.py`, kiểm tra trực quan 6 slide PDF và chạy `python -m labkit --checkpoint submit` đạt `0` lỗi.

## 4. Exit ticket (3 câu)

1. **Xe đỗ khớp ảnh nhưng xe chạy lệch 10 px. Lỗi nhiều khả năng ở đâu, mã nguyên nhân gì?**
   - **Trả lời:** Nhiều khả năng là **lệch đồng bộ thời gian** giữa camera và LiDAR. Trong khoảng trễ $\Delta t$, xe đứng yên không đổi vị trí nên hình chiếu vẫn khớp thân xe, còn xe đang chạy đã dịch chuyển thêm quãng đường $v \cdot \Delta t$ khiến cuboid chiếu lệch khỏi thân xe tỷ lệ thuận với vận tốc. Mã nguyên nhân gốc: **`SNS`** (đồng hồ / trigger cảm biến lệch pha) hoặc **`PRC`** (quy trình ghép timestamp giữa các luồng cảm biến sai).
2. **Vì sao phải khóa ngưỡng trước khi chạy sequence 05?**
   - **Trả lời:** `sequence_05` là tập kiểm tra độc lập (hold-out) dùng để đo khả năng tổng quát hóa của bộ ngưỡng chọn từ `sequence_01..04`. Nếu chạy `sequence_05` trước rồi mới chỉnh lại ngưỡng cho vừa kết quả thì sẽ phát sinh rò rỉ dữ liệu (data leakage / overfitting vào tập kiểm tra), làm mất tính khách quan của đánh giá. Tag `lock-d27` giúp Coach đối chiếu đúng bản ngưỡng đã khóa trước khi chạy `sequence_05` một lần duy nhất.
3. **Cờ `implied_speed` báo 80 m/s ở một xe con. Hai nguyên nhân có thể, và một lượt mở ảnh để phân biệt.**
   - **Trả lời:** Ở tần số `10 Hz` (`0,1 s/frame`), `80 m/s` tương ứng tâm cuboid nhảy `8 m` giữa hai frame liên tiếp. Hai nguyên nhân có thể là: **(1) Đổi nhãn ID (`ID swap`)** giữa hai xe chạy gần nhau, hoặc **(2) Đặt nhầm vị trí tâm cuboid / lỗi gán box (`bad box`)**. **Một lượt mở ảnh để phân biệt:** Mở đúng 1 frame ngay sau cú nhảy trên camera thấy rõ cả hai vị trí cũ và mới của track đó: nếu cuboid mang ID này ôm khít một chiếc xe khác (và ID kia nhảy sang xe cũ) thì là **ID swap**; nếu cuboid trôi vào khoảng trống hoặc không khớp xe nào trong khi xe cũ vẫn nằm tại vị trí ban đầu thì là **đặt nhầm box**.
