# Hướng dẫn Phân công & Điều phối Nhóm N04 · Day 27 (Fusion Audit)

Tài liệu này tổng hợp phân công công việc, quy ước đặt tên, bản đồ phụ thuộc (**Song song vs Đợi nhau**), quyền sở hữu tệp (tránh xung đột Git) và đường dẫn tới guideline chi tiết cho từng thành viên.

---

## 1. Thông tin chung & Quy ước hằng số

| Tham số | Giá trị cố định của nhóm | Ghi chú |
| --- | --- | --- |
| **Mã nhóm (`--group`)** | `N04` | Dùng khi tạo task CVAT (`D27-N04-seq0N`) |
| **SEED** | `004` | Dùng nếu có script/thử nghiệm ngẫu nhiên (nhánh B/C hoặc phép thử ngược) |
| **Nhánh mục tiêu** | Nhánh `A` (trọn vẹn trước phút 105) | Có thể mở rộng nhánh `B` hoặc điểm cộng `cvat_features.md` nếu dư giờ |
| **CVAT local** | `http://localhost:8080` (bản `≥ 2.84.0`) | Mỗi người chạy local trên máy riêng, không chia sẻ mật khẩu |
| **Ngân sách mở ảnh** | Tối đa **30 lượt** cả nhóm | ≤ 3 lượt/track, ≤ 10 lượt/sequence. Chỉ **Khanh (`P2`)** ghi `audit_log.csv` |
| **Mốc cứng 1** | **Phút 80** — Tag `lock-d27` | Bắt buộc push tag trước khi chạy `sequence_05` |
| **Mốc cứng 2** | **Phút 135** — `labkit --checkpoint submit` | Đủ hồ sơ `ket-qua/` + `report/team/` |

### Bảng thành viên & định danh

| ID nội bộ | Bí danh (`reviewer`) | Họ tên | GitHub | MSSV | Vai trò chính | Guideline chi tiết |
| :---: | :---: | --- | --- | --- | --- | --- |
| **`101`** | **`P1`** | **Nguyễn Văn Bảo** *(Lead)* | `@baobao201` | `2A202603104` | Lead · Trưởng guideline · Người chạy lệnh & Git · Điều phối | [101_NguyenVanBao_Lead.md](101_NguyenVanBao_Lead.md) |
| **`102`** | **`P2`** | **Vũ Duy Khanh** | `@o0DzeroK0o` | `2A202603142` | Trưởng nhật ký (`audit_log.csv`) · Báo cáo bộ kiểm tra (`check_report.md`) | [102_VuDuyKhanh.md](102_VuDuyKhanh.md) |
| **`103`** | **`P3`** | **Nguyễn Tuấn Điệp** | `@diepnguyentuan` | `2A202603057` | Trưởng QC (`qc6.csv`, `decision.md`) · Thiết kế 5 slide (`present.pdf`) | [103_NguyenTuanDiep.md](103_NguyenTuanDiep.md) |

---

## 2. Phân chia máy CVAT & Quyền sở hữu tệp (Zero Conflict)

> **Nguyên tắc vàng:** Mỗi tệp trong `ket-qua/` chỉ có **1 người duy nhất được quyền sửa & commit** để tuyệt đối không xảy ra merge conflict khi chạy đua với mốc 80′ và 135′.

| Thành viên | Sequence CVAT trên máy riêng | Tên Task CVAT | Tệp sở hữu ghi (độc quyền commit) |
| --- | --- | --- | --- |
| **Bảo (`101` / `P1`)** | `sequence_01` (T1, T3)<br>`sequence_05` (T4 hold-out) | `D27-N04-seq01`<br>`D27-N04-seq05` | `TEAM.md`<br>`ket-qua/track_health_01..04.csv`<br>`ket-qua/thresholds.yaml`<br>`ket-qua/flags_01..04.csv`<br>`ket-qua/flags_holdout.csv`<br>`report/team/group_report.md`<br>`report/team/2A202603104_NguyenVanBao.md` |
| **Khanh (`102` / `P2`)** | `sequence_02` (T3)<br>`sequence_04` (T3) | `D27-N04-seq02`<br>`D27-N04-seq04` | `ket-qua/audit_log.csv` *(duy nhất)*<br>`ket-qua/check_report.md`<br>`report/team/2A202603142_VuDuyKhanh.md` |
| **Điệp (`103` / `P3`)** | `sequence_03` (T3) | `D27-N04-seq03` | `ket-qua/qc6.csv`<br>`ket-qua/decision.md`<br>`ket-qua/present.pdf`<br>`report/team/2A202603057_NguyenTuanDiep.md`<br>*(tùy chọn)* `ket-qua/cvat_features.md`, `ket-qua/tinh-nang/` |

