# Báo cáo nhóm · Day 27

## 1. Thông tin nhóm

- **Tên nhóm:** `N04` (`SEED = 004`)
- **Lớp / Level:** `K5-L23`
- **Nhánh thực hiện:** `A` *(hoàn chỉnh trọn vẹn nhánh A kèm điểm cộng Xưởng tính năng CVAT)*
- **Repo nhóm:** `K5-L23-Day27-NguyenVanBao-2A20260310-Fusion-Audit-Student` (Public fork, tag khóa ngưỡng **`lock-d27`** tại commit `b2254d3`)
- **Danh sách thành viên, MSSV và phân công vai:** xem [TEAM.md](../../TEAM.md) và hướng dẫn điều phối tại [guidelines/README.md](../../guidelines/README.md)
  - `101` (`P1`) · Nguyễn Văn Bảo (`@baobao201` · `2A202603104`) — Lead / Trưởng guideline / Người chạy lệnh & Git ([2A202603104_NguyenVanBao.md](2A202603104_NguyenVanBao.md))
  - `102` (`P2`) · Vũ Duy Khanh (`@o0DzeroK0o` · `2A202603142`) — Trưởng nhật ký (`audit_log.csv`) & `check_report.md` ([2A202603142_VuDuyKhanh.md](2A202603142_VuDuyKhanh.md))
  - `103` (`P3`) · Nguyễn Tuấn Điệp (`@diepnguyentuan` · `2A202603057`) — Trưởng QC (`qc6.csv`, `decision.md`) ([2A202603057_NguyenTuanDiep.md](2A202603057_NguyenTuanDiep.md))
  - `104` (`P4`) · Hồ Trung Kiên (`@TrungKien0905` · `2A202603090`) — Điều phối Báo cáo & Trình bày (`group_report.md`, `present.pdf`) · Điểm cộng CVAT ([2A202603090_HoTrungKien.md](2A202603090_HoTrungKien.md))

## 2. Tóm tắt ngưỡng và kết quả kiểm định

### 2.1. Bảng ngưỡng khóa tại tag `lock-d27` (trên 41 track của `sequence_01..04`)

Chi tiết đầy đủ trong [ket-qua/thresholds.yaml](../../ket-qua/thresholds.yaml) và [ket-qua/track_health_01.csv](../../ket-qua/track_health_01.csv) – [track_health_04.csv](../../ket-qua/track_health_04.csv):

| Tham số | Giá trị khóa | Lý do từ phân bố `track_health_01..04.csv` |
| --- | ---: | --- |
| `calib_deg` | `0.5°` | Tiêu chí lô giữ nguyên (`~8,73 px` ở tâm ảnh với `fx = fy = 1000 px`) |
| `calib_min_frames` | `3` | Mỗi sequence dài 20 frame (`10 Hz`); 3 frame liên tiếp (`0,3 s`) loại nhiễu 1–2 frame lẻ |
| `moving_px` | `6.0` | Trung vị độ lệch xe đỗ `2,4 px` vs xe chạy `3,0 px` (chênh `0,6 px`); tách sạch lỗi đồng bộ khỏi nhiễu `1–3 px` |
| `moving_speed_ms` | `1.0` | Trên 41 track, 25 xe đỗ `0,00–0,75 m/s` vs 16 xe chạy `6,77–13,36 m/s`; mốc `1,0 m/s` nằm giữa khoảng trống |
| `size_cv` | `0.05` | `38/41` track `= 0,0`, 2 track `0,0208–0,0210` (`seq03/4, 6`), 1 ngoại lai `0,1111` (`seq01/3`) |
| `yaw_jump_deg` | `120°` | `40/41` track `= 0,0°`, 1 ngoại lai `180,0°` (`seq03/2`, frame `6–9`) |
| `v_max_car_ms` | `50` | `16/16` xe chạy `≤ 13,36 m/s`; lọc riêng cú nhảy `84 m/s` ở `seq03` track 4 và 6 (`frame 11 → 12`) |
| `no_support_frames` | `3` | `40/41` track đủ 20 frame có residual; riêng `seq04/90` chỉ 8 frame và `0` điểm sau lọc nền |

### 2.2. Bảng đúng/sai bộ kiểm tra và quỹ lượt mở ảnh (`sequence_01..04`)

Tổng hợp từ [ket-qua/check_report.md](../../ket-qua/check_report.md) và [ket-qua/flags_01.csv](../../ket-qua/flags_01.csv) – [flags_04.csv](../../ket-qua/flags_04.csv):

