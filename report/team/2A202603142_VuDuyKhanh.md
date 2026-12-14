# Báo cáo cá nhân · Vũ Duy Khanh · 2A202603142

## 1. Thông tin thành viên

- Họ tên **Vũ Duy Khanh** · MSSV **2A202603142**
- Email `khanhvd.ldm.0299@gmail.com` · GitHub `@o0DzeroK0o`
- Lớp K5-L23 · Nhóm N04 · Nhánh A · P2 (ID 102)
- Trưởng nhật ký và phụ trách báo cáo bộ kiểm tra. Phân tích sequence 02 và 04, tổng hợp lượt xem của nhóm và chuẩn bị số liệu slide 2–3 cho Kiên (P4).

## 2. Phần việc và đóng góp

### Ba ngưỡng tôi đề xuất

Cả 21 track của sequence 02 và 04 đều có hệ số biến thiên kích thước bằng 0 và không có bước nhảy góc. Sau khi đối chiếu thêm 20 track của sequence 01 và 03, tôi đề xuất giữ ba [ngưỡng nhóm](../../ket-qua/thresholds.yaml) dưới đây.

| Ngưỡng giữ lại | Bằng chứng |
| --- | --- |
| `size_cv = 0.05` | 40/41 track có CV tối đa 0,0210. Track 3 của 01 đạt 0,1111. Chiều dài thay đổi 25% so với ba frame đầu, vượt mức 10% mà luật dùng để báo cờ. |
| `yaw_jump_deg = 120` | 40/41 track có bước nhảy lớn nhất 0°. Riêng track 2 của 03 nhảy 180°, đoạn bị gắn cờ là frame 6–9. |
| `v_max_car_ms = 50` | Trong 02 và 04, tốc độ trung vị của 8 xe chạy nằm trong 8,37–13,14 m/s. Ở 03, tốc độ suy ra từ bước nhảy tâm ở frame 11 → 12 của track 4 và 6 đều xấp xỉ 84 m/s. |

### Một cờ đã kiểm và điều khiến tôi đổi cách đánh giá

Nếu chỉ nhìn `size_cv = 0`, tôi sẽ xếp track 5 của sequence 04 cùng nhóm xe có kích thước ổn định. Khi đối chiếu chiều dài, tôi đổi thứ tự ưu tiên và đưa track này lên đầu danh sách kiểm tra. Cuboid dài **9,50 m** trong 20 frame, dài hơn giới hạn **6,00 m** của lớp Car tới **3,50 m**. Một hộp có thể giữ nguyên kích thước sai suốt cả track.

