# Team · Day 27

## Thông tin nhóm

- Tên nhóm (mã nhóm): `N04` (SEED = `004`)
- Lớp / Level: `K5-L23`
- Nhánh thực hiện: `A` (ưu tiên hoàn thành trọn nhánh A đạt chuẩn; nếu kịp mốc phút 105 thì mở rộng nhánh B / Xưởng tính năng CVAT)
- Repo nhóm: `K5-L23-Day27-NguyenVanBao-2A20260310-Fusion-Audit-Student` *(Coach đã xác nhận giữ nguyên tên repo này)*

## Thành viên

Nhóm gồm 3 thành viên. Dùng cột `Bí danh` (`P1` … `P3`) khi ghi cột `reviewer` trong `ket-qua/audit_log.csv` và dùng `ID` (`101` … `103`) khi cần mã định danh nội bộ khác MSSV.

| STT | Họ tên | MSSV | GitHub / ID | Bí danh | Vai trò |
| --: | ------ | ---- | ----------- | ------- | ------- |
|   1 | Nguyễn Văn Bảo | 2A202603104 | `@baobao201` (ID: 101) | P1 | **Lead · Trưởng guideline · Người chạy lệnh & Git · Điều phối** (chạy `labkit`, `fusion_checks_l2.py`, chốt `thresholds.yaml`, cập nhật `flags_01..04.csv`, gắn tag `lock-d27`, chạy hold-out `sequence_05`, viết `group_report.md`) |
|   2 | Vũ Duy Khanh | 2A202603142 | `@o0DzeroK0o` (ID: 102) | P2 | **Trưởng nhật ký & Báo cáo bộ kiểm tra** (người duy nhất ghi `ket-qua/audit_log.csv`, giữ quỹ 30 lượt, viết `ket-qua/check_report.md`, phụ trách phân tích `track_health_02/04` & Slide 2–3) |
|   3 | Nguyễn Tuấn Điệp | 2A202603057 | `@diepnguyentuan` (ID: 103) | P3 | **Trưởng QC & Thiết kế Slide** (lập `ket-qua/qc6.csv`, `ket-qua/decision.md`, thiết kế 5 slide `ket-qua/present.pdf`, phụ trách phân tích `track_health_01/03`, tùy chọn điểm cộng `cvat_features.md`) |

*(Lưu ý kỹ thuật: Coach đã xác nhận nhóm 3 thành viên hợp lệ; cảnh báo `mới đọc được 3 MSSV` khi chạy `labkit --checkpoint` là bình thường, chỉ cần không có lỗi nào khác.)*

## Phân công máy CVAT, quyền sở hữu tệp và luồng Song song / Phụ thuộc

Chi tiết lệnh chạy và quy trình từng bước xem trong thư mục [guidelines/](guidelines/README.md):
- **Nguyễn Văn Bảo (P1 · ID 101 · Lead)**: [guidelines/101_NguyenVanBao_Lead.md](guidelines/101_NguyenVanBao_Lead.md) — giữ CVAT local cho `sequence_01` (T1 & T3) và `sequence_05` (T4 hold-out). Sở hữu ghi: `TEAM.md`, `ket-qua/track_health_01..04.csv`, `ket-qua/thresholds.yaml`, `ket-qua/flags_01..04.csv`, `ket-qua/flags_holdout.csv`, `report/team/group_report.md`, `report/team/2A202603104_NguyenVanBao.md`.
- **Vũ Duy Khanh (P2 · ID 102)**: [guidelines/102_VuDuyKhanh.md](guidelines/102_VuDuyKhanh.md) — giữ CVAT local cho `sequence_02` và `sequence_04` (dựng song song ngay ở T1–T2). Sở hữu ghi: `ket-qua/audit_log.csv` (**người duy nhất ghi** để không đếm trùng quỹ 30 lượt), `ket-qua/check_report.md`, `report/team/2A202603142_VuDuyKhanh.md`.
- **Nguyễn Tuấn Điệp (P3 · ID 103)**: [guidelines/103_NguyenTuanDiep.md](guidelines/103_NguyenTuanDiep.md) — giữ CVAT local cho `sequence_03` (dựng song song ngay ở T1–T2). Sở hữu ghi: `ket-qua/qc6.csv`, `ket-qua/decision.md`, `ket-qua/present.pdf`, `report/team/2A202603057_NguyenTuanDiep.md` (và tùy chọn `ket-qua/cvat_features.md`, `ket-qua/tinh-nang/`).

