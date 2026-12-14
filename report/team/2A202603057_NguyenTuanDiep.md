# Báo cáo cá nhân · Nguyễn Tuấn Điệp · 2A202603057

## 1. Thông tin thành viên

- Nguyễn Tuấn Điệp · MSSV 2A202603057 · nhóm N04, lớp K5-L23
- Bí danh P3 (ID 103) · Trưởng QC, phụ trách sequence 03, `qc6.csv` và `decision.md`.

## 2. Phần việc và phân tích hiện có

Tôi phụ trách đề xuất `calib_min_frames=3`, `moving_px=6,0` và `no_support_frames=3` trong [ngưỡng nhóm](../../ket-qua/thresholds.yaml). Ba frame liên tiếp tương đương 0,3 s ở 10 Hz, tránh báo từ 1–2 frame lẻ. Trong 41 track, 25 xe đỗ có tốc độ 0–0,75 m/s và 16 xe chạy 6,77–13,36 m/s; `moving_speed_ms=1,0` tách hai nhóm. Sequence 02 nghi sạch có chênh xe chạy/đỗ 1,36 px trên cam01 khi thử ngưỡng 1 px, còn sequence 03/cam05 có hiệu 9,67 px trong frame 0–9; điều này ủng hộ giữ 6 px. Ba frame dưới 10 điểm giúp tránh kết luận ghost từ một frame che khuất ngắn.

Trên [sequence 03](../../ket-qua/flags_03.csv), bộ kiểm phát bốn cờ: cam05 `moving_only` frame 0–9 (hiệu 9,7 px); track 2 lật yaw 180° ở frame 6–9; track 4 và 6 có bước nhảy tâm khoảng 84 m/s ở frame 11→12. Nếu ghép chéo tâm track 4/6, khoảng cách chỉ còn 0,10/0,06 m, nên nghi đổi ID. Tôi bật `Cuboid orientation` và đối chiếu frame 5–6 của track 2: mũi tên cuboid đảo hướng, trong khi tâm chỉ dịch 0,111 m và kích thước giữ 4,29 × 1,87 m. Nhãn yaw đổi từ −180° ở frame 5 sang 0° suốt frame 6–9 rồi trở về −180° ở frame 10. Kết luận P3: cờ `yaw_flip` đúng; đây là lỗi hướng cuboid/nhãn `LBL` trên track 2 frame 6–9, cần sửa hướng theo cùng đối tượng ở frame 5 và 10 rồi kiểm lại. Ảnh mô phỏng không cho biết riêng đầu xe thật, nên không tự đặt một hướng mới chỉ từ ảnh.

Số đo tôi dùng để tách calibration khỏi đồng bộ là residual xe đỗ/xe chạy trên cùng camera. Sequence 01/cam03 từ frame 8 có hai nhóm cùng lệch 18,78/20,41 px, gợi ý calibration `SNS`. Sequence 03/cam05 frame 0–9 có xe đỗ 2,06 px và xe chạy 12,62 px. Tôi đã cho chạy các frame 0–10 trên cam05 trước khi nhận xét: xe đỗ track 3 nhìn chung khớp khối màu trong ảnh mô phỏng, còn khối màu của xe chạy track 7 tụt phía sau đường viền chiếu; frame 4 là một ví dụ quan sát rõ. Tại frame 12, track 3 lệch nhẹ sang trái so với viền nhưng ở frame kế tiếp lại khớp; track 7 vẫn tụt phía sau viền ở frame 12. Quan sát lặp lại này phù hợp dấu hiệu `moving_only` và ủng hộ giả thuyết lệch thời gian còn sau frame 9. Tôi chưa đo độ lệch pixel riêng từ ảnh ở những frame này; cần đối chiếu timestamp trước khi chốt `SNS` hay `PRC`.

Khi lập QC, tôi sẽ không coi cờ `moving_only` kết thúc ở frame 9 là bằng chứng đồng bộ đã hết lỗi: phép ghép detection với nhãn dịch +2 frame trong `check_report.md` vẫn giảm median 4,98 xuống 1,48 px trên 20 cặp frame 10–17. Điều này thay đổi phạm vi cần kiểm từ riêng đoạn cờ 0–9 sang cả phần sau của cam05. Vì vậy trong bản QC cuối, `03/cam05` vẫn giữ **Hold** (kèm yêu cầu đối chiếu timestamp và phạm vi sau frame 9), đồng thời các đơn vị chưa kiểm xác nhận trên CVAT (`sequence_02`, `03/track 4–6`, `sequence_05`) đều giữ **Hold** trung thực có điều kiện thay vì tự suy là sạch.

## 3. Bằng chứng và sản phẩm bàn giao P3

