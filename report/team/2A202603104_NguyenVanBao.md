# Báo cáo cá nhân · Nguyễn Văn Bảo · 2A202603104

## 1. Thông tin thành viên

- **Họ tên:** Nguyễn Văn Bảo
- **MSSV:** `2A202603104`
- **GitHub:** `@baobao201`
- **Lớp / Nhóm:** `K5-L23` · Nhóm `N04` (`SEED = 004`) · Nhánh `A`
- **Bí danh & vai trò trong nhóm:** `P1` (ID `101`) — **Lead · Trưởng guideline · Người chạy lệnh & Git** (chạy `labkit`, `fusion_checks_l2.py`, chốt `thresholds.yaml`, cập nhật `flags_01..04.csv`, gắn tag `lock-d27`, chạy hold-out `sequence_05`, dựng & kiểm định task CVAT `D27-N04-seq01` / `seq05`).

## 2. Phần việc phụ trách và đóng góp cụ thể

- **Ngưỡng đã đề xuất và con số làm căn cứ:**
  Chốt toàn bộ 6 ngưỡng trong [ket-qua/thresholds.yaml](../../ket-qua/thresholds.yaml) dựa trên phân bố 41 track từ `track_health_01..04.csv`:
  - `calib_deg: 0.5` (giữ nguyên tiêu chí lô, tương đương ~9 px tại tâm ảnh với `fx = 1000 px`).
  - `moving_speed_ms: 1.0` (25 xe đỗ nằm trong `0.00–0.75 m/s`, 16 xe chạy trong `6.77–13.36 m/s`, khoảng trống rộng tách sạch 2 nhóm).
  - `size_cv: 0.05` (38/41 track `= 0.0`, 2 track `0.0208–0.021`, chỉ 1 ngoại lai `0.1111` ở `sequence_01` track 3).
  - `yaw_jump_deg: 120` (40/41 track `= 0°`, 1 ngoại lai `180°` ở `sequence_03` track 2).
  - `v_max_car_ms: 50` (16/16 xe chạy thực tế `≤ 13.36 m/s`, tách riêng bước nhảy 84 m/s ở `sequence_03` track 4 & 6).
  - `moving_px: 6.0`, `calib_min_frames: 3`, `no_support_frames: 3` (trung vị độ lệch xe đỗ `2.4 px` vs xe chạy `3.0 px`; yêu cầu 3 frame liên tiếp `0.3 s` để loại nhiễu thoáng qua).

- **Một cờ đã xem trên CVAT và đối chiếu số liệu (`sequence_01`):**
  - **Cờ `calib_step` (`sequence_01`, `cam03`, frame `8–19`, `1.10 deg`):** Trên task CVAT `D27-N04-seq01` (Task ID 33) và số liệu hình chiếu độc lập, tại frame `0–7` cả xe đỗ (`track 4`: `1.19–1.27 px`) và xe chạy (`track 9`: `0.98–3.15 px`) đều khớp sát. Từ frame `8` đến `19`, **cả hai nhóm cùng lệch mạnh trên `cam03`**: `track 4` (xe đỗ) nhảy lên `18.97 px` (frame 8) và `18.56 px` (frame 19); `track 9` (xe chạy) nhảy lên `21.33 px` (frame 8) và `18.46 px` (frame 19). Ngoại tham số `cam03` xoay đột ngột `0.900°` giữa frame `7 → 8`. Kết luận: **Cờ đúng**, lỗi **Calibration (`SNS`)** riêng `cam03` từ frame 8.
  - **Cờ `size_drift` (`sequence_01`, `track 3`, `cam01`, frame `10–19`, `25% vs first frames`):** Tại frame `0–9`, cuboid dài `4.35 m` khớp cụm điểm LiDAR (`4.27–4.33 m`) và độ rộng chiếu `179.9–180.2 px` sát detection `181.2–181.3 px`. Từ frame `10–19`, cuboid tăng lên `5.44 m` (+25%) trong khi cụm điểm LiDAR vẫn giữ `4.35 m` và hình chiếu phình lên `201.1–202.5 px` so với detection `178.5–180.9 px`. Kết luận: **Cờ đúng**, lỗi **Size drift (`LBL`)**.

- **Một lần đổi ý khi thấy số liệu mới:**
  Ban đầu khi xem frame 0 của `sequence_01` (T1), cả 10 track đều có độ lệch rất thấp (`0.34–3.43 px`) nên tôi tưởng `sequence_01` có thể là sequence sạch. Tuy nhiên khi chạy `track_health_01.csv` và `fusion_checks_l2.py` trên đủ 20 frame, tôi đổi ý ngay vì `cam03` xuất hiện bước nhảy calibration `0.900°` từ frame 8 và `track 3` bị trôi chiều dài +25% từ frame 10. Điều này cho thấy không thể đánh giá chất lượng cả sequence chỉ từ frame đầu.

- **Dấu hiệu tin nhất để phân biệt calibration và đồng bộ:**
  So sánh **độ lệch hình chiếu của xe đỗ với xe chạy trên cùng một camera và cùng một đoạn frame**. Nếu xe đỗ cũng lệch gần bằng xe chạy (như `sequence_01/cam03` frame `8–19`: xe đỗ `18.78 px`, xe chạy `20.41 px`) thì đó là lỗi **calibration (`SNS`)** vì góc xoay camera không phụ thuộc vận tốc. Ngược lại, nếu xe đỗ vẫn khớp (`~2 px`) còn xe chạy lệch mạnh theo tốc độ (như `sequence_03/cam05` frame `0–9`: xe đỗ `2.06 px`, xe chạy `12.62 px`) thì đó là lỗi **đồng bộ thời gian (`SNS`/`PRC`)**.

