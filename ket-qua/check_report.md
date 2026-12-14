# Báo cáo bộ kiểm tra Camera–LiDAR · Day 27

**N04 · Nhánh A · 41 track · 8 cờ · 7/30 lượt mở ảnh.** Hai cờ của sequence 04 đều có bằng chứng từ số đo và quan sát LiDAR bằng AI trong CVAT 3D. Sequence 02 không phát cờ với ngưỡng của nhóm. Sáu cờ còn lại có số đo đối chiếu, đang chờ kết quả xem ảnh từ P1 và P3.

## 1. Bảng đúng/sai theo luật

| Luật | Sequence | Cờ báo | Đã xem 3D | Đúng | Sai | Precision mẫu P2 (đúng/đã xem) | Vị trí |
| --- | --- | ---: | ---: | ---: | ---: | --- | --- |
| calib_step | [01](flags_01.csv#L2) | 1 | 0 | 0 | 0 | — | cam03, frame 8–19 |
| moving_only | [03](flags_03.csv#L2) | 1 | 0 | 0 | 0 | — | cam05, frame 0–9 |
| size_plausible | [04](flags_04.csv#L2) | 1 | 1 | 1 | 0 | 1/1 | Track 5, frame 0–19 |
| size_drift | [01](flags_01.csv#L3), [03](flags_03.csv#L3) | 2 | 0 | 0 | 0 | — | 01/3, frame 10–19 và 03/2, frame 6–9 (`yaw_flip`) |
| implied_speed | [03](flags_03.csv#L4-L5) | 2 | 0 | 0 | 0 | — | Track 4 và 6, frame 11 → 12 |
| no_support | [04](flags_04.csv#L3) | 1 | 1 | 1 | 0 | 1/1 | Track 90, frame 4–11 |
| **Tổng** | **01–04** | **8** | **2** | **2** | **0** | **2/2** | **6 cờ chờ P1/P3** |

**Cách tính.** AI đã đối chiếu cuboid với điểm LiDAR ở các góc Top, Side và Front trong CVAT 2.85, task `D27-N04-seq04`. Kết quả được đối chiếu với số đo API, nhãn và detection 2D ở cùng frame. Mỗi cờ tính một lần dù mở nhiều ảnh. Dấu — chỉ mẫu số bằng 0. [Hàm `size_drift()`](../scripts/fusion_checks_l2.py) sinh cả `size_drift` và `yaw_flip` nên tính hai dòng trong cùng luật. Hai ID đổi chỗ vẫn là hai cờ riêng.

**Giới hạn.** Các tệp `flags_01.csv` đến `flags_04.csv` của P1 còn trống `checked/correct`. Kết quả 2/2 chỉ tính hai cờ P2 đã kiểm bằng AI. Nhóm chưa chốt precision cho cả bốn sequence. Mỗi luật có dưới 3 cờ nên cần đối chiếu đủ cả 8. Chương trình cục bộ đo độ lệch trên camera. Học viên cần xác nhận riêng trên CVAT trước khi chốt kết quả nhóm. Chạy lại sáu luật trong bộ nhớ với [ngưỡng nhóm](thresholds.yaml) cho đúng 2, 0, 4, 2 cờ theo thứ tự 01–04, khớp cả 8 dòng gốc.

## 2. Bằng chứng từ hai task của P2

Đọc lại hai task 3D cho thấy đủ 20 frame mỗi task, 3 camera mỗi frame. Cả 200 cuboid của 02 và 208 cuboid của 04 khớp vị trí, kích thước và hướng trong nhãn đầu vào. Đây là kiểm tra nạp dữ liệu. Chất lượng nhãn được xét riêng dưới đây.

### Sequence 04 · Hai cờ có căn cứ

| Cờ | Kiểm tra độc lập | Đề xuất cho P1 và QC |
| --- | --- | --- |
| [Track 5 · size_plausible](audit_log.csv#L4-L5) | Cuboid dài 9,50 m ở 20/20 frame, vượt giới hạn chiều dài 6,00 m của lớp Car thêm 3,50 m. Sau lọc nền, mỗi frame còn 357–386 điểm trải 4,77 m dọc trục xe. Trên cam01, bề rộng hình chiếu so với detection lần lượt là 155,44/109,40 px tại frame 0 và 155,95/110,90 px tại frame 19. | **Đúng, hộp quá dài (`LBL`).** Ở frame 0 và 19, góc Top và Side cho thấy cụm điểm chỉ chiếm khoảng nửa chiều dài, thừa cả hai đầu. Ở hai frame này, cụm điểm và hộp cùng rộng 1,77 m, khớp với góc Front. Đề xuất chỉnh chiều dài track 5 ở frame 0–19 rồi kiểm lại giới hạn 3–6 m. |
| [Track 90 · no_support](audit_log.csv#L6-L8) | Cả 8 frame từ 4 đến 11 có 0 điểm sau lọc nền. Hộp chiếu nằm trong ảnh. Tâm detection gần nhất cách 157,33 px và 157,93 px trên cam01 tại frame 4 và 11, cách 148,89 px trên cam05 tại frame 8. Cả ba vượt ngưỡng ghép 120 px. | **Đúng, thiếu điểm hỗ trợ.** Mục 11 trong CVAT có `track_id=90`. Ở frame 4, 8 và 11, góc Top hiện lưới điểm nền, Side và Front không có cụm điểm thân xe phía trên đáy. Nghi box ma (`LBL` hoặc `MDL`). Cần loại trừ che khuất trước khi xóa nhãn. |

### Sequence 02 · Không có cờ với ngưỡng nhóm

[Không có cờ](flags_02.csv) với cấu hình nhóm. [Mười track](track_health_02.csv) đều đủ 20 frame, chiều dài 4,21–4,63 m, độ lệch trung vị từng track 1,4–4,6 px. Track 8 có trung vị cao nhất. [Hai lượt trên cam01](audit_log.csv#L2-L3) cho sai lệch tâm 3,64 px tại frame 0 và 1,42 px tại frame 4. Ở frame 4, bề rộng chiếu 319,16 px sát detection 318,70 px.

**Kiểm tra ngưỡng trên sequence nghi sạch.** Khi hạ riêng `moving_px` từ 6 xuống 1 px trong bộ nhớ, luật `moving_only` báo hai đoạn mới trên cam01 (frame 0–3) và cam03 (0–2). Trên cam01, trung vị theo frame là 1,59 px cho xe đỗ và 2,95 px cho xe chạy. Hiệu từng frame chỉ từ 1,05 đến 1,91 px, trung vị 1,36 px. Cả bốn frame đều vượt 1 px nhưng cách xa 6 px.

Phép thử dùng nhãn và detection 2D có sẵn, không mở thêm ảnh. Với mỗi frame f, giữ nguyên tập detection và thông số camera tại f rồi chiếu nhãn ở ba thời điểm. Mỗi lần đo khoảng cách đến tâm detection gần nhất. Chỉ so sánh các cặp track × frame có tâm hình chiếu trong ảnh ở cả ba lần.

| 02 · cam01 · frame 0–3 | Số cặp | Nhãn f | Nhãn f+1 | Nhãn f+2 | Ghép cùng frame tốt nhất |
| --- | ---: | ---: | ---: | ---: | ---: |
| Xe chạy, track 7–10 | 16 | 3,28 px | 9,40 px | 19,54 px | 12/16 |
| Riêng track 8 | 4 | 3,64 px | 21,03 px | 48,20 px | 4/4 |

Bảng lấy trung vị trực tiếp trên các cặp nên khác trung vị theo frame. Trên track 8, cả ba cách ghép đều chọn cùng một detection trong từng frame. Dịch nhãn làm sai lệch tăng ở cả 4 lần. Vì vậy cờ thử trên cam01 có khả năng báo nhầm. **Giữ 6 px** vì mức này loại được chênh lệch nhỏ trên 02 và vẫn bắt được chênh lệch 9,67 px trên 03. Chưa đủ căn cứ kết luận toàn bộ 02 sạch. Hai cờ thử không tính vào precision và không làm thay đổi [ngưỡng nhóm](thresholds.yaml).

## 3. Căn cứ chọn ba ngưỡng của P2

Trên [02](track_health_02.csv) và [04](track_health_04.csv), 21/21 track có CV kích thước bằng 0 và bước nhảy yaw tối đa 0°. Tốc độ trung vị của 8 xe chạy nằm trong khoảng 8,37–13,14 m/s. Đối chiếu thêm [01](track_health_01.csv) và [03](track_health_03.csv) cho thấy các ngoại lệ sau.

```yaml
size_cv: 0.05     # lý do: 40/41 track có CV ≤ 0,0210. Track 3 của 01 đạt 0,1111.
yaw_jump_deg: 120 # lý do: 40/41 track có bước nhảy tối đa 0°. Track 2 của 03 nhảy 180°.
v_max_car_ms: 50  # lý do: 16 xe chạy có tốc độ trung vị 6,77–13,36 m/s. Hai bước 11 → 12 của 03/4 và 03/6 đạt 84 m/s.
```

- **01, track 3, frame 10–19.** Nghi trôi kích thước (`LBL`). Chiều dài tăng từ 4,35 lên 5,44 m ở frame 10 trong khi cụm điểm vẫn trải 4,35 m. Mức tăng 25% vượt ngưỡng 10% (2 × 0,05) so với trung vị ba frame đầu.
- **03, track 2, frame 6–9.** Nghi lật hướng (`LBL`). Yaw đổi từ −180° sang 0° ở frame 6 rồi về −180° ở frame 10. Cần kiểm hướng đầu xe trong đoạn 6–9.
- **03, track 4 và 6.** Từ frame 11 sang 12, track 4 nhảy 8,45 m và track 6 nhảy 8,44 m trong 0,1 s. Nếu ghép chéo, hai khoảng cách chỉ còn 0,10 và 0,06 m. Nghi đổi ID (`LBL`). Tốc độ trung vị cả track 0,55 và 0,45 m/s che mất bước nhảy này.

## 4. Calibration và đồng bộ · Slide 3

Xe chạy có `speed_ms > 1` m/s. Mỗi ô ghi **xe đỗ / xe chạy** (px). Với từng camera, lấy trung vị khoảng cách tâm của mỗi nhóm trong từng frame, sau đó lấy trung vị theo đoạn. Cả ba camera đều có đủ hai nhóm trong toàn bộ số frame ghi ở mỗi dòng.

| Sequence | Frame | Số frame | cam01 | cam03 | cam05 |
| --- | --- | ---: | ---: | ---: | ---: |
| 01 | 0–7 | 8 | 2,26 / 2,49 | 1,62 / 3,09 | 2,16 / 3,28 |
| 01 | 8–19 | 12 | 2,49 / 1,96 | **18,78 / 20,41** | 2,85 / 1,77 |
| 02 | 0–19 | 20 | 1,70 / 2,29 | 1,92 / 2,68 | 2,38 / 2,50 |
| 03 | 0–9 | 10 | 2,07 / 1,77 | 1,88 / 2,49 | **2,06 / 12,62** |
| 03 | 10–19 | 10 | 2,21 / 1,22 | 2,27 / 2,16 | 2,29 / 4,68 |
| 04 | 0–19 | 20 | 2,54 / 2,58 | 1,79 / 2,97 | 3,10 / 2,46 |

**Calibration, 01/cam03.** Từ frame 8, cả hai nhóm đều vượt 8,73 px (0,5° với tiêu cự 1.000 px). Trong 12 frame này, xe đỗ track 4 lệch 18,85 px và xe chạy track 9 lệch 20,55 px. Ma trận ngoại tham số đổi khoảng 0,90° ở frame 8. [Cờ 1,10°](flags_01.csv#L2) là góc quy đổi từ độ lệch hình chiếu. Trên cam01 và cam05, cả bốn trung vị cùng đoạn đều dưới 3 px. Ưu tiên kiểm calibration riêng cam03 từ frame 8 (`SNS`).

**Đồng bộ, 03/cam05.** Trong frame 0–9, xe đỗ track 3 lệch 1,65 px, xe chạy track 7 lệch 10,87 px. Luật lấy hiệu chạy trừ đỗ ở từng frame rồi lấy trung vị của 10 hiệu. Kết quả là 9,67 px, làm tròn thành [9,7 px](flags_03.csv#L2). Cả 10 hiệu đều vượt 6 px. Sau frame 9, trung vị của hiệu giảm còn 2,42 px. Ưu tiên kiểm đồng hồ và ghép thời gian (`SNS` hoặc `PRC`).

**Cờ dừng ở frame 9, dấu hiệu lệch thời gian còn sau đó.** Giữ cố định các cặp track chạy × frame có hình chiếu hợp lệ ở cả ba cách ghép. So detection tại frame f với hình chiếu của nhãn tại f, f+1 và f+2. Trên cam05, trung vị giảm từ 11,59 xuống 6,67 rồi 1,69 px trong đoạn 0–9 (33 cặp), từ 4,98 xuống 3,03 rồi 1,48 px trong đoạn 10–17 (20 cặp). Ghép f+2 tốt nhất ở 52/53 cặp. Nếu loại 5 cặp mà detection gần nhất thay đổi khi dịch nhãn, f+2 vẫn tốt nhất ở 47/48 cặp. Kết quả gợi ý lệch khoảng 0,2 s. Không kết luận đã hết lỗi từ frame 10. Hai frame cuối thiếu nhãn f+2 để thử.

## 5. Nhật ký và bàn giao cho nhóm

[Nhật ký P2](audit_log.csv) có **7 bộ sequence × frame × camera** khác nhau. 02 dùng 2 lượt cho track 8. 04 dùng 2 lượt cho track 5 và 3 lượt cho track 90. Đối chiếu 3D tại 5 frame đã ghi ở 04 không phát sinh lượt ảnh mới. Track 90 đã đủ 3 lượt. Còn 23 lượt theo sổ, dự kiến tối đa 5 cho P1 trên 01, 10 cho P3 trên 03 và 8 cho 05 sau khi khóa ngưỡng. Lượt làm quen T1 không tính vào quỹ.

**P1 · Đề xuất sau khi học viên kiểm lại.** Đối chiếu [dòng 2 của flags_04](flags_04.csv#L2) với [lượt 04/5](audit_log.csv#L4-L5) và [dòng 3](flags_04.csv#L3) với [lượt 04/90](audit_log.csv#L6-L8). Nếu kết quả trùng khớp, P1 ghi `checked=yes`, `correct=yes` cho từng dòng. Với track 90, kết luận chỉ xác nhận thiếu điểm hỗ trợ. [flags_02](flags_02.csv) chỉ có tiêu đề.

**P3 · Slide 2**

| Ví dụ | Vị trí và số đo | Kết luận |
| --- | --- | --- |
| Cờ đúng trong mẫu P2 | 04, track 5, cam01, frame 0 và 19. Chiều dài hộp 9,50 m so với cụm điểm 4,77 m. Độ rộng chiếu / detection lần lượt 155,44 / 109,40 px và 155,95 / 110,90 px. | Hộp quá dài suốt frame 0–19 (`LBL`). |
| Nghi báo sai khi thử 1 px | 02, cam01, frame 0–3. Chênh lệch xe chạy và xe đỗ 1,36 px. Riêng track 8, độ lệch tăng từ 3,64 lên 48,20 px khi dịch nhãn +2 frame (4 cặp). | Ghép cùng frame tốt nhất cả 4 lần. Giữ 6 px. |

**Precision mẫu P2** là `size_plausible` 1/1 và `no_support` 1/1, tổng 2/2. Bốn luật còn lại chưa có mẫu xem. **Chưa có cờ sai chính thức được xác nhận.** Nếu P1 hoặc P3 xác nhận cờ sai trong sáu cờ còn lại, dùng dòng nhật ký tương ứng thay ví dụ thử ngưỡng và cập nhật bảng mục 1.