Tóm tắt điểm **Song song** và điểm **Đợi nhau (Phụ thuộc)**:
- **T1 (0–15′)**: Cả 3 **song song** giải nén `data/` và build/push CVAT (`seq01` máy Bảo, `seq02/04` máy Khanh, `seq03` máy Điệp). Sau đó **đợi Bảo** xong `seq01` để cả 3 cùng xem frame 0 và chốt mục T1 trong `TEAM.md`.
- **T2 (15–40′)**: **Đợi Bảo** chạy `labkit --health` tạo `track_health_01..04.csv` (~1 phút). Sau đó Khanh (`02, 04`) và Điệp (`01, 03`) **song song** phân tích phân bố gửi ngưỡng đề xuất cho Bảo chốt `ket-qua/thresholds.yaml`.
- **T3 (40–80′)**: **Đợi Bảo** chạy `fusion_checks_l2.py` sinh `flags_01..04.csv` (~1 phút). Sau đó cả 3 **song song** soi cờ trên CVAT theo máy được chia, nhưng **bắt buộc qua Khanh** duyệt lượt và ghi `audit_log.csv`. Cuối T3 (phút 75–80), **Bảo đợi Khanh** push `audit_log.csv` + `check_report.md` để kiểm `labkit --checkpoint flags` và gắn tag `lock-d27`.
- **T4 (80–95′)**: **Đợi tag `lock-d27`** và Coach phát `day27_holdout_seq05.zip`. Bảo chạy `sequence_05` đúng 1 lần sinh `flags_holdout.csv`; trong lúc đó Khanh và Điệp **song song** hoàn thiện `check_report.md`, khung `qc6.csv`, `decision.md` cho `seq01..04`.
- **T5 (95–135′)**: Sau khi có `flags_holdout.csv`, cả 3 **song song** hoàn thiện: Điệp chốt `qc6.csv`, `decision.md`, `present.pdf`; Khanh chốt `audit_log.csv`, `check_report.md`, số liệu Slide 2–3; Bảo chốt `group_report.md`, số liệu Slide 1 & 4; cả 3 tự viết báo cáo cá nhân + Exit ticket. Phút 128–135, **Bảo đợi Khanh & Điệp** push hết để chạy `labkit --checkpoint submit`.
- **T6 (135–180′)**: Cả 3 **song song** nộp URL fork công khai lên LMS và cùng trình bày 6′ (Bảo Slide 1 & 4, Khanh Slide 2 & 3, Điệp Slide 5).

## Ghi nhận T1 · Ba nhân chứng (frame 0, sequence 01)

- Xe đỗ track: Track `1` (`speed = 0.58 m/s`, 371 điểm LiDAR trong box; độ lệch chiếu `cam01: 0.96 px`, `cam05: 1.37 px`; các xe đỗ track 1–6 đều khớp, lệch 0.62–3.43 px)
- Xe chạy track: Track `7` (`speed = 13.05 m/s`, 380 điểm LiDAR trong box; độ lệch chiếu `cam01: 0.78 px`, `cam03: 2.95 px`, `cam05: 2.27 px`; các xe chạy track 7–10 đều khớp, lệch 0.34–2.95 px)
- Nhân chứng đang bất đồng (nếu có): Không có tại frame 0 — điểm LiDAR, cuboid 3D và hình chiếu lên cả 3 camera (`cam01`, `cam03`, `cam05`) đều đồng thuận (< 3.5 px, thấp hơn xa ngưỡng lô 0,5° ≈ 9 px)

## Cá nhân

Mỗi thành viên tạo một báo cáo riêng trong `report/team/` theo dạng `report/team/<MSSV>_<HoTen>.md`:

- `report/team/2A202603104_NguyenVanBao.md`
- `report/team/2A202603142_VuDuyKhanh.md`
- `report/team/2A202603057_NguyenTuanDiep.md`
