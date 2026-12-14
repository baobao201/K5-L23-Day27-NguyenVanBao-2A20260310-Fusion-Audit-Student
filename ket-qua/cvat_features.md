# Xưởng tính năng CVAT · Nhóm N04

Tài liệu đề xuất và hiện thực hóa công cụ cho phần điểm cộng **Xưởng tính năng CVAT** (Nhóm `N04`, `K5-L23`, `SEED = 004`). Hướng dẫn tham chiếu: [ngay-27/nang-cao-cvat.md](../ngay-27/nang-cao-cvat.md).
Chỉ ghi số tổng hợp và mã nguồn; không dán ảnh dữ liệu hay ảnh chụp CVAT.

## Nhật ký chỗ đau khi dùng CVAT

| # | Đang làm gì | Tốn bao nhiêu (click / giây / frame phải lướt) | Mong CVAT làm gì | Bản trả phí có chưa? |
| --- | --- | --- | --- | --- |
| 1 | Tìm đúng frame nghi ngờ trong 4 sequence thực hành (mỗi seq 20 frame × 3 camera) | Lướt tuần tự tối đa **80 frame** (~15–20 giây/frame mở và chuyển 3 góc cam) để không sót đoạn lỗi | Hiển thị bảng đèn tín hiệu frame × camera và lọc task chỉ giữ đúng frame có cờ | Có một phần (*Automatic QA / Reports*) |
| 2 | Phân biệt lỗi calibration vs lệch đồng bộ thời gian bằng mắt trên từng camera | Mở luân phiên 3 panel `cam01/cam03/cam05` và dò từng xe đỗ vs xe chạy (~4–6 click đổi đối tượng/frame) | Tự tách độ lệch trung vị giữa xe đỗ và xe chạy theo camera ngay trên giao diện | Chưa (chỉ thảo luận ở `cvat#11396`, `cvat#5227`) |
| 3 | Kiểm soát quỹ mở ảnh của nhóm (tối đa 30 lượt, ≤ 10/seq, ≤ 3/track) khi 4 người làm song song | Phải nhắn tin duyệt tay từng lượt và kiểm chéo `audit_log.csv` (~30–60 giây/lượt) | Bộ định tuyến tự gợi ý danh sách lượt tối ưu kèm cảnh báo chạm trần 30 / 10 / 3 | Có một phần (*Audit logs*) |
| 4 | Phát hiện box quá dài / trôi kích thước / box ma không điểm LiDAR | Đổi 3 góc Top / Side / Front trong CVAT 3D (~3–5 click/track) để đo kích thước và đếm điểm bằng mắt | Hiện cảnh báo số điểm LiDAR trong box và chênh lệch kích thước so với trung vị track | Chưa (`cvat#6417`, thiếu checker vật lý) |

## Thẻ 1 · Đèn tín hiệu camera & Bác sĩ xe đỗ / xe chạy

