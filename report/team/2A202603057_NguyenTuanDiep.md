# Báo cáo cá nhân · Nguyễn Tuấn Điệp · 2A202603057

## 1. Thông tin thành viên

- Nguyễn Tuấn Điệp · MSSV 2A202603057 · nhóm N04, lớp K5-L23
- Bí danh P3 (ID 103) · Trưởng QC, phụ trách sequence 03, `qc6.csv` và `decision.md`.

## 2. Phần việc và phân tích hiện có

Tôi phụ trách đề xuất `calib_min_frames=3`, `moving_px=6,0` và `no_support_frames=3` trong [ngưỡng nhóm](../../ket-qua/thresholds.yaml). Ba frame liên tiếp tương đương 0,3 s ở 10 Hz, tránh báo từ 1–2 frame lẻ. Trong 41 track, 25 xe đỗ có tốc độ 0–0,75 m/s và 16 xe chạy 6,77–13,36 m/s; `moving_speed_ms=1,0` tách hai nhóm. Sequence 02 nghi sạch có chênh xe chạy/đỗ 1,36 px trên cam01 khi thử ngưỡng 1 px, còn sequence 03/cam05 có hiệu 9,67 px trong frame 0–9; điều này ủng hộ giữ 6 px. Ba frame dưới 10 điểm giúp tránh kết luận ghost từ một frame che khuất ngắn.

Trên [sequence 03](../../ket-qua/flags_03.csv), bộ kiểm phát bốn cờ: cam05 `moving_only` frame 0–9 (hiệu 9,7 px); track 2 lật yaw 180° ở frame 6–9; track 4 và 6 có bước nhảy tâm khoảng 84 m/s ở frame 11→12. Nếu ghép chéo tâm track 4/6, khoảng cách chỉ còn 0,10/0,06 m, nên nghi đổi ID. Tôi bật `Cuboid orientation` và đối chiếu frame 5–6 của track 2: mũi tên cuboid đảo hướng, trong khi tâm chỉ dịch 0,111 m và kích thước giữ 4,29 × 1,87 m. Nhãn yaw đổi từ −180° ở frame 5 sang 0° suốt frame 6–9 rồi trở về −180° ở frame 10. Kết luận P3: cờ `yaw_flip` đúng; đây là lỗi hướng cuboid/nhãn `LBL` trên track 2 frame 6–9, cần sửa hướng theo cùng đối tượng ở frame 5 và 10 rồi kiểm lại. Ảnh mô phỏng không cho biết riêng đầu xe thật, nên không tự đặt một hướng mới chỉ từ ảnh.

Số đo tôi dùng để tách calibration khỏi đồng bộ là residual xe đỗ/xe chạy trên cùng camera. Sequence 01/cam03 từ frame 8 có hai nhóm cùng lệch 18,78/20,41 px, gợi ý calibration `SNS`. Sequence 03/cam05 frame 0–9 có xe đỗ 2,06 px và xe chạy 12,62 px. Tôi đã cho chạy các frame 0–10 trên cam05 trước khi nhận xét: xe đỗ track 3 nhìn chung khớp khối màu trong ảnh mô phỏng, còn khối màu của xe chạy track 7 tụt phía sau đường viền chiếu; frame 4 là một ví dụ quan sát rõ. Tại frame 12, track 3 lệch nhẹ sang trái so với viền nhưng ở frame kế tiếp lại khớp; track 7 vẫn tụt phía sau viền ở frame 12. Quan sát lặp lại này phù hợp dấu hiệu `moving_only` và ủng hộ giả thuyết lệch thời gian còn sau frame 9. Tôi chưa đo độ lệch pixel riêng từ ảnh ở những frame này; cần đối chiếu timestamp trước khi chốt `SNS` hay `PRC`.

Khi lập QC, tôi sẽ không coi cờ `moving_only` kết thúc ở frame 9 là bằng chứng đồng bộ đã hết lỗi: phép ghép detection với nhãn dịch +2 frame trong `check_report.md` vẫn giảm median 4,98 xuống 1,48 px trên 20 cặp frame 10–17. Điều này thay đổi phạm vi cần kiểm từ riêng đoạn cờ 0–9 sang cả phần sau của cam05. Hiện quyết định cuối vẫn là Hold cho đơn vị chưa xác nhận.

