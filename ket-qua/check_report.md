# Báo cáo bộ kiểm tra Camera–LiDAR · Day 27

**N04 · Nhánh A · 41 track · 8 cờ · 14/30 lượt đã ghi.** P1 đã xác nhận 6 cờ đúng, mỗi sequence 01, 03 và 04 có 2 cờ đã chốt. Sequence 02 không phát cờ. Hai cờ tốc độ của 03 còn chờ kiểm. Số lượt phát lại trên cam05 còn phải đối chiếu (mục 5).

## 1. Bảng đúng/sai theo luật

| Luật | Sequence | Cờ báo | Đã xem và chốt | Đúng | Sai | Precision (đúng/đã xem) | Vị trí và trạng thái |
| --- | --- | ---: | ---: | ---: | ---: | --- | --- |
| calib_step | [01](flags_01.csv#L2) | 1 | 1 | 1 | 0 | 1/1 | cam03, frame 8–19, P1 xác nhận |
| moving_only | [03](flags_03.csv#L2) | 1 | 1 | 1 | 0 | 1/1 | cam05, frame 0–9, P1 xác nhận sau khi đối chiếu P2 và P3 |
| size_plausible | [04](flags_04.csv#L2) | 1 | 1 | 1 | 0 | 1/1 | Track 5, frame 0–19, P1 xác nhận |
| size_drift | [01](flags_01.csv#L3), [03](flags_03.csv#L3) | 2 | 2 | 2 | 0 | 2/2 | Đã chốt 01/3, frame 10–19 và 03/2, frame 6–9 (`yaw_flip`) |
| implied_speed | [03](flags_03.csv#L4-L5) | 2 | 0 | 0 | 0 | — | Track 4 và 6, frame 11 → 12, P3 chưa kiểm ảnh |
| no_support | [04](flags_04.csv#L3) | 1 | 1 | 1 | 0 | 1/1 | Track 90, frame 4–11, P1 xác nhận thiếu điểm |
| **Tổng** | **01–04** | **8** | **6** | **6** | **0** | **6/6** | **Đã chốt 6/8 cờ** |

**Cách tính.** Mẫu số chỉ gồm các dòng có `checked=yes` và `correct=yes|no` trong tệp cờ của P1. Mỗi cờ tính một lần dù xem nhiều frame. Dấu — nghĩa là chưa có mẫu đã chốt. [Hàm `size_drift()`](../scripts/fusion_checks_l2.py) sinh cả `size_drift` và `yaw_flip`. Hai ID nghi đổi chỗ là hai cờ riêng. Mỗi luật có dưới 3 cờ nên nhóm cần kiểm đủ cả 8.

**Nguồn đối chiếu.** [P1](../report/team/2A202603104_NguyenVanBao.md#L36-L41) xác nhận 01 trên CVAT và 04 dựa trên bằng chứng của P2. Với 04, AI đối chiếu cuboid và điểm LiDAR ở góc Top, Side và Front trong CVAT 2.85. Chương trình cục bộ tính số đo camera từ nhãn và detection 2D. P1 cũng đã duyệt [cờ đồng bộ của 03](flags_03.csv#L2) sau khi đối chiếu với [quan sát của P3](../report/team/2A202603057_NguyenTuanDiep.md#L14) và nhật ký. Việc duyệt dựa trên bằng chứng P2 cung cấp cho 04 chưa xác nhận học viên đã tự xem lại từng ảnh. Chạy lại sáu luật trong bộ nhớ với [ngưỡng nhóm](thresholds.yaml) cho 2, 0, 4, 2 cờ theo thứ tự 01–04, khớp 8 dòng gốc trước khi điền kết quả duyệt.

## 2. Bằng chứng từ hai task của P2

Đọc lại hai task 3D cho thấy đủ 20 frame mỗi task, 3 camera mỗi frame. Cả 200 cuboid của 02 và 208 cuboid của 04 khớp vị trí, kích thước và hướng trong nhãn đầu vào. Đây là kiểm tra nạp dữ liệu. Chất lượng nhãn được xét riêng dưới đây.

### Sequence 04 · Hai cờ có căn cứ

| Cờ | Kiểm tra độc lập | Đề xuất cho P1 và QC |
| --- | --- | --- |
| [Track 5 · size_plausible](audit_log.csv#L4-L5) | Cuboid dài 9,50 m ở 20/20 frame, vượt giới hạn chiều dài 6,00 m của lớp Car thêm 3,50 m. Sau lọc nền, mỗi frame còn 357–386 điểm trải 4,77 m dọc trục xe. Trên cam01, bề rộng hình chiếu so với detection lần lượt là 155,44/109,40 px tại frame 0 và 155,95/110,90 px tại frame 19. | **Đúng, hộp quá dài (`LBL`).** Ở frame 0 và 19, góc Top và Side cho thấy cụm điểm chỉ chiếm khoảng nửa chiều dài, thừa cả hai đầu. Ở hai frame này, cụm điểm và hộp cùng rộng 1,77 m, khớp với góc Front. Đề xuất chỉnh chiều dài track 5 ở frame 0–19 rồi kiểm lại giới hạn 3–6 m. |
| [Track 90 · no_support](audit_log.csv#L6-L8) | Cả 8 frame từ 4 đến 11 có 0 điểm sau lọc nền. Hộp chiếu nằm trong ảnh. Tâm detection gần nhất cách 157,33 px và 157,93 px trên cam01 tại frame 4 và 11, cách 148,89 px trên cam05 tại frame 8. Cả ba vượt ngưỡng ghép 120 px. | **Đúng, thiếu điểm hỗ trợ.** Mục 11 trong CVAT có `track_id=90`. Ở frame 4, 8 và 11, góc Top hiện lưới điểm nền, Side và Front không có cụm điểm thân xe phía trên đáy. Nghi box ma (`LBL` hoặc `MDL`). Cần loại trừ che khuất trước khi xóa nhãn. |

**Thử sửa riêng chiều dài track 5.** Trên bản sao trong bộ nhớ, P2 đổi 9,50 m thành 4,77 m theo độ trải điểm LiDAR, giữ nguyên tâm, hướng, chiều rộng và chiều cao. Sau lọc nền với biên hộp 0,10 m như [hàm đếm điểm](../scripts/day27_geometry.py#L100-L105), hộp mới giữ đúng tập điểm cũ ở 20/20 frame, tổng cộng 7.443 điểm. Cờ `size_plausible` biến mất khi chạy lại luật trên bản sao.

| Camera | Số cặp trước và sau | Trung vị sai số tuyệt đối về bề rộng (px) | Trung vị khoảng cách tâm (px) |
| --- | ---: | ---: | ---: |
| cam01 | 20 | 46,62 → 0,86 | 9,34 → 1,23 |
| cam05 | 20 | 46,45 → 0,66 | 7,77 → 1,48 |

Cả 40/40 phép chiếu vẫn ghép với cùng detection gần nhất và giảm cả hai sai số. Trên cam03, tâm hộp nằm ngoài mép phải ở cả hai cấu hình trong 20/20 frame nên không tính vào bảng. Kết quả ủng hộ [đề xuất Rework](decision.md) riêng chiều dài. P2 giữ nguyên nhãn gốc, task CVAT và tệp cờ.

**Track 90 có bị xe khác che hết không?** Trên 8 frame từ 4 đến 11, cam01 và cam05 cho 16 hình chiếu hợp lệ. Cam03 không thấy hộp. Với từng hình chiếu, P2 tính diện tích phần giao với hợp các hình chữ nhật chiếu từ mọi cuboid khác rồi chia cho diện tích hộp 90. Mức phủ cao nhất là 28,89% trên cam01 và 28,53% trên cam05. Ngay cả khi tính cả các hộp ở phía sau, riêng các xe đã gán nhãn cũng không che kín vùng chiếu.

Ở mỗi frame, P2 bỏ điểm thấp hơn hoặc bằng đáy hộp 90 cộng 0,20 m. Với mỗi điểm còn lại, P2 kéo tia từ gốc LiDAR qua điểm đó. Chỉ đếm điểm nằm giữa gốc LiDAR và giao điểm đầu tiên của tia với hộp 90. Có 20–33 điểm như vậy mỗi frame. Trong 8 frame, cả 208 điểm đều nằm trong hộp của track 1 (118 điểm) hoặc track 3 (90 điểm) khi tính biên 0,10 m. Phép thử không phát hiện thêm vật cản ngoài hai xe này ở các tia có điểm trả về. Vùng thiếu điểm vẫn có thể có vật cản. Giữ [Hold cho track 90](decision.md) và dùng lại ba ảnh đã ghi để kiểm trước khi quyết định xóa.

### Sequence 02 · Không có cờ với ngưỡng nhóm

[Không có cờ](flags_02.csv) với cấu hình nhóm. [Mười track](track_health_02.csv) đều đủ 20 frame, chiều dài 4,21–4,63 m, độ lệch trung vị từng track 1,4–4,6 px. Track 8 có trung vị cao nhất. [Hai lượt trên cam01](audit_log.csv#L2-L3) cho sai lệch tâm 3,64 px tại frame 0 và 1,42 px tại frame 4. Ở frame 4, bề rộng chiếu 319,16 px sát detection 318,70 px.

**Đối chiếu với [phiếu QC](qc6.csv#L5-L7).** Sau lọc nền, 200/200 cuboid có 336–618 điểm hỗ trợ. Với các tâm hình chiếu nằm trong ảnh, 441/441 trường hợp có detection gần nhất trong ngưỡng ghép 120 px. Bảng dùng 20 frame mỗi camera, không mở thêm ảnh.

| Camera | Số tâm ghép được | Trung vị theo frame cao nhất (px) | Hiệu chạy trừ đỗ cao nhất (px) | Số tâm lệch trên 8,73 px |
| --- | ---: | ---: | ---: | ---: |
| cam01 | 170 | 3,16 | 2,32 | 1 |
| cam03 | 131 | 3,60 | 4,48 | 3 |
| cam05 | 140 | 4,13 | 4,32 | 0 |

Cả 4 ngoại lệ đều ở track 8, trên cam01 tại frame 8 và cam03 tại frame 8–10. Ở cam03 frame 10, track 8 lệch 18,72 px nhưng trung vị toàn frame chỉ 1,40 px. Luật `calib_step` xét trung vị của cả frame. Không frame nào vượt 8,73 px và không hiệu chạy trừ đỗ nào vượt 6 px. Ghép theo tâm gần nhất chưa xác minh đúng đối tượng. [Quyết định Hold](decision.md) vẫn phù hợp khi chưa có mẫu xem đại diện cho cả ba camera.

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

- **01, track 3, frame 10–19.** [P1 xác nhận trôi kích thước](audit_log.csv#L10-L11) trên cam01 (`LBL`). Chiều dài tăng từ 4,35 lên 5,44 m ở frame 10 trong khi cụm điểm vẫn trải 4,35 m. Mức tăng 25% vượt ngưỡng 10% (2 × 0,05) so với trung vị ba frame đầu.
- **03, track 2, frame 6–9.** [P3 xác nhận lật hướng](../report/team/2A202603057_NguyenTuanDiep.md#L12) (`LBL`) khi bật `Cuboid orientation`. Giữa frame 5 và 6, tâm chỉ dịch 0,111 m trên mặt phẳng ngang, chiều dài và rộng giữ nguyên 4,29 × 1,87 m. Yaw đổi từ −180° sang 0° ở frame 6 rồi về −180° ở frame 10. Hai mốc 5 và 10 là căn cứ kiểm lại hướng. Ảnh mô phỏng chưa đủ để tự xác định đầu xe. P1 đã chốt [cờ này](flags_03.csv#L3) theo kết quả đối chiếu của P3.
- **03, track 4 và 6.** Từ frame 11 sang 12, track 4 nhảy 8,45 m và track 6 nhảy 8,44 m trong 0,1 s. Nếu ghép chéo, hai khoảng cách chỉ còn 0,10 và 0,06 m. Nghi đổi ID (`LBL`). Tốc độ trung vị cả track 0,55 và 0,45 m/s che mất bước nhảy này.

### Kiểm hai cờ tốc độ của 03 mà không mở ảnh mới

P2 thử đổi chéo hai ID từ frame 12 đến 19 trong bộ nhớ, giữ nguyên vị trí và kích thước từng hộp. Bảng so sánh tốc độ ở bước 11 → 12. Số điểm LiDAR sau lọc nền đi theo cùng vị trí vật lý qua hai frame.

| ID ở frame 11 → 12 nếu ghép chéo | Tọa độ x (m) | Điểm LiDAR | Giữ ID gốc (m/s) | Ghép chéo (m/s) |
| --- | --- | --- | ---: | ---: |
| 4 → 6 | 23,03 → 23,09 | 348 → 365 | 84,46 | 0,99 |
| 6 → 4 | 31,54 → 31,48 | 354 → 375 | 84,44 | 0,61 |

Trên cùng 38 bước của hai track, số bước vượt 50 m/s giảm từ 2 xuống 0. Sau khi ghép chéo, mỗi xe giữ nguyên ba kích thước trong 20 frame, tốc độ lớn nhất là 1,14 m/s. Kết quả ủng hộ đổi ID (`LBL`). Phép thử giữ nguyên nhãn gốc và hai dòng cờ.

**P3 có thể kiểm lại ngay, 0 lượt mới.** Dùng [03/cam05, frame 12 đã ghi](audit_log.csv#L14) và đối chiếu ID ở hai vị trí trên với nhãn số frame 11. Track 4 và 6 ở frame 12 lệch tâm lần lượt 0,65 và 3,00 px so với detection. Hộp track 6 bị cắt ở mép trái. Nếu ảnh chưa đủ rõ, chỉ xem thêm điểm và cuboid 3D ở frame 11–12 khi đã ẩn các camera. Chưa đủ bằng chứng thì giữ Hold. P2 sẽ bổ sung nhận xét vào dòng đã có sau khi P3 xác nhận, P1 chốt từng cờ riêng.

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

**Calibration, 01/cam03.** Từ frame 8, cả hai nhóm đều vượt 8,73 px (0,5° với tiêu cự 1.000 px). Trong 12 frame này, xe đỗ track 4 lệch 18,85 px và xe chạy track 9 lệch 20,55 px. Ma trận ngoại tham số đổi khoảng 0,90° ở frame 8. [Cờ 1,10°](flags_01.csv#L2) là góc quy đổi từ độ lệch hình chiếu. Trên cam01 và cam05, cả bốn trung vị cùng đoạn đều dưới 3 px. Tại [frame 8](audit_log.csv#L9), P1 ghi nhận track 4 lệch 18,97 px và track 9 lệch 21,33 px trong cùng ảnh. P1 xác nhận lỗi calibration riêng cam03 từ frame 8 (`SNS`).

**Đồng bộ, 03/cam05.** Trong frame 0–9, xe đỗ track 3 lệch 1,65 px, xe chạy track 7 lệch 10,87 px. Luật lấy hiệu chạy trừ đỗ ở từng frame rồi lấy trung vị của 10 hiệu. Kết quả là 9,67 px, làm tròn thành [9,7 px](flags_03.csv#L2). Cả 10 hiệu đều vượt 6 px. Sau frame 9, trung vị của hiệu giảm còn 2,42 px. Ưu tiên kiểm đồng hồ và ghép thời gian (`SNS` hoặc `PRC`).

**Quan sát của P3.** [Trên cam05](audit_log.csv#L12-L15), P3 thấy xe chạy tụt sau viền ở frame 4 và 12. Đối chiếu bằng số đo ở frame 4, xe đỗ track 3 lệch 0,97 px còn xe chạy track 7 lệch 11,11 px. Tại frame 12, track 3 lệch 6,09 px và track 7 lệch 5,21 px. Đến frame 13, track 3 chỉ còn lệch 0,54 px. Frame 12 riêng lẻ không tách được hai nhóm. P1 đã đánh dấu `checked=yes`, `correct=yes` cho đoạn 0–9. Cần đối chiếu timestamp để phân biệt lỗi đồng hồ cảm biến với lỗi ghép dữ liệu.

**Cờ dừng ở frame 9, dấu hiệu lệch thời gian còn sau đó.** Giữ cố định các cặp track chạy × frame có hình chiếu hợp lệ ở cả ba cách ghép. So detection tại frame f với hình chiếu của nhãn tại f, f+1 và f+2. Trên cam05, trung vị giảm từ 11,59 xuống 6,67 rồi 1,69 px trong đoạn 0–9 (33 cặp), từ 4,98 xuống 3,03 rồi 1,48 px trong đoạn 10–17 (20 cặp). Ghép f+2 tốt nhất ở 52/53 cặp. Nếu loại 5 cặp mà detection gần nhất thay đổi khi dịch nhãn, f+2 vẫn tốt nhất ở 47/48 cặp. Kết quả gợi ý lệch khoảng 0,2 s. Không kết luận đã hết lỗi từ frame 10. Hai frame cuối thiếu nhãn f+2 để thử.

## 5. Nhật ký và quỹ mở ảnh

Mỗi bộ `sequence, frame, camera` mới chiếm một dòng theo [quy định lượt xem](../README.md#L155). Cột `track_id` ghi xe chính, xe đối chứng trong cùng ảnh được ghi ở `finding`. Lượt làm quen T1 và phép tính từ dữ liệu số không tính lượt.

| Sequence | Người xem | Lượt đã ghi | Bằng chứng |
| --- | --- | ---: | --- |
| [01](audit_log.csv#L9-L11) | P1 | 3 | [4 nhận xét của P1](../report/team/2A202603104_NguyenVanBao.md#L42-L46) dùng 3 ảnh. Xe đỗ 4 và xe chạy 9 cùng ở frame 8 trên cam03. Track 3 có 2 lượt trên cam01. |
| [02](audit_log.csv#L2-L3) | P2 | 2 | Track 8, cam01, frame 0 và 4. |
| [03](audit_log.csv#L12-L15) | P3 | 4 | Cam05, frame 0, 4, 12 và 13. Track 7 có 3 lượt chính, track 3 có 1 lượt chính. |
| [04](audit_log.csv#L4-L8) | P2 | 5 | Track 5 có 2 lượt, track 90 đã đủ 3 lượt. |
| **Tổng** | **P1–P3** | **14/30** | **16 lượt còn lại theo sổ, chờ đối soát 03.** |

**Phần còn chờ ở 03**

- P3 xác nhận mở riêng frame 0 và 12 trong báo cáo ở commit `6078340`. [Bản QC của P3](../report/team/2A202603057_NguyenTuanDiep.md#L25) giữ nguyên 4 lượt tạm ghi. Để tránh bỏ sót, nhật ký tạm tính thêm [frame 4 và frame ngay sau 12](../report/team/2A202603057_NguyenTuanDiep.md#L14) vì P3 có mô tả cụ thể. Các số px trong bốn dòng này do P2 tính từ dữ liệu số.
- P3 cũng cho phát đoạn 0–10 trên cam05. Cần xác định các frame thực sự hiển thị và cách tính lượt phát lại. Nếu cả đoạn đều tính, 11 ảnh cộng frame 12 và 13 là **13 lượt trên 03**, vượt trần 10. Chín frame còn lại trong đoạn chưa có thông tin riêng để ghi. Trong lúc đối soát, chỉ dùng lại ảnh đã ghi hoặc xem riêng 3D theo mục 3.
- P3 đã xác nhận hướng cuboid đổi ở frame 5–6, nhưng chưa xác định camera trong lần kiểm hướng (bàn giao `6078340`). Chỉ tính thêm lượt nếu đã mở ảnh camera mới. Không cộng lượt cho riêng thao tác xem hướng 3D. Hai cờ đổi ID ở frame 11 → 12 vẫn chờ kiểm. Không suy ra lượt đã xem từ kế hoạch của công cụ P4.

### Đối chiếu lịch đề xuất với nhật ký

Trong [bản demo của Kiên](tinh-nang/cockpit_report.html) ở commit `6a8e991`, công cụ đề xuất **14 lần kiểm tra track trên 11 ảnh khác nhau**. Ba ảnh có hai track cùng được đề xuất là 01/cam03 frame 8, 03/cam05 frame 0 và 03/cam01 frame 12. Khi tính quỹ, mỗi ảnh chỉ tính một lần.

So theo bộ `sequence, frame, camera`, **8/11 ảnh đề xuất trùng với nhật ký**. Việc trùng ảnh chưa chứng minh từng track trên đó đã được kiểm. Nhật ký vẫn có **14/30 lượt tạm ghi**. Ba ảnh chỉ có trong lịch đề xuất cần xử lý như sau.

- **03/cam01, frame 6 và 12.** Chưa có xác nhận mở hai ảnh này. Ở frame 12, ảnh đã ghi là **cam05**. Để kiểm lại ID 4 và 6, dùng ảnh đó hoặc góc nhìn 3D như mục 3.
- **04/cam05, frame 7.** P2 đã kiểm giữa đoạn tại [frame 8](audit_log.csv#L7). Track 90 đã đủ 3/3 lượt nên không mở thêm frame 7.

### T4 · Sequence 05, tách riêng khỏi precision 01–04

[P1 báo đã chạy một lần](../report/team/2A202603104_NguyenVanBao.md#L37-L41) sau tag `lock-d27` (`b2254d3`). P2 đối chiếu [ngưỡng](thresholds.yaml) với tag và đọc [kết quả P1 đã đẩy](flags_holdout.csv) ở commit `657c714`. Ngưỡng khớp bản khóa. Ba dòng cờ chưa có `checked/correct`. Hiện chưa có lượt mở ảnh 05 nào được bàn giao cho P2.

| Cờ | Phạm vi | Số đo do P1 cung cấp | Điểm cần đối chiếu |
| --- | --- | --- | --- |
| [calib_step](flags_holdout.csv#L2) | cam01, frame 12–19 | Cờ 0,75°. Xe đỗ / xe chạy từ 2,21 / 2,17 px lên 13,47 / 12,18 px. | So xe đỗ và xe chạy trên cam01 trước và sau bước 11 → 12. |
| [implied_speed](flags_holdout.csv#L3-L4) | Track 3 và 8, frame 14 → 15 | Hai cờ 95 và 91 m/s. Khoảng nhảy 9,459 và 9,089 m giảm còn 0,038 và 0,654 m khi ghép chéo. | Kiểm vị trí hai xe và tính liên tục của ID trên cùng camera thấy cả hai, ưu tiên cam03 hoặc cam05 nếu phù hợp. |

**Quỹ chung cho P1 và P4 trên 05.** Tạm dành tối đa **5 lượt mới cho cả hai người cộng lại**, mỗi track tối đa 3. Từ 16 lượt còn trên sổ, dự phòng 9 frame phát lại và tối đa 2 ảnh kiểm hướng chưa rõ camera ở 03. Phần dự phòng không thay đổi trần 10 lượt mỗi sequence. Ưu tiên cam01 ở frame 11 và 12, sau đó kiểm cả hai ID ở frame 14 và 15. Chỉ dùng lượt thứ năm nếu còn nghi vấn. Phối hợp để tránh mở trùng. P2 ghi theo lượt thực tế khi nhận đủ `seq, frame, track_id, cam, reviewer, reason, finding`.

## 6. Số liệu bàn giao Kiên (P4) cho slide và báo cáo nhóm

**Slide 2 · Cờ đúng và nguy cơ báo nhầm**

| Ví dụ | Vị trí và số đo | Kết luận |
| --- | --- | --- |
| Cờ đúng đã chốt | 04, track 5, cam01, frame 0 và 19. Chiều dài hộp 9,50 m so với cụm điểm 4,77 m. Độ rộng chiếu / detection lần lượt 155,44 / 109,40 px và 155,95 / 110,90 px. | Hộp quá dài suốt frame 0–19 (`LBL`). |
| Nghi báo sai khi thử 1 px | 02, cam01, frame 0–3. Chênh lệch xe chạy và xe đỗ 1,36 px. Riêng track 8, độ lệch tăng từ 3,64 lên 48,20 px khi dịch nhãn +2 frame (4 cặp). | Ghép cùng frame tốt nhất cả 4 lần. Giữ 6 px. |

Đã đối chiếu [slide 2–3](present.pdf) của Kiên ở commit `6a8e991` với bảng mục 1 và 4. Cả 6 dòng precision và 36 số đo trung vị đều khớp. **Precision 6/6 trên 6/8 cờ đã chốt.** Chưa có cờ sai chính thức. Ghi rõ ví dụ 1 px là thử nghiệm riêng. Nếu 03 có cờ sai được xác nhận, thay ví dụ thử bằng cờ đó và cập nhật mẫu số.

**Slide 3 · Calibration và đồng bộ.** Dùng bảng ba camera ở mục 4. Ở 01/cam03 từ frame 8, xe đỗ và xe chạy cùng lệch 18,78 và 20,41 px. Ở 03/cam05 trong frame 0–9, xe đỗ lệch 2,06 px còn xe chạy lệch 12,62 px. P1 đã xác nhận cả hai cờ. Với cam05, nguyên nhân cụ thể còn chờ đối chiếu timestamp.

**Khi trình bày.** Trên slide 3, “sạch” ở 02 chỉ có nghĩa là không phát cờ với bộ ngưỡng đã khóa. Cả ba camera của 02 vẫn [giữ Hold](qc6.csv#L5-L7). Mức 9,67 px là trung vị của 10 hiệu theo frame. Mức 4,68 px dùng đủ 10 frame từ 10–19, còn phép thử 4,98 → 1,48 px chỉ so cùng 20 cặp ở frame 10–17.