| Luật | Sequence | Cờ báo | Đã xem và chốt | Đúng | Sai | Precision (`đúng/đã xem`) | Vị trí và trạng thái |
| --- | --- | ---: | ---: | ---: | ---: | --- | --- |
| `calib_step` | `01` | 1 | 1 | 1 | 0 | `1/1` | `cam03`, frame `8–19` (`1,10°`; P1 xác nhận) |
| `moving_only` | `03` | 1 | 1 | 1 | 0 | `1/1` | `cam05`, frame `0–9` (`9,7 px`; P1 chốt theo P2/P3) |
| `size_plausible` | `04` | 1 | 1 | 1 | 0 | `1/1` | `track 5`, frame `0–19` (`l = 9,50 m`; P1 chốt theo P2) |
| `size_drift` | `01`, `03` | 2 | 2 | 2 | 0 | `2/2` | `01/3` frame `10–19` (`+25%`) và `03/2` frame `6–9` (`yaw_flip`) |
| `implied_speed` | `03` | 2 | 0 | 0 | 0 | `—` | `track 4` và `6`, frame `11 → 12` (`84 m/s`, ghép chéo còn `0,99 / 0,61 m/s`; chờ xác nhận) |
| `no_support` | `04` | 1 | 1 | 1 | 0 | `1/1` | `track 90`, frame `4–11` (`0` điểm sau lọc nền; P1 chốt theo P2) |
| **Tổng** | **01–04** | **8** | **6** | **6** | **0** | **`6/6`** | **Đã chốt `6/8` cờ (`0` cờ sai chính thức)** |

- **Sequence sạch (`sequence_02`) và kiểm tra độ nhạy ngưỡng:** `sequence_02` có `0` cờ ở ngưỡng nhóm (`10` track đủ 20 frame, `size_cv = 0`, `200/200` cuboid có `336–618` điểm hỗ trợ, `441/441` tâm chiếu trong ảnh khớp detection trong ngưỡng `120 px`). Khi thử hạ `moving_px` từ `6` xuống `1 px`, `cam01` báo nhầm ở frame `0–3` (chênh xe chạy/đỗ `1,36 px`; trên `track 8` dịch nhãn `+2` frame tăng độ lệch `3,64 → 48,20 px`, `4/4` cặp ghép cùng frame tốt nhất) → **giữ `6,0 px`** và ghi lại trong `check_report.md`.
- **Phân biệt Calibration vs Đồng bộ thời gian (xe đỗ / xe chạy, đơn vị px):**
  - `sequence_01 / cam03` (frame `8–19`): xe đỗ `18,78 px` vs xe chạy `20,41 px` (ngoại tham số xoay `0,900°`, `cam01` và `cam05` `< 3 px`) → lỗi **Calibration (`SNS`)**.
  - `sequence_03 / cam05` (frame `0–9`): xe đỗ `2,06 px` vs xe chạy `12,62 px` (hiệu `9,67 px`). Phép ghép dịch nhãn `f+2` giảm trung vị từ `11,59 → 1,69 px` (`0–9`, 33 cặp) và `4,98 → 1,48 px` (`10–17`, 20 cặp; tốt nhất `52/53` cặp) → dấu hiệu **Đồng bộ thời gian (`~0,2 s`, `SNS` hoặc `PRC`)** còn kéo dài sau frame 9.
- **Quỹ lượt mở ảnh đã dùng:** **`14 / 30`** lượt đã ghi trong [ket-qua/audit_log.csv](../../ket-qua/audit_log.csv) (`sequence_01`: 3 lượt bởi `P1`; `sequence_02`: 2 lượt bởi `P2`; `sequence_03`: 4 lượt tạm ghi bởi `P3`; `sequence_04`: 5 lượt bởi `P2`, `track 90` đủ `3/3`), còn `16 / 30` lượt theo sổ (trong đó P2 đối soát phần phát lại `0–10` ở `03/cam05` và dự phòng `5` lượt cho `sequence_05`).

## 3. Kết quả sequence kiểm tra (`sequence_05`)

Sau khi Bảo (`P1`) gắn và push tag **`lock-d27`** (commit `b2254d3`), nhóm giải nén và chạy `fusion_checks_l2.py` **đúng 1 lần** trên `data/sequence_05` với bộ ngưỡng không đổi trong `ket-qua/thresholds.yaml`, xuất [ket-qua/flags_holdout.csv](../../ket-qua/flags_holdout.csv) (commit `657c714`, đạt `labkit --checkpoint holdout` 0 lỗi):