---

## 3. Bản đồ Song song vs Phụ thuộc (Đợi nhau) theo 6 chặng

```mermaid
flowchart TD
    S0["Trước buổi: Bảo mời collaborator -> Cả 3 SONG SONG cài Python & nâng CVAT >= 2.84"]
    S0 --> T1A["T1 (0-10'): SONG SONG giải nén data/ & dựng CVAT<br/>Bảo: seq01 | Khanh: seq02,04 | Điệp: seq03"]
    T1A --> T1B["T1 (10-15'): ĐỢI Bảo xong seq01 -> Cả 3 xem frame 0 -> Bảo chốt TEAM.md"]
    T1B --> T2A["T2 (15-17'): ĐỢI Bảo chạy labkit --health sinh track_health_01..04.csv"]
    T2A --> T2B["T2 (17-32'): SONG SONG đọc phân bố<br/>Khanh: 02,04 (size_cv, yaw, v_max)<br/>Điệp: 01,03 (calib_min, moving_px, no_support)<br/>Bảo: tổng quan 01..04"]
    T2B --> T2C["T2 (32-40'): ĐỢI Khanh & Điệp gửi đề xuất -> Bảo chốt thresholds.yaml & push"]
    T2C --> T3A["T3 (40-42'): ĐỢI Bảo chạy fusion_checks_l2.py sinh flags_01..04.csv & push"]
    T3A --> T3B["T3 (42-75'): SONG SONG soi CVAT (Bảo:01, Khanh:02/04, Điệp:03)<br/>Luật cứng: Mọi lượt mở ảnh qua Khanh duyệt & ghi audit_log.csv<br/>Bảo cập nhật checked/correct | Điệp nháp qc6 & decision"]
    T3B --> T3C["T3 (75-80'): ĐỢI Khanh push audit_log & check_report<br/>Bảo pull -> labkit --checkpoint flags -> TAG lock-d27 & PUSH"]
    T3C --> T4A["T4 (80-95'): ĐỢI tag lock-d27 & zip seq05 từ Coach<br/>Bảo chạy seq05 ĐÚNG 1 LẦN -> flags_holdout.csv<br/>SONG SONG: Khanh chốt check_report | Điệp dựng khung qc6 & decision (seq01..04)"]
    T4A --> T5A["T5 (95-128'): SONG SONG sau khi có flags_holdout.csv<br/>Điệp: qc6.csv, decision.md, present.pdf + báo cáo 103<br/>Khanh: chốt audit_log, số liệu Slide 2-3 + báo cáo 102<br/>Bảo: group_report.md, số liệu Slide 1&4 + báo cáo 101"]
    T5A --> T5B["T5 (128-135'): ĐỢI Khanh & Điệp push -> Bảo pull -> labkit --checkpoint submit -> PUSH"]
    T5B --> T6["T6 (135-180'): SONG SONG nộp link fork lên LMS + Trình bày 6' (Bảo S1,4 | Khanh S2,3 | Điệp S5)"]
```

### Tóm tắt nhanh các điểm ĐỢI NHAU quan trọng (Critical Handoffs)