## 3. Bằng chứng

- [TEAM.md](../../TEAM.md): Khai báo đủ 4 thành viên, phân công máy CVAT, ghi nhận T1 (frame 0 `sequence_01`).
- [ket-qua/track_health_01.csv](../../ket-qua/track_health_01.csv) đến [track_health_04.csv](../../ket-qua/track_health_04.csv) và [ket-qua/thresholds.yaml](../../ket-qua/thresholds.yaml): Chốt ngưỡng có lý do từ dữ liệu, đạt `labkit --checkpoint thresholds` 0 lỗi.
- [ket-qua/flags_01.csv](../../ket-qua/flags_01.csv) và [ket-qua/flags_04.csv](../../ket-qua/flags_04.csv): Đã xác nhận và cập nhật `checked=yes, correct=yes` cho 4 cờ của `sequence_01` (2 cờ) và `sequence_04` (2 cờ đối chiếu với bằng chứng của P2).
- **4 lượt đề xuất bàn giao cho P2 (`102`) ghi vào `ket-qua/audit_log.csv` (mỗi track ≤ 2 lượt, `reviewer=P1`):**
  1. `sequence_01,8,4,cam03,P1,"Xac nhan calib_step tren xe do tai frame 8","Xe do track 4 lech 18.97 px tren cam03 (frame 7 la 1.19 px), ngoai tham so xoay 0.900 deg -> xac nhan loi calibration (SNS)"`
  2. `sequence_01,8,9,cam03,P1,"Doi chung xe chay cung frame 8 tren cam03 de tach calib va dong bo","Xe chay track 9 lech 21.33 px tren cam03, xap xi xe do (18.97 px) -> khang dinh loi calibration (SNS) khong phai dong bo"`
  3. `sequence_01,10,3,cam01,P1,"Xac nhan size_drift track 3 khi bat dau tang chieu dai","Cuboid tang tu 4.35 m len 5.44 m (+25%) trong khi cum diem LiDAR van 4.35 m; be rong chieu 201.1 px vs detection 180.9 px -> xac nhan size_drift (LBL)"`
  4. `sequence_01,19,3,cam01,P1,"Kiem tra size_drift track 3 co keo dai den cuoi chuoi","Den frame 19 cuboid van giu 5.44 m, cum diem LiDAR 4.35 m; be rong chieu 202.5 px vs detection 178.5 px -> xac nhan loi keo dai frame 10-19 (LBL)"`
- **Dùng AI:** Có dùng AI hỗ trợ phân tích số liệu/mã nguồn (không đưa ảnh camera vào AI) và kiểm chứng lại bằng cách chạy trực tiếp `fusion_checks_l2.py`, `labkit --checkpoint` và đối chiếu trên task CVAT local `D27-N04-seq01` (Task 33).

## 4. Exit ticket (3 câu)

1. **Xe đỗ khớp ảnh nhưng xe chạy lệch 10 px. Lỗi nhiều khả năng ở đâu, mã nguyên nhân gì?**
   - **Trả lời:** Lỗi nhiều khả năng là **lệch đồng bộ thời gian** giữa camera và LiDAR. Trong khoảng trễ thời gian $\Delta t$, xe đỗ không di chuyển nên cuboid chiếu vẫn khớp thân xe trên ảnh, còn xe đang chạy đã đi thêm quãng đường $v \cdot \Delta t$ khiến hình chiếu lệch đi theo vận tốc. Mã nguyên nhân gốc: **`SNS`** (đồng hồ cảm biến lệch) hoặc **`PRC`** (quy trình ghép mốc thời gian / timestamp xử lý dữ liệu sai).
2. **Vì sao phải khóa ngưỡng trước khi chạy sequence 05?**
   - **Trả lời:** `sequence_05` là tập kiểm tra độc lập (hold-out) để đánh giá khách quan bộ ngưỡng chọn từ `sequence_01..04` trên dữ liệu chưa từng nhìn thấy. Nếu xem kết quả trên `sequence_05` rồi mới chỉnh lại ngưỡng thì sẽ gây rò dữ liệu (data leakage / overfitting vào tập test), làm sai lệch đánh giá năng lực tổng quát của bộ kiểm tra. Tag `lock-d27` giúp Coach kiểm chứng nhóm chạy `sequence_05` đúng một lần với ngưỡng đã khóa.
3. **Cờ `implied_speed` báo 80 m/s ở một xe con. Hai nguyên nhân có thể, và một lượt mở ảnh để phân biệt.**
   - **Trả lời:** Với nhịp 10 Hz (`0,1 s/frame`), vận tốc suy ra `80 m/s` tương ứng tâm cuboid nhảy `8 m` giữa hai frame liên tiếp. Hai nguyên nhân có thể là: **(1) Đổi nhãn ID (ID swap)** giữa hai xe gần nhau, hoặc **(2) Đặt nhầm vị trí tâm cuboid / lỗi gán box (bad box)** làm box nhảy ra vị trí không đúng thân xe. **Một lượt mở ảnh để phân biệt:** Mở đúng 1 frame ngay sau bước nhảy (frame $t+1$) trên camera nhìn rõ cả hai vị trí cũ và mới: nếu cuboid của track này ôm khít một chiếc xe khác (và track kia nhảy sang xe cũ) thì là **ID swap**; nếu cuboid nằm lệch vào khoảng trống hoặc không khớp thân xe nào trong khi xe cũ vẫn ở vị trí cũ thì là **đặt nhầm box**.