- **Sản phẩm chính của P3:** [ket-qua/qc6.csv](../../ket-qua/qc6.csv) (đủ 15 cặp `sequence_01..05 × cam01/03/05`, đúng 9 cột mẫu) và [ket-qua/decision.md](../../ket-qua/decision.md) (ra quyết định theo đơn vị nhỏ nhất, tách lỗi calibration/sync riêng camera khỏi lỗi nhãn 3D chung 3 camera).
- **Căn cứ số liệu:** [track_health_01.csv](../../ket-qua/track_health_01.csv), [track_health_03.csv](../../ket-qua/track_health_03.csv), [flags_01..04.csv](../../ket-qua/flags_03.csv), [flags_holdout.csv](../../ket-qua/flags_holdout.csv), [audit_log.csv](../../ket-qua/audit_log.csv) và [check_report.md](../../ket-qua/check_report.md) (đối chiếu tới commit `03c63c9`, sau tag `lock-d27` tại `b2254d3`).
- **Tóm tắt quyết định QC cuối:**
  - `Rework` có xác nhận: `01/cam03` frame `8–19` (`SNS`, `1,10°`, `18,78/20,41 px`), `01/track 3` frame `10–19` (`LBL`, dài `+25%`), `03/track 2` frame `6–9` (`LBL`, `yaw_flip 180°`), `04/track 5` frame `0–19` (`LBL`, dài `9,50 m` vs `4,77 m`).
  - `Hold` có điều kiện rõ ràng: `03/cam05` (đã xác nhận dấu hiệu đồng bộ `9,7 px`, tạm ghi `PRC` trong cặp `SNS`/`PRC`, chờ đối chiếu timestamp và phạm vi sau frame 9); `03/track 4–6` bước `11→12` (`84 m/s`, ghép chéo `0,10/0,06 m`, chờ kiểm không tốn thêm lượt theo hướng dẫn P2 ở `93fabbd`); `04/track 90` frame `4–11` (`0` điểm, cần loại trừ che khuất trước khi xóa); `sequence_02` (chưa đủ lượt xác nhận 3 camera); `sequence_05` hold-out (`cam01` frame `12–19` nghi `calib_step 0,75°` và `track 3/8` bước `14→15` nghi đổi ID `95/91 m/s`, giữ `Hold` chờ P1/P4 kiểm trong quỹ 5 lượt dự phòng của P2).
- **Trạng thái đối soát nhật ký `seq03`:** Quan sát trực tiếp và chuỗi yaw xác nhận cờ `yaw_flip` track 2, frame `6–9`; P1 đã điền `checked=yes, correct=yes` ở commit `36e44b8`, P2 đã đồng bộ `check_report.md` lên **6/8 cờ đã chốt, precision 6/6** (`72e4254`) và ghi nhận không cộng lượt cho riêng thao tác xem hướng 3D nếu không mở ảnh camera mới. Trên `03/cam05`, P2 tạm ghi 4 lượt (frame 0, 4, 12, 13; tổng nhóm `14/30` lượt), đoạn phát `0–10` vẫn chờ đối soát nên tiếp tục tạm dừng mở ảnh mới cho `seq03`.
- **Sử dụng AI:** AI chỉ hỗ trợ tổng hợp số liệu, đối chiếu tệp CSV/báo cáo của nhóm và kiểm cấu trúc phiếu QC (không đưa ảnh dữ liệu vào AI); mọi con số đều kiểm chéo với `flags_*.csv`, `check_report.md` và `python -m labkit --checkpoint submit`.

## 4. Exit ticket

1. **Xe đỗ khớp ảnh nhưng xe chạy lệch 10 px. Lỗi nhiều khả năng ở đâu, mã nguyên nhân gì?** Nghi lệch thời gian: xe chạy di chuyển trong khoảng trễ, xe đỗ thì không. Kiểm đồng hồ cảm biến (`SNS`) và phép ghép timestamp (`PRC`) trước khi gán mã gốc cuối.
2. **Vì sao phải khóa ngưỡng trước khi chạy sequence 05?** Vì 05 là tập kiểm tra giữ lại. Nếu nhìn 05 rồi chỉnh ngưỡng, nhóm đã dùng dữ liệu kiểm tra để chọn tham số. Tag `lock-d27` cố định cấu hình và cờ 01–04 trước lần chạy 05 duy nhất.
3. **`implied_speed` báo 80 m/s ở một xe con: hai nguyên nhân và một lượt mở ảnh để phân biệt?** Có thể hai xe đổi ID hoặc một tâm cuboid đặt sai. Với 0,1 s/frame, 80 m/s là bước nhảy 8 m. So tọa độ trước/sau trong nhãn, rồi mở một ảnh tại frame sau ở camera thấy cả hai xe: nếu mỗi box bám đúng xe nhưng ID đổi chéo thì nghi ID swap; nếu một box rời xe và cụm điểm LiDAR thì nghi tâm sai. Nếu bị che khuất, giữ Hold.
