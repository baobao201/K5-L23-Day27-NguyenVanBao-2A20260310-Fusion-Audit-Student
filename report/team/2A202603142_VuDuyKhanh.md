# Báo cáo cá nhân · Vũ Duy Khanh · 2A202603142

## 1. Thông tin thành viên

- Họ tên **Vũ Duy Khanh** · MSSV **2A202603142**
- Email `khanhvd.ldm.0299@gmail.com` · GitHub `@o0DzeroK0o`
- Lớp K5-L23 · Nhóm N04 · Nhánh A · P2 (ID 102)
- Trưởng nhật ký và phụ trách báo cáo bộ kiểm tra. Phân tích sequence 02, 04 và chuẩn bị nội dung slide 2–3.

## 2. Phần việc và đóng góp

### Ba ngưỡng tôi đề xuất

Trong 21 track của sequence 02 và 04, cả 21 có hệ số biến thiên kích thước bằng 0 và không có bước nhảy góc. Tôi đối chiếu thêm 20 track của sequence 01 và 03 để xem các ngưỡng có tách được ngoại lệ hay không.

| Ngưỡng giữ lại | Bằng chứng |
| --- | --- |
| `size_cv = 0.05` | 40/41 track có CV tối đa 0,0210. Track 3 của 01 đạt 0,1111. Chiều dài thay đổi 25% so với ba frame đầu, vượt mức 10% mà luật dùng để báo cờ. |
| `yaw_jump_deg = 120` | 40/41 track có bước nhảy lớn nhất 0°. Riêng track 2 của 03 nhảy 180°, đoạn bị gắn cờ là frame 6–9. |
| `v_max_car_ms = 50` | Trong 02 và 04, tốc độ trung vị của 8 xe chạy nằm trong 8,37–13,14 m/s. Ở 03, cả track 4 và 6 đều nhảy 84 m/s từ frame 11 sang 12. |

### Một cờ đã kiểm và điều khiến tôi đổi cách đánh giá

Nếu chỉ nhìn `size_cv = 0`, tôi sẽ xếp track 5 của sequence 04 cùng nhóm xe có kích thước ổn định. Khi đối chiếu chiều dài, tôi đổi thứ tự ưu tiên và đưa track này lên đầu danh sách kiểm tra. Cuboid dài **9,50 m** trong 20 frame, vượt trần lớp Car **3,50 m**. Một hộp có thể giữ nguyên kích thước sai suốt cả track.

Tôi dùng chương trình đo trên ảnh và cuboid đọc từ API CVAT 2.85. Trên cam01, ở frame 0 và 19, hình chiếu của track 5 rộng 155,44 và 155,95 px, trong khi detection rộng 109,40 và 110,90 px. Ở cả hai thời điểm, cụm điểm LiDAR chỉ trải 4,77 m theo chiều dài xe. Vì vậy tôi đánh giá cờ `size_plausible` đúng theo số đo và đề xuất kiểm lại chiều dài của riêng track 5, frame 0–19. Khi đối chiếu trực quan bằng AI trong CVAT 3D ở cả hai frame, góc Top và Side đều cho thấy hai đầu hộp nhô ra khỏi cụm điểm. Ở góc Front, bề ngang hộp gần khớp với cụm điểm. Kết quả ủng hộ sửa chiều dài trước.

### Dấu hiệu phân biệt calibration và đồng bộ

Tôi tin nhất vào thay đổi của xe đỗ so với xe chạy trên cùng camera. Ở sequence 01, cam03, từ frame 8, xe đỗ và xe chạy cùng lệch mạnh, lần lượt 18,78 và 20,41 px. Tôi nghi calibration. Với sequence 03, cam05, frame 0–9, xe đỗ chỉ lệch 2,06 px trong khi xe chạy lệch 12,62 px. Ghép detection với nhãn muộn hơn hai frame giúp giảm sai lệch ở cả đoạn 10–17. Vì thế tôi đề xuất kiểm tiếp thời gian ghép ảnh ngay cả khi bộ kiểm tra đã ngừng báo cờ.

## 3. Bằng chứng