| Loại | Camera / Track | Frame | Luật | Giá trị đo & Bằng chứng số | Trạng thái |
| --- | --- | --- | --- | --- | --- |
| `calib` | `cam01` | `12–19` | `calib_step` | Cờ `0,75 deg`; trung vị xe đỗ/xe chạy nhảy đồng thời từ `2,21 / 2,17 px` (`0–11`) lên `13,47 / 12,18 px` (`12–19`), ngoại tham số `cam01` xoay `0,700°` giữa frame `11 → 12` (nghi **`SNS`**) | Chờ xác nhận CVAT (`Hold`) |
| `label` | `track 3` | `14–15` | `implied_speed` | `95 m/s` (`9,459 m` trong `0,1 s`, kích thước `4,40 → 4,31 m`); ghép chéo với `track 8` còn `0,038 m` (`0,4 m/s`, nghi **`LBL`** đổi ID) | Chờ xác nhận CVAT (`Hold`) |
| `label` | `track 8` | `14–15` | `implied_speed` | `91 m/s` (`9,089 m` trong `0,1 s`, kích thước `4,31 → 4,40 m`); ghép chéo với `track 3` còn `0,654 m` (`6,5 m/s`, nghi **`LBL`** đổi ID) | Chờ xác nhận CVAT (`Hold`) |

- Hai camera còn lại của `sequence_05` là `cam03` (`2,55 / 2,12 px`) và `cam05` (`2,07 / 1,59 px`) không phát cờ camera và giữ độ lệch `< 2,8 px` suốt 20 frame.

## 4. Quyết định bàn giao và điều kiện

Tổng hợp quyết định theo đơn vị nhỏ nhất từ [ket-qua/qc6.csv](../../ket-qua/qc6.csv) (**15** dòng `seq × cam`: **8 `Rework`**, **7 `Hold`**, **0 `Release`**) và [ket-qua/decision.md](../../ket-qua/decision.md):

| Sequence | Đơn vị nhỏ nhất | Quyết định | Mã gốc | Con số làm bằng chứng | Điều kiện mở khóa / Bàn giao |
| --- | --- | --- | --- | --- | --- |
| `01` | `cam03`, frame `8–19` | **Rework** | `SNS` | Cờ `calib_step` `1,10°`; xoay `0,900°`; xe đỗ/chạy `18,78 / 20,41 px` | Hiệu chỉnh ngoại tham số riêng `cam03` từ frame `8–19` đạt `< 0,5°` (`~8,73 px`); giữ nguyên `cam01`, `cam05` |
| `01` | `track 3` (nhãn 3D), frame `10–19` | **Rework** | `LBL` | `size_drift` `+25%` (`4,35 → 5,44 m`), cụm điểm vẫn `4,35 m` | Chỉnh chiều dài `track 3` frame `10–19` về `~4,35 m` (`size_cv < 0,05`) và kiểm chiếu 3 camera |
| `02` | `cam01`, `cam03`, `cam05` (`0–19`) | **Hold** | `chua_kiem` | `0` cờ; `441/441` ghép `< 120 px`; mới có `2` lượt ảnh trên `cam01` (`track 8`: `3,64 / 1,42 px`) | Đối chiếu mẫu kiểm đại diện các track còn lại trên `cam01` và mẫu riêng `cam03`, `cam05` trước khi `Release` |
| `03` | `cam05`, frame `0–9` & mở rộng `10–19` | **Hold** | `PRC` *(cặp `SNS/PRC`)* | `moving_only` `9,7 px` (`2,06 / 12,62 px`); dịch nhãn `f+2` tốt nhất ở `52/53` cặp (`4,98 → 1,48 px` ở `10–17`) | Đối chiếu log timestamp gốc để tách `SNS` vs `PRC` và chốt phạm vi kết thúc sau frame 9 trước khi `Rework` `cam05` |
| `03` | `track 2` (nhãn 3D), frame `6–9` | **Rework** | `LBL` | Cờ `yaw_flip` lật `180°` (`-180° → 0° → -180°`), tâm chỉ dịch `0,111 m` | Sửa `yaw` `track 2` frame `6–9` nhất quán mốc `5` & `10` (`-180°`), bước nhảy góc `< 120°` |
| `03` | `track 4 & 6` (nhãn 3D), `11→12` (`12–19`) | **Hold** | `chua_kiem` *(nghi `LBL`)* | `implied_speed` `84 m/s`; ghép chéo 38 bước còn `0,99 / 0,61 m/s` (`0/38` vượt `50 m/s`) | Dùng ảnh `03/cam05` frame 12 đã ghi hoặc 3D ẩn camera xác nhận đổi ID, cập nhật `flags_03.csv` rồi `Rework` (`LBL`) |
| `04` | `track 5` (nhãn 3D), frame `0–19` | **Rework** | `LBL` | `size_plausible` `l = 9,50 m` vs `357–386` điểm LiDAR trải `4,77 m`; chiếu `155,44 / 109,40 px` | Cắt chiều dài `track 5` đoạn `0–19` khớp `~4,77 m` (chuẩn Car `3–6 m`) trên 3 góc nhìn và 3 camera |
| `04` | `track 90` (nhãn 3D), frame `4–11` | **Hold** | `LBL` / `MDL` | `no_support` `0` điểm sau lọc nền ở `8/8` frame; det cách `148,89–157,93 px`; phủ xe khác `≤ 28,89%` | Loại trừ hoàn toàn che khuất bởi vật cản chưa gán nhãn; nếu xác nhận không có xe thật thì chốt `LBL`/`MDL` và xóa (`Rework`) |
| `05` | `cam01`, frame `12–19` | **Hold** | `chua_kiem` *(nghi `SNS`)* | `calib_step` `0,75°` (`2,21/2,17 → 13,47/12,18 px`, xoay `0,700°`) | Kiểm CVAT tại `cam01` frame `11, 12` trong quỹ `5` lượt dự phòng; nếu đúng chuyển `Rework` (`SNS`) |
| `05` | `track 3 & 8` (nhãn 3D), `14→15` | **Hold** | `chua_kiem` *(nghi `LBL`)* | `implied_speed` `95 / 91 m/s`; ghép chéo còn `0,038 / 0,654 m` (`4,40 ↔ 4,31 m`) | Kiểm CVAT tại frame `14, 15` trong quỹ `5` lượt dự phòng; nếu đúng đổi ID chuyển `Rework` (`LBL`) |
| `05` | `cam03 & cam05`, frame `0–19` | **Hold** | `chua_kiem` | Không cờ camera (`cam03`: `2,55/2,12 px`, `cam05`: `2,07/1,59 px`), chưa kiểm CVAT | Không sửa calib/sync `cam03`, `cam05`; chỉ `Release` sau khi chốt kiểm chứng `track 3/8` |