| Thời điểm | Ai phải đợi ai? | Đợi điều gì? | Trong lúc đợi làm gì cho khỏi trống? |
| --- | --- | --- | --- |
| **T1 (phút 10)** | Khanh & Điệp đợi Bảo | Bảo dựng xong `D27-N04-seq01` trên CVAT | Khanh dựng `seq02`, `seq04`; Điệp dựng `seq03` song song |
| **T2 (phút 15–17)** | Khanh & Điệp đợi Bảo | Bảo chạy `labkit --health` sinh 4 file `track_health_01..04.csv` và push | Hoàn tất nạp CVAT `seq02/03/04` nếu chưa xong |
| **T2 (phút 32)** | Bảo đợi Khanh & Điệp | Nhận đề xuất 6 ngưỡng + con số phân bố | Bảo rà `track_health_01..04.csv` và kiểm tra sẵn `templates/thresholds.yaml` |
| **T3 (phút 40–42)** | Khanh & Điệp đợi Bảo | Bảo chạy `fusion_checks_l2.py` sinh `flags_01..04.csv` và push | Mở sẵn CVAT task trên máy mình |
| **T3 (phút 42–75)** | Cả nhóm phối hợp Khanh | Khanh cấp lượt trong quỹ 30 lượt & ghi `audit_log.csv` | Soi song song 3 máy; báo ngay bằng chat ngắn `(seq, frame, track_id, cam, reviewer, reason, finding)` |
| **T3 (phút 75)** | Bảo đợi Khanh | Khanh push `audit_log.csv` & `check_report.md` trước khi gắn tag `lock-d27` | Bảo hoàn tất điền `checked/correct` trong `flags_01..04.csv` |
| **T4 (phút 80–85)** | Khanh & Điệp đợi Bảo | Bảo push `lock-d27` và chạy `flags_holdout.csv` | Điệp tạo trước `qc6.csv` & `decision.md` cho `seq01..04`; Khanh viết trước phần báo cáo cá nhân |
| **T5 (phút 115)** | Điệp đợi Bảo & Khanh | Số liệu chốt cho Slide 1 & 4 (Bảo) và Slide 2 & 3 (Khanh) | Điệp hoàn thiện `qc6.csv`, `decision.md`, khung 5 slide và Slide 5 |
| **T5 (phút 128)** | Bảo đợi Khanh & Điệp | Push toàn bộ tệp sở hữu + báo cáo cá nhân để chạy `--checkpoint submit` | Bảo hoàn thiện `group_report.md` và báo cáo cá nhân `2A202603104_NguyenVanBao.md` |

---

## 4. Lưu ý kỹ thuật quan trọng (từ rà soát source code)

1. **Cảnh báo nhóm 3 người trong `labkit/__main__.py`:**
   - Dòng 98 của `labkit/__main__.py` kiểm tra `if len(mssvs) < 4:` và sẽ báo: `TEAM.md: mới đọc được 3 MSSV hợp lệ trong bảng thành viên (cần nhóm 4–5 người)`.
   - **Coach đã xác nhận nhóm 3 thành viên được phép.** Không tự ý sửa `labkit/__main__.py`; khi chạy `--checkpoint`, chỉ cần đảm bảo **không còn bất kỳ lỗi nào khác** ngoài dòng cảnh báo số lượng thành viên này.
2. **Tên repo trên GitHub:**
   - Coach đã xác nhận giữ nguyên tên repo hiện tại `K5-L23-Day27-NguyenVanBao-2A20260310-Fusion-Audit-Student` (đảm bảo chế độ **public**).
3. **Không commit dữ liệu cấm:**
   - Tuyệt đối không commit thư mục `data/`, zip task CVAT (phải lưu ra ngoài repo tại `../d27-cvat/`), ảnh `.jpg/.png`, file `.pcd/.bin`, mật khẩu CVAT hay `.env`.
4. **Quy tắc nhánh Git để tránh conflict:**
   - Vì mỗi người sở hữu tệp riêng biệt (không trùng file), cả nhóm có thể làm trực tiếp trên `main` nhưng **luôn chạy `git pull --rebase origin main` trước khi `git push`**, hoặc dùng nhánh cá nhân `member-101`, `member-102`, `member-103` rồi Bảo merge vào `main` trước phút 75 và phút 128. Khuyến nghị: **làm trên `main` + `git pull --rebase` trước khi push**, vì danh sách file hoàn toàn tách biệt.
5. **Nhắc hạn nộp LMS:**
   - Dù dùng chung 1 repo fork công khai, **cả 3 thành viên đều phải tự nộp URL fork lên LMS** bằng tài khoản cá nhân trước hạn `GMT+7` (ca sáng: 23h59 cùng ngày; ca chiều/tối: 11h59 hôm sau).
