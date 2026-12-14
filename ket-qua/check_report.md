# Báo cáo bộ kiểm tra Camera–LiDAR · Day 27

**N04 · Nhánh A · 41 track · 8 cờ · 7/30 lượt mở ảnh.** Đối chiếu trực quan trong CVAT 3D xác nhận cả hai cờ của sequence 04. Sequence 02 không phát cờ với ngưỡng của nhóm. Sáu cờ còn lại có số đo đối chiếu, đang chờ kết quả xem ảnh từ P1 và P3.

## 1. Bảng đúng/sai theo luật

| Luật | Sequence | Cờ báo | Đã xem 3D | Đúng | Sai | Precision mẫu P2 (đúng/đã xem) | Vị trí |
| --- | --- | ---: | ---: | ---: | ---: | --- | --- |
| calib_step | [01](flags_01.csv#L2) | 1 | 0 | 0 | 0 | — | cam03, frame 8–19 |
| moving_only | [03](flags_03.csv#L2) | 1 | 0 | 0 | 0 | — | cam05, frame 0–9 |
| size_plausible | [04](flags_04.csv#L2) | 1 | 1 | 1 | 0 | 1/1 | Track 5, frame 0–19 |
| size_drift | [01](flags_01.csv#L3), [03](flags_03.csv#L3) | 2 | 0 | 0 | 0 | — | 01/3, frame 10–19 và 03/2, frame 6–9 (`yaw_flip`) |
| implied_speed | [03](flags_03.csv#L4-L5) | 2 | 0 | 0 | 0 | — | Track 4 và 6, frame 11 → 12 |
| no_support | [04](flags_04.csv#L3) | 1 | 1 | 1 | 0 | 1/1 | Track 90, frame 4–11 |
| **Tổng** | **01–04** | **8** | **2** | **2** | **0** | **2/2** | **Còn 6 cờ chưa có lượt xem** |

**Cách tính.** AI đã kiểm tra trực quan cuboid và điểm LiDAR trong giao diện Standard 3D của CVAT 2.85, job `D27-N04-seq04`. Kết quả được đối chiếu với số đo API, nhãn và detection 2D ở cùng frame. Mỗi cờ tính một lần dù mở nhiều ảnh. Dấu — chỉ mẫu số bằng 0. [Hàm `size_drift()`](../scripts/fusion_checks_l2.py) sinh cả `size_drift` và `yaw_flip` nên tính hai dòng trong cùng luật. Hai ID đổi chỗ vẫn là hai cờ riêng.

**Giới hạn.** Các tệp `flags_01.csv` đến `flags_04.csv` của P1 còn trống `checked/correct`. Kết quả 2/2 chỉ tính hai cờ P2 đã kiểm bằng AI. Nhóm chưa chốt precision cho cả bốn sequence. Mỗi luật có dưới 3 cờ nên cần đối chiếu đủ cả 8. Phần trực quan dùng ba góc Top, Side và Front của đám mây điểm. Số liệu camera lấy từ phép đo cục bộ trước đó. Kết quả không thay cho xác nhận cá nhân của học viên. Chạy lại sáu luật trong bộ nhớ với [ngưỡng nhóm](thresholds.yaml) cho đúng 2, 0, 4, 2 cờ theo thứ tự 01–04, khớp cả 8 dòng gốc.

## 2. Bằng chứng từ hai task của P2

Đọc lại hai task 3D cho thấy đủ 20 frame mỗi task, 3 camera mỗi frame. Cả 200 cuboid của 02 và 208 cuboid của 04 khớp vị trí, kích thước và hướng trong nhãn đầu vào. Đây là kiểm tra nạp dữ liệu. Chất lượng nhãn được xét riêng dưới đây.

### Sequence 04 · Hai cờ có căn cứ

| Cờ | Kiểm tra độc lập | Đề xuất cho P1 và QC |
| --- | --- | --- |
| [Track 5 · size_plausible](audit_log.csv#L4-L5) | Cuboid dài 9,50 m ở 20/20 frame, vượt trần lớp Car 3,50 m. Sau lọc nền, mỗi frame còn 357–386 điểm trải 4,77 m dọc trục xe. Trên cam01, bề rộng hình chiếu so với detection lần lượt là 155,44/109,40 px tại frame 0 và 155,95/110,90 px tại frame 19. | **Đúng, hộp quá dài (`LBL`).** Ở frame 0 và 19, góc Top và Side cho thấy cụm điểm chỉ chiếm khoảng nửa chiều dài, thừa cả hai đầu. Góc Front cho thấy bề ngang khớp hơn. Đề xuất chỉnh chiều dài track 5 ở frame 0–19 rồi kiểm lại giới hạn 3–6 m. |
| [Track 90 · no_support](audit_log.csv#L6-L8) | Cả 8 frame từ 4 đến 11 có 0 điểm sau lọc nền. Hộp chiếu nằm trong ảnh. Tâm detection gần nhất cách 157,33 px và 157,93 px trên cam01 tại frame 4 và 11, cách 148,89 px trên cam05 tại frame 8. Cả ba vượt ngưỡng ghép 120 px. | **Đúng, thiếu điểm hỗ trợ.** Mục 11 trong CVAT có `track_id=90`. Ở frame 4, 8 và 11, góc Top hiện lưới điểm nền, Side và Front không có cụm điểm thân xe phía trên đáy. Nghi box ma (`LBL` hoặc `MDL`). Cần loại trừ che khuất trước khi xóa nhãn. |

### Sequence 02 · Đối chứng và thử ngưỡng

[Không có cờ](flags_02.csv) với cấu hình nhóm. [Mười track](track_health_02.csv) đều đủ 20 frame, chiều dài 4,21–4,63 m, độ lệch trung vị từng track 1,4–4,6 px. Track 8 có trung vị cao nhất. [Hai lượt trên cam01](audit_log.csv#L2-L3) cho sai lệch tâm 3,64 px tại frame 0 và 1,42 px tại frame 4. Ở frame 4, bề rộng chiếu 319,16 px sát detection 318,70 px.

**Vì sao giữ `moving_px = 6`?** Thử hạ riêng ngưỡng này xuống 1 px trong bộ nhớ làm 02 phát sinh hai cờ `moving_only` trên cam01 (0–3) và cam03 (0–2). Ở cam01, chênh lệch chỉ 1,36 px. Trên cùng 16 cặp xe chạy × frame, độ lệch tâm trung vị là 3,28 px khi ghép đúng frame, tăng lên 9,40 và 19,54 px khi dịch nhãn thêm 1 và 2 frame. Số liệu ủng hộ ghép đúng thời điểm. Giữ ngưỡng 6 px để tránh báo nhầm do chênh lệch nhỏ. Không thay đổi YAML hoặc cộng cờ thử vào bảng chính. Mẫu này chưa loại trừ mọi lỗi trên 02.

## 3. Căn cứ chọn ba ngưỡng của P2

Trên [02](track_health_02.csv) và [04](track_health_04.csv), 21/21 track có CV kích thước bằng 0 và bước nhảy yaw tối đa 0°. Tốc độ trung vị của 8 xe chạy nằm trong khoảng 8,37–13,14 m/s. Đối chiếu thêm [01](track_health_01.csv) và [03](track_health_03.csv) cho thấy các ngoại lệ sau.

```yaml
size_cv: 0.05     # lý do: 40/41 track có CV ≤ 0,0210. Track 3 của 01 đạt 0,1111.
yaw_jump_deg: 120 # lý do: 40/41 track có bước nhảy tối đa 0°. Track 2 của 03 nhảy 180°.
v_max_car_ms: 50  # lý do: 16 xe chạy có tốc độ trung vị 6,77–13,36 m/s. Hai bước 11 → 12 của 03/4 và 03/6 đạt 84 m/s.
```

- **01, track 3.** Chiều dài tăng từ 4,35 lên 5,44 m ở frame 10 trong khi cụm điểm vẫn trải 4,35 m. Mức tăng 25% vượt ngưỡng 10% (2 × 0,05) so với trung vị ba frame đầu.
- **03, track 2.** Yaw đổi từ −180° sang 0° ở frame 6 rồi về −180° ở frame 10. Cần kiểm hướng đầu xe trong đoạn 6–9.
- **03, track 4 và 6.** Từ frame 11 sang 12, mỗi ID nhảy khoảng 8,44 m trong 0,1 s. Nếu ghép chéo, hai khoảng cách chỉ còn 0,10 và 0,06 m. Nghi đổi ID (`LBL`). Tốc độ trung vị cả track 0,55 và 0,45 m/s che mất bước nhảy này.

## 4. Calibration và đồng bộ · Slide 3

Tách xe chạy bằng `speed_ms > 1`. Trên cùng camera, lấy trung vị khoảng cách tâm theo từng nhóm trong từng frame, sau đó lấy trung vị theo đoạn. Cột cuối lấy trung vị của hiệu từng frame theo đúng `moving_only`, nên có thể khác hiệu của hai cột trước.

| Sequence · camera | Frame | Xe đỗ (px) | Xe chạy (px) | Chạy trừ đỗ (px) |
| --- | --- | ---: | ---: | ---: |
| 01 · cam03 | 0–7 | 1,62 | 3,09 | +0,96 |
| **01 · cam03** | **8–19** | **18,78** | **20,41** | **+2,06** |
| **03 · cam05** | **0–9** | **2,06** | **12,62** | **+9,67** |
| 03 · cam05 | 10–19 | 2,29 | 4,69 | +2,42 |

**Calibration, 01/cam03.** Từ frame 8, cả hai nhóm đều vượt 8,73 px (0,5° với tiêu cự 1.000 px). Trong 12 frame này, xe đỗ track 4 lệch 18,85 px và xe chạy track 9 lệch 20,55 px. Ma trận ngoại tham số đổi khoảng 0,90° ở frame 8. [Cờ 1,10°](flags_01.csv#L2) là góc quy đổi từ độ lệch hình chiếu. Ưu tiên kiểm calibration cam03 từ frame 8 (`SNS`).

**Đồng bộ, 03/cam05.** Trong frame 0–9, xe đỗ track 3 lệch 1,65 px, xe chạy track 7 lệch 10,87 px. [Cờ 9,7 px](flags_03.csv#L2) vượt ngưỡng 6 px trong 10 frame. Ưu tiên kiểm đồng hồ và ghép thời gian (`SNS` hoặc `PRC`).

**Cờ dừng ở frame 9, dấu hiệu lệch thời gian còn sau đó.** Giữ cố định các cặp track chạy × frame có hình chiếu hợp lệ ở cả ba cách ghép. So detection tại frame f với hình chiếu của nhãn tại f, f+1 và f+2. Trên cam05, trung vị giảm từ 11,59 xuống 6,67 rồi 1,69 px trong đoạn 0–9 (33 cặp), từ 4,98 xuống 3,03 rồi 1,48 px trong đoạn 10–17 (20 cặp). Ghép f+2 tốt nhất ở 52/53 cặp, gợi ý lệch khoảng 0,2 s. Không kết luận đã hết lỗi từ frame 10. Hai frame cuối thiếu nhãn f+2 để thử.

## 5. Nhật ký và nội dung Slide 2

[Nhật ký P2](audit_log.csv) có **7 bộ sequence × frame × camera** khác nhau. 02 dùng 2 lượt cho track 8. 04 dùng 2 lượt cho track 5 và 3 lượt cho track 90. Đối chiếu 3D tại 5 frame đã ghi ở 04 không phát sinh lượt ảnh mới. Track 90 đã đủ 3 lượt. Còn 23 lượt theo sổ, dự kiến tối đa 5 cho P1 trên 01, 10 cho P3 trên 03 và 8 cho 05 sau khi khóa ngưỡng. Lượt làm quen T1 không tính vào quỹ.

**Slide 2.** Ở track 5 của 04, hai đầu hộp đều thừa trên góc Top và Side. Hộp dài 9,50 m trong khi cụm điểm chỉ trải 4,77 m. Ví dụ báo nhầm là **thử nghiệm ngưỡng 1 px** trên 02/cam01 ở frame 0–3. Với cấu hình chính thức, P2 kiểm được 2/2 cờ có căn cứ và chưa gặp cờ sai. Ghi rõ hai cấu hình khi trình bày.