| Mục | Nội dung |
| --- | --- |
| Nguồn | Lỗi nhãn + chỗ đau số 2 trong nhật ký |
| Lỗi thật hoặc chỗ đau hôm nay | `sequence_01` · `cam03` · frame `8–19` (xe đỗ `track 4` lệch `18,78 px`, xe chạy `track 9` lệch `20,41 px`, góc xoay `0,900°`/`1,10°` → `SNS`) và `sequence_03` · `cam05` · frame `0–9` (xe đỗ `track 3` lệch `2,06 px`, xe chạy `track 7` lệch `12,62 px`, chênh `9,67 px` → `SNS/PRC`) |
| Họ lỗi | `calibration` / `đồng bộ` |
| Người gán nhãn đang khổ ở đâu | Khi thấy khung 2D chiếu lệch trên ảnh camera, người xem phải tự so sánh nhiều xe đỗ và xe chạy qua 3 cửa sổ camera mới biết lỗi do góc camera hay do trễ thời gian. |
| Hành vi mong muốn trong CVAT | Khi mở job 3D đa camera, CVAT hiển thị dải đèn tín hiệu Xanh / Vàng / Đỏ theo `frame × camera` và tách sẵn độ lệch trung vị `xe đỗ / xe chạy` để người duyệt nhảy thẳng tới frame khởi phát lỗi và kết luận đúng nguyên nhân gốc. |
| CVAT hiện có | Từ v2.84.0 đã chiếu cuboid 3D lên ảnh ngữ cảnh camera dựa trên `cvat-image-meta`. |
| Còn thiếu | Chưa có HUD tổng hợp độ lệch đa camera theo thời gian và tách nhóm theo vận tốc ([cvat#11396](https://github.com/cvat-ai/cvat/issues/11396), [cvat#5227](https://github.com/cvat-ai/cvat/issues/5227)). |
| Tier | ⭐⭐ (ghép ⭐ Đèn tín hiệu camera + ⭐⭐ Bác sĩ xe đỗ/chạy + ⭐⭐⭐ Quét độ trễ `f+2`) |

## Thẻ 2 · Bộ định tuyến lượt mở ảnh & Task chỉ chứa frame nghi ngờ

| Mục | Nội dung |
| --- | --- |
| Nguồn | Chỗ đau số 1 & 3 trong nhật ký |
| Lỗi thật hoặc chỗ đau hôm nay | Tổng 8 cờ trên `sequence_01..04` nằm rải rác trên 80 frame (`seq01`: 2 cờ, `seq02`: 0 cờ, `seq03`: 4 cờ, `seq04`: 2 cờ); nếu lướt thủ công tốn 80 frame và dễ vượt trần `3 lượt/track` (như `seq04/track 90` đã chạm `3/3` lượt trong `audit_log.csv`). |
| Họ lỗi | `thao tác CVAT` / quản lý ngân sách mắt người |
| Người gán nhãn đang khổ ở đâu | Nhóm dễ mở trùng hoặc mở dư lượt trên một track/sequence trong khi bỏ sót đại diện xe đỗ/xe chạy để chứng minh calibration vs đồng bộ. |
| Hành vi mong muốn trong CVAT | Khi nhận `flags_0N.csv`, hệ thống xếp hạng đúng các bộ `(seq, frame, track_id, cam)` tối thiểu bảo đảm mỗi luật được xem đủ đại diện và đóng gói task chỉ chứa các frame bị gắn cờ để người duyệt không phải lướt 20 frame. |
| CVAT hiện có | Hỗ trợ tạo task 3D từ zip theo danh sách frame chọn lọc qua `cvat-sdk`. |
| Còn thiếu | Bản Community chưa có hàng đợi QA theo cờ tự động (*Automatic verification and QA*) và chưa có bộ đếm ngân sách lượt mở ảnh theo `track_id`. |
| Tier | ⭐⭐ (ghép Bộ định tuyến lượt mở ảnh + Task chỉ chứa frame nghi ngờ) |

## Thẻ 3 · Máy dò bóng ma & Cờ kích thước thời gian thực trong CVAT 3D

| Mục | Nội dung |
| --- | --- |
| Nguồn | Lỗi nhãn + chỗ đau số 4 trong nhật ký |
| Lỗi thật hoặc chỗ đau hôm nay | `sequence_04` · `track 90` · frame `4–11` (`0` điểm LiDAR sau lọc nền, detection gần nhất cách `148,89–157,93 px` ngoài gate `120 px`), `sequence_04` · `track 5` · frame `0–19` (`l = 9,50 m` so với cụm điểm `4,77 m`), và `sequence_01` · `track 3` · frame `10–19` (`l` trôi `+25%` từ `4,35 m` lên `5,44 m`, `size_cv = 0,1111`). |
| Họ lỗi | `ghost` (`no_support`) / `size drift` / `size_plausible` |
| Người gán nhãn đang khổ ở đâu | CVAT 3D không báo khi kích thước một cuboid phình bất thường so với đầu track hoặc khi bên trong cuboid không có điểm LiDAR sau lọc mặt đường. |
| Hành vi mong muốn trong CVAT | Khi người gán nhãn chỉnh cuboid trong 3D workspace, CVAT hiển thị ngay số điểm LiDAR nằm trong box (trừ nền) và cảnh báo nếu `l, w, h` lệch quá `10%` so với trung vị track hoặc vượt dải lớp `Car (3–6 m)`. |
| CVAT hiện có | Cho phép xem góc Top / Side / Front và chỉnh thuộc tính cuboid từng frame. |
| Còn thiếu | Thiếu ràng buộc kích thước vật cứng theo track và bộ đếm điểm hỗ trợ thời gian thực ([cvat#6417](https://github.com/cvat-ai/cvat/issues/6417), hướng dẫn Voxel51). |
| Tier | ⭐⭐ |

## Thẻ 4 · Chống lật hướng & Cảnh báo đổi ID tức thời

| Mục | Nội dung |
| --- | --- |
| Nguồn | Lỗi nhãn trên `sequence_03` |
| Lỗi thật hoặc chỗ đau hôm nay | `sequence_03` · `track 2` · frame `6–9` (`max_yaw_jump_deg = 180,0°`, đổi từ `-180°` sang `0°`) và `sequence_03` · `track 4 & 6` · frame `11 → 12` (bước nhảy `8,45 m` và `8,44 m` trong `0,1 s` → `84 m/s`, ghép chéo còn `0,10 m` và `0,06 m`). |
| Họ lỗi | `yaw lật` / `ID swap` (`implied_speed`) |
| Người gán nhãn đang khổ ở đâu | Khi xem `track_health_03.csv`, tốc độ trung vị cả track của `track 4` (`0,55 m/s`) và `track 6` (`0,45 m/s`) che mất cú nhảy `84 m/s` ở frame `11 → 12`, còn trong CVAT người gán nhãn dễ lật nhầm đầu/đuôi cuboid `180°` khi nội suy. |
| Hành vi mong muốn trong CVAT | Khi chuyển frame hoặc nối track, CVAT khóa hướng đầu xe không cho nhảy > `120°` khi vận tốc `≤ 1 m/s` và cảnh báo ngay nếu tâm hai frame liên tiếp suy ra vận tốc > `50 m/s`. |
| CVAT hiện có | Cho phép nội suy cuboid theo track qua các keyframe. |
| Còn thiếu | Thiếu kiểm tra ràng buộc động học (gia tốc / vận tốc tối đa / lật yaw `180°`) ngay khi lưu track. |
| Tier | ⭐ / ⭐⭐ |

---

## Tính năng đã làm thật: Ghép Thẻ 1 + Thẻ 2 (`CVAT Audit Cockpit`)

Nhóm hiện thực hóa công cụ **`ket-qua/tinh-nang/cvat_audit_cockpit.py`** ghép **3 tính năng**:
1. **Bộ định tuyến lượt mở ảnh** (đọc `flags_01..04.csv`, `track_health_01..04.csv`, `thresholds.yaml`, `audit_log.csv`) để lập lịch mở ảnh tối thiểu tuân thủ trần `≤ 30` tổng / `≤ 10` mỗi sequence / `≤ 3` mỗi track.
2. **Đèn tín hiệu camera + Bác sĩ xe đỗ/chạy + Quét độ trễ `f, f+1, f+2`** (tự kích hoạt khi truyền `--data` chứa `sequence_01..04`, tuyệt đối không động tới `sequence_05`).
3. **Đóng gói task CVAT chỉ chứa frame nghi ngờ** (tùy chọn `--build-flagged-zips <thư-mục-ngoài-repo>`).

**Chạy lại (1 dòng lệnh từ gốc repo, ≤ 5 dòng):**

```bash
python ket-qua/tinh-nang/cvat_audit_cockpit.py --data data --ket-qua ket-qua --out ket-qua/tinh-nang/cockpit_report.html
```

*(Nếu chạy trên máy chưa giải nén `data/`, bỏ qua `--data` hoặc giữ nguyên lệnh — script tự động chạy chế độ `ket-qua/` và xuất đầy đủ kế hoạch lượt mở ảnh mà không lỗi. Có thể thêm `--build-flagged-zips ../d27-cvat-flagged` để xuất bộ zip CVAT 3D chỉ chứa các frame có cờ ra ngoài repo.)*

**Đầu ra:**
- Tệp HTML tự chứa **`ket-qua/tinh-nang/cockpit_report.html`** (mở bằng trình duyệt: xem thẻ KPI, bảng định tuyến lượt mở ảnh tối ưu, và bảng đèn tín hiệu 20 frame × 3 camera + chẩn đoán xe đỗ/chạy + kết quả quét độ trễ `f+2` khi chạy kèm `--data`).
- Bảng tóm tắt trực tiếp trên terminal (`stdout`) nêu rõ số frame cần xem và số lượt tối ưu cho từng `sequence_01..04`.

**Số đo trước / sau (chỉ tính trên `sequence_01..04`):**

| Sequence | Trước (cách duyệt tuần tự / thủ công) | Sau (có `CVAT Audit Cockpit`) | Ghi chú |
| --- | --- | --- | --- |
| 01 | Lướt tối đa **20/20** frame (60 ảnh cam) để rà `calib_step` & `size_drift` | Mở đúng **3/20** frame (`[8, 10, 19]`), **4** lượt xem ảnh tối ưu (2 lượt `calib_step` xe đỗ/chạy + 2 lượt `size_drift`) | Giảm `85,0%` số frame phải duyệt (`17/20` frame) |
| 02 | Lướt **20/20** frame dù sạch (nhóm đã dùng 2 lượt đối chứng ở `audit_log.csv`) | **0/20** frame nghi ngờ (**0** lượt bắt buộc; chỉ đối chứng nếu cần kiểm ngưỡng) | Xác nhận nhanh sequence sạch từ `flags_02.csv` + đèn Xanh |
| 03 | Lướt tối đa **20/20** frame để tìm 4 cờ (`moving_only`, `yaw_flip`, 2 `implied_speed`) | Mở đúng **3/20** frame (`[0, 6, 12]`), **5** lượt xem ảnh tối ưu | Giảm `85,0%` số frame phải duyệt, đủ 100% cờ |
| 04 | Lướt tối đa **20/20** frame để soi `track 5` & `track 90` (nhóm đã dùng 5 lượt) | Mở đúng **5/20** frame (`[0, 4, 7, 11, 19]`), **5** lượt xem ảnh tối ưu | Khớp chính xác ngân sách `5` lượt cho `seq04` (`≤ 10`) |
| **Tổng 01–04** | **80/80 frame** · tối đa **30/30 lượt** nếu mở dàn trải | **11/80 frame** (giảm **86,25%**) · **14/30 lượt** tối ưu (đối chiếu nhật ký thực tế `audit_log.csv` ghi nhận **14/30 lượt**, chừa **16/30 lượt** cho kiểm chứng bổ sung & `seq05`) | `≤ 3` lượt/track, `≤ 5` lượt/seq |

**Giới hạn đã biết:**
- Phần *Đèn tín hiệu camera* và *Quét độ trễ* phụ thuộc vào tập `detections_2d.json` và ngưỡng ghép `match_gate_px = 120 px`; trường hợp box ma không có detection gần (như `seq04/track 90`) cần kết hợp `no_support` và 1–3 lượt mở ảnh để loại trừ che khuất.
- Phép chiếu dùng mô hình lỗ kim như CVAT (`project_box`), chưa mô phỏng méo ống kính ở sát rìa ảnh.
- Công cụ chỉ hỗ trợ ra quyết định và định tuyến trên `sequence_01..04`; không tự động sửa nhãn gốc và không chạy trên `sequence_05` trước tag `lock-d27`.

**Dùng AI?** Có: dùng AI hỗ trợ viết script Python `cvat_audit_cockpit.py` và kiểm tra logic số liệu (tuyệt đối không đưa ảnh camera vào AI); nhóm kiểm gợi ý bằng cách chạy trực tiếp script trên `ket-qua/` thực tế và chạy bộ kiểm tra giả lập `labels.json`/`calib_log.json`/`detections_2d.json`/`lidar/*.pcd` khớp schema `fusion_checks_l2.py` để xác nhận chẩn đoán đúng cả lỗi `CALIBRATION (SNS)`, `TIME-SYNC (SNS/PRC)` và xuất zip CVAT hợp lệ.

**Tốn lượt mở ảnh?** Không (`0` lượt phát sinh thêm từ công cụ vì chỉ tính toán trên số liệu và hình chiếu).