- [Bảng sức khỏe 02](../../ket-qua/track_health_02.csv) và [04](../../ket-qua/track_health_04.csv) làm căn cứ chọn ngưỡng. Tôi đã kiểm tra lại 408 cuboid thuộc 21 track sau khi nạp hai task CVAT, không sửa nhãn gốc của bài kiểm định.
- [Nhật ký, dòng 2–3](../../ket-qua/audit_log.csv#L2-L3) ghi hai lượt đối chứng trên 02, track 8. [Dòng 4–8](../../ket-qua/audit_log.csv#L4-L8) ghi năm lượt trên 04 cho track 5 và 90. Trong CVAT, mục 11 mang thuộc tính `track_id=90`. Ở frame 4, 8 và 11, góc Top cho thấy lưới điểm nền, còn Side và Front không có cụm điểm thân xe. Số liệu xác nhận 0 điểm hỗ trợ trong 8 frame. Đây là bằng chứng cho cờ `no_support`, còn giả thuyết box ma cần loại trừ che khuất.
- [Báo cáo bộ kiểm tra](../../ket-qua/check_report.md) tổng hợp 8 cờ theo 6 luật, kết quả thử ngưỡng và số liệu slide 2–3. Nhật ký hiện dùng **7/30 lượt**. Cả hai cờ P2 đều khớp giữa quan sát 3D bằng AI và số đo qua API (**2/2**). Xem lại 5 frame đã ghi không tăng số lượt. Còn sáu cờ của 01 và 03 chờ kết quả xem ảnh từ P1 và P3. Tôi không tính các cờ này vào mẫu đã xem.
- AI hỗ trợ đọc trực quan các góc nhìn LiDAR trong CVAT, tổng hợp số liệu và soạn báo cáo. Tôi đối chiếu kết quả bằng cách chạy lại các luật trên 01–04, kiểm số liệu từ nhãn, LiDAR và detection 2D, rồi so với nhật ký. Các số đo camera do chương trình cục bộ tính. Phần quan sát 3D do AI thực hiện.

## 4. Exit ticket

1. **Xe đỗ khớp ảnh nhưng xe chạy lệch 10 px. Lỗi nhiều khả năng ở đâu, mã nguyên nhân gì?**

   Tôi nghi camera và LiDAR lệch thời điểm. Xe đỗ gần như giữ nguyên vị trí trong khoảng trễ, còn xe chạy đã đi thêm một đoạn. Tôi kiểm tra thêm xe nhanh và xe chậm trên cùng camera. Nếu độ lệch tăng theo chuyển động, tôi kiểm tra đồng hồ cảm biến (`SNS`) và cách ghép mốc thời gian khi xử lý dữ liệu (`PRC`).

2. **Vì sao phải khóa ngưỡng trước khi chạy sequence 05?**

   Sequence 05 dùng để xem các ngưỡng chọn từ 01–04 hoạt động thế nào trên dữ liệu mới. Nếu thấy kết quả rồi chỉnh ngưỡng, nhóm đã dùng chính tập kiểm tra để chọn tham số. Tag `lock-d27` lưu đúng cấu hình để coach đối chiếu với lần chạy duy nhất của 05.

3. **Cờ `implied_speed` báo 80 m/s ở một xe con. Hai nguyên nhân có thể, và một lượt mở ảnh để phân biệt.**

   Hai khả năng là hai xe bị đổi ID hoặc tâm cuboid bị đặt nhầm. Với nhịp 0,1 giây, 80 m/s tương ứng quãng nhảy 8 m. Tôi lấy tọa độ hai ID ở frame trước từ nhãn, rồi mở đúng một ảnh tại frame sau trên camera thấy cả hai vị trí. Nếu hai hộp đều khớp xe và cụm điểm nhưng mỗi ID chuyển sang xe kia, tôi nghi đổi ID. Nếu một hộp rơi vào khoảng trống trong khi xe vẫn ở gần vị trí cũ, tôi nghi đặt sai tâm. Khi xe bị che, tôi giữ kết luận ở mức chưa đủ bằng chứng.