Trên cam01 ở frame 0 và 19, chương trình đo được hình chiếu rộng 155,44 và 155,95 px, trong khi detection rộng 109,40 và 110,90 px. Ở cả hai frame, cụm điểm LiDAR dài 4,77 m và rộng 1,77 m. Bề ngang khớp với hộp. Trong CVAT 3D, AI quan sát thấy hai đầu hộp nhô ra ở góc Top và Side. Tôi đánh giá [cờ `size_plausible`](../../ket-qua/flags_04.csv#L2) có căn cứ và đề xuất sửa riêng chiều dài track 5, frame 0–19 (`LBL`).

### Đối chứng cho slide 2

Với sequence 02, thử hạ `moving_px` từ 6 xuống 1 px làm cam01 báo `moving_only` ở frame 0–3. Chênh lệch giữa hai nhóm chỉ 1,36 px. Riêng track 8, ghép cùng frame cho sai lệch nhỏ nhất ở 4/4 cặp. Dịch nhãn thêm hai frame làm trung vị tăng từ 3,64 lên 48,20 px. Tôi đề xuất giữ 6 px và chỉ dùng ví dụ này để minh họa nguy cơ báo nhầm. Hai cờ chính thức của P2 chưa có trường hợp nào được xác nhận sai.

### Dấu hiệu phân biệt calibration và đồng bộ

Tôi tin nhất vào thay đổi của xe đỗ so với xe chạy trên cùng camera. Ở sequence 01, cam03, từ frame 8, xe đỗ và xe chạy cùng lệch mạnh, lần lượt 18,78 và 20,41 px. Hai nhóm trên hai camera còn lại đều dưới 3 px. [P1 xác nhận lỗi calibration](../../ket-qua/flags_01.csv#L2) riêng cam03 (`SNS`). Với sequence 03, cam05, frame 0–9, xe đỗ chỉ lệch 2,06 px trong khi xe chạy lệch 12,62 px. Ghép detection với nhãn muộn hơn hai frame làm trung vị giảm từ 4,98 còn 1,48 px trên cùng 20 cặp xe và frame trong đoạn 10–17 (`SNS` hoặc `PRC`). Vì thế tôi đề xuất kiểm tiếp thời gian ghép ảnh ngay cả khi bộ kiểm tra đã ngừng báo cờ.

## 3. Bằng chứng

- [Bảng sức khỏe 02](../../ket-qua/track_health_02.csv) và [04](../../ket-qua/track_health_04.csv) làm căn cứ chọn ngưỡng. Đọc lại hai task CVAT qua API cho thấy 200/200 cuboid của 02 và 208/208 cuboid của 04 khớp nhãn gốc. Nhãn được giữ nguyên trong bài kiểm định.
- [Nhật ký, dòng 2–3](../../ket-qua/audit_log.csv#L2-L3) ghi hai lượt đối chứng trên 02, track 8. [Dòng 4–8](../../ket-qua/audit_log.csv#L4-L8) ghi năm lượt trên 04 cho track 5 và 90. Trong CVAT, mục 11 mang thuộc tính `track_id=90`. Ở frame 4, 8 và 11, góc Top cho thấy lưới điểm nền, còn Side và Front không có cụm điểm thân xe. Số liệu xác nhận 0 điểm hỗ trợ trong 8 frame. Đây là bằng chứng cho [cờ `no_support`](../../ket-qua/flags_04.csv#L3), còn giả thuyết box ma cần loại trừ che khuất.
- [Dòng 9–11](../../ket-qua/audit_log.csv#L9-L11) ghi 3 lượt từ 4 nhận xét của Bảo. Hai xe ở frame 8 trên cam03 dùng chung một ảnh. Tôi giữ track 4 làm xe chính và ghi track 9 trong phát hiện để tránh đếm trùng.
- [Dòng 12–15](../../ket-qua/audit_log.csv#L12-L15) ghi 4 frame trên cam05 từ [báo cáo của Điệp](2A202603057_NguyenTuanDiep.md#L14-L25). Điệp chủ động mở frame 0 và 12. Tôi tạm tính cả frame 4 và 13 vì có mô tả riêng, rồi tính lại độ lệch từng xe từ nhãn và detection. Nhật ký hiện có **14/30 lượt**, gồm 7 lượt của tôi. Số lượt phát lại đoạn 0–10 và camera khi kiểm hướng track 2 ở frame 5–6 vẫn chờ xác nhận.
- [Báo cáo bộ kiểm tra](../../ket-qua/check_report.md) tổng hợp 6 luật và số liệu slide 2–3. P1 đã xác nhận 2 cờ của [01](../../ket-qua/flags_01.csv), 2 cờ [`moving_only` và `yaw_flip` của 03](../../ket-qua/flags_03.csv#L2-L3) và 2 cờ của [04](../../ket-qua/flags_04.csv). Precision hiện là **6/6** với **6/8 cờ đã chốt**. [Điệp xác nhận lật hướng track 2](2A202603057_NguyenTuanDiep.md#L12). Tôi kiểm lại chuỗi nhãn và thấy yaw đảo 180° dù tâm xe chỉ dịch 0,111 m từ frame 5 sang 6. Hai cờ tốc độ của track 4 và 6 còn chờ kiểm ảnh.
- Tôi bổ sung hai phép đối chiếu cho [quyết định QC](../../ket-qua/decision.md). Trên 02, cả 4/441 trường hợp lệch trên 8,73 px đều thuộc track 8. Trên 04, các hộp đã gán nhãn khác chỉ phủ tối đa 28,89% vùng chiếu của track 90. Tôi giữ riêng phần số đo vì vẫn cần kiểm tra mẫu camera trên 02 và khả năng có vật cản chưa gán nhãn trên 04.
- Tôi thử rút chiều dài track 5 của 04 xuống 4,77 m trên bản sao. Hộp vẫn giữ đúng 7.443 điểm qua 20 frame. Cả 40 phép chiếu trên cam01 và cam05 đều giảm sai số bề rộng và tâm. Khi kiểm khả năng che khuất track 90, cả 208 điểm nằm trước hộp trên các tia cắt hộp đều thuộc vùng của track 1 hoặc 3 với biên 0,10 m. Tôi vẫn giữ đề xuất Hold cho track 90 vì LiDAR có vùng thiếu điểm.
- Ở T4, tôi đối chiếu ngưỡng trong tag `lock-d27` với bản sinh [ba cờ hold-out](../../ket-qua/flags_holdout.csv) do Bảo bàn giao. Tôi giữ riêng kết quả 05 và tạm dành 5 lượt cho Bảo và Kiên dùng chung. Số lượt này chưa tính vào nhật ký khi chưa có thông tin mở ảnh thực tế.
- Tôi đối chiếu [slide 2–3](../../ket-qua/present.pdf) với bảng 6 luật và 36 số đo theo camera. Khi kiểm quỹ cho phần demo của Kiên ở commit `6a8e991`, tôi thấy [14 đề xuất theo track](../../ket-qua/tinh-nang/cockpit_report.html) chỉ cần 11 ảnh khác nhau. Trong đó 8 ảnh trùng nhật ký. Tôi giữ nguyên số lượt đã ghi và dùng lại frame 8 của 04/cam05 khi cần kiểm track 90 vì đã đủ 3 lượt.
- AI hỗ trợ tính toán, đọc các góc nhìn LiDAR trong CVAT 3D của 04 và soạn báo cáo. Chương trình cục bộ chạy lại sáu luật trên 01–04, đối chiếu với tám dòng cờ, kiểm tra nhãn, số điểm và khoảng cách tới detection 2D. Quan sát camera của 01 và 03 do P1 và P3 báo lại. Phần kiểm tra camera của P2 dùng số đo cục bộ.

## 4. Exit ticket

1. **Xe đỗ khớp ảnh nhưng xe chạy lệch 10 px. Lỗi nhiều khả năng ở đâu, mã nguyên nhân gì?**

   Tôi nghi camera và LiDAR lệch thời điểm. Xe đỗ gần như giữ nguyên vị trí trong khoảng trễ, còn xe chạy đã đi thêm một đoạn. Tôi kiểm tra thêm xe nhanh và xe chậm trên cùng camera. Nếu độ lệch tăng theo chuyển động, tôi kiểm tra đồng hồ cảm biến (`SNS`) và cách ghép mốc thời gian khi xử lý dữ liệu (`PRC`).

2. **Vì sao phải khóa ngưỡng trước khi chạy sequence 05?**

   Sequence 05 dùng để xem các ngưỡng chọn từ 01–04 hoạt động thế nào trên dữ liệu mới. Nếu thấy kết quả rồi chỉnh ngưỡng, nhóm đã dùng chính tập kiểm tra để chọn tham số. Tag `lock-d27` lưu đúng cấu hình để coach đối chiếu với lần chạy duy nhất của 05.

3. **Cờ `implied_speed` báo 80 m/s ở một xe con. Hai nguyên nhân có thể, và một lượt mở ảnh để phân biệt.**

   Hai khả năng là hai xe bị đổi ID hoặc tâm cuboid bị đặt nhầm. Với nhịp 0,1 giây, 80 m/s tương ứng quãng nhảy 8 m. Tôi lấy tọa độ hai ID ở frame trước từ nhãn, rồi mở đúng một ảnh tại frame sau trên camera thấy cả hai vị trí. Nếu hai hộp đều khớp xe và cụm điểm nhưng mỗi ID chuyển sang xe kia, tôi nghi đổi ID. Nếu một hộp rơi vào khoảng trống trong khi xe vẫn ở gần vị trí cũ, tôi nghi đặt sai tâm. Khi xe bị che, tôi giữ kết luận ở mức chưa đủ bằng chứng.