## 5. Tổng hợp đóng góp và phần nâng cao (nếu có)

- **Đóng góp từng thành viên và 3 câu Exit ticket:**
  - `101` (`P1`) · Nguyễn Văn Bảo: [2A202603104_NguyenVanBao.md](2A202603104_NguyenVanBao.md) — thiết lập repo, `TEAM.md`, `track_health_01..04.csv`, `thresholds.yaml`, xác nhận `flags_01..04.csv`, gắn tag `lock-d27`, chạy hold-out `flags_holdout.csv` và phụ trách Slide 1 & 4.
  - `102` (`P2`) · Vũ Duy Khanh: [2A202603142_VuDuyKhanh.md](2A202603142_VuDuyKhanh.md) — giữ quỹ `14/30` lượt trong `audit_log.csv`, phân tích sâu `check_report.md` (Precision `6/6`, kiểm tra độ nhạy `seq02`, quét độ trễ `f+2`, ghép chéo `seq03/4-6`, kiểm tra che phủ `seq04/90`) và phụ trách Slide 2 & 3.
  - `103` (`P3`) · Nguyễn Tuấn Điệp: [2A202603057_NguyenTuanDiep.md](2A202603057_NguyenTuanDiep.md) — kiểm định CVAT `sequence_03` (`moving_only`, `yaw_flip`), lập `qc6.csv` (15 dòng `seq × cam`) và `decision.md` (đơn vị nhỏ nhất) và phụ trách Slide 5.
  - `104` (`P4`) · Hồ Trung Kiên: [2A202603090_HoTrungKien.md](2A202603090_HoTrungKien.md) — tổng hợp `group_report.md`, thiết kế 6 slide [ket-qua/present.pdf](../../ket-qua/present.pdf) (chỉ dùng bảng/biểu đồ vector, không dán ảnh dữ liệu) và chủ trì phần cộng điểm CVAT.
- **Phần nâng cao · Xưởng tính năng CVAT (+10 điểm cộng):**
  - Hồ sơ đề xuất và kết quả đo: [ket-qua/cvat_features.md](../../ket-qua/cvat_features.md) (4 chỗ đau CVAT thực tế, 4 thẻ tính năng gắn số liệu lỗi thật của nhóm).
  - Công cụ chạy thật (ghép *Đèn tín hiệu camera + Bác sĩ xe đỗ/chạy + Quét độ trễ `f+2` + Bộ định tuyến quỹ 30 lượt + Đóng gói task chỉ chứa frame có cờ*): [ket-qua/tinh-nang/cvat_audit_cockpit.py](../../ket-qua/tinh-nang/cvat_audit_cockpit.py) và báo cáo HTML tự chứa [cockpit_report.html](../../ket-qua/tinh-nang/cockpit_report.html).
  - **Số đo trước / sau trên `sequence_01..04`:** rút số frame cần duyệt từ **`80/80`** xuống **`11/80` frame (giảm `86,25%`)** và lập lịch **`14/30` lượt mở ảnh tối ưu** đủ xác nhận toàn bộ `8` cờ (khớp chặt tổng `14/30` lượt thực tế trong `audit_log.csv` và để dư `16/30` lượt cho kiểm chứng bổ sung & hold-out).