## 3. Bằng chứng và việc còn phải xác nhận

- [track_health_01.csv](../../ket-qua/track_health_01.csv), [track_health_03.csv](../../ket-qua/track_health_03.csv), [flags_03.csv](../../ket-qua/flags_03.csv), [check_report.md](../../ket-qua/check_report.md) là căn cứ số liệu.
- Tôi đã mở job seq03 trong CVAT; nháp QC chỉ lưu cục bộ trong `local/` và không phải phiếu QC nộp. Sau khi kiểm tiếp và có hold-out, tôi hoàn thiện `ket-qua/qc6.csv` cùng `ket-qua/decision.md`.
- Quan sát trực tiếp và chuỗi yaw xác nhận cờ `yaw_flip` track 2, frame 6–9; P1 đã đối chiếu và điền `checked=yes, correct=yes` trong `flags_03.csv` ở commit `36e44b8`. Lượt xem này chưa có trong `audit_log.csv` vì chưa xác định camera cụ thể; P2 đã ghi nhận ở `check_report.md` (`72e4254`) rằng không cộng lượt cho riêng thao tác xem hướng 3D và chỉ tính thêm lượt nếu có mở ảnh camera mới.
- Tôi đã chủ động mở frame 0 và frame 12 để kiểm seq03/cam05. P2 đã ghi tạm bốn lượt cam05 (frame 0, 4, 12, 13) vào `audit_log.csv` và báo 14/30 lượt toàn nhóm ở commit `fd07c43`; lượt phát qua đoạn 0–10 vẫn cần đối soát, nên chưa xem con số này là quỹ cuối và tạm dừng mở ảnh mới của seq03 theo lưu ý của P2. P1 đã đánh dấu cờ `moving_only` là đúng ở commit `dc72ec0`. Hai cờ `implied_speed` của track 4 và 6 (frame 11→12) chưa được tôi kiểm trên CVAT.
- Báo cáo bộ kiểm tra của P2 (`check_report.md`) đã được đồng bộ tại commit `72e4254` với **6/8 cờ đã chốt và precision 6/6** (gồm cả `moving_only` 03/cam05 và `yaw_flip` 03/track 2); chỉ còn 2 cờ `implied_speed` của seq03 chưa chốt và đang chờ mốc `lock-d27` cùng `flags_holdout.csv` để hoàn thiện `qc6.csv` và `decision.md`.

## 4. Exit ticket

1. **Xe đỗ khớp ảnh nhưng xe chạy lệch 10 px. Lỗi nhiều khả năng ở đâu, mã nguyên nhân gì?** Nghi lệch thời gian: xe chạy di chuyển trong khoảng trễ, xe đỗ thì không. Kiểm đồng hồ cảm biến (`SNS`) và phép ghép timestamp (`PRC`) trước khi gán mã gốc cuối.
2. **Vì sao phải khóa ngưỡng trước khi chạy sequence 05?** Vì 05 là tập kiểm tra giữ lại. Nếu nhìn 05 rồi chỉnh ngưỡng, nhóm đã dùng dữ liệu kiểm tra để chọn tham số. Tag `lock-d27` cố định cấu hình và cờ 01–04 trước lần chạy 05 duy nhất.
3. **`implied_speed` báo 80 m/s ở một xe con: hai nguyên nhân và một lượt mở ảnh để phân biệt?** Có thể hai xe đổi ID hoặc một tâm cuboid đặt sai. Với 0,1 s/frame, 80 m/s là bước nhảy 8 m. So tọa độ trước/sau trong nhãn, rồi mở một ảnh tại frame sau ở camera thấy cả hai xe: nếu mỗi box bám đúng xe nhưng ID đổi chéo thì nghi ID swap; nếu một box rời xe và cụm điểm LiDAR thì nghi tâm sai. Nếu bị che khuất, giữ Hold.
